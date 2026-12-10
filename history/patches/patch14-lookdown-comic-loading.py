#!/usr/bin/env python3
"""Patch 14: look straight down, and a comic-poster style match loading screen.

- Camera pitch can now go to about 89 degrees down (was about 57 degrees),
  for touch, mouse and arrow-key look.
- Loading screen hero: cel shading (3 flat tones), black ink outlines,
  focus lines bursting from behind the character, halftone dots, a white
  flash halo behind the character and a heavier glowing reticle.
  The character is still the player's own outfit.
"""
import sys
p = sys.argv[1] if len(sys.argv) > 1 else '/home/user/storm-island-project/game/storm-island.html'
s = open(p, encoding='utf8').read()


def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)


# ---- look straight down -------------------------------------------------
rep("P.pitch=Math.min(1,P.pitch+lk*.6)", "P.pitch=Math.min(PMAX,P.pitch+lk*.6)")
rep("P.pitch=Math.max(-.5,Math.min(1,P.pitch+", "P.pitch=Math.max(-.5,Math.min(PMAX,P.pitch+", 3)
rep("let HR=null;function heroArt", "const PMAX=1.55;let HR=null;function heroArt")

# ---- comic style hero ---------------------------------------------------
rep("const cm=new T.PerspectiveCamera(27,1,.1,60);cm.position.set(2.2,.1,8.6);cm.lookAt(-.75,1.1,0);r.render(sc,cm);HR={r,sc}}",
    "comicify(pv);const cm=new T.PerspectiveCamera(27,1,.1,60);cm.position.set(2.2,.1,8.6);cm.lookAt(-.75,1.1,0);r.render(sc,cm);HR={r,sc}}")
rep("sc.add(new T.AmbientLight(0x662222,.7));const k1=new T.DirectionalLight(0xff2a2a,1.7);k1.position.set(-4,2.5,2);const k2=new T.DirectionalLight(0xffffff,1);k2.position.set(3,2,4);const k3=new T.DirectionalLight(0xff8a6a,.6);k3.position.set(0,-3,3);sc.add(k1,k2,k3);",
    "sc.add(new T.AmbientLight(0xffd0c8,.55));const k1=new T.DirectionalLight(0xff3a30,.9);k1.position.set(-4,2.5,2);const k2=new T.DirectionalLight(0xffffff,.95);k2.position.set(3,3,4);sc.add(k1,k2);")

# comicify(): toon materials with a 3-step ramp, plus inverted-hull ink outlines
rep("function heroFree(){",
    "function comicify(root){const d=new Uint8Array([70,70,70,255,165,165,165,255,255,255,255,255]),gm=new T.DataTexture(d,3,1,T.RGBAFormat);gm.minFilter=gm.magFilter=T.NearestFilter;gm.generateMipmaps=false;gm.needsUpdate=true;"
    "const ink=new T.MeshBasicMaterial({color:0x14050a,side:T.BackSide}),ms=[];root.updateMatrixWorld(true);root.traverse(o=>{if(o.isMesh&&!o.userData.ink)ms.push(o)});"
    "const v=new T.Vector3();for(const o of ms){const m=Array.isArray(o.material)?o.material[0]:o.material;if(!m||!m.color)continue;"
    "const tm=new T.MeshToonMaterial({color:m.color.clone(),gradientMap:gm,transparent:!!m.transparent,opacity:m.opacity==null?1:m.opacity});if(m.emissive&&m.emissive.getHex()){tm.emissive=m.emissive.clone();tm.emissiveIntensity=m.emissiveIntensity||1}o.material=tm;"
    "if(m.transparent&&m.opacity<.6)continue;const gq=o.geometry;if(!gq)continue;if(!gq.boundingBox)gq.computeBoundingBox();const bb=gq.boundingBox,sz=bb.getSize(new T.Vector3()),ce=bb.getCenter(new T.Vector3());o.getWorldScale(v);"
    "const t=.024,f=(a,w)=>a>1e-4?1+2*t/(a*Math.max(1e-3,Math.abs(w))):1,sx=f(sz.x,v.x),sy=f(sz.y,v.y),sz2=f(sz.z,v.z);if(Math.max(sz.x*v.x,sz.y*v.y,sz.z*v.z)<.05)continue;"
    "const h=new T.Mesh(gq,ink);h.userData.ink=1;h.scale.set(sx,sy,sz2);h.position.set(ce.x*(1-sx),ce.y*(1-sy),ce.z*(1-sz2));o.add(h)}}\n"
    "function heroFree(){")
