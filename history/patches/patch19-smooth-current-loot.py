#!/usr/bin/env python3
"""Patch 19: smoother (less blocky) look and the current-season loot pools.

Less blocky:
- New rbox() helper: a box with rounded edges and smooth shading (cached and shared).
- Characters: rounded body, arms and legs; rounder head, hands and hair.
- Cars: rounded body, cabin and roof; rounder wheels with hubcaps.
- Chests, weapons, heals, ammo boxes: rounded.
- Rocks: lumpy rounded rocks (own instanced mesh, still the same collision boxes;
  they still break and get repaired between matches).
- Trees: mergeG kept flat (faceted) normals; it now keeps the smooth ones, so pine trees,
  snow caps, oaks and cacti are smooth shaded.
  Pine cones have 10 sides instead of 8. Bushes are 3 smooth lumps instead of one 7-sided ball.

Loot pools (researched December 2026, the season that started on December 5, 2026),
with generic names:
- Battle Royale / Zero Build: Scoped Assault Rifle, Anti-Shield Rifle (extra damage to
  shields), Auto Shotgun (magazine grows +2 per elimination), Slug Shotgun (the slug
  breaks into ricochet fragments), Rush SMG (fires faster right after sprinting), Final
  Shot Revolver (5 rounds, the last one hits much harder), Marksman Rifle (scope);
  Assault Rifle, Pump Shotgun, Precision SMG (quiet: bots do not hear it) and Pistol are
  back. No Jug, Rocket Launcher, Minigun or snipers. Bandages now heal to 100.
  New items: Sticky Grenade, Bounce Pad, Wall Climbers, Shield Barrel, Pepper Splash.
  Exotic versions: Auto Shotgun (hits put a shell back in the magazine) and Slug Shotgun
  (fragments explode).
- Reload: Tactical AR added; Pistol, Hunting Rifle and Rocket Launcher vaulted;
  Bounce Pads added.
- Blitz: the new guns plus Wall Climbers; Bandages and Medkits; you drop in with a Rare
  new weapon and a Shield Bubble (blocks bullets for 12 s).
- Floor ammo now matches the guns in the pool (no rockets where there is no launcher).

Storm: when the camera is in the storm the whole screen is tinted purple and the wall
fades (a tiny last circle looked like a purple wedge behind you); the last two circles
are at least 10 m and 6 m wide (the last one was 3 m).
"""
import sys
p = sys.argv[1] if len(sys.argv) > 1 else '/home/user/storm-island-project/game/storm-island.html'
s = open(p, encoding='utf8').read()


def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:100])
    s = s.replace(a, b)


def rep_after(marker, a, b):
    global s
    i = s.index(marker)
    assert s[i:].count(a) == 1, (s[i:].count(a), a[:100])
    s = s[:i] + s[i:].replace(a, b)


# ---------------------------------------------------------------- smooth shapes
RBOX = r"""
const RBC={};
function rbox(w,h,d,r,q,ty){const key=w+','+h+','+d+','+r+','+q+','+(ty?1:0);if(RBC[key])return RBC[key];
const s=q>1?5:3,H=[w/2,h/2,d/2];r=Math.min(r,H[0],H[1],H[2]);const A=H.map(x=>x-r),L=H.map((x,j)=>q>1?[-x,-A[j]-r*.414,-A[j],A[j],A[j]+r*.414,x]:[-x,-A[j],A[j],x]),g=new T.BoxGeometry(w,h,d,s,s,s),p=g.attributes.position,n=g.attributes.normal,v=[0,0,0],e=[0,0,0];
for(let i=0;i<p.count;i++){const u=[p.getX(i),p.getY(i),p.getZ(i)];let l=0;for(let j=0;j<3;j++){v[j]=L[j][Math.round((u[j]+H[j])/(2*H[j])*s)];const c=Math.max(-A[j],Math.min(A[j],v[j]));e[j]=v[j]-c;l+=e[j]*e[j];v[j]=c}l=Math.sqrt(l)||1;for(let j=0;j<3;j++){e[j]/=l;v[j]+=e[j]*r}p.setXYZ(i,v[0],v[1],v[2]);n.setXYZ(i,e[0],e[1],e[2])}
if(ty)g.translate(0,-h/2,0);return RBC[key]=g}
function sph(r){const g=new T.IcosahedronGeometry(r,0),p=g.attributes.position,n=g.attributes.normal;for(let i=0;i<p.count;i++){const l=Math.hypot(p.getX(i),p.getY(i),p.getZ(i));n.setXYZ(i,p.getX(i)/l,p.getY(i)/l,p.getZ(i)/l)}return g}
function rockGeo(){const g=rbox(1,1,1,.36,1).clone(),p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),k=1+.08*Math.sin(x*9.1+y*4.3)*Math.cos(z*7.7-y*3.1)+.05*Math.sin((x+z)*13.3+y*5);p.setXYZ(i,x*k,y*(k*.9+.1),z*k)}return g}
"""
rep("const C=new T.PerspectiveCamera(70,1,.1,1500);", "const C=new T.PerspectiveCamera(70,1,.1,1500);" + RBOX)

# mergeG keeps the smooth normals of the parts (was computeVertexNormals on non-indexed = flat)
rep("m.setAttribute('normal',new T.Float32BufferAttribute(ns,3));m.computeVertexNormals();return m}",
    "m.setAttribute('normal',new T.Float32BufferAttribute(ns,3));return m}")

# characters
rep("B=(w,h,d,c,x,y,z,t)=>{const m=new T.Mesh(new T.BoxGeometry(w,h,d),M(c));if(t)m.geometry.translate(0,-h/2,0);m.position.set(x,y,z);m.castShadow=true;return m};",
    "B=(w,h,d,c,x,y,z,t)=>{const m=new T.Mesh(w<.2?new T.BoxGeometry(w,h,d):rbox(w,h,d,Math.min(w,d)*.42,1,t),M(c));m.position.set(x,y,z);m.castShadow=true;return m};")
rep("h=new T.Mesh(new T.SphereGeometry(.28,12,10),M(0xffd9b0)),lL=B(",
    "h=new T.Mesh(new T.SphereGeometry(.28,14,11),M(0xffd9b0)),lL=B(")
