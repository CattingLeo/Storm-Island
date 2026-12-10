#!/usr/bin/env python3
"""Patch 16: bullet fixes found by the bullet audit (dev/tests/s16-bullet-audit.js).

1. Point blank: shots started at the gun muzzle, 0.7 in front of you, so an enemy
   closer than about 1.5 was often missed. Bullets now start at your chest and fly
   out through the muzzle, for you and for bots.
2. Long range: the aim point was only searched to 150 units, so past about 170 every
   shot missed, even with snipers. Now searched to 420 units, and things between the
   camera and you are ignored.
3. Crouch / slide: shots now come from your lowered gun.
4. Shotgun pellets spread in a fixed pattern around where you aim (it used to change
   with the direction you faced and when looking down).
5. Memory: every bullet, flash and spark made a new 3D shape that was never freed
   (a slow GPU memory leak). They now reuse shared shapes and materials; destroyed
   builds free theirs.
6. Speed: bullets check only the players, builds and cars near their path each frame
   instead of everything on the map at every step.
7. Builds take damage from the weapon's damage (sniper 105, AR 33, pump pellets 13
   each) instead of a flat 25 for every bullet.
8. Shotgun pellets that hit the same target show one combined damage number and one
   hit sound.
"""
import sys
p = sys.argv[1] if len(sys.argv) > 1 else '/home/user/storm-island-project/game/storm-island.html'
s = open(p, encoding='utf8').read()


def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:100])
    s = s.replace(a, b)


def rep_in_fn(name, a, b, n=1):
    """replace only inside function `name`"""
    global s
    i = s.index('function ' + name + '(')
    j = s.index('{', i); d = 0; k = j
    while True:
        if s[k] == '{': d += 1
        elif s[k] == '}':
            d -= 1
            if d == 0: break
        k += 1
    body = s[i:k + 1]
    c = body.count(a)
    assert c == n, (name, c, a[:80])
    s = s[:i] + body.replace(a, b) + s[k + 1:]


# ---- shared shapes / materials -------------------------------------------
rep("function shot(o,d,v,c,own,dm,life,by,ex){const m=new T.Mesh(ex?new T.BoxGeometry(.3,.3,1.2):new T.BoxGeometry(.08,.08,own?3.2:1.8),new T.MeshBasicMaterial({color:c,fog:false}));m.position.copy(o);m.lookAt(o.clone().add(d));S.add(m);bl.push({m,p:o.clone(),v:d.clone().multiplyScalar(v),t:life||1.4,own,by,dm:dm||10,ex})}",
    "let BGEO=null,SID=0,HMS=-1;const BMAT={},UPV=new T.Vector3(0,1,0);\n"
    "function bgeo(){return BGEO||(BGEO={o:new T.BoxGeometry(.08,.08,3.2),b:new T.BoxGeometry(.08,.08,1.8),x:new T.BoxGeometry(.3,.3,1.2),s:new T.SphereGeometry(1,8,6),p:new T.SphereGeometry(1,5,4)})}\n"
    "function bmat(c){return BMAT[c]||(BMAT[c]=new T.MeshBasicMaterial({color:c,fog:false}))}\n"
    "function pelDir(d0,h,v){const rt=new T.Vector3().crossVectors(d0,UPV);if(rt.lengthSq()<1e-6)rt.set(1,0,0);rt.normalize();const up=new T.Vector3().crossVectors(rt,d0),a=Math.random()*6.2832,r=Math.sqrt(Math.random());return d0.clone().addScaledVector(rt,Math.cos(a)*r*h).addScaledVector(up,Math.sin(a)*r*v).normalize()}\n"
    "function rayL(o,d,t0,t1){const ax=o.x+d.x*t0,az=o.z+d.z*t0,vx=d.x*(t1-t0),vz=d.z*(t1-t0),l2=vx*vx+vz*vz||1,nr=(x,z,q)=>{let u=((x-ax)*vx+(z-az)*vz)/l2;u=u<0?0:u>1?1:u;const qx=ax+vx*u-x,qz=az+vz*u-z;return qx*qx+qz*qz<q*q};"
    "return{s:st.filter(e=>nr(e.x,e.z,3.2)),v:vehs.filter(e=>!e.dead&&nr(e.x,e.z,4.6)),b:bots.filter(e=>e.a&&nr(e.x,e.z,1.6))}}\n"
    "function shot(o,d,v,c,own,dm,life,by,ex){const G=bgeo(),m=new T.Mesh(ex?G.x:own?G.o:G.b,bmat(c));m.position.copy(o);m.lookAt(o.clone().add(d));S.add(m);bl.push({m,p:o.clone(),v:d.clone().multiplyScalar(v),t:life||1.4,own,by,dm:dm||10,ex,sid:SID})}")
