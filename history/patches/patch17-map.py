#!/usr/bin/env python3
"""Patch 17: a better island.

- The island is the same every match (seeded generator), so it can be learned.
- Named places: 22 towns plus big landmark areas, shown on the big map and in a
  label under the minimap when you are in one.
- Real roads (asphalt with dashed centre lines) between all places, a street grid
  in the city, roads also drawn on the minimap and big map. Trees, rocks and grass
  keep off the roads; cars are parked along them.
- New landmark areas (original designs):
  * Neon Heights (centre): city with 8 enterable 2-5 floor buildings with stairs,
    rooftop access and chests on every floor, a plaza with a fountain, street lamps,
    neon signs and parked cars.
  * Rustworks: factory hall with a catwalk, chimneys, silos, a container yard and
    an office.
  * Stonewatch Keep: castle on a hill with walls you can walk on, corner towers and
    a 3-floor keep.
  * Gull Harbor: wooden piers, boats and a boathouse on the biggest lake.
  * Beacon Point: striped lighthouse with a keeper's cottage at the island's edge.
  * Pump & Go and Pit Stop: gas stations along roads.
"""
import sys
p = sys.argv[1] if len(sys.argv) > 1 else '/home/user/storm-island-project/game/storm-island.html'
s = open(p, encoding='utf8').read()


def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:100])
    s = s.replace(a, b)