rep("for(const a of[aL,aR]){const q=new T.Mesh(new T.SphereGeometry(.13,8,6),sk);q.position.y=-.74;a.add(q)}for(const l of[lL,lR]){const q=new T.Mesh(new T.BoxGeometry(.34,.16,.46),dk);q.position.set(0,-.66,.06);l.add(q)}const bt=new T.Mesh(new T.BoxGeometry(.84,.12,.54),dk);bt.position.y=.66;const hr=new T.Mesh(new T.SphereGeometry(.3,12,8,0,6.28,0,1.25),M(0x4a2f1f));",
    "for(const a of[aL,aR]){const q=new T.Mesh(new T.SphereGeometry(.13,8,6),sk);q.position.y=-.74;a.add(q)}for(const l of[lL,lR]){const q=new T.Mesh(new T.BoxGeometry(.34,.16,.46),dk);q.position.set(0,-.66,.06);l.add(q)}const bt=new T.Mesh(new T.BoxGeometry(.84,.12,.54),dk);bt.position.y=.66;const hr=new T.Mesh(new T.SphereGeometry(.3,14,7,0,6.28,0,1.25),M(0x4a2f1f));")

# cars
rep("add(new T.BoxGeometry(2.1,.7,4.4),bm,0,.78,0);add(new T.BoxGeometry(1.86,.58,2.2),M(0x9fd6ff),0,1.42,-.3);add(new T.BoxGeometry(1.96,.12,2),bm,0,1.76,-.3);for(const sx of[-.9,.9])add(new T.BoxGeometry(.12,.6,.18),bm,sx,1.42,.75);",
    "add(rbox(2.1,.7,4.4,.28,2),bm,0,.78,0);add(rbox(1.86,.58,2.2,.22,1),M(0x9fd6ff),0,1.42,-.3);add(rbox(1.96,.12,2,.06,1),bm,0,1.76,-.3);for(const sx of[-.9,.9])add(new T.BoxGeometry(.12,.6,.18),bm,sx,1.42,.75);")
rep("const wg=new T.CylinderGeometry(.42,.42,.32,14),wm=M(0x151515);for(const sx of[-1.02,1.02])for(const sz of[-1.4,1.4]){const w=add(wg,wm,sx,.42,sz);w.rotation.z=Math.PI/2}",
    "const wg=VWG||(VWG=new T.CylinderGeometry(.42,.42,.32,18)),hg=VHG||(VHG=new T.CylinderGeometry(.22,.22,.34,10)),wm=M(0x151515),hm=M(0xb8bec8);for(const sx of[-1.02,1.02])for(const sz of[-1.4,1.4]){const w=add(wg,wm,sx,.42,sz);w.rotation.z=Math.PI/2;const u=add(hg,hm,sx,.42,sz);u.rotation.z=Math.PI/2}")
rep("function vcar(x,z){", "let VWG=null,VHG=null;function vcar(x,z){")

# chests
rep("bg:CHG.b||(CHG.b=new T.BoxGeometry(1.4,.8,.9)),lg:CHG.l||(CHG.l=new T.BoxGeometry(1.4,.4,.9)),",
    "bg:CHG.b||(CHG.b=rbox(1.4,.8,.9,.1,1)),lg:CHG.l||(CHG.l=rbox(1.4,.4,.9,.17,1)),")

# weapons, heals, ammo on the ground
rep("B=(x,y,z,sx,sy,sz,m)=>{const b=new T.Mesh(new T.BoxGeometry(sx,sy,sz),m||D);b.position.set(x,y,z);g.add(b)};",
    "B=(x,y,z,sx,sy,sz,m)=>{const q=Math.min(sx,sy,sz),b=new T.Mesh(q<.15?new T.BoxGeometry(sx,sy,sz):rbox(sx,sy,sz,q*.4,1),m||D);b.position.set(x,y,z);g.add(b)};")
rep("B=(sx,sy,sz,x,y,z,m)=>{const b=new T.Mesh(new T.BoxGeometry(sx,sy,sz),m);b.position.set(x,y,z);g.add(b)};",
    "B=(sx,sy,sz,x,y,z,m)=>{const b=new T.Mesh(rbox(sx,sy,sz,Math.min(sx,sy,sz)*.4,1),m);b.position.set(x,y,z);g.add(b)};")
rep("function ammoMesh(a){const g=new T.Group(),c=AC[a],b=new T.Mesh(new T.BoxGeometry(.7,.4,.45),",
    "function ammoMesh(a){const g=new T.Group(),c=AC[a],b=new T.Mesh(rbox(.7,.4,.45,.1,1),")
rep("const k=new T.Mesh(new T.CylinderGeometry(.08,.08,.35,6),new T.MeshLambertMaterial({color:0xd9b45a}))",
    "const k=new T.Mesh(new T.CylinderGeometry(.08,.08,.35,10),new T.MeshLambertMaterial({color:0xd9b45a}))")

# trees, cacti, bushes, flowers
rep("const ic=mI(mergeG([new T.ConeGeometry(2.4,4,8).translate(0,-1,0),new T.ConeGeometry(1.8,3.4,8).translate(0,1.2,0),new T.ConeGeometry(1.15,2.4,8).translate(0,2.8,0)]),WM(),pn.length),ik=mI(new T.CylinderGeometry(.3,.4,2),TM,pn.length)",
    "const ic=mI(mergeG([new T.ConeGeometry(2.4,4,10).translate(0,-1,0),new T.ConeGeometry(1.8,3.4,10).translate(0,1.2,0),new T.ConeGeometry(1.15,2.4,10).translate(0,2.8,0)]),WM(),pn.length),ik=mI(new T.CylinderGeometry(.3,.4,2,10),TM,pn.length)")
rep("ok2=mI(new T.CylinderGeometry(.35,.5,3),TM,ok.length),cap=mI(mergeG([new T.ConeGeometry(1.43,2.2,8).translate(0,-.1,0),new T.ConeGeometry(1.08,1.87,8).translate(0,1.97,0),new T.ConeGeometry(.7,1.32,8).translate(0,3.34,0)])",
    "ok2=mI(new T.CylinderGeometry(.35,.5,3,10),TM,ok.length),cap=mI(mergeG([new T.ConeGeometry(1.43,2.2,10).translate(0,-.1,0),new T.ConeGeometry(1.08,1.87,10).translate(0,1.97,0),new T.ConeGeometry(.7,1.32,10).translate(0,3.34,0)])")
rep("const cm=mI(mergeG([new T.CylinderGeometry(.42,.48,4.2,8),new T.CylinderGeometry(.26,.26,.9,6)",
    "const cm=mI(mergeG([new T.CylinderGeometry(.42,.48,4.2,12),new T.CylinderGeometry(.26,.26,.9,9)")
