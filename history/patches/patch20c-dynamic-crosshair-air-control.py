"""Patch 20c: dynamic crosshair and no automatic forward movement in the air.

- Dynamic crosshair: the crosshair now opens up while you move and closes when you stand
  still, like Fortnite. Standing still adds nothing, walking a little, sprinting and sliding
  more, and being in the air (jumping or falling) the most. Crouching and aiming still make it
  tighter, and shooting still blooms it. The change is smooth (it grows fast and settles back
  a bit slower) and it is the real spread: shots land inside the crosshair, so moving and
  jumping make your shots less accurate, just like the crosshair shows.
- Air control: skydiving and gliding used to push you forward even with the stick or keys
  released. Now you only move when you push the stick or press a move key; with nothing
  pressed you fall straight down.

Run: python3 patch20c-dynamic-crosshair-air-control.py path/to/storm-island.html
"""
import sys
f = sys.argv[1]
s = open(f, encoding='utf-8').read()


def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)


# 1. no forced forward movement while skydiving or gliding
rep("if(P.drop)my=Math.max(my,.45);\n", "")

# 2. movement spread, worked out every frame from how you move
rep("bloom:0,gl:0,", "bloom:0,mvs:0,gl:0,")
rep("{const s3=Math.hypot(P.x-(P.px||P.x),P.z-(P.pz||P.z))/dt;",
    "{const s3=Math.hypot(P.x-(P.px||P.x),P.z-(P.pz||P.z))/dt;{const t=P.drop||P.veh||P.bus||P.wait?0:P.air>.12?MVS.air:P.sl?MVS.run:s3>9?MVS.run:s3>1.2?MVS.walk:0,m=P.mvs||0;P.mvs=m+(t-m)*Math.min(1,dt*(t>m?12:5))}")
rep("function xh(){", "const MVS={walk:.016,run:.028,air:.045};\nfunction xh(){")

# 3. the shot spread and the crosshair both use it
rep("const sp=(W.sp+P.bloom)*(1-.55*AIM)*(P.cr?.7:1);",
    "const sp=(W.sp+(P.mvs||0)+P.bloom)*(1-.55*AIM)*(P.cr?.7:1);")
rep("(W.pel>1?Math.max(12,(W.sp+P.bloom+.045)*innerHeight/2/Math.tan(C.fov*Math.PI/360)):Math.max(8,(W.sp+P.bloom)*(1-.55*AIM)*(P.cr?.7:1)*innerHeight/2+4))",
    "(W.pel>1?Math.max(12,(W.sp+(P.mvs||0)*(1-.55*AIM)*(P.cr?.7:1)+P.bloom+.045)*innerHeight/2/Math.tan(C.fov*Math.PI/360)):Math.max(8,(W.sp+(P.mvs||0)+P.bloom)*(1-.55*AIM)*(P.cr?.7:1)*innerHeight/2+4))")

open(f, 'w', encoding='utf-8').write(s)
print('patch20c ok')