NEW_FUNCS = r"""
const SPEC=[{k:'city',n:'Neon Heights',x:0,z:0,c:100,r:72},{k:'factory',n:'Rustworks',x:330,z:-300,c:70,r:48},{k:'castle',n:'Stonewatch Keep',x:-350,z:-310,c:78,r:44},{k:'light',n:'Beacon Point',x:-545,z:505,c:45,r:36}];
const TNAMES=['Maple Hollow','Cedar Crossing','Pebble Creek','Foxglove Farm','Lantern Lane','Mossy Mill','Copper Gulch','Willow Bend','Pinecone Ridge','Thistle Downs','Brambleton','Kettle Cove','Juniper Junction','Clover Corners','Owl Hill','Saltwind','Hayloft Grove','Bluebell Bay','Quarry Rock','Fernwood','Tumbleweed Ranch','Old Orchard','Birchwood','Marigold'];
let RDS=[],NOB=[],NOR=[],LOC=[],MAPX=[],LOCN=null;
function rdist(x,z){let m=1e9;for(const s of RDS){const dx=s[2]-s[0],dz=s[3]-s[1],t=Math.max(0,Math.min(1,((x-s[0])*dx+(z-s[1])*dz)/(dx*dx+dz*dz||1))),d=Math.hypot(x-s[0]-dx*t,z-s[1]-dz*t)-s[4]/2;if(d<m)m=d}return m}
function nob(x,z){for(const r of NOB)if(Math.abs(x-r[0])<r[2]&&Math.abs(z-r[1])<r[3])return 1;return 0}
function mkRoads(tw){RDS=[];const ord=tw.filter(t=>!t.sp).concat(tw.filter(t=>t.sp)),seg=(a,b,w)=>RDS.push([a[0],a[1],b[0],b[1],w||6,0]);
for(let i=1;i<ord.length;i++){let b=0,m=1e9;for(let j=0;j<i;j++){const d=Math.hypot(ord[i][0]-ord[j][0],ord[i][1]-ord[j][1]);if(d<m){m=d;b=j}}seg(ord[i],ord[b])}
for(let i=0;i<ord.length;i++){let b=-1,m=1e9;for(let j=0;j<ord.length;j++){if(j==i||RDS.some(s=>(s[0]==ord[i][0]&&s[2]==ord[j][0]&&s[1]==ord[i][1]&&s[3]==ord[j][1])||(s[2]==ord[i][0]&&s[0]==ord[j][0]&&s[3]==ord[i][1]&&s[1]==ord[j][1])))continue;const d=Math.hypot(ord[i][0]-ord[j][0],ord[i][1]-ord[j][1]);if(d<m){m=d;b=j}}if(b>=0&&m<230&&Math.random()<.55)seg(ord[i],ord[b])}
for(const g of[-14,14]){RDS.push([g,-64,g,64,8,1]);RDS.push([-64,g,64,g,8,1])}}
function park(x,z,yaw){const n=vehs.length;vcar(x,z);const v=vehs[n];if(v){v.yaw=v.y0=yaw;v.g.rotation.y=yaw+Math.PI}}
function bld(cx,cz,y0,rot,fl,W,D,col,base){const R=(x,z)=>{for(let i=0;i<rot;i++){const t=x;x=z;z=-t}return[cx+x,cz+z]},Q=(w,d)=>rot%2?[d,w]:[w,d],
B=(x,y,z,w,h,d,c,v)=>{const p=R(x,z),q=Q(w,d);(v?deco:box)(p[0],y,p[1],q[0],h,q[1],c)},V=(dx,dz)=>{for(let i=0;i<rot;i++){const t=dx;dx=dz;dz=-t}return[dx,dz]},
hw=W/2,hd=D/2,gl=0x3f6f8f,sl=0x8f8f94;if(base)B(0,y0-base,0,W+.4,base,D+.4,0x77777a);
for(let f=0;f<fl;f++){const y=y0+f*4.4,sd=f%2?1:-1;
B(0,y,-hd,W,4,.5,col);B(-hw,y,0,.5,4,D,col);B(hw,y,0,.5,4,D,col);
if(f==0){const gw=(W-2.8)/2;B(-hw+gw/2,y,hd,gw,4,.5,col);B(hw-gw/2,y,hd,gw,4,.5,col);B(0,y+2.8,hd,2.8,1.2,.5,col)}else B(0,y,hd,W,4,.5,col);
for(const wx of[-hw/2,hw/2]){B(wx,y+1.3,-hd-.3,2.2,1.4,.12,gl,1);if(f)B(wx,y+1.3,hd+.3,2.2,1.4,.12,gl,1)}for(const wz of[-hd/2,hd/2]){B(-hw-.3,y+1.3,wz,.12,1.4,2.2,gl,1);B(hw+.3,y+1.3,wz,.12,1.4,2.2,gl,1)}
B(0,y,0,W-.6,.1,D-.6,f%2?0xa09a90:0x8a8f99,1);
B(sd<0?1.75:-1.75,y+4,0,W-3.5,.4,D,sl);B(sd*(hw-1.75),y+4,2.25,3.5,.4,D-4.5,sl);
{const p=R(sd*(hw-1.75),-hd+2.5),v=V(0,1);stair(p[0],p[1],v[0],v[1],y,3,4.5,3.6,4.4)}for(let i=0;i<8;i++)B(sd*(hw-1.75),y,-hd+.725+.45*i,3,(i+1)*.55,.45,0x7a7a80,1);
B(sd*(hw-3.55),y+4.4,-hd+2.1,.12,.9,4.2,0x555555);
B(-sd*(hw-3),y,hd-2.2,1.6,.9,1.6,0x6a4a2a);B(-sd*(hw-.6),y,1,.6,2.2,2.4,0x5a4a3a);
{const c=R(sd*(hw-1.7),hd-1.7);cpos.push([c[0],c[1],y])}}
const yt=y0+fl*4.4;B(0,yt,-hd+.15,W,.9,.3,col);B(0,yt,hd-.15,W,.9,.3,col);B(-hw+.15,yt,0,.3,.9,D,col);B(hw+.15-.3,yt,0,.3,.9,D,col);
B(fl%2?-hw/2+1:hw/2-1,yt,hd/2-1,2.4,1.2,2,0xb0b0b8);B(fl%2?-hw/2+1:hw/2-1,yt+1.2,hd/2-1,.12,2.6,.12,0x444444,1);
{const c=R(fl%2?2:-2,1.5);cpos.push([c[0],c[1],yt])}HS.push([cx,cz,2])}
function city(cx,cz){CM=1;const L=[[-28,-28,0,5,12,12],[28,-28,0,4,12,12],[-28,28,2,4,12,12],[28,28,2,5,12,12],[0,-34,0,3,12,10],[0,34,2,2,12,10],[-34,0,1,3,12,10],[34,0,3,2,12,10]],C=[0xb8c4d0,0xd9c7a0,0x9fb3c8,0xc98b6b,0xe0e0e0,0x8fa8b8,0xcfa0a0,0xa0c0a0],NE=[0xff3fa4,0x2ff0ff,0x9dff2f,0xffd23f];
L.forEach((b,i)=>{bld(cx+b[0],cz+b[1],0,b[2],b[3],b[4],b[5],C[i]);const hd=b[5]/2+.36,v=[[0,hd],[hd,0],[0,-hd],[-hd,0]][b[2]];deco(cx+b[0]+v[0],3.3,cz+b[1]+v[1],v[0]?.1:3.6,.8,v[0]?3.6:.1,NE[i%4])});
deco(cx,-.2,cz,132,.25,132,0xb7b2a8);deco(cx,0,cz,22,.1,22,0xc9c1b2);CM=1;box(cx,0,cz-3.2,7,.7,.6,0x9a9aa0);box(cx,0,cz+3.2,7,.7,.6,0x9a9aa0);box(cx-3.2,0,cz,.6,.7,6,0x9a9aa0);box(cx+3.2,0,cz,.6,.7,6,0x9a9aa0);deco(cx,.1,cz,5.8,.5,5.8,0x3fa9e8);box(cx,0,cz,1,2.6,1,0xd0d0d0);deco(cx,2.6,cz,1.8,.3,1.8,0x3fa9e8);
for(const [bx,bz,w,d] of [[-7,0,.8,2.4],[7,0,.8,2.4],[0,-7,2.4,.8],[0,7,2.4,.8]])box(cx+bx,0,cz+bz,w,.5,d,0x7a5a3a);
for(const a of[-1,1])for(const b of[-1,1]){deco(cx+a*19,0,cz+b*19,.25,5,.25,0x444448);deco(cx+a*19,5,cz+b*19,.9,.35,.9,0xfff2a0);deco(cx+a*9.5,0,cz+b*9.5,.25,4,.25,0x444448);deco(cx+a*9.5,4,cz+b*9.5,.7,.3,.7,0xfff2a0)}
deco(cx-28,22.9,cz-33,8,3,.3,0xff3fa4);deco(cx-28,23.2,cz-32.8,7.4,2.4,.3,0x20202a);deco(cx-31,22,cz-33,.25,1,.25,0x444448);deco(cx-25,22,cz-33,.25,1,.25,0x444448);
for(const g of[-14,14])for(const t of[-50,-22,22,50]){park(cx+g+2.6,cz+t,0);park(cx+t,cz+g-2.6,Math.PI/2)}
cpos.push([cx+5,cz+8]);cpos.push([cx-8,cz-5]);NOB.push([cx,cz,64,64]);NOR.push([cx,cz,60,60,1]);MAPX.push([cx,cz,22,22,'#c9c1b2']);CM=0}
function factory(cx,cz){CM=2;const y=th(cx,cz),c=0x8a5a3c,r=0x5f636b;
box(cx-16,y,cz,.6,8,20,c);box(cx+16,y,cz,.6,8,20,c);for(const s of[-1,1]){box(cx-9.5,y,cz+s*10,13,8,.6,c);box(cx+9.5,y,cz+s*10,13,8,.6,c);box(cx,y+5,cz+s*10,6,3,.6,c)}
box(cx,y+8,cz,32.6,.5,20.6,r);for(const x of[-10,0,10])deco(cx+x,y+8.5,cz,4,.12,16,0x9fd6ff);deco(cx,y,cz,31,.05,19,0x6f6f6f);
box(cx,y+4,cz-8.5,30,.4,3,0x555a60);box(cx-2.5,y+4.4,cz-7,25,.9,.12,0x444444);box(cx+14.5,y+4.4,cz-7,3,.9,.12,0x444444);
stair(cx+12,cz-4.75,0,-1,y,3,5.5,3.6,4.4);for(let i=0;i<8;i++)deco(cx+12,y,cz-2.225-.45*i,3,(i+1)*.55,.45,0x6a6e76);
box(cx-5,y,cz+3,14,1,1.6,0x3a3a3a);for(let i=0;i<7;i++)deco(cx-11+2*i,y+1,cz+3,.3,.12,1.7,0x999999);box(cx-12,y,cz-2,2.4,2.4,2.4,0xc9a04a);box(cx-9,y,cz-2,2.4,2.4,2.4,0xc9a04a);box(cx-12,y+2.4,cz-2,2.4,2.4,2.4,0xb08a3a);box(cx+6,y,cz+5,3,3.4,3,0x7a8a9a);box(cx+6,y,cz-3,3,1.4,5,0x2f6f9f);
for(const [x,z,h] of[[19,-6,26],[19,6,21]]){box(cx+x,y,cz+z,2.4,h,2.4,0x9a5040);deco(cx+x,y+h-3,cz+z,2.6,1,2.6,0xf2f2f2);deco(cx+x,y+h-1.4,cz+z,2.6,1,2.6,0xd23c3c)}
for(const z of[-6,6]){const sm=new T.Mesh(new T.CylinderGeometry(3,3,14,14),new T.MeshLambertMaterial({color:0xb7bcc4}));sm.position.set(cx-22,y+7,cz+z);sm.castShadow=true;S.add(sm);const cn=new T.Mesh(new T.ConeGeometry(3.2,2,14),new T.MeshLambertMaterial({color:0x8f949c}));cn.position.set(cx-22,y+15,cz+z);S.add(cn);box(cx-22,y,cz+z,4.2,14,4.2,0xb7bcc4)}
for(const [x,z] of[[-10,18],[-4,19],[4,18],[10,19],[14,24],[-14,24]])container(cx+x,cz+z);
bld(cx+8,cz-22,y,2,2,10,8,0xc9c2b0);
cpos.push([cx-10,cz+6,y]);cpos.push([cx+3,cz-3,y]);cpos.push([cx-6,cz-8.5,y+4.4]);NOB.push([cx,cz+2,30,30]);NOR.push([cx,cz,17,11]);MAPX.push([cx,cz,32,20,'#9a7a5a']);HS.push([cx,cz,3]);CM=0}
function castle(cx,cz){CM=1;const y=th(cx,cz),c=0x9a9a92,d=0x82827a,H=6.5,S2=18,w=(x,z,a,b)=>box(x,y-3,z,a,H+3,b,c);
w(cx,cz-S2,2*S2,1.4);w(cx-S2,cz,1.4,2*S2);w(cx+S2,cz,1.4,2*S2);w(cx-11.25,cz+S2,13.5,1.4);w(cx+11.25,cz+S2,13.5,1.4);box(cx,y+4.2,cz+S2,9,H-4.2,1.4,c);
for(let i=-S2;i<=S2;i+=2.4){deco(cx+i,y+H,cz-S2,1,1.1,1.5,c);deco(cx-S2,y+H,cz+i,1.5,1.1,1,c);deco(cx+S2,y+H,cz+i,1.5,1.1,1,c);if(Math.abs(i)>4.6||1)deco(cx+i,y+H,cz+S2,1,1.1,1.5,c)}
for(const a of[-1,1])for(const b of[-1,1]){box(cx+a*S2,y-3,cz+b*S2,5,H+6.5,5,d);for(const [ox,oz] of[[-2,-2],[2,-2],[-2,2],[2,2],[0,-2],[0,2],[-2,0],[2,0]])deco(cx+a*S2+ox,y+H+3.5,cz+b*S2+oz,1,1,1,d)}
for(const a of[-1,1]){const x=cx+a*(S2-2.2),yb=Math.min(y,th(x,cz+5.2)-.05),rr=y+H-yb;stair(x,cz+2,0,-1,yb,3,6.4,5.4,rr);box(x,y+H-.4,cz-2.4,3,.4,2.6,c);for(let i=0;i<12;i++)deco(x,yb-.5,cz+4.95-.45*i,3,.5+(i+1)*rr/12,.45,0x8a8a84)}
bld(cx,cz-6,y,0,3,14,12,0xa8a8a0,3);
deco(cx-6,y+2,cz+S2+.8,1.6,3.4,.1,0xb03030);deco(cx+6,y+2,cz+S2+.8,1.6,3.4,.1,0xb03030);deco(cx-6,y+2,cz-S2-.8,1.6,3.4,.1,0x3050b0);
box(cx+9,y-1,cz+8,2.6,1.9,2.6,0x77746c);deco(cx+9,y+.9,cz+8,2,.1,2,0x2a5a8a);box(cx-10,y-1,cz+10,1.8,2.5,1.8,0xd9b45a);box(cx-12,y-1,cz+7,.9,2.2,.9,0x8a3a2a);
cpos.push([cx-S2,cz-S2,y+H+3.5]);cpos.push([cx+10,cz+3]);NOB.push([cx,cz,S2+5,S2+5]);NOR.push([cx,cz,S2+3,S2+3]);MAPX.push([cx,cz,2*S2,2*S2,'#9a9a92']);CM=0}
function lighthouse(cx,cz){const y=th(cx,cz),M=c=>new T.MeshLambertMaterial({color:c});for(let i=0;i<5;i++){const r0=2.6-i*.14,m=new T.Mesh(new T.CylinderGeometry(r0-.14,r0,4,16),M(i%2?0xd23c3c:0xf2f2f2));m.position.set(cx,y+2+i*4,cz);m.castShadow=true;S.add(m)}
deco(cx,y+20,cz,5.4,.3,5.4,0x444448);const ln=new T.Mesh(new T.CylinderGeometry(1.6,1.6,2.2,12),new T.MeshLambertMaterial({color:0xfff1a0,emissive:0xffc830}));ln.position.set(cx,y+21.4,cz);S.add(ln);const cp=new T.Mesh(new T.ConeGeometry(2.1,1.8,12),M(0xd23c3c));cp.position.set(cx,y+23.4,cz);S.add(cp);
box(cx,y,cz,2.6,20,2.6,0xf2f2f2);ob[ob.length-1].hp=1e9;house(cx+15,cz-2);CM=1;for(const [x,z,a] of[[-7,4,2.6],[-5,-6,2],[6,8,1.8],[-9,-1,1.6]])box(cx+x,y-.4,cz+z,a,a*.8,a,0x8d8d93);CM=0;
cpos.push([cx-4,cz+4]);NOB.push([cx,cz,9,9]);NOR.push([cx,cz,5,5]);MAPX.push([cx,cz,5,5,'#d23c3c'])}
function harbor(lk){if(!lk.length)return;const l=lk.slice().sort((a,b)=>b[2]-a[2])[0],ux=-l[0],uz=-l[1],ax=Math.abs(ux)>Math.abs(uz),dx=ax?Math.sign(ux)||1:0,dz=ax?0:Math.sign(uz)||1,r=l[2];CM=0;
const P=(d,s)=>[l[0]+dx*d-dz*s,l[1]+dz*d+dx*s],bx=(d,s,y,ld,ls,h,c,v)=>{const p=P(d,s);(v?deco:box)(p[0],y,p[1],ax?ld:ls,h,ax?ls:ld,c)};
const d0=r*.42,d1=r*1.08,mid=(d0+d1)/2;bx(mid,0,-.2,d1-d0,3,.45,0x8a6b4a);bx(d0+1.5,0,-.2,3,14,.45,0x8a6b4a);bx(mid,2.8,-.2,8,2.6,.45,0x8a6b4a);
for(let d=d0;d<=d1;d+=3)for(const s of[-1.4,1.4])bx(d,s,-3.4,.3,.3,3.4,0x5a4632,1);for(const s of[-6.5,6.5])bx(d0+1.5,s,-3.4,.3,.3,3.4,0x5a4632,1);
for(const [d,s,c] of[[d0+6,4.6,0xf2f2f2],[d0+12,-4.4,0xd23c3c]]){bx(d,s,-1.7,7,2.6,1.1,c);bx(d,s,-.6,2,1.6,.9,0xdedede,1)}
bx(d0+3,1,.25,1.2,1.2,1,0x8a6b4a);bx(d0+3,-1,.25,.9,.9,1.2,0x2f6f9f);bx(d1-3,1,.25,.9,.9,1.2,0x8a3a2a);
const hd=r*1.15+6;{const p=P(hd,0),hy=th(p[0],p[1]);bx(hd,0,hy-1,8.6,8,1,0x77746c);bx(hd+3.8,0,hy,.5,8,3.6,0x7a5a3a);bx(hd-3.8,-2.8,hy,.5,2.4,3.6,0x7a5a3a);bx(hd-3.8,2.8,hy,.5,2.4,3.6,0x7a5a3a);bx(hd,-4,hy,8,.5,3.6,0x7a5a3a);bx(hd,4,hy,8,.5,3.6,0x7a5a3a);bx(hd,0,hy+3.6,9,8.8,.35,0x4a6a8a);cpos.push([p[0],p[1],hy])}
{const p=P(d0+1.5,4);cpos.push([p[0],p[1],.25])}const c=P(r*1.0,0);NOB.push([c[0],c[1],r*.75+9,r*.75+9]);LOC.push({n:'Gull Harbor',x:c[0],z:c[1],r:r*.9+14,sp:1});const m=P(mid,0);MAPX.push([m[0],m[1],ax?d1-d0:3,ax?3:d1-d0,'#8a6b4a'])}
function gas(n){let k=0;const cand=RDS.filter(s=>!s[5]&&Math.hypot(s[2]-s[0],s[3]-s[1])>140).sort((a,b)=>Math.hypot(b[2]-b[0],b[3]-b[1])-Math.hypot(a[2]-a[0],a[3]-a[1]));
for(const s of cand){if(k>=n)break;for(const t of[.5,.35,.65]){const L=Math.hypot(s[2]-s[0],s[3]-s[1]),ux=(s[2]-s[0])/L,uz=(s[3]-s[1])/L,ax=Math.abs(ux)>Math.abs(uz),px=-uz,pz=ux,x=s[0]+(s[2]-s[0])*t+px*12,z=s[1]+(s[3]-s[1])*t+pz*12;
let ok=th(x,z)>-.1&&!nob(x,z)&&!HS.some(h=>Math.hypot(h[0]-x,h[1]-z)<40)&&!LOC.some(l=>Math.hypot(l.x-x,l.z-z)<l.r+30);if(!ok)continue;let lo=1e9,hi=-1e9;for(let a=-9;a<=9;a+=3)for(let b=-9;b<=9;b+=3){const h=th(x+a,z+b);lo=Math.min(lo,h);hi=Math.max(hi,h)}if(hi-lo>1.2)continue;
const y=hi;CM=2;for(const a of[-4,4])for(const b of[-2.6,2.6])box(x+a,y,z+b,.4,4.2,.4,0xdddddd);box(x,y+4.2,z,10,.5,7,0xf2f2f2);deco(x,y+4.24,z,10.2,.4,7.2,k?0x2f7bff:0xd9382e);for(const a of[-2.2,2.2])box(x+a,y,z,1,1.5,.7,0x404048);
deco(x,y-.6,z,13,.65,9,0x6a6a6e);CM=1;const sx=x+px*10,sz=z+pz*10,wc=0xe8e0d0;box(sx,y-1,sz,9,1,7,0x77777a);
if(Math.abs(px)>Math.abs(pz)){const g=Math.sign(-px)||1;box(sx,y,sz-3.25,8,3.4,.5,wc);box(sx,y,sz+3.25,8,3.4,.5,wc);box(sx-g*3.75,y,sz,.5,3.4,7,wc);box(sx+g*3.75,y,sz-2.2,.5,3.4,2.6,wc);box(sx+g*3.75,y,sz+2.2,.5,3.4,2.6,wc)}
else{const g=Math.sign(-pz)||1;box(sx-3.75,y,sz,.5,3.4,7,wc);box(sx+3.75,y,sz,.5,3.4,7,wc);box(sx,y,sz-g*3.25,8,3.4,.5,wc);box(sx-2.5,y,sz+g*3.25,3,3.4,.5,wc);box(sx+2.5,y,sz+g*3.25,3,3.4,.5,wc)}
box(sx,y+3.4,sz,9,.4,7.6,k?0x2f7bff:0xd9382e);box(sx+1.5,y,sz+1,1.2,1.6,3,0x8a8f99);cpos.push([sx-1.5,sz-1,y]);CM=0;
const nm=k?'Pit Stop':'Pump & Go';LOC.push({n:nm,x:(x+sx)/2,z:(z+sz)/2,r:22,sp:1});NOB.push([(x+sx)/2,(z+sz)/2,13,13]);NOR.push([sx,sz,5,4.5]);MAPX.push([x,z,10,7,k?'#2f7bff':'#d9382e']);k++;break}}}
function roadMesh(){const P=[],D=[],ok=(x,z,g)=>{if(th(x,z)<-.45)return 0;for(const h of HS){const m=h[2]==3?17:h[2]==2?7.4:h[2]==1?9.5:6.4;if(Math.abs(x-h[0])<m&&Math.abs(z-h[1])<m)return 0}for(const r of NOR)if(!(g&&r[4])&&Math.abs(x-r[0])<r[2]&&Math.abs(z-r[1])<r[3])return 0;return 1};
const quad=(A,a,b,c,d)=>A.push(a[0],a[1],a[2],b[0],b[1],b[2],c[0],c[1],c[2],a[0],a[1],a[2],c[0],c[1],c[2],d[0],d[1],d[2]);
for(const s of RDS){const L=Math.hypot(s[2]-s[0],s[3]-s[1]);if(L<1)continue;const ux=(s[2]-s[0])/L,uz=(s[3]-s[1])/L,nx=-uz*s[4]/2,nz=ux*s[4]/2,n=Math.ceil(L/2.5);let pv=null;
for(let i=0;i<=n;i++){const t=Math.min(L,i*2.5),x=s[0]+ux*t,z=s[1]+uz*t,o=ok(x,z,s[5]),l=[x+nx,th(x+nx,z+nz)+.1,z+nz],r=[x-nx,th(x-nx,z-nz)+.1,z-nz];if(o&&pv)quad(P,pv[0],l,r,pv[1]);pv=o?[l,r]:null}
for(let t=2;t+2.6<L;t+=6){const x=s[0]+ux*t,z=s[1]+uz*t,x2=x+ux*2.6,z2=z+uz*2.6;if(!ok(x,z,s[5])||!ok(x2,z2,s[5]))continue;const w=.13,ax=-uz*w,az=ux*w;quad(D,[x+ax,th(x,z)+.13,z+az],[x2+ax,th(x2,z2)+.13,z2+az],[x2-ax,th(x2,z2)+.13,z2-az],[x-ax,th(x,z)+.13,z-az])}}
const mk=(A,c,f)=>{if(!A.length)return;const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(A,3));g.computeVertexNormals();const m=new T.Mesh(g,new T.MeshLambertMaterial({color:c,side:T.DoubleSide,polygonOffset:true,polygonOffsetFactor:f,polygonOffsetUnits:f}));m.receiveShadow=true;S.add(m);return m};
RDM=[mk(P,0x56585e,-2),mk(D,0xf4f1dc,-4)];
let pc=0;for(let i=0;i<120&&pc<26;i++){const s=RDS[Math.random()*RDS.length|0];if(s[5])continue;const L=Math.hypot(s[2]-s[0],s[3]-s[1]),t=Math.random()*L,ux=(s[2]-s[0])/L,uz=(s[3]-s[1])/L,x=s[0]+ux*t-uz*4.6,z=s[1]+uz*t+ux*4.6;if(th(x,z)<0||th(x,z)>4||nob(x,z)||HS.some(h=>Math.hypot(h[0]-x,h[1]-z)<10))continue;park(x,z,Math.atan2(ux,uz));pc++}}
"""