rep("new T.CylinderGeometry(.26,.26,1.7,6).translate(1.1", "new T.CylinderGeometry(.26,.26,1.7,9).translate(1.1")
rep("new T.CylinderGeometry(.24,.24,.8,6).rotateZ", "new T.CylinderGeometry(.24,.24,.8,9).rotateZ")
rep("new T.CylinderGeometry(.24,.24,1.3,6).translate(-1.02,1.05,0),new T.SphereGeometry(.42,8,5,0,6.283,0,1.6)",
    "new T.CylinderGeometry(.24,.24,1.3,9).translate(-1.02,1.05,0),new T.SphereGeometry(.42,12,6,0,6.283,0,1.6)")
rep("const bb=mI(new T.SphereGeometry(.9,7,5),new T.MeshLambertMaterial({color:0xffffff}),bp.length);",
    "const bb=mI(mergeG([new T.IcosahedronGeometry(.85,1),sph(.6).translate(.62,-.08,.22),sph(.58).translate(-.56,-.1,-.26)]),new T.MeshLambertMaterial({color:0xffffff}),bp.length);")

# rocks: own instanced mesh with a lumpy rounded shape, same collision boxes
rep("bg?rnd(4,8):rnd(1.4,3.4),BROCK[bi][i%3])}",
    "bg?rnd(4,8):rnd(1.4,3.4),BROCK[bi][i%3]);BX[BX.length-1][7]=1+(Math.random()*4|0)}")
rep("const ib=new T.InstancedMesh(new T.BoxGeometry(1,1,1),new T.MeshLambertMaterial({color:0xffffff}),BX.length);BX.forEach((b,i)=>{M4.compose(v0.set(b[0],b[1],b[2]),q0,s0.set(b[3],b[4],b[5]));ib.setMatrixAt(i,M4);ib.setColorAt(i,cc.set(b[6]))});ib.castShadow=ib.receiveShadow=true;ib.frustumCulled=false;S.add(ib);IB=ib;",
    "const ib=new T.InstancedMesh(new T.BoxGeometry(1,1,1),new T.MeshLambertMaterial({color:0xffffff}),BX.length);RKI=BX.map(()=>-1);let nr=0;BX.forEach((b,i)=>{if(b[7]){RKI[i]=nr++;ib.setMatrixAt(i,ZM)}else{M4.compose(v0.set(b[0],b[1],b[2]),q0,s0.set(b[3],b[4],b[5]));ib.setMatrixAt(i,M4)}ib.setColorAt(i,cc.set(b[6]))});ib.castShadow=ib.receiveShadow=true;ib.frustumCulled=false;S.add(ib);IB=ib;"
    "{const ir=new T.InstancedMesh(rockGeo(),new T.MeshLambertMaterial({color:0xffffff}),Math.max(1,nr));ir.count=nr;BX.forEach((b,i)=>{if(RKI[i]<0)return;bxMat(i,M4);ir.setMatrixAt(RKI[i],M4);ir.setColorAt(RKI[i],cc.set(b[6]))});ir.castShadow=ir.receiveShadow=true;ir.frustumCulled=false;S.add(ir);IR=ir}")
rep("let CM=0,IB=null;",
    "let CM=0,IB=null,IR=null,RKI=null;const QR=new T.Quaternion(),VR=new T.Vector3(),SR=new T.Vector3();\n"
    "function bxMat(i,M){const b=BX[i],k=b[7]?b[7]-1:0,f=b[7]?1.06:1;QR.setFromAxisAngle(UPV,k*Math.PI/2);M.compose(VR.set(b[0],b[1],b[2]),QR,k%2?SR.set(b[5]*f,b[4],b[3]*f):SR.set(b[3]*f,b[4],b[5]*f));return M}\n"
    "function bxPut(i,M){const r=RKI?RKI[i]:-1;if(r>=0&&IR){IR.setMatrixAt(r,M);IR.instanceMatrix.needsUpdate=true}else IB.setMatrixAt(i,M)}")
rep("if(IB){IB.setMatrixAt(o.bi,ZM);for(const d of DC)if(!d.dead&&Math.abs(d.x-o.x)<o.hx+.4&&Math.abs(d.z-o.z)<o.hz+.4&&d.y>o.oy0-.3&&d.y<o.oy1+.3){d.dead=1;IB.setMatrixAt(d.i,ZM)}",
    "if(IB){bxPut(o.bi,ZM);for(const d of DC)if(!d.dead&&Math.abs(d.x-o.x)<o.hx+.4&&Math.abs(d.z-o.z)<o.hz+.4&&d.y>o.oy0-.3&&d.y<o.oy1+.3){d.dead=1;bxPut(d.i,ZM)}")
rep("const put=(i)=>{const b=BX[i];M4R.compose(V3R.set(b[0],b[1],b[2]),Q0R,S3R.set(b[3],b[4],b[5]));IB.setMatrixAt(i,M4R);ch=1};",
    "const put=(i)=>{bxMat(i,M4R);bxPut(i,M4R);ch=1};")

# ---------------------------------------------------------------- weapons
NEWW = r"""Object.assign(WP,{
sar:{n:'Scoped Assault Rifle',s:'Scoped AR',dm:32,rate:.25,mag:27,rl:2.2,v:200,sp:.003,bl:.006,pel:1,a:'m',hm:1.85,zm:32},
asr:{n:'Anti-Shield Rifle',s:'Anti-Shield',dm:14,rate:.082,mag:33,rl:2.8,v:170,sp:.007,bl:.0035,pel:1,a:'m',hm:1.5,sx:1.6},
ksg:{n:'Auto Shotgun',s:'Auto SG',dm:7,rate:.3,mag:12,rl:3,v:130,sp:.012,bl:.012,pel:8,a:'s',life:.33,km:2},
slug:{n:'Slug Shotgun',s:'Slug',dm:62,rate:1,mag:4,rl:2.6,v:190,sp:.003,bl:.02,pel:1,a:'s',life:.55,fr:4},
rsmg:{n:'Rush SMG',s:'Rush SMG',dm:16,rate:.075,mag:30,rl:2,v:150,sp:.011,bl:.004,pel:1,a:'l',rush:1},
psmg:{n:'Precision SMG',s:'Prec SMG',dm:18,rate:.085,mag:25,rl:1.9,v:160,sp:.006,bl:.003,pel:1,a:'l',sil:1},
fsr:{n:'Final Shot Revolver',s:'Final Shot',dm:38,rate:.45,mag:5,rl:2.1,v:185,sp:.003,bl:.014,pel:1,a:'m',last:2.5},
dmr:{n:'Marksman Rifle',s:'DMR',dm:40,rate:.4,mag:10,rl:2.4,v:280,sp:.0015,bl:.012,pel:1,a:'h',life:1.2,zm:30},
tar:{n:'Tactical Assault Rifle',s:'Tac AR',dm:24,rate:.105,mag:30,rl:1.9,v:170,sp:.004,bl:.004,pel:1,a:'m'}});
"""
rep("const MN=['Wood','Stone','Metal'],RA=", NEWW + "const MN=['Wood','Stone','Metal'],RA=")

