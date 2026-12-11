// Cars: tilt on slopes, smash wooden builds, launch the people they hit. Bigger jump. No enemy health bars by default.
let bad=0;const ok=(c,t)=>{console.log((c?'ok   ':'FAIL ')+t);if(!c)bad=1};
MD=mdFor('solo');SET.mode='solo';init();for(let f=0;f<2400&&(P.bus||P.drop);f++){if(f==270)jump=1;upd(1/60)}run=1;
for(const b of bots){b.bus=1;b.jt=1e9;b.air=0;b.a=0;b.g.visible=false}
for(const q of['w','a','s','d','shift'])k[q]=0;jx=jy=0;sprint=0;firing=0;aim=0;SET.as=0;
// 1. jump height
{let f=null;for(let n=0;n<3000&&!f;n++){const x=rnd(-200,200),z=rnd(-200,200),h=th(x,z);if(h>.5&&h<4&&!blk(x,z,h)&&!cellO(x,z).length&&Math.abs(th(x+3,z)-h)<.3&&Math.abs(th(x,z+3)-h)<.3)f=[x,z]}
P.x=f[0];P.z=f[1];P.y=th(P.x,P.z);P.vy=0;P.on=1;P.drop=0;P.gl=0;P.bus=0;P.veh=null;upd(1/60);const y0=P.y;jump=1;let top=y0;for(let i=0;i<90;i++){upd(1/60);top=Math.max(top,P.y)}console.log('jump height',(top-y0).toFixed(2));ok(top-y0>1.9&&top-y0<2.5,'jump is bigger (about 2 m)')}
// 2. car on a slope tilts and stays above ground
{let v=null,best=0;for(const w of vehs){if(w.dead)continue;const s=Math.abs(th(w.x,w.z+1.7)-th(w.x,w.z-1.7))+Math.abs(th(w.x+1.7,w.z)-th(w.x-1.7,w.z));if(s>best&&s<3){best=s;v=w}}
let sv=null;for(let n=0;n<6000&&!sv;n++){const x=rnd(-300,300),z=rnd(-300,300),h=th(x,z);if(h<1)continue;const g=Math.hypot(th(x+2,z)-th(x-2,z),th(x,z+2)-th(x,z-2))/4;if(g>.18&&g<.35&&!blk(x,z,h)&&!cellO(x,z).length)sv=[x,z]}
ok(!!sv,'found a slope');v.x=sv[0];v.z=sv[1];v.y=th(v.x,v.z);const gx=th(v.x+2,v.z)-th(v.x-2,v.z),gz=th(v.x,v.z+2)-th(v.x,v.z-2);v.yaw=Math.atan2(gx,gz);enterCar(v);for(let i=0;i<30;i++){upd(1/60)}
const Y=v.yaw+Math.PI,c=Math.cos(Y),s=Math.sin(Y);let under=0;for(const q of[[1,1.7],[-1,1.7],[1,-1.7],[-1,-1.7]]){const x=v.x+q[0]*c+q[1]*s,z=v.z-q[0]*s+q[1]*c;const p=new THREE.Vector3(q[0],.42,q[1]).applyEuler(v.g.rotation).add(v.g.position);under=Math.max(under,th(x,z)-p.y)}
console.log('slope car pitch',(v.px||0).toFixed(2),'roll',(v.rl||0).toFixed(2),'worst wheel-centre below ground',under.toFixed(2));ok(Math.abs(v.px||0)+Math.abs(v.rl||0)>.1,'car tilts with the slope');ok(under<.35,'wheels do not sink into the hill');exitCar()}
// 3. driving into a wooden wall smashes it at once
{let f=null;for(let n=0;n<6000&&!f;n++){const x=rnd(-250,250),z=rnd(-250,250),h=th(x,z);let flat=1;for(let d=-12;d<=14;d+=2)if(Math.abs(th(x,z+d)-h)>.4||blk(x,z+d,th(x,z+d))||cellO(x,z+d).length||cellT(x,z+d).length)flat=0;if(flat&&h>0)f=[x,z]}
ok(!!f,'found a flat road spot');const v=vehs.find(w=>!w.dead&&!w.drv);v.x=f[0];v.z=f[1]-10;v.y=th(v.x,v.z);v.yaw=Math.PI;v.sp=0;const wx=Math.round(f[0]/4)*4,wz=Math.round((f[1]+4)/4)*4;addS(wx,wz,th(wx,wz),false);const sw=st[st.length-1];v.x=wx;enterCar(v);k.w=1;let gone=-1;for(let i=0;i<150;i++){upd(1/60);if(gone<0&&!st.includes(sw))gone=i}k.w=0;
console.log('wall broken after frames',gone,'car hp',Math.round(v.hp),'speed',v.sp.toFixed(1));ok(gone>=0,'car smashes the wooden wall');ok(v.hp>600,'car keeps most of its health');
// 4. hitting a bot launches it
const b=bots[1];Object.assign(b,{a:1,air:0,bus:0,hp:100,sh:0,team:0,tm:999,veh:null,wp:null,on:1,vy:0});b.g.visible=true;v.sp=20;const fx=-Math.sin(v.yaw),fz=-Math.cos(v.yaw);b.x=v.x+fx*4;b.z=v.z+fz*4;b.y=th(b.x,b.z);let maxY=b.y,y0=b.y;k.w=1;for(let i=0;i<60;i++){upd(1/60);maxY=Math.max(maxY,b.y)}k.w=0;console.log('bot launched',(maxY-y0).toFixed(2),'m, hp',Math.round(b.hp));ok(maxY-y0>1.5,'a bot hit by a car flies up');exitCar()}
ok(!SET.ehb,'enemy health bars are off by default');
console.log(bad?'PROBLEMS':'ALL CHECKS PASSED');
