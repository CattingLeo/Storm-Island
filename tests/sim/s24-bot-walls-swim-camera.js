// Bots cannot track you through walls, deep water makes you swim, and the camera stays out of walls.
let bad=0;const ok=(c,t)=>{console.log((c?'ok   ':'FAIL ')+t);if(!c)bad=1};
MD=mdFor('solo');SET.mode='solo';init();for(let f=0;f<2400&&(P.bus||P.drop);f++){if(f==40)jump=1;upd(1/60)}run=1;
for(const b of bots){b.bus=1;b.jt=1e9;b.air=0;b.a=0;b.g.visible=false}
const keys=()=>{for(const q of['w','a','s','d','shift'])k[q]=0;jx=jy=0;sprint=0;firing=0;aim=0;SET.as=0};keys();
// 1. hidden inside a closed house: a bot outside with a rifle must not hunt you down through the wall
{let h=null,sp=null;for(const q of HS.slice().sort((u,v)=>Math.hypot(u[0]-STM.x,u[1]-STM.z)-Math.hypot(v[0]-STM.x,v[1]-STM.z))){if(q.length>2)continue;const y=th(q[0],q[1]);let s=null;for(let a=-3;a<=3&&!s;a+=.5)for(let c=-3;c<=1&&!s;c+=.5)if(!blk(q[0]+a,q[1]+c,y+.1)&&!blk(q[0]+a+.4,q[1]+c,y+.1))s=[q[0]+a,q[1]+c];if(!s)continue;const bx=q[0]+17;if(Math.abs(th(bx,q[1])-y)>1.5||blk(bx,q[1],th(bx,q[1])))continue;h=q;sp=s;break}
 ok(!!h,'found a house');addS(h[0],h[1]+5,th(h[0],h[1]),false);// close the front door so the house is really closedP.x=sp[0];P.z=sp[1];P.y=th(P.x,P.z)+.05;P.vy=0;P.on=1;P.hp=100;P.sh=100;P.drop=0;P.gl=0;P.bus=0;
 const b=bots[0];Object.assign(b,{a:1,air:0,bus:0,x:h[0]+17,z:h[1],y:th(h[0]+17,h[1]),hp:100,sh:100,wp:{w:'ar',r:2,mag:30},ar:200,team:0,tm:999,lt:null,km:null,hu:0,te:null,tc:0,lq:0,ls:false,agg:1,wt:1e9,wx:1,wz:0,lt:null,lc:1e9});// wanders straight away from the house and skips loot runs: only hunting would bring it closerb.g.visible=true;
 const los0=los(b,P);console.log('line of sight from bot to player at start',los0);
 const hp0=P.hp+P.sh;let seen=0,minD=1e9;for(let i=0;i<60*20;i++){upd(1/60);P.x=sp[0];P.z=sp[1];if(b.ls)seen++;minD=Math.min(minD,Math.hypot(b.x-P.x,b.z-P.z))}
 console.log('in storm',inSt(P),'damage taken',hp0-(P.hp+P.sh),'frames bot saw player',seen,'closest bot distance',minD.toFixed(1),'bot alive',!!b.a);
 ok(los0===false,'wall blocks the view');ok(hp0-(P.hp+P.sh)<=0,'no damage through walls');ok(minD>12,'bot does not walk up to you without seeing or hearing you');b.a=0;b.g.visible=false}
// 2. swimming in a deep lake
{const l=HI.filter(h=>h[3]<-3&&!h.fz).sort((a,b)=>b[2]-a[2])[0];ok(!!l,'found a lake');P.x=l[0];P.z=l[1];P.y=0;P.vy=0;P.on=0;P.drop=0;P.gl=0;P.sl=0;
 for(let i=0;i<120;i++)upd(1/60);console.log('lake floor',th(P.x,P.z).toFixed(2),'player y',P.y.toFixed(2),'swim level',SWY);ok(Math.abs(P.y-SWY)<.05,'floats at the surface');
 k.w=1;sprint=1;P.yaw=0;const x0=P.x,z0=P.z;for(let i=0;i<60;i++)upd(1/60);k.w=0;sprint=0;const v=Math.hypot(P.x-x0,P.z-z0);console.log('swim speed',v.toFixed(2),'m/s');ok(v>3&&v<7.5,'swims slower than running');
 ok(!!P.g.userData.sw,'swim animation on');ok(Math.abs(P.g.rotation.x)>.5,'body lies in the water ('+P.g.rotation.x.toFixed(2)+')')}
// 3. camera against a wall never ends inside it
{let bad3=0,n=0;for(const o of ob){if(o.hx<2||o.hz<2||o.y0>th(o.x,o.z)+.5||o.y1-o.y0<3)continue;const y=th(o.x,o.z+o.hz+.6);if(Math.abs(y-th(o.x,o.z))>1)continue;P.x=o.x;P.z=o.z+o.hz+.45;P.y=y;P.vy=0;P.on=1;if(blk(P.x,P.z,P.y))continue;
 for(const yaw of[0,Math.PI/2,-Math.PI/2,2.5]){P.yaw=yaw;upd(1/60);const c=new THREE.Vector3().copy(C.position);if(bhit(c,0,null,1)==='o')bad3++;n++}if(n>=60)break}
 console.log('camera checks',n,'inside a wall',bad3);ok(n>=20&&bad3==0,'camera stays out of walls')}
console.log(bad?'PROBLEMS':'ALL CHECKS PASSED');