NEWH = r"""Object.assign(HL,{
stk:{n:'Sticky Grenade',t:.35,th:1,st:6,q:3},
pad:{n:'Bounce Pad',t:.35,th:1,st:3,q:2},
bub:{n:'Shield Bubble',t:.35,th:1,st:2,q:1},
wcl:{n:'Wall Climbers',t:.6,wc:25,st:2,q:1},
keg:{n:'Shield Barrel',t:2.5,kg:1,st:2,q:1},
chili:{n:'Pepper Splash',t:.8,ov:20,spd:6,st:6,q:2}});
"""
rep("band:{n:'Bandage',t:3.5,hp:15,mx:75,st:15,q:5}", "band:{n:'Bandage',t:3.5,hp:15,st:15,q:5}")
rep("const ob=[],HS=[],cpos=[],pk=[],cs=[],", NEWH + "const ob=[],HS=[],cpos=[],pk=[],cs=[],")

# loot pools
i = s.index('const LP={')
j = s.index('\nfunction poolKeyFor')
NEWLP = r"""const LP={
br:{n:'Battle Royale',d:'The newest season pool (December 2026). New: Scoped Assault Rifle, Anti-Shield Rifle (extra damage to shields), Auto Shotgun (magazine grows with every elimination), Slug Shotgun (the slug breaks into ricochet fragments), Rush SMG (fires faster right after you sprint), Final Shot Revolver (the 5th shot hits hardest) and Marksman Rifle. Back: Assault Rifle, Pump Shotgun, Precision SMG and Pistol. Bandages now heal to 100. Sticky Grenades, Bounce Pads, Wall Climbers, Shield Barrels and Pepper Splashes are in; the Jug, Rocket Launcher, Minigun and snipers are out. 80% of chest spots have a chest and 14% of chests are rare.',ws:['sar','sar','sar','asr','asr','ar','ar','ksg','ksg','slug','slug','sg','sg','rsmg','rsmg','psmg','psmg','fsr','fsr','pistol','dmr'],rr:[[38,78,95,99],[0,71.5,98,99.4],[0,18.1,83.7,95.1]],cw:[['band',14],['ssh',16],['med',8],['pot',22],['fizz',8],['spl',10],['chili',7],['keg',5]],fu:[['stk',.08],['pad',.05],['wcl',.03]],cu:[['stk',.2],['pad',.12],['shock',.1],['wcl',.08]],cr:.8,rc:.14,fl:1,ex:1,xw:['ksg','slug']},
zb:{n:'Zero Build',d:'The same new-season weapons, more shields and more mobility (Shockwave Grenades, Bounce Pads, Wall Climbers) and no building materials. You drop in with a Pistol, a Small Shield Potion and 2 Shockwave Grenades, and fall damage can not eliminate you.',ws:['sar','sar','sar','asr','asr','ar','ar','ksg','ksg','slug','slug','sg','sg','rsmg','rsmg','psmg','psmg','fsr','fsr','pistol','dmr'],rr:[[38,78,95,99],[0,71.5,98,99.4],[0,18.1,83.7,95.1]],cw:[['band',12],['ssh',20],['med',8],['pot',22],['fizz',8],['spl',12],['chili',8],['keg',8]],fu:[['shock',.08],['pad',.06],['wcl',.04],['stk',.06]],cu:[['shock',.3],['pad',.2],['wcl',.15],['stk',.15]],cr:.8,rc:.14,fl:1,ex:1,nm:1,nofall:1,xw:['ksg','slug'],start:[{w:'pistol',r:0},{c:'ssh',n:1},{c:'shock',n:2}]},
reload:{n:'Reload (classic)',d:'The classic remix pool after the December 2026 update: Heavy Assault Rifle, Tactical Assault Rifle and Burst Rifle are in; the Pistol, Hunting Rifle and Rocket Launcher were vaulted. Bounce Pads were added. Every chest spot has a chest, more chests are rare, there is more floor loot and rarity is higher.',ws:['ar','ar','ar','hvy','hvy','tar','tar','burst','burst','sg','sg','sg','dbsg','dbsg','tac','tac','drum','drum','smg','rev','sn'],rr:[[20,55,85,96],[0,45,85,95],[0,10,60,88]],cw:[['band',12],['ssh',16],['med',10],['pot',30],['chug',6],['fizz',6],['spl',6]],fu:[['shock',.1],['gren',.08],['pad',.05]],cu:[['shock',.3],['gren',.15],['pad',.12]],cr:1,rc:.18,fl:1.3,ex:2,xw:['ex']},
blitz:{n:'Blitz (top tier)',d:'Top-tier pool after the December 2026 update: the new Scoped Assault Rifle, Anti-Shield Rifle, Auto Shotgun, Rush SMG and Final Shot Revolver, plus Wall Climbers. Bandages and Medkits are back. You drop in with a Rare new weapon and a Shield Bubble (it replaced the Shockwave Grenade). Every chest spot has a chest, a quarter of them are rare, and there is extra floor loot.',ws:['sar','sar','asr','asr','ksg','ksg','rsmg','rsmg','fsr','fsr','slug','sg','ar','dmr'],rr:[[5,25,60,85],[0,15,55,82],[0,0,30,70]],cw:[['band',10],['ssh',18],['med',14],['pot',22],['fizz',10],['spl',14],['chili',8]],fu:[['wcl',.08],['stk',.1]],cu:[['wcl',.25],['stk',.25],['bub',.12]],cr:1,rc:.25,fl:1.4,ex:3,xw:['ksg','slug','ex'],start:[{wr:['sar','asr','ksg','rsmg','fsr'],r:2},{c:'bub',n:1}]}};"""
s = s[:i] + NEWLP + s[j:]

rep("L.start.forEach((it,i)=>{const o=Object.assign({},it);if(o.w){",
    "L.start.forEach((it,i)=>{const o=Object.assign({},it);if(o.wr){o.w=o.wr[Math.random()*o.wr.length|0];delete o.wr}if(o.w){")

# exotic weapons come from the pool's exotic list; floor ammo follows the pool's guns
rep("W=sp?{w:'ex',r:5,mag:WP.ex.mag}:mkW(gw);", "W=sp?mkX(L):mkW(gw);")
rep("if(sp&&Math.hypot(x-P.x,z-P.z)<20)banner('EXOTIC!',WP.ex.n,'gold');return}",
    "if(sp&&Math.hypot(x-P.x,z-P.z)<20)banner('EXOTIC!',WP[W.w].n,'gold');return}")