# ---------- insert new functions before genWorld --------------------------------
rep("function genWorld(){const tw=[],W=MODES.solo.sz,free=(x,z,m)=>th(x,z)>-.3&&!HS.some(h=>Math.abs(h[0]-x)<(m||10)&&Math.abs(h[1]-z)<(m||10));",
    NEW_FUNCS + "let RDM=null;\n"
    "function genWorld(){const r0=Math.random;let a=20261210;Math.random=()=>{a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};try{genWorld0()}finally{Math.random=r0}}\n"
    "function genWorld0(){const tw=SPEC.map(q=>Object.assign([q.x,q.z],{sp:q})),W=MODES.solo.sz,free=(x,z,m)=>th(x,z)>-.3&&!HS.some(h=>Math.abs(h[0]-x)<(m||10)&&Math.abs(h[1]-z)<(m||10))&&!nob(x,z)&&rdist(x,z)>3;"
    "RDS=[];NOB=[];NOR=[];LOC=[];MAPX=[];HI.push([SPEC[2].x,SPEC[2].z,95,9]);")

# towns: more of them, keep away from landmarks
rep("for(let n=0;n<1500&&tw.length<24;n++){const x=rnd(-W*.85,W*.85),z=rnd(-W*.85,W*.85);if(!tw.some(t=>Math.hypot(t[0]-x,t[1]-z)<130))tw.push([x,z])}",
    "for(let n=0;n<1500&&tw.length<26;n++){const x=rnd(-W*.85,W*.85),z=rnd(-W*.85,W*.85);if(!tw.some(t=>Math.hypot(t[0]-x,t[1]-z)<(t.sp?Math.max(130,t.sp.c+60):130)))tw.push([x,z])}")