rep("function heroFree(){if(!HR)return;try{HR.sc.traverse(o=>{if(o.geometry)o.geometry.dispose()});",
    "function heroFree(){if(!HR)return;try{HR.sc.traverse(o=>{if(o.geometry)o.geometry.dispose();if(o.isMesh&&o.material&&o.material.isMeshToonMaterial){if(o.material.gradientMap)o.material.gradientMap.dispose();o.material.dispose()}});")

# ---- poster layers -------------------------------------------------------
rep('<div id="mload"><div class="spd" id="mlspd"></div>',
    '<div id="mload"><div class="mlf"></div><div class="spd" id="mlspd"></div><div class="mlg"></div>')
rep('<canvas id="mlcv" width="900" height="900"></canvas><div class="mlv"></div>',
    '<canvas id="mlcv" width="900" height="900"></canvas><div class="mlh"></div><div class="mlv"></div>')
rep("#mload .mlv{",
    "#mload .mlf{position:absolute;inset:0;background:repeating-conic-gradient(from 3deg at 60% 46%,rgba(255,255,255,0) 0 3.1deg,rgba(255,240,235,.2) 3.1deg 3.6deg,rgba(255,255,255,0) 3.6deg 5.3deg,rgba(60,0,0,.22) 5.3deg 5.7deg);-webkit-mask:radial-gradient(circle at 60% 46%,transparent 17%,#000 48%);mask:radial-gradient(circle at 60% 46%,transparent 17%,#000 48%);animation:mlfl .5s steps(2) infinite}\n"
    "@keyframes mlfl{to{transform:rotate(1.2deg) scale(1.01)}}\n"
    "#mload .mlg{position:absolute;left:60%;top:46%;width:min(95vh,80vw);height:min(95vh,80vw);transform:translate(-50%,-50%);background:radial-gradient(circle,rgba(255,250,240,.9) 0,rgba(255,180,150,.55) 22%,rgba(255,60,40,.15) 45%,transparent 62%);pointer-events:none}\n"
    "#mload .mlh{position:absolute;inset:0;background-image:radial-gradient(rgba(40,0,0,.34) 1.3px,transparent 1.8px);background-size:8px 8px;-webkit-mask:linear-gradient(115deg,transparent 45%,#000 85%);mask:linear-gradient(115deg,transparent 45%,#000 85%);pointer-events:none}\n"
    "#mload .mlv{")
rep("#mload .ret{position:absolute;left:3%;top:4%;width:min(52vh,42vw);overflow:visible;fill:none;stroke:#fff;stroke-width:3.5;",
    "#mload .ret{position:absolute;left:3%;top:4%;width:min(52vh,42vw);overflow:visible;fill:none;stroke:#fff;stroke-width:4.5;")
rep("#mlcv{position:absolute;right:0;bottom:-4%;height:min(112vh,96vw);width:auto;filter:drop-shadow(0 0 18px rgba(255,70,70,.9))}",
    "#mlcv{position:absolute;right:0;bottom:-4%;height:min(112vh,96vw);width:auto;filter:drop-shadow(0 0 2px #fff) drop-shadow(0 0 3px #fff) drop-shadow(0 0 22px rgba(255,90,70,.9))}")

open(p, 'w', encoding='utf8').write(s)
print('patch14 ok')
