#!/usr/bin/env python3
"""Patch 18: biomes, chests that move every match, loot pool fixes.

Loot pools (found with dev/tests/s18-loot-audit.js):
- Rocket Launcher and Minigun were forced up to Rare after the rarity roll, so every
  pool gave more Rare weapons than its table said (Battle Royale chests 33.7% Rare
  instead of 26.5%, floor loot 24.8% instead of 17%). Now the rarity is rolled first
  and the weapon is picked from the weapons that exist at that rarity, so the odds
  match the tables exactly.
- Floor loot could spawn under water and inside rocks. It now spawns on free ground or
  on building floors (about 45% indoors, like real floor loot).
- Items from chests could land on the other side of a wall (floating outside upper
  floors). They are now dropped only on free floor on the chest's side of the wall.
- Chests outside the first storm circle are not made any more (they were 80% of the
  chests in Blitz and Reload), and small modes get extra chests so there are about
  1.8 chests per player.

Chests move:
- Every chest spot has up to 3 other places nearby (other corner of the room, other
  side of the roof...), checked so the chest fits on the floor and does not cut into
  walls, furniture, stairs, trees or cars. Each match picks one of them at random.
- The 90 fixed outdoor chests are gone; instead each match puts outdoor chests at new
  random free spots.

World reset: walls, furniture and trees broken in the last match are repaired at the
start of the next one.

Speed: loot items further than 120, chests further than 230 and parked cars further than
420 (or past the fog) are not drawn. These were up to 3,500 draw calls per frame.

Biomes (around the green middle):
- Frostlands (north-west): snowy ground, snow-capped pines, white roofs, log cabins,
  frozen lakes you can walk on, taller snowy hills, falling snow.
- Sunscorch Dunes (north-east): sand, cacti, red rocks and mesas, adobe houses with
  terracotta roofs, teal oasis water, blowing dust.
- Ember Woods (south-west): orange, red and yellow trees, golden grass, pumpkins,
  falling leaves.
- Murkwater Marsh (south-east): dark mud and grass, flat land with many ponds, murky
  water with lily pads and reeds, dark wood houses, thicker green fog, fireflies.
- Green Meadows (middle): the old look.
Town names fit their biome; the minimap and big map show the biomes and their names;
the name of the biome shows under the minimap when you are not in a town.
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
    """replace a (must be unique after marker) only in the part after marker"""
    global s
    i = s.index(marker)
    assert s[i:].count(a) == 1, (s[i:].count(a), a[:100])
    s = s[:i] + s[i:].replace(a, b)


NEW = r"""
const BIO=[{n:'Green Meadows'},{n:'Frostlands'},{n:'Sunscorch Dunes'},{n:'Ember Woods'},{n:'Murkwater Marsh'}];
const BNAMES=[['Cedar Crossing','Foxglove Farm','Clover Corners','Fernwood','Hayloft Grove','Thistle Downs','Lantern Lane','Bluebell Bay','Marigold','Sunny Acres'],
['Owl Hill','Frostpine','Snowberry','Icefall','Coldwater Camp','Whitecap','Birchwood','Pinecone Ridge','Sleet Hollow'],
['Tumbleweed Ranch','Copper Gulch','Quarry Rock','Dry Creek','Red Mesa','Cactus Flats','Sunbaked','Dustbowl'],
['Maple Hollow','Old Orchard','Juniper Junction','Kettle Cove','Pebble Creek','Acorn Hill','Harvest Hollow','Amberfield'],
['Mossy Mill','Willow Bend','Brambleton','Croakwater','Reedmarsh','Bog End','Lilypad','Fogwater']];
const BCOL=[0x5fbf4a,0xe4ebf0,0xe0be7a,0x97963c,0x5b7342].map(c=>new T.Color(c)),BMC=[[79,154,69],[214,226,234],[214,182,110],[160,140,58],[74,104,60]];
const BROCK=[[0x8d8d93,0x7a6f64,0x9a7b4f],[0xb9c3cc,0xdfe7ee,0x9aa6b0],[0xc0703f,0xd28c56,0xa85a35],[0x8d8d93,0x7a6f64,0x9a7b4f],[0x5f6650,0x6b6a58,0x4f5a45]];
const BPAL=[null,{w:[0x8a5a3a,0x7a4a2a,0x9a6a48,0x6f4a30],r:0xf2f6fa,ch:0x5a4a44,b:0x8f2f25,br:0xf2f6fa},{w:[0xdcb98c,0xe3c79a,0xcf9f6f,0xd8a878],r:0xb5582f,ch:0xc98a5a,b:0xc99a6a,br:0xa04a28},
{w:[0xe8d9b5,0xc9734a,0xd9a35a,0xb85a3a],r:0x5a3424,ch:0x7a3a2a,b:0xa33b2b,br:0x4a2a1c,pk:1},{w:[0x6a5a40,0x5a4a35,0x7a6a4a,0x4f5a40],r:0x3f5232,ch:0x4a3a2a,b:0x5a4a35,br:0x3a4a2a}];
const FLC=[[0xff6fa8,0xffd23f,0xffffff,0xb06bff],[0xffffff,0xffffff,0xffffff,0xffffff],[0xff6fa8,0xffa0d0,0xffd23f,0xff6fa8],[0xff8a1a,0xffd23f,0xd2401a,0xffb03f],[0xffffff,0xb06bff,0xe0f0ff,0x9a6bff]];
const FGC=[0xd8ecff,0xe8f0f8,0xf0e2c6,0xf0e2cc,0xbccbb2].map(c=>new T.Color(c)),FCT=new T.Color(),RKD=new T.Color(0xb5683f),RKT=new T.Color();
const WXS=[null,{c:0xffffff,s:.32,vy:2.4,sw:.7,f:1.3,wx:.4,wz:.2,op:.95},{c:0xe9d4a2,s:.17,vy:-.15,sw:.5,f:.7,wx:7,wz:2,op:.55},{c:0xe2742a,s:.36,vy:1.1,sw:1.3,f:1.6,wx:1,wz:.5,op:.95},{c:0xd8ff6a,s:.24,vy:0,sw:.6,f:.9,wx:0,wz:0,op:.85}];
const BWT=[1,0,0,0,0];let FZ=[],CALT=[],FLS=[],BIMG=null,BE=700,BLAB=[],FOGN=130,FOGF=560,HP=null,WX=null;const CHM=[],CHG={},M4R=new T.Matrix4(),V3R=new T.Vector3(),S3R=new T.Vector3(),Q0R=new T.Quaternion();
const sst=(a,b,v)=>{const t=Math.max(0,Math.min(1,(v-a)/(b-a)));return t*t*(3-2*t)};
function bioW(x,z,o){const r=Math.hypot(x,z)+Math.sin(x*.011+1.3)*Math.cos(z*.009-.4)*36+Math.sin(x*.027-z*.021)*14,out=sst(200,262,r),wx=sst(-38,38,x+Math.sin(z*.013+.7)*42+Math.sin(z*.031)*14),wz=sst(-38,38,z+Math.sin(x*.012-1.1)*42+Math.sin(x*.029+.5)*14);
o[0]=1-out;o[1]=out*(1-wx)*(1-wz);o[2]=out*wx*(1-wz);o[3]=out*(1-wx)*wz;o[4]=out*wx*wz;return o}
function bioAt(x,z){const o=bioW(x,z,[0,0,0,0,0]);let b=0;for(let i=1;i<5;i++)if(o[i]>o[b])b=i;return b}
function chestFit(x,z,y,grd){const h0=th(x,z);for(const [a,b] of[[0,0],[.75,.5],[-.75,.5],[.75,-.5],[-.75,-.5]]){const px=x+a,pz=z+b;if(grd){const t=th(px,pz);if(Math.abs(t-h0)>.35||gh(px,pz,t+.5)>t+.05)return 0}else if(Math.abs(gh(px,pz,y+.5)-y)>.12)return 0}
const yy=grd?h0:y;for(const o of cellO(x,z))if(!o.dead&&o.y1>yy+.06&&o.y0<yy+1.4&&Math.abs(x-o.x)<o.hx+1&&Math.abs(z-o.z)<o.hz+.75)return 0;
for(const s of cellR(x,z))if(Math.abs(x-s.x)<s.hx+1&&Math.abs(z-s.z)<s.hz+.8&&s.y<yy+1.4&&s.y+s.r>yy-.1)return 0;for(const t of cellT(x,z))if(!t.dead&&Math.hypot(t[0]-x,t[1]-z)<1.8)return 0;for(const v of vehs)if(Math.abs(v.x-x)<3.6&&Math.abs(v.z-z)<3.6)return 0;return 1}
function lineClear(x0,z0,x1,z1,y){const n=Math.ceil(Math.hypot(x1-x0,z1-z0)/.4);for(let k=1;k<=n;k++){const x=x0+(x1-x0)*k/n,z=z0+(z1-z0)*k/n;for(const o of cellO(x,z))if(!o.dead&&o.y0<y+1.1&&o.y1>y+.3&&Math.abs(x-o.x)<o.hx+.05&&Math.abs(z-o.z)<o.hz+.05)return 0}return 1}
function dropOK(x0,z0,x,z,y){if(Math.abs(gh(x,z,y+.6)-y)>.35)return 0;return lineClear(x0,z0,x,z,y)}
function wildOK(x,z){const h=th(x,z);if(h<-.2||h>26||nob(x,z)||rdist(x,z)<4)return 0;if(Math.abs(th(x+1.5,z)-h)+Math.abs(th(x,z+1.5)-h)>.7)return 0;for(const q of HS)if(Math.abs(q[0]-x)<9&&Math.abs(q[1]-z)<9)return 0;return chestFit(x,z,h,1)}
function mkAlt(){CALT=cpos.map(p=>{const grd=p[2]==null,y=grd?th(p[0],p[1]):p[2],g=[p];for(let t=0;t<48&&g.length<4;t++){const a=Math.random()*6.283,r=1.5+Math.random()*4.5,x=p[0]+Math.cos(a)*r,z=p[1]+Math.sin(a)*r;
if(grd&&(th(x,z)<-.3||rdist(x,z)<2))continue;if(g.some(q=>Math.hypot(q[0]-x,q[1]-z)<2.2))continue;if(!chestFit(x,z,y,grd))continue;if(!lineClear(p[0],p[1],x,z,grd?Math.max(y,th(x,z)):y))continue;g.push(grd?[x,z]:[x,z,y])}return g});
FLS=[];for(const g of CALT)for(const q of g)FLS.push([q[0],q[1],q[2]??th(q[0],q[1])])}
function snapTrees(){for(const t of trees){t.y0=t[2];t.h0=t[6];t.mm=[t[3],t[4],t.cp&&t.cp[0]].map((m,k)=>{const i=k<2?t[5]:t.cp&&t.cp[1];return m?m.instanceMatrix.array.slice(i*16,i*16+16):null})}}
function restoreWorld(){if(!IB)return;let ch=0;const put=(i)=>{const b=BX[i];M4R.compose(V3R.set(b[0],b[1],b[2]),Q0R,S3R.set(b[3],b[4],b[5]));IB.setMatrixAt(i,M4R);ch=1};
for(const o of ob){if(o.h0==null)o.h0=o.hp;if(o.dead){o.dead=0;o.y0=o.oy0;o.y1=o.oy1;put(o.bi)}o.hp=o.h0}for(const d of DC)if(d.dead){d.dead=0;put(d.i)}if(ch)IB.instanceMatrix.needsUpdate=true;
for(const t of trees){if(t.h0!=null)t[6]=t.h0;if(t.dead&&t.mm){t.dead=0;t[2]=t.y0;const ms=[t[3],t[4],t.cp&&t.cp[0]],ix=[t[5],t[5],t.cp&&t.cp[1]];for(let k=0;k<3;k++)if(ms[k]&&t.mm[k]){ms[k].instanceMatrix.array.set(t.mm[k],ix[k]*16);ms[k].instanceMatrix.needsUpdate=true}}}}
function lakeDeco(lk){const big=lk.slice().sort((a,b)=>b[2]-a[2])[0];for(const l of lk){const b=bioAt(l[0],l[1]);l.bi=b;l.fz=b==1&&bioW(l[0],l[1],[0,0,0,0,0])[1]>.85&&l!==big;if(b!=4)continue;
for(let i=0,n=6+(l[2]/3|0);i<n;i++){const a=rnd(0,6.28),r=Math.sqrt(Math.random())*l[2]*.6,x=l[0]+Math.cos(a)*r,z=l[1]+Math.sin(a)*r,q=rnd(.7,1.4);if(th(x,z)>-1.3)continue;deco(x,-1.22,z,q,.05,q,0x3f8a3a);if(Math.random()<.25)deco(x+.2,-1.17,z,.28,.14,.28,0xff8ad8)}
for(let i=0;i<26;i++){const a=rnd(0,6.28),r=l[2]*rnd(.65,1),x=l[0]+Math.cos(a)*r,z=l[1]+Math.sin(a)*r,h=th(x,z);if(h<-1.6||h>.3)continue;const hh=rnd(1,1.9);deco(x,h-.2,z,.12,hh,.12,0x6a8a3a);deco(x,h-.2+hh,z,.2,.38,.2,0x6a4a2a)}}}
function mkBimg(){try{const n=176,cv=document.createElement('canvas');cv.width=cv.height=n;const g=cv.getContext('2d'),im=g.createImageData(n,n),o=[0,0,0,0,0];BE=MODES.solo.sz+40;
for(let j=0;j<n;j++)for(let i=0;i<n;i++){const x=-BE+(i+.5)*2*BE/n,z=-BE+(j+.5)*2*BE/n;bioW(x,z,o);let r=0,gg=0,b=0;for(let q=0;q<5;q++){r+=BMC[q][0]*o[q];gg+=BMC[q][1]*o[q];b+=BMC[q][2]*o[q]}const k=(j*n+i)*4;im.data[k]=r;im.data[k+1]=gg;im.data[k+2]=b;im.data[k+3]=255}
g.putImageData(im,0,0);BIMG=cv}catch(e){BIMG=null}}
function mkBlab(){BLAB=[];const o=[0,0,0,0,0];for(let b=0;b<5;b++){let best=null,bd=1e9;const cx=[0,-1,1,-1,1][b]*400,cz=[0,-1,-1,1,1][b]*400+(b?0:150);for(let x=-540;x<=540;x+=20)for(let z=-540;z<=540;z+=20){bioW(x,z,o);if(o[b]<.95)continue;if(LOC.some(l=>Math.hypot(l.x-x,l.z-z)<l.r+60))continue;const d=Math.hypot(x-cx,z-cz);if(d<bd){bd=d;best=[x,z]}}if(best)BLAB.push({n:BIO[b].n,x:best[0],z:best[1],bl:1,b})}}
function wxTex(){const n=16,a=new Uint8Array(n*n*4);for(let j=0;j<n;j++)for(let i=0;i<n;i++){const d=Math.hypot(i-7.5,j-7.5)/7.5,k=(j*n+i)*4;a[k]=a[k+1]=a[k+2]=255;a[k+3]=Math.max(0,Math.min(255,(1-d)*1.6*255))}const t=new T.DataTexture(a,n,n,T.RGBAFormat);t.needsUpdate=true;return t}
function wxUpd(dt){const live=run&&P&&!P.bus;if(!WX){const n=600,g=new T.BufferGeometry(),a=new Float32Array(n*3);for(let i=0;i<n;i++){a[i*3]=rnd(-30,30);a[i*3+1]=rnd(-12,18);a[i*3+2]=rnd(-30,30)}g.setAttribute('position',new T.BufferAttribute(a,3));
const m=new T.PointsMaterial({color:0xffffff,size:.3,map:wxTex(),transparent:true,opacity:0,depthWrite:false});const pt=new T.Points(g,m);pt.frustumCulled=false;pt.visible=false;S.add(pt);WX={p:pt,a,m,b:0,o:0,t:0}}
WX.t+=dt;const x=C.position.x,z=C.position.z;if(live&&(WX.cu=(WX.cu||0)-dt)<=0){WX.cu=.2;const fa=S.fog.far,dc=Math.min(fa,230)**2,dv=Math.min(fa,420)**2;for(const o of pk)o.g.visible=(o.x-x)**2+(o.z-z)**2<14400;for(const c of cs)c.g.visible=(c.x-x)**2+(c.z-z)**2<dc;for(const v of vehs)if(!v.dead)v.g.visible=v.drv===P||(v.x-x)**2+(v.z-z)**2<dv}if(live)bioW(x,z,BWT);else{BWT.fill(0);BWT[0]=1}let b=0;for(let i=1;i<5;i++)if(BWT[i]>BWT[b])b=i;
FCT.setRGB(0,0,0);for(let i=0;i<5;i++){FCT.r+=FGC[i].r*BWT[i];FCT.g+=FGC[i].g*BWT[i];FCT.b+=FGC[i].b*BWT[i]}S.fog.color.copy(FCT);S.fog.near=FOGN*(1-.65*BWT[4]);S.fog.far=FOGF*(1-.45*BWT[4]);
const want=live&&(SET.gq??3)>0&&b>0?BWT[b]:0;if(b!==WX.b){WX.o=Math.max(0,WX.o-dt*1.5);if(WX.o<=0){WX.b=b;if(WXS[b]){WX.m.color.set(WXS[b].c);WX.m.size=WXS[b].s}}}else WX.o+=(want-WX.o)*Math.min(1,dt*1.5);
const q=WXS[WX.b];WX.p.visible=!!q&&WX.o>.02;if(!WX.p.visible)return;WX.m.opacity=WX.o*q.op;const A=WX.a,cy=C.position.y,t=WX.t;
for(let i=0;i<A.length;i+=3){const k=i*.37;A[i]+=(q.wx+Math.sin(t*q.f+k)*q.sw)*dt;A[i+1]-=q.vy*dt*(.7+.3*Math.sin(k*3.1))+(q.vy?0:Math.sin(t*q.f*.7+k)*.3*dt);A[i+2]+=(q.wz+Math.cos(t*q.f*.8+k*.5)*q.sw)*dt;
A[i]=((A[i]-x+30)%60+60)%60-30+x;A[i+2]=((A[i+2]-z+30)%60+60)%60-30+z;A[i+1]=((A[i+1]-cy+12)%30+30)%30-12+cy}WX.p.geometry.attributes.position.needsUpdate=true}
"""

# ---------- new helpers before the world generator ------------------------------------
rep("let RDM=null;\nfunction genWorld(){", NEW + "let RDM=null;\nfunction genWorld(){")

G0 = 'function genWorld0('
# hills: taller in snow, flatter in desert and marsh; remember the biome for the map
rep_after(G0, "if(tw.some(t=>Math.hypot(t[0]-x,t[1]-z)<r+(t.sp?t.sp.c:55)))continue;HI.push([x,z,r,rnd(6,32)])}",
          "if(tw.some(t=>Math.hypot(t[0]-x,t[1]-z)<r+(t.sp?t.sp.c:55)))continue;{const b=bioAt(x,z),e=[x,z,r,rnd(6,32)*[1,1.45,.55,1,.3][b]];e.bi=b;HI.push(e)}}")
# marsh ponds (after the roads exist, so they keep off them)
rep_after(G0, "mkRoads(tw);city(",
          "mkRoads(tw);for(let n=0,k=0;n<1400&&k<12;n++){const x=rnd(-W*.92,W*.92),z=rnd(-W*.92,W*.92);if(bioAt(x,z)!=4)continue;const r=rnd(12,22);"
          "if(tw.some(t=>Math.hypot(t[0]-x,t[1]-z)<r+(t.sp?t.sp.c:50))||HI.some(h=>Math.hypot(h[0]-x,h[1]-z)<(h[3]<0?h[2]:h[2]*.6)+r)||rdist(x,z)<r*1.25+5)continue;const l=[x,z,r];l.sw=1;lk.push(l);HI.push([x,z,r*1.15,-3]);k++}city(")
# town names that fit the biome
rep("{let ni=0;for(const t of tw)if(!t.sp)LOC.push({n:TNAMES[ni++%TNAMES.length],x:t[0],z:t[1],r:46})}",
    "{const ni=[0,0,0,0,0],us=new Set();for(const t of tw)if(!t.sp){const b=bioAt(t[0],t[1]);let n=BNAMES[b][ni[b]++];if(!n||us.has(n))n=TNAMES.find(q=>!us.has(q));us.add(n);LOC.push({n,x:t[0],z:t[1],r:46,b})}}")
# houses and barns use the biome's colours
rep("tw.forEach(t=>{if(t.sp)return;", "tw.forEach(t=>{if(t.sp)return;HP=BPAL[bioAt(t[0],t[1])];")
rep_after(G0, "for(let i=0;i<14;i++){const x=rnd(-W,W),z=rnd(-W,W);if(free(x,z,12)&&th(x,z)<.2)tower(x,z,th(x,z))}",
          "HP=null;for(let i=0;i<14;i++){const x=rnd(-W,W),z=rnd(-W,W);if(free(x,z,12)&&th(x,z)<.2)tower(x,z,th(x,z))}")
rep("function house(x,z){const c=[0xe8d9b5,0xd9a384,0xb7c9d6,0xc9d6a0,0xe3b7a0][Math.random()*5|0]",
    "function house(x,z){const c=HP?HP.w[Math.random()*HP.w.length|0]:[0xe8d9b5,0xd9a384,0xb7c9d6,0xc9d6a0,0xe3b7a0][Math.random()*5|0]")
rep("box(x,H,z,11,.4,11,0x9b3d3d);deco(x+3.4,H+.4,z-2,1,2.2,1,0x7a3a2a);",
    "box(x,H,z,11,.4,11,HP?HP.r:0x9b3d3d);deco(x+3.4,H+.4,z-2,1,2.2,1,HP?HP.ch:0x7a3a2a);if(HP&&HP.pk){deco(x+2.4,0,z+6.3,.8,.6,.8,0xff7a1a);deco(x-2.7,0,z+6.6,.6,.45,.6,0xf0901f)}")
rep("function barn(x,z){const c=0xa33b2b;", "function barn(x,z){const c=HP?HP.b:0xa33b2b;")
rep("box(x,6,z,17,.5,13,0x5a2a22);deco(x,6.5,z,17,1,3,0x5a2a22)", "box(x,6,z,17,.5,13,HP?HP.br:0x5a2a22);deco(x,6.5,z,17,1,3,HP?HP.br:0x5a2a22)")
# rocks in biome colours, bigger rocks and mesas in the desert; the 90 fixed outdoor chests go (new ones every match)
rep_after(G0, "if(!free(x,z,9))continue;const bg=Math.random()<.14;box(x,th(x,z)-.6,z,bg?rnd(4,8):rnd(1.4,3.4),(bg?rnd(3,6):rnd(1,2.4))+.6,bg?rnd(4,8):rnd(1.4,3.4),[0x8d8d93,0x7a6f64,0x9a7b4f][i%3])}",
          "if(!free(x,z,9))continue;const bi=bioAt(x,z),bg=Math.random()<(bi==2?.3:.14);box(x,th(x,z)-.6,z,bg?rnd(4,8):rnd(1.4,3.4),(bg?rnd(3,6):rnd(1,2.4))+.6,bg?rnd(4,8):rnd(1.4,3.4),BROCK[bi][i%3])}"
          "for(let i=0,m=0;i<500&&m<7;i++){const x=rnd(-W*.95,W*.95),z=rnd(-W*.95,W*.95);if(bioAt(x,z)!=2||!free(x,z,24)||rdist(x,z)<22||th(x,z)<0||HI.some(h=>h[3]>0&&Math.hypot(h[0]-x,h[1]-z)<h[2]*.8))continue;"
          "const w=rnd(16,26),d=rnd(16,26),h=rnd(10,15),y=th(x,z)-1,h1=h*.55;box(x,y,z,w,h1,d,0xd9844e);deco(x,y+h1*.5,z,w+.3,1,d+.3,0xe8a070);const ox=rnd(-2,2),oz=rnd(-2,2);box(x+ox,y+h1,z+oz,w*.62,h-h1,d*.62,0xcf7a46);deco(x+ox,y+h1+(h-h1)*.5,z+oz,w*.62+.3,.8,d*.62+.3,0xe8a070);cpos.push([x+ox,z+oz,y+h]);m++}")
rep_after(G0, "CM=0;for(let i=0;i<90;i++){const x=rnd(-W,W),z=rnd(-W,W);if(free(x,z,12))cpos.push([x,z])}", "CM=0;")
# trees by biome: snow-capped pines, autumn colours, cacti, dark marsh trees
OLD_TREES = s[s.index("const pn=tp.filter((p,i)=>i%2==0)", s.index(G0)):s.index("put(pn,ic,ik,4.5,1);put(ok,oc2,ok2,4.6,1.5);", s.index(G0)) + len("put(pn,ic,ik,4.5,1);put(ok,oc2,ok2,4.6,1.5);")]
assert OLD_TREES.count("const ic=mI(") == 1
NEW_TREES = (
 "const pn=[],ok=[],cx=[];for(const p of tp){const b=p.b=bioAt(p[0],p[1]),r=Math.random();if(b==2){if(r<.4)cx.push(p);else if(r<.5)ok.push(p)}else if(b==1)(r<.88?pn:ok).push(p);else if(b==3)(r<.72?ok:pn).push(p);else if(b==4)(r<.65?ok:pn).push(p);else(r<.5?pn:ok).push(p)}\n"
 "const TM=new T.MeshLambertMaterial({color:0x7a4a22}),mI=(g,m,n)=>{const x=new T.InstancedMesh(g,m,Math.max(1,n));x.count=n;x.castShadow=true;x.frustumCulled=false;S.add(x);return x},WM=()=>new T.MeshLambertMaterial({color:0xffffff});\n"
 "const ic=mI(mergeG([new T.ConeGeometry(2.4,4,8).translate(0,-1,0),new T.ConeGeometry(1.8,3.4,8).translate(0,1.2,0),new T.ConeGeometry(1.15,2.4,8).translate(0,2.8,0)]),WM(),pn.length),ik=mI(new T.CylinderGeometry(.3,.4,2),TM,pn.length),"
 "oc2=mI(mergeG([new T.IcosahedronGeometry(2.2,1),new T.IcosahedronGeometry(1.6,1).translate(1.3,.3,.4),new T.IcosahedronGeometry(1.5,1).translate(-1.1,.6,-.6),new T.IcosahedronGeometry(1.3,1).translate(.2,1.3,-.8)]),WM(),ok.length),ok2=mI(new T.CylinderGeometry(.35,.5,3),TM,ok.length),"
 "cap=mI(mergeG([new T.ConeGeometry(1.43,2.2,8).translate(0,-.1,0),new T.ConeGeometry(1.08,1.87,8).translate(0,1.97,0),new T.ConeGeometry(.7,1.32,8).translate(0,3.34,0)]),new T.MeshLambertMaterial({color:0xf3f7fa}),pn.filter(p=>p.b==1).length);\n"
 "const PC0=new T.Color(0x3aa04a),OC0=new T.Color(0x5ab84a),tcol=(b,pine)=>{if(b==1)return pine?cc.setHSL(.37,.38,.17+rnd(0,.06)):cc.setHSL(.55,.1,.82+rnd(0,.08));if(b==2)return cc.setHSL(.17,.35,.36+rnd(0,.06));"
 "if(b==3)return pine?cc.setHSL(.33,.45,.2+rnd(0,.06)):cc.setHSL([.035,.05,.065,.085,.11][Math.random()*5|0],.8,.47+rnd(0,.07));if(b==4)return pine?cc.setHSL(.28,.35,.15+rnd(0,.05)):cc.setHSL(.22,.4,.18+rnd(0,.06));return cc.setHSL(.3+rnd(-.03,.04),.5,.27+rnd(0,.1)).multiply(pine?PC0:OC0)};let ci=0;\n"
 "const put=(arr,top,tr,yt,yk,pine)=>arr.forEach((p,i)=>{const y=th(p[0],p[1]);M4.makeTranslation(p[0],y+yt,p[1]);top.setMatrixAt(i,M4);if(top.setColorAt)top.setColorAt(i,tcol(p.b,pine));M4.makeTranslation(p[0],y+yk,p[1]);tr.setMatrixAt(i,M4);const t=[p[0],p[1],y,top,tr,i,150];"
 "if(pine&&p.b==1){M4.makeTranslation(p[0],y+yt,p[1]);cap.setMatrixAt(ci,M4);t.cp=[cap,ci++]}trees.push(t);addG(TG,t,p[0]-3,p[0]+3,p[1]-3,p[1]+3)});\n"
 "put(pn,ic,ik,4.5,1,1);put(ok,oc2,ok2,4.6,1.5,0);\n"
 "{const cm=mI(mergeG([new T.CylinderGeometry(.42,.48,4.2,8),new T.CylinderGeometry(.26,.26,.9,6).rotateZ(Math.PI/2).translate(.75,-.3,0),new T.CylinderGeometry(.26,.26,1.7,6).translate(1.1,.4,0),new T.CylinderGeometry(.24,.24,.8,6).rotateZ(Math.PI/2).translate(-.7,.5,0),"
 "new T.CylinderGeometry(.24,.24,1.3,6).translate(-1.02,1.05,0),new T.SphereGeometry(.42,8,5,0,6.283,0,1.6).translate(0,2.1,0)]),WM(),cx.length);"
 "cx.forEach((p,i)=>{const y=th(p[0],p[1]),k=rnd(.8,1.3);M4.compose(v0.set(p[0],y+2.1*k,p[1]),q0.setFromAxisAngle(UPV,rnd(0,6.28)),s0.set(k,k,k));cm.setMatrixAt(i,M4);if(cm.setColorAt)cm.setColorAt(i,cc.setHSL(.3+rnd(-.03,.03),.45,.3+rnd(0,.08)));"
 "const t=[p[0],p[1],y,cm,null,i,100];trees.push(t);addG(TG,t,p[0]-3,p[0]+3,p[1]-3,p[1]+3)});q0.identity()}"
)
s = s.replace(OLD_TREES, NEW_TREES)
# bushes, flowers and grass in biome colours
rep_after(G0, "const bb=mI(new T.SphereGeometry(.9,7,5),new T.MeshLambertMaterial({color:0x3f8f3a}),bp.length);bp.forEach((p,i)=>{M4.compose(v0.set(p[0],th(p[0],p[1])+.35,p[1]),q0,s0.set(rnd(.8,1.5),rnd(.6,1),rnd(.8,1.5)));bb.setMatrixAt(i,M4)});",
          "const bb=mI(new T.SphereGeometry(.9,7,5),new T.MeshLambertMaterial({color:0xffffff}),bp.length);bp.forEach((p,i)=>{M4.compose(v0.set(p[0],th(p[0],p[1])+.35,p[1]),q0,s0.set(rnd(.8,1.5),rnd(.6,1),rnd(.8,1.5)));bb.setMatrixAt(i,M4);const b=bioAt(p[0],p[1]);"
          "if(bb.setColorAt)bb.setColorAt(i,b==1?cc.setHSL(.45,.12,.8+rnd(0,.08)):b==2?cc.setHSL(.13,.35,.42+rnd(0,.06)):b==3?cc.setHSL([.04,.07,.1][Math.random()*3|0],.7,.42):b==4?cc.setHSL(.25,.35,.2+rnd(0,.05)):cc.set(0x3f8f3a).offsetHSL(rnd(-.02,.02),0,rnd(-.04,.04)))});")
rep_after(G0, "if(h>-.1&&h<8&&free(x,z,6)&&!cellO(x,z).length)fl.push([x,z])}",
          "if(h>-.1&&h<8&&free(x,z,6)&&!cellO(x,z).length&&(b=>b!=1&&(b!=2||Math.random()<.25))(bioAt(x,z)))fl.push([x,z])}")
rep_after(G0, "fi.setColorAt(i,cc.set([0xff6fa8,0xffd23f,0xffffff,0xb06bff][i%4]))",
          "fi.setColorAt(i,cc.set(FLC[bioAt(p[0],p[1])][i%4]))")
rep_after(G0, "!nob(x,z)&&rdist(x,z)>1)gr.push([x,z,h])}",
          "!nob(x,z)&&rdist(x,z)>1){const b=bioAt(x,z);if(b==0||b==3||b==4||Math.random()<(b==2?.3:.15))gr.push([x,z,h,b])}}")
rep_after(G0, "gr.forEach((p,i)=>{M4.compose(v0.set(p[0],p[2]+.3,p[1]),q0,s0.set(1,rnd(.7,1.5),1));gi.setMatrixAt(i,M4);if(gi.setColorAt)gi.setColorAt(i,cc.setHSL(.27+rnd(-.03,.05),.55,.3+rnd(0,.14)))});",
          "gr.forEach((p,i)=>{const b=p[3];M4.compose(v0.set(p[0],p[2]+.3,p[1]),q0,s0.set(1,b==4?rnd(1.2,2.2):rnd(.7,1.5),1));gi.setMatrixAt(i,M4);"
          "if(gi.setColorAt)gi.setColorAt(i,b==1?cc.setHSL(.45,.15,.85):b==2?cc.setHSL(.12,.45,.55+rnd(0,.08)):b==3?cc.setHSL(.13,.6,.42+rnd(0,.1)):b==4?cc.setHSL(.25,.45,.22+rnd(0,.08)):cc.setHSL(.27+rnd(-.03,.05),.55,.3+rnd(0,.14)))});")
# lake decorations must exist before the instanced box mesh is built
rep_after(G0, "const ib=new T.InstancedMesh(new T.BoxGeometry(1,1,1),new T.MeshLambertMaterial({color:0xffffff}),BX.length);",
          "lakeDeco(lk);const ib=new T.InstancedMesh(new T.BoxGeometry(1,1,1),new T.MeshLambertMaterial({color:0xffffff}),BX.length);")
# water: frozen in the snow (walkable), murky in the marsh, teal in the desert
rep_after(G0, "for(const l of lk){const w=new T.Mesh(new T.CircleGeometry(l[2]*1.05,28),new T.MeshPhongMaterial({color:0x1f8fd8,specular:0xffffff,shininess:90,transparent:true,opacity:.84}));w.rotation.x=-Math.PI/2;w.position.set(l[0],-1.2,l[1]);S.add(w)}",
          "FZ=[];for(const l of lk){const b=l.bi,fz=l.fz,w=new T.Mesh(new T.CircleGeometry(l[2]*1.05,28),fz?new T.MeshPhongMaterial({color:0xa9d6ee,specular:0xffffff,shininess:140}):new T.MeshPhongMaterial({color:b==4?0x34502e:b==2?0x2bb5c0:0x1f8fd8,specular:0xffffff,shininess:b==4?30:90,transparent:true,opacity:b==4?.93:.84}));"
          "w.rotation.x=-Math.PI/2;w.position.set(l[0],fz?-1.15:-1.2,l[1]);w.receiveShadow=!!fz;S.add(w);const he=HI.find(h=>h[0]==l[0]&&h[1]==l[1]&&h[3]<0);if(he){he.fz=fz;he.sw=b==4}if(fz)FZ.push([l[0],l[1],l[2]*1.05])}")
# ground colours by biome
rep_after(G0, "c3.set(0x5fbf4a).offsetHSL(n*.012,0,n*.035);",
          "bioW(x,z,BWT);c3.setRGB(0,0,0);for(let q=0;q<5;q++){const w=BWT[q];if(w>0){c3.r+=BCOL[q].r*w;c3.g+=BCOL[q].g*w;c3.b+=BCOL[q].b*w}}c3.offsetHSL(n*.012,0,n*.035*(1-.6*BWT[1]));")
rep_after(G0, "if(h>6)c3.lerp(RK,Math.min(1,(h-6)/10));if(h>22)c3.lerp(SN,Math.min(1,(h-22)/5));if(sl>1.1)c3.lerp(RK,Math.min(.8,sl-1.1));if(h<.3)c3.lerp(SD,Math.min(1,(.3-h)/1.2));",
          "{const ws=BWT[1],rk=BWT[2]>.01?RKT.copy(RK).lerp(RKD,BWT[2]):RK,sl0=22-17*ws;if(h>6)c3.lerp(rk,Math.min(1,(h-6)/10)*(1-ws));if(h>sl0)c3.lerp(SN,Math.min(1,(h-sl0)/5));if(sl>1.1)c3.lerp(rk,Math.min(.8,sl-1.1)*(1-.5*ws));if(h<.3)c3.lerp(SD,Math.min(1,(.3-h)/1.2)*(1-ws)*(1-BWT[4]))}")
# finish: chest alternatives, tree snapshots for repair, map picture and biome labels
rep_after(G0, "pruneCars();mkEnv()}", "pruneCars();mkAlt();snapTrees();mkBimg();mkBlab();mkEnv()}")

# ---------- ice you can stand on ----------------------------------------------------
rep("function gh(x,z,py){let h=th(x,z);", "function gh(x,z,py){let h=th(x,z);if(h<-1.15)for(const f of FZ)if((x-f[0])**2+(z-f[1])**2<f[2]*f[2]){h=-1.15;break}")
# snow caps disappear with the tree
rep("for(const m of[t[3],t[4]])if(m){m.setMatrixAt(t[5],ZM);m.instanceMatrix.needsUpdate=true}",
    "for(const m of[t[3],t[4]])if(m){m.setMatrixAt(t[5],ZM);m.instanceMatrix.needsUpdate=true}if(t.cp){t.cp[0].setMatrixAt(t.cp[1],ZM);t.cp[0].instanceMatrix.needsUpdate=true}")

# ---------- loot ------------------------------------------------------------------
rep("function mkW(src){const ws=(LP[LPK]||LP.br).ws,w=ws[Math.random()*ws.length|0];let r=rollR(src);if(w=='rpg'||w=='mini')r=Math.max(r,2);return{w,r,mag:WP[w].mag}}",
    "const MR={rpg:2,mini:2};\nfunction mkW(src){const ws=(LP[LPK]||LP.br).ws,r=rollR(src),ok=ws.filter(w=>(MR[w]||0)<=r),L=ok.length?ok:ws,w=L[Math.random()*L.length|0];return{w,r:Math.max(r,MR[w]||0),mag:WP[w].mag}}")
rep("const put=it=>{const an=i*2.1+rnd(0,.6),rr=n>1||gw?1.8:0,px=x+Math.cos(an)*rr,pz=z+Math.sin(an)*rr;i++;spawn(px,pz,it,cy);return[px,pz]};",
    "const put=it=>{const a0=i*2.1+rnd(0,.6),r0=n>1||gw?1.8:0;let px=x,pz=z;i++;if(r0){const yy=cy??th(x,z);let ok=0;for(const rr of[r0,1.2])for(let k=0;k<6&&!ok;k++){const an=a0+k*1.05,qx=x+Math.cos(an)*rr,qz=z+Math.sin(an)*rr;if(dropOK(x,z,qx,qz,yy)){px=qx;pz=qz;ok=1}}}spawn(px,pz,it,cy);return[px,pz]};")
rep("if(it.w&&n==1)spawn(p[0]+1.5,p[1]+1,{a:WP[it.w].a,n:AQ[WP[it.w].a]},cy)",
    "if(it.w&&n==1){const yy=cy??th(p[0],p[1]),ax=dropOK(p[0],p[1],p[0]+1.1,p[1]+.6,yy)?1.1:dropOK(p[0],p[1],p[0]-1.1,p[1]-.6,yy)?-1.1:0;spawn(p[0]+ax,p[1]+ax*.55,{a:WP[it.w].a,n:AQ[WP[it.w].a]},cy)}")
OLD_RL = "function resetLoot(){pk.forEach(p=>S.remove(p.g));pk.length=0;cs.forEach(c=>S.remove(c.g));cs.length=0;LPK=poolKey();const L=LP[LPK];cpos.forEach(p=>{if(Math.random()<L.cr)cs.push(mkChest(p,Math.random()<L.rc))});for(let i=0;i<Math.round(MD.sz*.75*L.fl);i++)loot(rnd(-MD.sz*.95,MD.sz*.95),rnd(-MD.sz*.95,MD.sz*.95),1)}"
NEW_RL = ("function resetLoot(){pk.forEach(p=>S.remove(p.g));pk.length=0;cs.forEach(c=>S.remove(c.g));cs.length=0;LPK=poolKey();const L=LP[LPK],R0=MD.sz*1.05+8,inC=(x,z)=>x*x+z*z<R0*R0,rp=()=>{const a=Math.random()*6.283,r=Math.sqrt(Math.random())*R0*.97;return[Math.cos(a)*r,Math.sin(a)*r]};\n"
 "for(const g of CALT){const p=g[Math.random()*g.length|0];if(inC(p[0],p[1])&&Math.random()<L.cr)cs.push(mkChest(p,Math.random()<L.rc))}\n"
 "const wild=Math.round(90*Math.min(1,R0*R0/(MODES.solo.sz*MODES.solo.sz*1.1)))+Math.max(0,Math.ceil((MD.bots+1)*1.8)-cs.length);for(let t=0,n=0;t<wild*40&&n<wild;t++){const [x,z]=rp();if(cs.some(c=>Math.abs(c.x-x)<18&&Math.abs(c.z-z)<18)||!wildOK(x,z))continue;cs.push(mkChest([x,z],Math.random()<L.rc));n++}\n"
 "const nf=Math.round(MD.sz*.75*L.fl);for(let t=0,f=0;t<nf*30&&f<nf;t++){let x,z,y;if(Math.random()<.45&&FLS.length){const q=FLS[Math.random()*FLS.length|0];x=q[0]+rnd(-.4,.4);z=q[1]+rnd(-.4,.4);y=q[2];if(!inC(x,z)||!dropOK(q[0],q[1],x,z,y))continue}else{[x,z]=rp();if(!wildOK(x,z))continue;y=th(x,z)}\n"
 "if(pk.some(o=>Math.abs(o.x-x)<2.5&&Math.abs(o.z-z)<2.5&&Math.abs(o.g.position.y-y)<2)||cs.some(c=>Math.abs(c.x-x)<1.8&&Math.abs(c.z-z)<1.8&&Math.abs(c.g.position.y-y)<2))continue;loot(x,z,1,0,y);f++}}")
rep(OLD_RL, NEW_RL)
# chests share their shapes and colours (was 6 new GPU objects per chest)
rep("function mkChest(p,rare){const g=new T.Group(),M=(c,e)=>new T.MeshLambertMaterial({color:c,emissive:e}),base=new T.Mesh(new T.BoxGeometry(1.4,.8,.9),rare?M(0x3a5fd8,0x102a6a):M(0xd4a017,0x664400)),lid=new T.Mesh(new T.BoxGeometry(1.4,.4,.9),rare?M(0x8fb8ff,0x2a4aa0):M(0xffc933,0x886600)),glow=new T.Mesh(new T.CylinderGeometry(rare?.25:.15,rare?.25:.15,rare?14:9,6,1,true),new T.MeshBasicMaterial({color:rare?0x7fb8ff:0xffd23f,transparent:true,opacity:.3,fog:false}));",
    "function mkChest(p,rare){const ri=rare?1:0,K=CHM[ri]||(CHM[ri]=(()=>{const M=(c,e)=>new T.MeshLambertMaterial({color:c,emissive:e});return{bg:CHG.b||(CHG.b=new T.BoxGeometry(1.4,.8,.9)),lg:CHG.l||(CHG.l=new T.BoxGeometry(1.4,.4,.9)),gg:new T.CylinderGeometry(rare?.25:.15,rare?.25:.15,rare?14:9,6,1,true),"
    "bm:rare?M(0x3a5fd8,0x102a6a):M(0xd4a017,0x664400),lm:rare?M(0x8fb8ff,0x2a4aa0):M(0xffc933,0x886600),gm:new T.MeshBasicMaterial({color:rare?0x7fb8ff:0xffd23f,transparent:true,opacity:.3,fog:false})}})()),g=new T.Group(),base=new T.Mesh(K.bg,K.bm),lid=new T.Mesh(K.lg,K.lm),glow=new T.Mesh(K.gg,K.gm);")
# repair the world at the start of every match
rep("P.g.scale.y=1;resetLoot();", "P.g.scale.y=1;restoreWorld();resetLoot();")

# ---------- fog / weather -----------------------------------------------------------
rep("S.fog.near=[110,130,170,230][q];S.fog.far=[380,520,720,980][q];", "FOGN=S.fog.near=[110,130,170,230][q];FOGF=S.fog.far=[380,520,720,980][q];")
rep("if(!paused)upd(dt)}else if(P)lobbyCam();if(P)R.render(S,C)", "if(!paused)upd(dt)}else if(P)lobbyCam();if(P){wxUpd(paused?0:dt);R.render(S,C)}")

# ---------- minimap / big map ---------------------------------------------------------
rep("c.clearRect(0,0,N,N);c.fillStyle='#4f9a45';c.fillRect(0,0,N,N);",
    "c.clearRect(0,0,N,N);c.fillStyle='#4f9a45';c.fillRect(0,0,N,N);if(BIMG){c.save();if(big)c.setTransform(k,0,0,k,h,h);else c.setTransform(rx0*k,-fx0*k,rz0*k,-fz0*k,h-(P.x*rx0+P.z*rz0)*k,h+(P.x*fx0+P.z*fz0)*k);c.drawImage(BIMG,-BE,-BE,2*BE,2*BE);c.restore()}")
rep("for(const b of HI){const p=T2(b[0],b[1]);c.fillStyle=b[3]<0?'rgba(40,140,220,.8)':'rgba(120,100,70,'+Math.min(.5,b[3]/50)+')';",
    "for(const b of HI){const p=T2(b[0],b[1]);c.fillStyle=b[3]<0?(b.fz?'rgba(180,220,240,.95)':b.sw?'rgba(70,108,66,.92)':'rgba(40,140,220,.8)'):b.bi==1?'rgba(255,255,255,'+Math.min(.6,b[3]/40)+')':'rgba(120,100,70,'+Math.min(.5,b[3]/50)+')';")
OLD_LAB = "if(big){c.textAlign='center';c.lineJoin='round';const cw=c.canvas.width,ch=c.canvas.height,U=[];for(const l of LOC.slice().sort((a,b)=>(b.sp|0)-(a.sp|0))){const p=T2(l.x,l.z);c.font=(l.sp?'800 13px ':'700 11px ')+'system-ui,sans-serif';const tx=l.sp?l.n.toUpperCase():l.n,w=c.measureText(tx).width+6,h=l.sp?15:13;"
NEW_LAB = "if(big){c.textAlign='center';c.lineJoin='round';const cw=c.canvas.width,ch=c.canvas.height,U=[],pr=l=>l.sp?2:l.bl?1:0;for(const l of LOC.concat(BLAB).sort((a,b)=>pr(b)-pr(a))){const p=T2(l.x,l.z);if(p[0]<-2||p[0]>cw+2||p[1]<-2||p[1]>ch+2)continue;c.font=(l.sp?'800 13px ':l.bl?'italic 800 12px ':'700 11px ')+'system-ui,sans-serif';const tx=l.sp||l.bl?l.n.toUpperCase():l.n,w=c.measureText(tx).width+6,h=l.sp?15:13;"
rep(OLD_LAB, NEW_LAB)
rep("c.lineWidth=3;c.strokeStyle='rgba(0,0,0,.75)';c.strokeText(tx,bs[0],bs[1]);c.fillStyle=l.sp?'#ffe680':'#fff';c.fillText(tx,bs[0],bs[1])}}",
    "c.lineWidth=3;c.strokeStyle=l.bl?'rgba(0,0,0,.35)':'rgba(0,0,0,.75)';c.strokeText(tx,bs[0],bs[1]);c.fillStyle=l.sp?'#ffe680':l.bl?'rgba(255,255,255,.72)':'#fff';c.fillText(tx,bs[0],bs[1])}}")
# biome name under the minimap when you are not in a town
rep("{let n='',bd=1e9;if(!P.bus)for(const l of LOC){const d=Math.hypot(P.x-l.x,P.z-l.z);if(d<l.r&&d<bd){bd=d;n=l.n}}",
    "{let n='',bd=1e9;if(!P.bus)for(const l of LOC){const d=Math.hypot(P.x-l.x,P.z-l.z);if(d<l.r&&d<bd){bd=d;n=l.n}}if(!n&&!P.bus&&P.y<120)n=BIO[bioAt(P.x,P.z)].n;")

open(p, 'w', encoding='utf8').write(s)
print('patch18 ok')