rep("const x=rnd(-W,W),z=rnd(-W,W),r=rnd(45,110);if(tw.some(t=>Math.hypot(t[0]-x,t[1]-z)<r+55))continue;",
    "const x=rnd(-W,W),z=rnd(-W,W),r=rnd(45,110);if(tw.some(t=>Math.hypot(t[0]-x,t[1]-z)<r+(t.sp?t.sp.c:55)))continue;")
rep("if(tw.some(t=>Math.hypot(t[0]-x,t[1]-z)<r+60)||HI.some(h=>Math.hypot(h[0]-x,h[1]-z)<h[2]+r))continue;lk.push([x,z,r]);HI.push([x,z,r*1.15,-3.4])}",
    "if(tw.some(t=>Math.hypot(t[0]-x,t[1]-z)<r+(t.sp?t.sp.c:60))||HI.some(h=>Math.hypot(h[0]-x,h[1]-z)<h[2]+r))continue;lk.push([x,z,r]);HI.push([x,z,r*1.15,-3.4])}\n"
    "mkRoads(tw);city(SPEC[0].x,SPEC[0].z);factory(SPEC[1].x,SPEC[1].z);castle(SPEC[2].x,SPEC[2].z);lighthouse(SPEC[3].x,SPEC[3].z);for(const q of SPEC)LOC.push({n:q.n,x:q.x,z:q.z,r:q.r,sp:1});\n"
    "{let ni=0;for(const t of tw)if(!t.sp)LOC.push({n:TNAMES[ni++%TNAMES.length],x:t[0],z:t[1],r:46})}harbor(lk);gas(2);")
