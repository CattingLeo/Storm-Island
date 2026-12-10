exec(open('/tmp/claude-0/s/028643980534/scratchpad/patches/pp.py').read())
def span(a0,b0,new):
    global s
    a=s.index(a0);b=s.index(b0,a)
    s=s[:a]+new+s[b:]
rep("function box(x,y,z,w,h,d,c){BX.push([x,y+h/2,z,w,h,d,c]);const o={x,z,hx:w/2,hz:d/2,y0:y,y1:y+h};",
    "function box(x,y,z,w,h,d,c){BX.push([x,y+h/2,z,w,h,d,c]);const o={x,z,hx:w/2,hz:d/2,y0:y,y1:y+h,oy0:y,oy1:y+h,bi:BX.length-1,mt:CM,col:c,hp:Math.min(400,Math.max(60,w*h*d*8))};")
rep("function deco(x,y,z,w,h,d,c){BX.push([x,y+h/2,z,w,h,d,c])}",
    """function deco(x,y,z,w,h,d,c){BX.push([x,y+h/2,z,w,h,d,c]);DC.push({i:BX.length-1,x,y:y+h/2,z})}
let CM=0,IB=null;const DC=[],ZM=new T.Matrix4().makeScale(0,0,0);
function breakBox(o){if(o.dead)return;o.dead=1;o.y1=-1e4;o.y0=-1e4-1;if(IB){IB.setMatrixAt(o.bi,ZM);for(const d of DC)if(!d.dead&&Math.abs(d.x-o.x)<o.hx+.4&&Math.abs(d.z-o.z)<o.hz+.4&&d.y>o.oy0-.3&&d.y<o.oy1+.3){d.dead=1;IB.setMatrixAt(d.i,ZM)}IB.instanceMatrix.needsUpdate=true}burst(o.x,(o.oy0+o.oy1)/2,o.z,o.col||0xc89b5a,16,5);snd('chest',.6)}
function killTree(t){if(t.dead)return;t.dead=1;t[2]=-1e4;for(const m of[t[3],t[4]])if(m){m.setMatrixAt(t[5],ZM);m.instanceMatrix.needsUpdate=true}burst(t[0],P.y+2,t[1],0x3f8f3a,18,5)}
function breakAt(x,y,z,r,dm){const seen=new Set(),q=Math.min(8,r);for(let a=-r;a<=r+.01;a+=q)for(let b=-r;b<=r+.01;b+=q){for(const o of cellO(x+a,z+b)){if(seen.has(o)||o.dead)continue;seen.add(o);const dx=Math.max(0,Math.abs(x-o.x)-o.hx),dz=Math.max(0,Math.abs(z-o.z)-o.hz),dy=Math.max(0,o.oy0-y,y-o.oy1);if(Math.hypot(dx,dy,dz)<r){o.hp-=dm;if(o.hp<=0)breakBox(o)}}for(const t of cellT(x+a,z+b))if(!t.dead&&Math.hypot(t[0]-x,t[1]-z)<r*.7)killTree(t)}}
function hitWorld(p){for(const s of st){const dx=p.x-s.x,dz=p.z-s.z;if(Math.abs(dx)>2.1||Math.abs(dz)>2.1)continue;if(s.k=='w'?(Math.abs(dx)<s.hx+.15&&Math.abs(dz)<s.hz+.15&&p.y>s.y&&p.y<s.y+4):s.k=='f'?(p.y>s.y-.1&&p.y<s.y+.5):Math.abs(p.y-(s.y+dx*s.dx+dz*s.dz+2))<.45)return{s}}
for(const v of vehs)if(!v.dead&&Math.abs(p.y-v.y-.8)<1&&vIn(v,p.x,p.z,.1))return{v};
for(const t of cellT(p.x,p.z)){const dx=p.x-t[0],dz=p.z-t[1],y=p.y-t[2];if(dx*dx+dz*dz<.8&&y>0&&y<7)return{t}}
for(const o of cellO(p.x,p.z))if(Math.abs(p.x-o.x)<o.hx+.05&&Math.abs(p.z-o.z)<o.hz+.05&&p.y>o.y0&&p.y<o.y1+.05)return{o};return null}
function gain(m,n,p){n=Math.round(n*rnd(.8,1.3));mats[m]=Math.min(999,mats[m]+n);if(SET.dn)dnum(p,'+'+n+' '+MN[m],1)}""")
span("function swing(){","function act(dt){","""function swing(){if(P.fire>0)return;P.fire=.45;snd('chop');const fx=-Math.sin(P.yaw),fz=-Math.cos(P.yaw);
for(const b of bots)if(b.a&&!b.air&&foe(P,b)){const dx=b.x-P.x,dz=b.z-P.z;if(Math.hypot(dx,dz)<2.8&&dx*fx+dz*fz>0&&Math.abs(b.y-P.y)<2){dmg(b,20);b.hb=3;HTn++;if(SET.dn)dnum(new T.Vector3(b.x,b.y+1.5,b.z),20);hitm(0);if(b.hp<=0&&b.a)die(b,1);return}}
rc.setFromCamera({x:0,y:0},C);const r=rc.ray,p=new T.Vector3();let h=null;
for(let t=0;t<12&&!h;t+=.15){p.copy(r.origin).addScaledVector(r.direction,t);const dx=p.x-P.x,dz=p.z-P.z;if(Math.hypot(dx,dz)>3.4||dx*fx+dz*fz<-.3||p.y<P.y-.5||p.y>P.y+3.6)continue;h=hitWorld(p)}
for(let t=.4;t<3.2&&!h;t+=.2){p.set(P.x+fx*t,P.y+1.2,P.z+fz*t);h=hitWorld(p)}
if(!h)return;burst(p.x,p.y,p.z,0xd9c48a,5,2.5);hitm(0);
if(h.s){hitS(h.s,50);return}
if(h.v){vdmg(h.v,40,P);gain(2,5,p);return}
if(h.t){const t=h.t;t[6]=(t[6]||150)-50;gain(0,10,p);if(t[6]<=0)killTree(t);return}
const o=h.o;o.hp-=50;gain(o.mt,o.mt==1?9:7,p);if(o.hp<=0){breakBox(o);gain(o.mt,8,p)}}
""")
rep("const t=[p[0],p[1],y];trees.push(t);","const t=[p[0],p[1],y,top,tr,i,150];trees.push(t);")
rep("ib.castShadow=ib.receiveShadow=true;ib.frustumCulled=false;S.add(ib);","ib.castShadow=ib.receiveShadow=true;ib.frustumCulled=false;S.add(ib);IB=ib;")
rep("for(let i=0;i<460;i++){const x=rnd(-W,W)","CM=1;for(let i=0;i<460;i++){const x=rnd(-W,W)")
rep("\nfor(let i=0;i<90;i++){const x=rnd(-W,W),z=rnd(-W,W);if(free(x,z,12))cpos","\nCM=0;for(let i=0;i<90;i++){const x=rnd(-W,W),z=rnd(-W,W);if(free(x,z,12))cpos")
rep("function container(x,z){","function container(x,z){CM=2;")
rep("box(x,y+2.6,z,r?6:2.4,2.6,r?2.4:6,[0x2f7bff,0xd9382e][Math.random()*2|0])}","box(x,y+2.6,z,r?6:2.4,2.6,r?2.4:6,[0x2f7bff,0xd9382e][Math.random()*2|0]);CM=0}")
rep("hurt:[140,60,.2,'sawtooth',.26],","hurt:[140,60,.2,'sawtooth',.26],chop:[260,140,.08,'square',.12],")
done()