rep("function flash(o,c,r){const m=new T.Mesh(new T.SphereGeometry(r||.22,8,6),new T.MeshBasicMaterial({color:c||0xffe066,fog:false}));m.position.copy(o);",
    "function flash(o,c,r){const m=new T.Mesh(bgeo().s,bmat(c||0xffe066));m.scale.setScalar(r||.22);m.position.copy(o);")
rep("function burst(x,y,z,c,n,sp){for(let i=0;i<n;i++){const m=new T.Mesh(new T.SphereGeometry(.09+Math.random()*.07,5,4),new T.MeshBasicMaterial({color:c,fog:false}));m.position.set(x,y,z);const a=rnd(0,6.28),u=rnd(.3,1)*(sp||4);fxp.push({m,",
    "function burst(x,y,z,c,n,sp){const G=bgeo(),mt=bmat(c);for(let i=0;i<n;i++){const r=.09+Math.random()*.07,m=new T.Mesh(G.p,mt);m.scale.setScalar(r);m.position.set(x,y,z);const a=rnd(0,6.28),u=rnd(.3,1)*(sp||4);fxp.push({m,r,")
rep("f.m.scale.setScalar(Math.max(.05,f.t*1.6))", "f.m.scale.setScalar((f.r||1)*Math.max(.05,f.t*1.6))")
rep("function hitS(s,n){s.hp-=n;if(s.hp<=0){S.remove(s.m);",
    "function hitS(s,n){s.hp-=n;if(s.hp<=0){S.remove(s.m);s.m.traverse(o=>{if(o.geometry)o.geometry.dispose();if(o.material)o.material.dispose()});")

# ---- bhit can take short candidate lists -----------------------------------
rep("function bhit(p,own,by,nu){", "function bhit(p,own,by,nu,L){")
rep_in_fn('bhit', "for(const s of st){", "for(const s of L?L.s:st){")
rep_in_fn('bhit', "for(const v of vehs)", "for(const v of L?L.v:vehs)")
rep_in_fn('bhit', "for(const b of bots)", "for(const b of L?L.b:bots)")

# ---- aim point: from just in front of you out to 420 units ------------------
rep("function aimPt(r){const p=new T.Vector3();for(let t=4.5;t<150;t+=t<60?.3:1){p.copy(r.origin).addScaledVector(r.direction,t);if(bhit(p,1))return p}return p}",
    "function aimPt(r){const o=r.origin,d=r.direction,p=new T.Vector3(),t0=Math.max(.3,(P.x-o.x)*d.x+(P.y+1.2-o.y)*d.y+(P.z-o.z)*d.z-.7),L=rayL(o,d,t0,420);"
    "for(let t=t0;t<420;t+=t<60?.25:t<200?.4:.6){p.copy(o).addScaledVector(d,t);if(bhit(p,1,undefined,0,L))return p}return p.copy(o).addScaledVector(d,1000)}")

# ---- bullets: per-frame candidate lists ------------------------------------
rep("function updB(dt){for(let i=bl.length-1;i>=0;i--){const b=bl[i];b.t-=dt;const n=Math.ceil(b.v.length()*dt/.18),sx=b.v.x*dt/n,sy=b.v.y*dt/n,sz=b.v.z*dt/n;let h=null;\nfor(let j=0;j<n&&!h;j++){b.p.x+=sx;b.p.y+=sy;b.p.z+=sz;h=bhit(b.p,b.own,b.by)}",
    "function updB(dt){for(let i=bl.length-1;i>=0;i--){const b=bl[i];b.t-=dt;const vl=b.v.length(),n=Math.ceil(vl*dt/.18),sx=b.v.x*dt/n,sy=b.v.y*dt/n,sz=b.v.z*dt/n,L=rayL(b.p,b.v.clone().divideScalar(vl||1),0,vl*dt);let h=null;\nfor(let j=0;j<n&&!h;j++){b.p.x+=sx;b.p.y+=sy;b.p.z+=sz;h=bhit(b.p,b.own,b.by,0,L)}")