_i = s.index('function genWorld0(')
_a = "tw.forEach(t=>{const want=3+(Math.random()*3|0),hs=[];"
assert s[_i:].count(_a) == 1
s = s[:_i] + s[_i:].replace(_a, "tw.forEach(t=>{if(t.sp)return;const want=3+(Math.random()*3|0),hs=[];")
# grass keeps off roads and landmarks
rep("const gr=[];for(let n=0;n<14000&&gr.length<6500;n++){const x=rnd(-W,W),z=rnd(-W,W),h=th(x,z);if(h>-.1&&h<14&&!cellO(x,z).length)gr.push([x,z,h])}",
    "const gr=[];for(let n=0;n<14000&&gr.length<6500;n++){const x=rnd(-W,W),z=rnd(-W,W),h=th(x,z);if(h>-.1&&h<14&&!cellO(x,z).length&&!nob(x,z)&&rdist(x,z)>1)gr.push([x,z,h])}")
# terrain shoulders follow the new road list
rep("for(let i=1;i<tw.length;i++){let b=0,m=1e9;for(let j=0;j<i;j++){const d=Math.hypot(tw[i][0]-tw[j][0],tw[i][1]-tw[j][1]);if(d<m){m=d;b=j}}sg.push([tw[i][0],tw[i][1],tw[b][0],tw[b][1]])}",
    "for(const q of RDS)sg.push(q);")