rep("else{const a2=['l','m','s','h','l','m','r'][Math.random()*7|0];it={a:a2,n:AQ[a2]}}",
    "else{const al=L.al||(L.al=L.ws.map(w=>WP[w].a)),a2=al[Math.random()*al.length|0];it={a:a2,n:AQ[a2]}}")
rep("const MR={rpg:2,mini:2};",
    "const MR={rpg:2,mini:2};\nfunction mkX(L){const a=L.xw||['ex'],w=a[Math.random()*a.length|0];return{w,r:5,mag:WP[w].mag}}")
rep("<span class=\"h\">${HL[c].n}</span>`).join('')}</div>",
    "<span class=\"h\">${HL[c].n}</span>`).join('')}${(L.xw||[]).map(w=>`<span class=\"x\">Exotic ${WP[w].n}</span>`).join('')}</div>")
rep(".lp span.h{border-color:#57e389}", ".lp span.h{border-color:#57e389}.lp span.x{border-color:#3ff0e0;color:#bffcf6}")

# shooting: headshot multiplier, shield bonus, fragments, rush, last round, quiet SMG, growing magazine
rep("function shot(o,d,v,c,own,dm,life,by,ex){const G=bgeo(),m=new T.Mesh(ex?G.x:own?G.o:G.b,bmat(c));m.position.copy(o);m.lookAt(o.clone().add(d));S.add(m);bl.push({m,p:o.clone(),v:d.clone().multiplyScalar(v),t:life||1.4,own,by,dm:dm||10,ex,sid:SID})}",
    "function shot(o,d,v,c,own,dm,life,by,ex){const G=bgeo(),m=new T.Mesh(ex?G.x:own?G.o:G.b,bmat(c));m.position.copy(o);m.lookAt(o.clone().add(d));S.add(m);const q={m,p:o.clone(),v:d.clone().multiplyScalar(v),t:life||1.4,own,by,dm:dm||10,ex,sid:SID};bl.push(q);return q}\n"
    "function frag(b){const v=b.v.clone().normalize(),o=b.p.clone().addScaledVector(v,-.8);for(let k=0;k<b.fr;k++){const d=new T.Vector3(rnd(-1,1),rnd(-.1,.7),rnd(-1,1)).normalize().addScaledVector(v,-.7).normalize();if(b.xf){if(k<3){const q=o.clone().addScaledVector(d,1.6+k*.6);boom(q.x,q.y,q.z,2.6,22,b.by,b.own)}}else{const f=shot(o.clone(),d,85,0xffc070,b.own,Math.max(4,Math.round(b.dm*.16)),.16,b.by);f.sid=b.sid}}}\n"
    "function sxd(e,n,sx){if(!sx||!(e.sh>0))return n;const s=Math.min(e.sh,n*sx);return Math.round(s+Math.max(0,n-s/sx))}")
rep("if(h===P){let n=b.dm;if(tm-(P.dwT??-9)>.3)", "if(h===P){let n=sxd(P,b.dm,b.sx);if(tm-(P.dwT??-9)>.3)")
rep("const head=hitZ(p,h)==2,n=Math.round(b.dm*(head?2:1)*(b.own?1:.55));dmg(h,n);",
    "const head=hitZ(p,h)==2,n=sxd(h,Math.round(b.dm*(head?(b.hm||2):1)*(b.own?1:.55)),b.sx);dmg(h,n);if(b.rf&&b.it&&b.it.rfs!==b.sid){b.it.rfs=b.sid;b.it.mag=Math.min(mcap(b.it),b.it.mag+1)}")
rep("if(h||b.t<=0){S.remove(b.m);bl.splice(i,1);if(b.ex)boom(b.p.x,b.p.y,b.p.z,b.ex,b.dm,b.by,b.own);else if(h)hit(h,b)}",
    "if(h||b.t<=0){S.remove(b.m);bl.splice(i,1);if(b.ex)boom(b.p.x,b.p.y,b.p.z,b.ex,b.dm,b.by,b.own);else if(h){hit(h,b);if(b.fr)frag(b)}}")
rep("it.mag--;if(W.bu){P.bq=au?P.bq-1:W.bu-1;P.fire=P.bq>0?.07:W.rate}else P.fire=W.rate;NZ.x=P.x;NZ.z=P.z;NZ.t=2.5;SHn+=W.pel;snd('shot');",
    "it.mag--;const lr=W.last&&it.mag==0?W.last:1;if(W.bu){P.bq=au?P.bq-1:W.bu-1;P.fire=P.bq>0?.07:W.rate}else P.fire=W.rush&&P.rsT>0?W.rate*.62:W.rate;if(!W.sil){NZ.x=P.x;NZ.z=P.z;NZ.t=2.5}SHn+=W.pel;snd('shot',W.sil?.3:lr>1?1.6:undefined);")
rep("for(let i=0;i<W.pel;i++){const d=W.pel>1?pelDir(d0,.05,.035):d0;shot(c0,d,W.v,it.w=='ex'?0x40f0e0:TC[SET.tr]||0xfff2a0,1,Math.round(W.dm*q),W.life,undefined,W.ex)}flash(o)}",
    "for(let i=0;i<W.pel;i++){const d=W.pel>1?pelDir(d0,.05,.035):d0,B=shot(c0,d,W.v,it.r==5?0x40f0e0:lr>1?0xffb02e:TC[SET.tr]||0xfff2a0,1,Math.round(W.dm*q*lr),W.life,undefined,W.ex);B.hm=W.hm;B.sx=W.sx;if(W.fr){B.fr=W.fr;B.xf=it.r==5}if(W.km&&it.r==5){B.rf=1;B.it=it}}flash(o,lr>1?0xffb02e:undefined,lr>1?.4:undefined)}")
rep("const ex={pistol:1,ar:1,burst:.9,smg:1.5,mini:1.7,sg:1.4,tac:1.5,rev:1,hr:.4,sn:.3,rpg:.6,ex:.8}[b.wp.w],",
    "const ex={pistol:1,ar:1,burst:.9,smg:1.5,mini:1.7,sg:1.4,tac:1.5,rev:1,hr:.4,sn:.3,rpg:.6,ex:.8,sar:.8,asr:1.2,ksg:1.5,slug:.9,rsmg:1.5,psmg:1.2,fsr:1,dmr:.5,tar:1}[b.wp.w]||1,")