# ---- player shots: start at the chest, lowered when crouched / sliding ------
rep("const tg=aimPt(rc.ray);\nconst fx=-Math.sin(P.yaw),fz=-Math.cos(P.yaw),o=new T.Vector3(P.x+fx*.7+fz*.4,P.y+1.25,P.z+fz*.7-fx*.4);\nlet dv=tg.sub(o);if(dv.dot(rc.ray.direction)<=0)dv=rc.ray.direction.clone();const d0=dv.normalize();for(let i=0;i<W.pel;i++){const d=W.pel>1?d0.clone().add(new T.Vector3(rnd(-.05,.05),rnd(-.03,.03),rnd(-.05,.05))).normalize():d0;shot(o,d,",
    "const tg=aimPt(rc.ray);SID++;\nconst fx=-Math.sin(P.yaw),fz=-Math.cos(P.yaw),gy=P.y+(P.sl?.8:1.25-.45*(P.cq||0)),o=new T.Vector3(P.x+fx*.7+fz*.4,gy,P.z+fz*.7-fx*.4),c0=new T.Vector3(P.x,gy,P.z);\nlet dv=tg.sub(c0);if(dv.x*fx+dv.z*fz<-.3||dv.lengthSq()<.01)dv=rc.ray.direction.clone();const d0=dv.normalize();for(let i=0;i<W.pel;i++){const d=W.pel>1?pelDir(d0,.05,.035):d0;shot(c0,d,")

# ---- bot shots: same, from the bot's chest ----------------------------------
rep("o=new T.Vector3(b.x+Math.sin(b.g.rotation.y)*.7,b.y+1.3,b.z+Math.cos(b.g.rotation.y)*.7),t=new T.Vector3(tg.x+rnd(-e,e),tg.y+1.1+rnd(-e,e)*.6,tg.z+rnd(-e,e)),d0=t.sub(o).normalize();\nfor(let i=0;i<W.pel;i++){const dr=W.pel>1?d0.clone().add(new T.Vector3(rnd(-.06,.06),rnd(-.04,.04),rnd(-.06,.06))).normalize():d0;shot(o,dr,",
    "o=new T.Vector3(b.x+Math.sin(b.g.rotation.y)*.7,b.y+1.3,b.z+Math.cos(b.g.rotation.y)*.7),c0=new T.Vector3(b.x,b.y+1.3,b.z),t=new T.Vector3(tg.x+rnd(-e,e),tg.y+1.1+rnd(-e,e)*.6,tg.z+rnd(-e,e)),d0=t.sub(c0).normalize();SID++;\nfor(let i=0;i<W.pel;i++){const dr=W.pel>1?pelDir(d0,.06,.04):d0;shot(c0,dr,")

# ---- hits: build damage from the weapon, one number per shotgun blast -------
rep("if(h.k){hitS(h,b.own?25:15);return}", "if(h.k){hitS(h,Math.max(5,Math.round(b.dm*(b.own?1:.8))));return}")
rep("if(b.own){HTn++;h.hb=3;if(SET.dn)dnum(p,n,head);hitm(head)}",
    "if(b.own){HTn++;h.hb=3;const g=h._dg;if(g&&g.sid===b.sid&&g.el&&g.el.isConnected){g.n+=n;g.el.textContent=g.n;if(head)g.el.classList.add('c')}else h._dg=SET.dn?{sid:b.sid,n,el:dnum(p,n,head)}:null;if(HMS!==b.sid||head){HMS=b.sid;hitm(head)}}")
rep("document.body.appendChild(d);setTimeout(()=>d.remove(),800)}", "document.body.appendChild(d);setTimeout(()=>d.remove(),800);return d}")

open(p, 'w', encoding='utf8').write(s)
print('patch16 ok')
