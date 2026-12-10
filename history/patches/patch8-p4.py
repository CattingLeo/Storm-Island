exec(open('/tmp/claude-0/s/028643980534/scratchpad/patches/pp.py').read())
def span(a0,b0,new):
    global s
    a=s.index(a0);b=s.index(b0,a)
    s=s[:a]+new+s[b:]
span("function vcar(x,z){","\nfunction pickIt(){","""function vcar(x,z){if(vehs.length>=90)return;const g=new T.Group(),c=[0xd9382e,0x2f7bff,0xeaeaea,0x2b2f3a,0xffd23f,0x57a64a,0xff7a2e][Math.random()*7|0],M=q=>new T.MeshLambertMaterial({color:q}),bm=M(c),add=(geo,m,px,py,pz)=>{const o=new T.Mesh(geo,m);o.position.set(px,py,pz);o.castShadow=true;g.add(o);return o};
add(new T.BoxGeometry(2.1,.7,4.4),bm,0,.78,0);add(new T.BoxGeometry(1.86,.58,2.2),M(0x9fd6ff),0,1.42,-.3);add(new T.BoxGeometry(1.96,.12,2),bm,0,1.76,-.3);for(const sx of[-.9,.9])add(new T.BoxGeometry(.12,.6,.18),bm,sx,1.42,.75);
const wg=new T.CylinderGeometry(.42,.42,.32,14),wm=M(0x151515);for(const sx of[-1.02,1.02])for(const sz of[-1.4,1.4]){const w=add(wg,wm,sx,.42,sz);w.rotation.z=Math.PI/2}
for(const sz of[-2.25,2.25])add(new T.BoxGeometry(2.16,.26,.2),M(0x8a8f98),0,.52,sz);for(const sx of[-.7,.7]){add(new T.BoxGeometry(.4,.18,.06),new T.MeshBasicMaterial({color:0xfff2a0}),sx,.9,2.22);add(new T.BoxGeometry(.4,.16,.06),new T.MeshBasicMaterial({color:0xff3030}),sx,.9,-2.22)}
S.add(g);const yaw=rnd(0,6.28),y=th(x,z);vehs.push({g,x,z,x0:x,z0:z,yaw,y0:yaw,sp:0,y,hp:700,vh:1,dead:0,drv:null});g.position.set(x,y,z);g.rotation.y=yaw+Math.PI}""")
span("function nearVeh(){","\nconst own=(k,v)=>","""function nearVeh(){let m=4.5,r=null;for(const v of vehs){if(v.dead||v.drv)continue;const d=Math.hypot(v.x-P.x,v.z-P.z);if(d<m){m=d;r=v}}return r}
let BLKX=null;
function vIn(v,x,z,m){const dx=x-v.x,dz=z-v.z;if(Math.abs(dx)>3.4||Math.abs(dz)>3.4)return 0;const s=Math.sin(v.yaw),c=Math.cos(v.yaw),f=-dx*s-dz*c,r=dx*c-dz*s;return Math.abs(f)<2.2+m&&Math.abs(r)<1.1+m}
function vBlk(v,x,z){const o=BLKX;BLKX=v;let b=0;const s=Math.sin(v.yaw),c=Math.cos(v.yaw);for(const q of[[2.1,.95],[2.1,-.95],[-2.1,.95],[-2.1,-.95],[0,1],[0,-1],[2.25,0],[-2.25,0]]){if(blk(x-s*q[0]+c*q[1],z-c*q[0]-s*q[1],v.y+.3)){b=1;break}}BLKX=o;return b}
function vOut(v){const s=Math.sin(v.yaw),c=Math.cos(v.yaw);for(const q of[[0,2.8],[0,-2.8],[3.5,0],[-3.5,0],[2,2.8],[-2,2.8],[2,-2.8],[-2,-2.8],[0,4.5],[0,-4.5]]){const x=v.x-s*q[0]+c*q[1],z=v.z-c*q[0]-s*q[1],y=gh(x,z,v.y+1);if(!blk(x,z,y))return[x,z,y]}return[v.x,v.z,v.y+1.6]}
function enterCar(v){if(v.dead||v.drv)return;P.veh=v;v.drv=P;P.g.visible=false;v.sp=0;aim=0;P.using=0;feed('Driving: stick steers. Car health '+Math.ceil(v.hp)+'/700')}
function exitCar(){const v=P.veh;if(!v)return;P.veh=null;v.drv=null;P.g.visible=true;const o=vOut(v);P.x=o[0];P.z=o[1];P.y=o[2];P.vy=0;v.sp*=.3}
function bExit(b){const v=b.veh;b.veh=null;if(!v)return;v.drv=null;v.sp*=.3;const o=vOut(v);b.x=o[0];b.z=o[1];b.y=o[2];b.vy=0;b.g.visible=true;b.vt=0;b.cc2=8}
function vdmg(v,n,by){if(v.dead||!(n>0))return;v.hp-=n;if(v.drv===P){HF=Math.max(HF,.25);snd('hit',.5)}if(v.hp<=0)vBoom(v,by)}
function vBoom(v,by){v.dead=1;v.hp=0;const d=v.drv;if(d===P)exitCar();else if(d)bExit(d);v.sp=0;v.g.visible=false;const w=new T.Mesh(new T.BoxGeometry(2.1,1.3,4.3),new T.MeshLambertMaterial({color:0x26221f}));w.position.set(v.x,v.y+.65,v.z);w.rotation.y=v.yaw;w.castShadow=true;S.add(w);v.wr=w;if(Math.hypot(v.x-P.x,v.z-P.z)<90)feed(by===P?'You blew up a car':'A car exploded');boom(v.x,v.y+1,v.z,7,70,by===P?null:by,by===P?1:0)}
function drive(v,dt,mx,my){const was=vBlk(v,v.x,v.z);v.sp+=(my*26-(my?0:Math.sign(v.sp)*12)-v.sp*.12)*dt;if(!my&&Math.abs(v.sp)<.6)v.sp=0;v.sp=Math.max(-9,Math.min(34,v.sp));const oy=v.yaw;v.yaw-=mx*dt*1.9*Math.max(-1,Math.min(1,v.sp/7));if(!was&&vBlk(v,v.x,v.z))v.yaw=oy;
const fx=-Math.sin(v.yaw),fz=-Math.cos(v.yaw),dx=fx*v.sp*dt,dz=fz*v.sp*dt;
if(was||!vBlk(v,v.x+dx,v.z+dz)){v.x+=dx;v.z+=dz}else if(Math.abs(fx)>.3&&!vBlk(v,v.x+dx,v.z)){v.x+=dx;v.sp*=.95}else if(Math.abs(fz)>.3&&!vBlk(v,v.x,v.z+dz)){v.z+=dz;v.sp*=.95}else{if(Math.abs(v.sp)>14)vdmg(v,(Math.abs(v.sp)-10)*4,null);v.sp*=-.3}
const L=MD.sz+30;v.x=Math.max(-L,Math.min(L,v.x));v.z=Math.max(-L,Math.min(L,v.z));{const o=BLKX;BLKX=v;v.y=gh(v.x,v.z,v.y+.5);BLKX=o}
if(Math.abs(v.sp)>5)for(const e of[P].concat(bots)){if(e===v.drv||(e===P?(P.hp<=0||P.veh||P.bus||P.drop||P.wait):(!e.a||e.air||e.bus||e.veh))||Math.abs(e.y-v.y)>2||!vIn(v,e.x,e.z,.5)||(e.cc||0)>tm)continue;e.cc=tm+.8;const by=v.drv,n=Math.min(30,Math.round(Math.abs(v.sp)*1.2));
if(foe(by||{},e)){dmg(e,n);if(e===P&&by)hurtAt(by.x,by.z);if(by===P){e.hb=3;if(SET.dn)dnum(new T.Vector3(e.x,e.y+1.6,e.z),n);hitm(0)}if(e!==P&&e.hp<=0&&e.a)die(e,by===P?1:0,by&&by!==P?by:null)}
const s=Math.sin(v.yaw),c=Math.cos(v.yaw),r=Math.sign((e.x-v.x)*c-(e.z-v.z)*s)||1;mv(e,c*r*1.3,-s*r*1.3);v.sp*=.7}
v.g.position.set(v.x,v.y,v.z);v.g.rotation.y=v.yaw+Math.PI;if(v.drv===P){P.x=v.x;P.z=v.z;P.y=v.y+.9;P.yaw=v.yaw}}
function botDrive(b,dt){const v=b.veh;b.vt=(b.vt||0)+dt;const out=Math.hypot(b.x-STM.x,b.z-STM.z)>STM.r-Math.min(30,STM.r*.2)||((STM.cl||STM.left<30)&&Math.hypot(b.x-STM.nx,b.z-STM.nz)>STM.nr*.8),g=out||!b.dst?{x:STM.nx,z:STM.nz}:b.dst,dx=g.x-v.x,dz=g.z-v.z,dist=Math.hypot(dx,dz),near=P.hp>0&&!P.drop&&!P.bus&&foe(b,P)&&Math.hypot(P.x-b.x,P.z-b.z)<28;
if(v.dead||(!out&&dist<18)||near||b.vt>45||(out&&dist<STM.nr*.45)){bExit(b);return}
const want=Math.atan2(-dx,-dz);let da=want-v.yaw;da=Math.atan2(Math.sin(da),Math.cos(da));let st2=Math.max(-1,Math.min(1,-da*2)),th2=Math.abs(da)>1.3?.35:1;
if(Math.abs(v.sp)<2.5)b.cs=(b.cs||0)+dt;else b.cs=0;if(b.cs>1.4){b.rev=1.1;b.cs=0}if(b.rev>0){b.rev-=dt;th2=-1;st2=-st2}
drive(v,dt,st2,th2);b.x=v.x;b.z=v.z;b.y=v.y+.9;if(inSt(b)){b.stT=(b.stT||0)+dt;if(b.stT>=1){b.stT-=1;b.hp-=STM.dm}}if(b.hp<=0&&b.a)die(b,0)}
function unstick(e){for(let r=.8;r<16;r+=.8)for(let a=0;a<6.28;a+=.5){const x=e.x+Math.cos(a)*r,z=e.z+Math.sin(a)*r,y=gh(x,z,e.y+1.5);if(!blk(x,z,y)){e.x=x;e.z=z;e.y=y;e.vy=0;return 1}}return 0}""")
rep("function blk(x,z,py){for(const s of st){","function blk(x,z,py){for(const v of vehs)if(v!==BLKX&&Math.abs(x-v.x)<3.4&&Math.abs(z-v.z)<3.4&&py<v.y+1.5&&py+1.7>v.y&&vIn(v,x,z,.3))return 1;for(const s of st){")
rep("function gh(x,z,py){let h=th(x,z);","function gh(x,z,py){let h=th(x,z);for(const v of vehs)if(v!==BLKX&&Math.abs(x-v.x)<3.4&&Math.abs(z-v.z)<3.4&&vIn(v,x,z,0)){const yy=v.y+1.55;if(yy>h&&yy<=py+.75)h=yy}")
rep("if(!nu)for(const b of bots)if(b.a&&b!==by&&","if(nu!==1)for(const v of vehs)if(!v.dead&&v!==(by&&by.veh)&&Math.abs(p.x-v.x)<3&&Math.abs(p.z-v.z)<3&&p.y>v.y+.25&&p.y<v.y+1.85&&vIn(v,p.x,p.z,0))return v;\nif(!nu)for(const b of bots)if(b.a&&!b.veh&&b!==by&&")
rep("if(!nu&&!own&&P.hp>0&&","if(!nu&&!own&&P.hp>0&&!P.veh&&")
rep("if(h.k){hitS(h,b.own?25:15);return}","if(h.vh){vdmg(h,b.dm,b.own?P:b.by);if(b.own)hitm(0);return}if(h.k){hitS(h,b.own?25:15);return}")
rep("if(P.veh)vehUpd(dt,mx,my);","if(P.veh)drive(P.veh,dt,mx,my);")
rep("function die(b,by,k){b.a=false;","function die(b,by,k){b.a=false;if(b.veh){b.veh.drv=null;b.veh.sp=0;b.veh=null}")
rep("if(P.hp<=0){if(!P.wait){","if(P.hp<=0&&P.veh)exitCar();if(P.hp<=0){if(!P.wait){")
rep("function amTxt(){","function amTxt(){if(P.veh)return'Car health '+Math.ceil(Math.max(0,P.veh.hp))+' / 700';")
rep("vehs.forEach(v=>{v.x=v.x0;v.z=v.z0;v.yaw=v.y0;v.sp=0;","vehs.forEach(v=>{v.x=v.x0;v.z=v.z0;v.yaw=v.y0;v.sp=0;v.hp=700;v.dead=0;v.drv=null;v.g.visible=true;if(v.wr){S.remove(v.wr);v.wr=null}")
rep("c.fillStyle='#9fe0ff';vehs.forEach(v=>{const p=T2(v.x,v.z);","c.fillStyle='#9fe0ff';vehs.forEach(v=>{if(v.dead)return;const p=T2(v.x,v.z);")
rep("for(const b of bots)if(b.a&&!b.air&&foe(P,b)){","for(const b of bots)if(b.a&&!b.air&&!b.veh&&foe(P,b)){")
# bots: drive & stuck handling
rep("b.hu-=dt;let tg=null;","b.hu-=dt;if(b.veh){botDrive(b,dt);continue}let tg=null;")
rep("if(b.air)sp2=14;const l=Math.hypot(tx,tz)||1;","""if(!b.air&&!see&&DRV<14){if(b.gc&&(b.gc.drv||b.gc.dead))b.gc=null;b.cc2=(b.cc2||0)-dt;if(!b.gc&&b.cc2<=0){b.cc2=rnd(1.5,3);if(out||(b.lt&&Math.hypot(b.lt.x-b.x,b.lt.z-b.z)>100)){let m=28;for(const v of vehs)if(!v.dead&&!v.drv){const q=Math.hypot(v.x-b.x,v.z-b.z);if(q<m){m=q;b.gc=v}}}}
if(b.gc){if(Math.hypot(b.gc.x-b.x,b.gc.z-b.z)<4.2){b.veh=b.gc;b.gc.drv=b;b.gc=null;b.vt=0;b.dst=out||!b.lt?null:{x:b.lt.x,z:b.lt.z};b.g.visible=false;b.x=b.veh.x;b.z=b.veh.z;DRV++;continue}tx=b.gc.x-b.x;tz=b.gc.z-b.z;sp2=6}}
if(b.air)sp2=14;const l=Math.hypot(tx,tz)||1;""")
rep("for(const b of bots){if(!b.a)continue;if(b.bus){","let DRV=0;for(const q of bots)if(q.veh)DRV++;\nfor(const b of bots){if(!b.a)continue;if(b.bus){")
rep("b.stk=(b.stk||0)+dt;if(b.stk>.7){b.stk=0;b.dv=1.3;b.ds=Math.random()<.5?1:-1}}else b.stk=0;","b.stk=(b.stk||0)+dt;b.sk2=(b.sk2||0)+dt;if(b.stk>.7){b.stk=0;b.dv=1.3;b.ds=Math.random()<.5?1:-1}if(b.sk2>6){b.sk2=0;unstick(b)}}else{b.stk=0;b.sk2=Math.max(0,(b.sk2||0)-dt*.5)}")
# player auto-unstick
rep("jump=0;phys(P,dt);","jump=0;phys(P,dt);if(!P.veh&&!P.bus&&!P.drop&&!P.wait&&blk(P.x,P.z,P.y)){P.ib=(P.ib||0)+dt;if(P.ib>1){P.ib=0;unstick(P)}}else P.ib=0;")
done()