rep("for(let i=0;i<W.pel;i++){const dr=W.pel>1?pelDir(d0,.06,.04):d0;shot(c0,dr,Math.min(W.v,95),0xff5a3c,0,Math.round(W.dm*(1+b.wp.r*.1)*BDM()),W.life,b,W.ex)}flash(o)}",
    "for(let i=0;i<W.pel;i++){const dr=W.pel>1?pelDir(d0,.06,.04):d0,B=shot(c0,dr,Math.min(W.v,95),0xff5a3c,0,Math.round(W.dm*(1+b.wp.r*.1)*BDM()),W.life,b,W.ex);B.sx=W.sx;B.fr=W.fr}flash(o)}")
rep("function reload(){const it=iv[sel];if(!it||!it.w||it.w=='pick'||P.rel>0)return;const W=WP[it.w];if(it.mag>=W.mag||am[W.a]<=0)return;",
    "const mcap=it=>WP[it.w].mag+(it.xm||0);\nfunction reload(){const it=iv[sel];if(!it||!it.w||it.w=='pick'||P.rel>0)return;const W=WP[it.w];if(it.mag>=mcap(it)||am[W.a]<=0)return;")
rep("const W=WP[it.w],n=Math.min(W.mag-it.mag,am[W.a]);it.mag+=n;am[W.a]-=n}",
    "const W=WP[it.w],n=Math.min(mcap(it)-it.mag,am[W.a]);it.mag+=n;am[W.a]-=n}")
rep("function elim(b,head){snd('elim');",
    "function elim(b,head){snd('elim');{const it=iv[sel],W=it&&it.w&&WP[it.w];if(W&&W.km&&(it.xm||0)<12){it.xm=(it.xm||0)+W.km;it.mag+=W.km;feed(W.n+' magazine +'+W.km+' ('+mcap(it)+')')}}")
# scopes
rep("const tf=SET.fov-(SET.fov-(sn?20:52))*AIM+FK;", "const tf=SET.fov-(SET.fov-(sn?20:wp&&WP[it.w].zm||52))*AIM+FK;")
# crosshairs, icons, models
rep("const CHT={pistol:'pi',", "const CHT={sar:'ar',asr:'ar',tar:'ar',ksg:'tc',slug:'rv',rsmg:'sm',psmg:'sm',fsr:'rv',dmr:'hr',pistol:'pi',")
rep("function gunMesh(w0,c){const w={burst:'ar',", "function gunMesh(w0,c){const w={sar:'ar',asr:'ar',tar:'ar',ksg:'sg',slug:'sg',rsmg:'smg',psmg:'smg',fsr:'pistol',dmr:'sn',burst:'ar',")
rep("else{B(.5,0,0,2.1,.07,.07,A);B(-.3,0,0,1,.2,.15);B(0,.2,0,.55,.11,.11);B(-1,-.03,0,.55,.24,.14);B(-.2,-.25,0,.14,.3,.12)}\ng.scale.setScalar(1.15);return g}",
    "else{B(.5,0,0,2.1,.07,.07,A);B(-.3,0,0,1,.2,.15);B(0,.2,0,.55,.11,.11);B(-1,-.03,0,.55,.24,.14);B(-.2,-.25,0,.14,.3,.12)}\n"
    "if(w0=='sar')B(.05,.25,0,.55,.13,.13);if(w0=='dmr')B(-.3,-.24,0,.2,.26,.12,A);if(w0=='psmg')B(.95,.03,0,.5,.11,.11);if(w0=='ksg')B(-.1,-.26,0,.34,.28,.22,A);if(w0=='asr')B(.6,-.13,0,.26,.12,.2,A);if(w0=='fsr')B(-.05,.12,0,.3,.22,.24);if(w0=='rsmg')B(.2,.16,0,.5,.06,.1,A);if(w0=='tar')B(.55,-.16,0,.12,.22,.1);if(w0=='slug')B(-.3,-.3,0,.3,.06,.1,A)\n"
    "g.scale.setScalar(1.15);return g}")
rep("const CCL={band:'#ffffff',", "const CCL={stk:'#58d07a',pad:'#5af0b0',wcl:'#a07bff',bub:'#7fd0ff',keg:'#2f7bff',chili:'#ff6a3a',band:'#ffffff',")
ICX = r"""IC.sar=IC.ar+'<rect x="15" y="0" width="14" height="5" rx="2.5"/>';IC.asr=IC.ar+'<path d="M40 15l5 2v4c0 2-2 3-5 4-3-1-5-2-5-4v-4z" fill="#46b6ff"/>';IC.tar=IC.ar+'<rect x="30" y="15" width="6" height="4"/>';IC.ksg=IC.sg+'<circle cx="22" cy="19" r="5"/>';IC.slug=IC.sg+'<path d="M13 15h7v3h-7z"/>';IC.rsmg=IC.smg+'<path d="M38 15l8 5-8 5z"/>';IC.psmg=IC.smg+'<rect x="31" y="8.5" width="16" height="4" rx="2"/>';IC.fsr=IC.rev+'<circle cx="16" cy="12" r="1.8" fill="#ffb02e"/>';IC.dmr=IC.sn+'<rect x="26" y="15" width="5" height="7"/>';
IC.stk='<circle cx="22" cy="14" r="8"/><circle cx="12" cy="7" r="2.5"/><circle cx="32" cy="7" r="2.5"/><circle cx="12" cy="21" r="2.5"/><circle cx="32" cy="21" r="2.5"/>';IC.pad='<ellipse cx="24" cy="19" rx="18" ry="5"/><path d="M24 2l6 8h-4v5h-4v-5h-4z"/>';IC.wcl='<path d="M7 5h10v10l6 2v6H7z"/><path d="M26 5h10v10l6 2v6H26z"/>';IC.bub='<path d="M6 21a18 18 0 0 1 36 0z" fill-opacity=".6"/><rect x="4" y="20" width="40" height="3"/>';IC.keg='<rect x="14" y="3" width="20" height="21" rx="4"/><rect x="13" y="8" width="22" height="2.5" fill="#ddd"/><rect x="13" y="17" width="22" height="2.5" fill="#ddd"/>';IC.chili='<circle cx="24" cy="15" r="9"/><rect x="21" y="1" width="6" height="6" fill="#ddd"/><path d="M31 5l6-4" stroke="#fff" stroke-width="2"/>';
"""
rep("function ico(it){", ICX + "function ico(it){")
CONS = r"""else if(c=='stk'){g.add(new T.Mesh(new T.SphereGeometry(.22,14,10),L(0x3fae5a,0x1f6e2a)));for(let i=0;i<6;i++){const q=new T.Mesh(new T.SphereGeometry(.07,8,6),L(0x9cff6a,0x9cff6a)),a=i*1.047;q.position.set(Math.cos(a)*.2,i%2?.1:-.1,Math.sin(a)*.2);g.add(q)}}
else if(c=='pad'){const d=new T.Mesh(new T.CylinderGeometry(.42,.46,.12,24),L(0x2b2f3a)),t=new T.Mesh(new T.CylinderGeometry(.34,.34,.04,24),L(0x5af0b0,0x2aa070)),a=new T.Mesh(new T.ConeGeometry(.14,.18,12),L(0xffffff,0xffffff));t.position.y=.08;a.position.y=.2;g.add(d,t,a)}
else if(c=='wcl'){for(const s of[-1,1]){const b=new T.Mesh(rbox(.2,.16,.38,.07,1),L(0x8a5cff,0x4a2a9a)),k=new T.Mesh(rbox(.2,.06,.1,.025,1),L(0xffd23f,0x806000));b.position.set(s*.14,0,0);k.position.set(s*.14,-.1,.16);g.add(b,k)}}
else if(c=='bub'){g.add(new T.Mesh(new T.SphereGeometry(.26,18,12),new T.MeshPhongMaterial({color:0x7fd0ff,emissive:0x2a6ab0,transparent:true,opacity:.75,shininess:90})));B(.1,.12,.1,0,.28,0,L(0xdddddd))}
else if(c=='keg'){g.add(new T.Mesh(new T.CylinderGeometry(.26,.26,.5,18),L(0x2f7bff,0x1a3a90)));for(const y of[-.17,.17]){const r=new T.Mesh(new T.TorusGeometry(.265,.025,6,24),L(0xdddddd));r.rotation.x=Math.PI/2;r.position.y=y;g.add(r)}}
else if(c=='chili'){g.add(new T.Mesh(new T.SphereGeometry(.26,14,10),L(0xff5a2a,0xff3a10)));B(.12,.14,.12,0,.3,0,L(0xdddddd))}
"""
rep("else if(c=='fizz'){const q=new T.Mesh(new T.CylinderGeometry(.2,.2,.55,12),L(0xb06bff,0xb06bff));g.add(q)}\n",
    "else if(c=='fizz'){const q=new T.Mesh(new T.CylinderGeometry(.2,.2,.55,12),L(0xb06bff,0xb06bff));g.add(q)}\n" + CONS)