rep("for(let i=0;i<70;i++){const x=rnd(-W,W),z=rnd(-W,W);if(th(x,z)>-.2&&th(x,z)<3&&free(x,z,10))vcar(x,z)}pruneCars();mkEnv()}",
    "roadMesh();for(let i=0;i<55;i++){const x=rnd(-W,W),z=rnd(-W,W);if(th(x,z)>-.2&&th(x,z)<3&&free(x,z,10))vcar(x,z)}pruneCars();mkEnv()}")

rep("const r=rd(x,z);if(r<5&&h<2)c3.lerp(DT,1-Math.max(0,(r-2.5)/2.5));",
    "const r=rd(x,z);if(r<6&&h<2)c3.lerp(DT,.28*(1-Math.max(0,(r-3)/3)));")

# ---------- minimap / big map --------------------------------------------------
rep("c.fillStyle='#e8d9b5';for(const q of HS){const p=T2(q[0],q[1]),z=big?(q[2]?7:5):(q[2]?10:7);c.fillRect(p[0]-z/2,p[1]-z/2,z,z)}",
    "c.strokeStyle='rgba(72,72,78,.95)';c.lineCap='round';for(const s of RDS){const a=T2(s[0],s[1]),b=T2(s[2],s[3]);c.lineWidth=Math.max(1.4,s[4]*k*.75);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke()}"
    "for(const m of MAPX){const p=T2(m[0],m[1]);c.fillStyle=m[4];if(big)c.fillRect(p[0]-m[2]*k/2,p[1]-m[3]*k/2,m[2]*k,m[3]*k);else{c.beginPath();c.arc(p[0],p[1],Math.max(3,Math.max(m[2],m[3])*k/2),0,6.283);c.fill()}}"
    "c.fillStyle='#e8d9b5';for(const q of HS){const p=T2(q[0],q[1]),z=(big?[5,7,6,11]:[7,10,8,16])[q[2]|0];c.fillRect(p[0]-z/2,p[1]-z/2,z,z)}")
rep("const pp=T2(P.x,P.z);c.save();c.translate(pp[0],pp[1]);",
    "if(big){c.textAlign='center';c.lineJoin='round';const cw=c.canvas.width,ch=c.canvas.height,U=[];for(const l of LOC.slice().sort((a,b)=>(b.sp|0)-(a.sp|0))){const p=T2(l.x,l.z);c.font=(l.sp?'800 13px ':'700 11px ')+'system-ui,sans-serif';const tx=l.sp?l.n.toUpperCase():l.n,w=c.measureText(tx).width+6,h=l.sp?15:13;let bs=null;for(const o of[[0,-7],[0,18],[w/2+7,5],[-w/2-7,5]]){const x=Math.max(w/2+2,Math.min(cw-w/2-2,p[0]+o[0])),y=Math.max(h,Math.min(ch-4,p[1]+o[1]));if(!U.some(u=>Math.abs(u[0]-x)<(u[2]+w)/2&&Math.abs(u[1]-y)<(u[3]+h)/2)){bs=[x,y,w,h];break}if(!bs&&l.sp)bs=[x,y,w,h,1]}if(!bs)continue;if(bs[4])bs.length=4;U.push(bs);c.lineWidth=3;c.strokeStyle='rgba(0,0,0,.75)';c.strokeText(tx,bs[0],bs[1]);c.fillStyle=l.sp?'#ffe680':'#fff';c.fillText(tx,bs[0],bs[1])}}"
    "{let n='',bd=1e9;if(!P.bus)for(const l of LOC){const d=Math.hypot(P.x-l.x,P.z-l.z);if(d<l.r&&d<bd){bd=d;n=l.n}}const e=$('loc');if(n!==LOCN){LOCN=n;e.textContent=n;e.classList.remove('nw');void e.offsetWidth;if(n)e.classList.add('nw')}e.style.translate=$('mm').style.translate;e.style.display=big?'none':''}"
    "const pp=T2(P.x,P.z);c.save();c.translate(pp[0],pp[1]);")
rep('<canvas id="mm" width="150" height="150"></canvas>', '<canvas id="mm" width="150" height="150"></canvas><div id="loc"></div>')
rep(".lobby #hb,.lobby #mm,.lobby #L,", ".lobby #hb,.lobby #mm,.lobby #loc,.lobby #L,")
rep("#mm.big{",
    "#loc{position:fixed;left:calc(16px + env(safe-area-inset-left));top:calc(212px + env(safe-area-inset-top));width:156px;text-align:center;font:800 14px system-ui,sans-serif;letter-spacing:.4px;color:#fff;text-shadow:0 1px 2px #000,0 0 6px rgba(0,0,0,.8);pointer-events:none;z-index:3}\n"
    "#loc.nw{animation:locin .9s ease-out}@keyframes locin{0%{opacity:0;transform:translateY(-6px) scale(1.25);color:#ffe680}40%{opacity:1}100%{transform:none;color:#fff}}\n"
    "#mm.big{")

open(p, 'w', encoding='utf8').write(s)
print('patch17 ok')