# items: use, throw, pads, bubbles, barrels, climbing, speed
rep("if(h.rg)P.rg=(P.rg||0)+h.rg;if(h.th){",
    "if(h.rg)P.rg=(P.rg||0)+h.rg;if(h.wc){P.wc=h.wc;feed('Wall Climbers on for '+h.wc+'s: run into a wall to climb it')}if(h.kg)mkKeg();if(h.spd){P.spd=h.spd;feed('Pepper Splash: faster for '+h.spd+'s')}if(h.th){")
rep("function canUse(h){if(h.th)return 1;", "function canUse(h){if(h.th||h.wc||h.kg)return 1;")
rep("gz.push({m,p:o.clone(),v:d.clone().multiplyScalar(24).add(new T.Vector3(0,5,0)),t:k=='shock'?3:2.2,by,own,k})}",
    "gz.push({m,p:o.clone(),v:d.clone().multiplyScalar(24).add(new T.Vector3(0,5,0)),t:{shock:3,pad:3,bub:3,stk:1.8}[k]||2.2,by,own,k})}")
i = s.index('function gzUpd(dt){')
j = s.index('\nconst foe=', i)
NEWGZ = r"""function gzUpd(dt){for(let i=gz.length-1;i>=0;i--){const g=gz[i],k=g.k,lnd=k=='shock'||k=='pad'||k=='bub';g.t-=dt;
if(g.st){if(g.at){if(g.at.a)g.p.set(g.at.x,g.at.y+1.2,g.at.z);else g.at=null}}
else{g.v.y-=22*dt;const np=g.p.clone().addScaledVector(g.v,dt);
if(k=='stk')for(const b of bots)if(b.a&&!b.air&&foe(g.own?P:g.by||{},b)&&Math.hypot(b.x-np.x,b.y+1.1-np.y,b.z-np.z)<1.1){g.st=1;g.at=b;break}
if(!g.st){if(bhit(np,g.own,g.by,1)){if(lnd)g.t=0;if(k=='stk')g.st=1;else g.v.multiplyScalar(-.3)}else g.p.copy(np);const gy=th(g.p.x,g.p.z);if(g.p.y<gy+.2){if(lnd)g.t=0;if(k=='stk')g.st=1;g.p.y=gy+.2;g.v.y=Math.abs(g.v.y)*.35;g.v.x*=.6;g.v.z*=.6}g.m.rotation.x+=dt*8}}
g.m.position.copy(g.p);if(g.t<=0){S.remove(g.m);gz.splice(i,1);if(k=='shock')shockAt(g.p.x,g.p.y,g.p.z,g.own);else if(k=='pad')mkPad(g.p);else if(k=='bub')mkBub(g.p);else boom(g.p.x,g.p.y,g.p.z,k=='stk'?5.5:6,k=='stk'?70:75,g.by,g.own)}}}
const PADS=[],BUBS=[],KEGS=[];let BUBG=null,BUBM=null;
function itClear(){for(const a of[PADS,BUBS,KEGS]){a.forEach(o=>S.remove(o.m));a.length=0}}
function mkPad(p){const y=gh(p.x,p.z,p.y+.5),m=consMesh('pad');m.scale.setScalar(2.2);m.position.set(p.x,y+.06,p.z);S.add(m);PADS.push({x:p.x,y,z:p.z,m,t:30});snd('pick')}
function mkBub(p){const y=gh(p.x,p.z,p.y+.5),m=new T.Mesh(BUBG||(BUBG=new T.SphereGeometry(5.5,40,16,0,6.2832,0,Math.PI/2)),BUBM||(BUBM=new T.MeshPhongMaterial({color:0x7fd0ff,emissive:0x1a4a80,specular:0xffffff,shininess:80,transparent:true,opacity:.3,side:T.DoubleSide,depthWrite:false})));m.position.set(p.x,y,p.z);S.add(m);BUBS.push({x:p.x,y,z:p.z,r:5.5,m,t:12});snd('pick')}
function mkKeg(){const x=P.x-Math.sin(P.yaw)*1.4,z=P.z-Math.cos(P.yaw)*1.4,y=gh(x,z,P.y+.5),m=consMesh('keg');m.scale.setScalar(2);m.position.set(x,y+.5,z);S.add(m);KEGS.push({x,y,z,m,t:10,ti:0,tm:P.tm});feed('Shield Barrel: +5 shield every half second nearby')}
function itUpd(dt){
for(let i=PADS.length-1;i>=0;i--){const q=PADS[i];q.t-=dt;q.m.rotation.y+=dt;if(q.t<=0){S.remove(q.m);PADS.splice(i,1);continue}
if(P.hp>0&&!P.veh&&!P.drop&&!P.bus&&P.vy<=1&&Math.hypot(P.x-q.x,P.z-q.z)<1.6&&Math.abs(P.y-q.y)<.9){P.vy=25;P.on=0;P.y=q.y+.3;P.sw=1;P.sl=0;P.cr=0;snd('pick')}
for(const b of bots)if(b.a&&!b.air&&!b.veh&&!b.bus&&b.vy<=1&&Math.hypot(b.x-q.x,b.z-q.z)<1.6&&Math.abs(b.y-q.y)<.9){b.vy=20;b.on=0;b.y=q.y+.3}}
for(let i=BUBS.length-1;i>=0;i--){const u=BUBS[i];u.t-=dt;u.m.scale.setScalar(Math.min(1,(12-u.t)*4+.2,u.t*2+.05));if(u.t<=0){S.remove(u.m);BUBS.splice(i,1)}}
for(let i=KEGS.length-1;i>=0;i--){const g=KEGS[i];g.t-=dt;g.ti+=dt;if(g.ti>=.5){g.ti-=.5;if(P.hp>0&&P.tm===g.tm&&P.sh<100&&Math.hypot(P.x-g.x,P.z-g.z)<5.5&&Math.abs(P.y-g.y)<3)P.sh=Math.min(100,P.sh+5);for(const b of bots)if(b.a&&b.tm===g.tm&&b.sh<100&&Math.hypot(b.x-g.x,b.z-g.z)<5.5&&Math.abs(b.y-g.y)<3)b.sh=Math.min(100,b.sh+5)}if(g.t<=0){S.remove(g.m);KEGS.splice(i,1)}}}"""
s = s[:i] + NEWGZ + s[j:]
# bubbles stop bullets and grenades
rep("function bhit(p,own,by,nu,L){if(p.y<th(p.x,p.z))return 'g';",
    "function bhit(p,own,by,nu,L){if(p.y<th(p.x,p.z))return 'g';if(BUBS.length)for(const u of BUBS){const d=Math.hypot(p.x-u.x,p.y-u.y,p.z-u.z);if(p.y>u.y-.3&&Math.abs(d-u.r*u.m.scale.x)<.35)return 'o'}")
rep("updB(dt);gzUpd(dt);for(let i=tr.length-1;", "updB(dt);gzUpd(dt);itUpd(dt);for(let i=tr.length-1;")
rep("gz.forEach(g=>S.remove(g.m));gz.length=0;st.forEach(", "gz.forEach(g=>S.remove(g.m));gz.length=0;itClear();st.forEach(")
rep("P.use=0;P.rel=0;P.kx=P.kz=0;P.sw=0;P.cr=0;P.cq=0;", "P.use=0;P.rel=0;P.kx=P.kz=0;P.sw=0;P.cr=0;P.cq=0;P.wc=0;P.spd=0;P.rsT=0;")
# speed boost, rush timer and climbing
rep("((sprint||k.shift||SET.as)&&Math.hypot(mx,my)>.2&&AIM<.3&&!firing&&!P.use?11.5:7);",
    "((sprint||k.shift||SET.as)&&Math.hypot(mx,my)>.2&&AIM<.3&&!firing&&!P.use?11.5:7);P.rsT=!P.drop&&sp0>=11.5?1.6:(P.rsT||0)-dt;if(P.spd>0&&!P.drop){P.spd-=dt;sp0*=1.3}")
rep("{const us=P.using?.6:1;mv(P,vx*sp0*dt*(1-.4*AIM)*us,vz*sp0*dt*(1-.4*AIM)*us)}",
    "{const us=P.using?.6:1;mv(P,vx*sp0*dt*(1-.4*AIM)*us,vz*sp0*dt*(1-.4*AIM)*us)}if(P.wc>0){P.wc-=dt;if(P.wc<=0)feed('Wall Climbers wore off');else if(my>.3&&!P.veh&&!P.drop&&!P.bus&&!P.wait&&P.hp>0&&blk(P.x+fx*.75,P.z+fz*.75,P.y+.2)){P.vy=Math.max(P.vy,7.5);P.on=0;P.sw=1;P.cr=0}}")
# bots and the new items
rep("if(H.sh)b.sh=Math.min(100,b.sh+H.sh*(it.n||1));else if(it.c=='chug'){b.hp=100;b.sh=100}else if(!HL[it.c].th)b.hl=Math.min(5,b.hl+(it.n||1))",
    "if(H.sh)b.sh=Math.min(100,b.sh+H.sh*(it.n||1));else if(it.c=='chug'){b.hp=100;b.sh=100}else if(H.kg)b.sh=Math.min(100,b.sh+50);else if(!H.th&&!H.wc)b.hl=Math.min(5,b.hl+(it.n||1))")
rep("it.c?(HL[it.c].sh?b.sh<100:HL[it.c].th?0:b.hl<3)",
    "it.c?(HL[it.c].sh||HL[it.c].kg?b.sh<100:HL[it.c].th||HL[it.c].wc?0:b.hl<3)")

# storm: tint the whole screen when the camera is in the storm, so a small last circle no
# longer looks like a purple wedge; the last two circles are at least 10 m and 6 m wide
rep("#vg{inset:0;box-shadow:inset 0 0 160px 50px var(--storm);opacity:0}",
    "#vg{inset:0;box-shadow:inset 0 0 160px 50px var(--storm);opacity:0}#stv{inset:0;background:radial-gradient(ellipse at center,rgba(123,60,255,.16),rgba(96,40,220,.42));opacity:0;transition:opacity .3s}")
rep('<div class="hud" id="vg"></div>', '<div class="hud" id="stv"></div><div class="hud" id="vg"></div>')
rep("$('vg').style.opacity=inSt(P)&&!P.bus?1:0;",
    "$('vg').style.opacity=inSt(P)&&!P.bus?1:0;{const ci=P.bus||Math.hypot(C.position.x-STM.x,C.position.z-STM.z)<STM.r;$('stv').style.opacity=ci?0:1;SM.material.opacity=ci?.38:.14}")
rep("$('end').style.display='flex';", "$('end').style.display='flex';$('stv').style.opacity=0;")
rep("const pr=SC[SC.length-1],r=Math.max(3,MD.sz*p[2]);", "const pr=SC[SC.length-1],r=Math.max(p[2]<.01?6:p[2]<.03?10:3,MD.sz*p[2]);")

open(p, 'w', encoding='utf8').write(s)
print('patch19 ok')
