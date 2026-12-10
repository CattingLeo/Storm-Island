// Patch 20c: dynamic crosshair (movement spread) and no automatic forward movement in the air.
let bad=[];const ok=(c,m)=>{if(!c){bad.push(m);console.log('  FAIL:',m)}};
MD=mdFor('solo');SET.mode='solo';init();for(let f=0;f<2400&&(P.bus||P.drop);f++){if(f==40)jump=1;upd(1/60)}run=1;
for(const b of bots){b.bus=1;b.jt=1e9;b.air=0}
const flat=()=>{for(let n=0;n<6000;n++){const x=rnd(-260,260),z=rnd(-260,260);if(th(x,z)>.2&&th(x,z)<8&&!blk(x,z,th(x,z))&&!cellO(x,z).length){let f=1;for(let a=0;a<6.28;a+=.4)for(const r of[2,5,9])if(blk(x+Math.cos(a)*r,z+Math.sin(a)*r,th(x,z))||Math.abs(th(x+Math.cos(a)*r,z+Math.sin(a)*r)-th(x,z))>1.2)f=0;for(let d=0;d<31;d+=.5)if(Math.abs(th(x,z-d)-th(x,z))>.25||blk(x,z-d,th(x,z)))f=0;if(f)return[x,z]}}};
const fp=flat();const put=()=>{P.x=fp[0];P.z=fp[1];P.y=th(P.x,P.z);P.vy=0;P.on=1;P.drop=0;P.gl=0;P.bus=0;P.veh=null;P.hp=100;P.sh=0;P.sl=0;P.cr=0;P.kx=P.kz=0;P.g.remove(GL)};
const keys=()=>{for(const q of['w','a','s','d','shift'])k[q]=0;jx=jy=0;sprint=0;firing=0;aim=0;SET.as=0};
// ---------- 1. air: nothing pressed -> no sideways movement
{keys();put();P.y+=120;P.on=0;P.drop=1;P.gl=0;P.vy=-30;P.yaw=.7;const x0=P.x,z0=P.z;for(let i=0;i<90;i++)upd(1/60);const d=Math.hypot(P.x-x0,P.z-z0);console.log('skydiving 1.5 s with nothing pressed: moved',d.toFixed(2),'m sideways, fell',(P.vy).toFixed(1),'m/s');ok(d<.05,'skydive no auto forward');
 P.gl=1;P.g.add(GL);const x1=P.x,z1=P.z;for(let i=0;i<90;i++)upd(1/60);const d2=Math.hypot(P.x-x1,P.z-z1);console.log('gliding 1.5 s with nothing pressed: moved',d2.toFixed(2),'m');ok(d2<.05,'glide no auto forward');
 k.w=1;const x2=P.x,z2=P.z;for(let i=0;i<60;i++)upd(1/60);k.w=0;const d3=Math.hypot(P.x-x2,P.z-z2);console.log('gliding 1 s holding forward: moved',d3.toFixed(1),'m');ok(d3>10,'glide forward when pressed');
 jy=-1;const x3=P.x,z3=P.z;for(let i=0;i<60;i++)upd(1/60);jy=0;const d4=Math.hypot(P.x-x3,P.z-z3);console.log('gliding 1 s with the touch stick up: moved',d4.toFixed(1),'m');ok(d4>10,'touch stick glide');
 for(let i=0;i<600&&!P.on;i++)upd(1/60);console.log('landed',!!P.on,'drop off',!P.drop)}
// ---------- 2. jump with nothing pressed goes straight up and down
{keys();put();for(let i=0;i<10;i++)upd(1/60);const x0=P.x,z0=P.z;jump=1;let mx=0;for(let i=0;i<70;i++){upd(1/60);mx=Math.max(mx,P.y-th(P.x,P.z))}console.log('jump in place: height',mx.toFixed(2),'moved',Math.hypot(P.x-x0,P.z-z0).toFixed(3));ok(Math.hypot(P.x-x0,P.z-z0)<.05,'jump in place')}
// ---------- 3. crosshair / spread by movement
const gap=()=>{const W=WP[iv[sel].w];return (W.sp+(P.mvs||0)+P.bloom)*(1-.55*AIM)*(P.cr?.7:1)};
iv[1]={w:'ar',r:3,mag:30};sel=1;
const st={};
{keys();put();P.bloom=0;for(let i=0;i<60;i++)upd(1/60);st.still=P.mvs;
 k.w=1;for(let i=0;i<40;i++)upd(1/60);st.walk=P.mvs;
 k.shift=1;for(let i=0;i<40;i++)upd(1/60);st.sprint=P.mvs;k.shift=0;
 jump=1;for(let i=0;i<14;i++)upd(1/60);st.air=P.mvs;k.w=0;
 for(let i=0;i<120;i++)upd(1/60);st.back=P.mvs;
 slide=1;k.w=1;k.shift=1;for(let i=0;i<30;i++)upd(1/60);k.shift=0;slide=1;for(let i=0;i<10;i++)upd(1/60);st.slide=P.mvs;st.sl=P.sl;k.w=0;for(let i=0;i<200;i++)upd(1/60);
 keys();P.cr=0;slide=1;upd(1/60);for(let i=0;i<30;i++)upd(1/60);st.crouch=P.cr?gap():null;P.cr=0;for(let i=0;i<30;i++)upd(1/60);
 console.log('movement spread: still',st.still.toFixed(4),'walk',st.walk.toFixed(4),'sprint',st.sprint.toFixed(4),'jump',st.air.toFixed(4),'slide',st.slide.toFixed(4),'(sliding',!!st.sl+')','back to still after 2 s',st.back.toFixed(4));
 ok(st.still<1e-4&&st.walk>.005&&st.sprint>st.walk&&st.air>st.sprint&&st.back<1e-3,'spread order');
 console.log('AR crosshair (NDC units): still',(WP.ar.sp).toFixed(4),'walk',(WP.ar.sp+st.walk).toFixed(4),'air',(WP.ar.sp+st.air).toFixed(4),'crouched still',st.crouch&&st.crouch.toFixed(4))}
// ---------- 4. real shots follow the crosshair: measure the spread of 300 shots standing vs in the air
const cone=(air)=>{keys();put();P.yaw=0;P.pitch=.05;for(let i=0;i<30;i++)upd(1/60);let mx=0,sum=0;const N=300,D=[];const os=shot;let last=null;shot=function(...a){const r=os(...a);last=r;return r};
 for(let n=0;n<N;n++){P.mvs=air?MVS.air:0;P.bloom=0;P.fire=0;P.rel=0;iv[1].mag=30;C.position.set(P.x,P.y+1.6,P.z);C.rotation.set(0,0,0);C.updateMatrixWorld();last=null;shoot(iv[1]);if(!last)continue;D.push(last.v.clone().normalize())}shot=os;const m=D.reduce((a,b)=>a.add(b),new THREE.Vector3()).normalize();for(const d of D){const a=Math.acos(Math.min(1,d.dot(m)));mx=Math.max(mx,a);sum+=a}return[mx,sum/D.length]};
{const s0=cone(0),s1=cone(1);console.log('AR shots, widest angle from centre: standing',(s0[0]*57.3).toFixed(2),'deg, in the air',(s1[0]*57.3).toFixed(2),'deg (average',(s0[1]*57.3).toFixed(2),'vs',(s1[1]*57.3).toFixed(2)+')');ok(s1[1]>s0[1]*2,'air shots spread more')}
// ---------- 5. crosshair code runs for every weapon and state without errors
{let er=0;for(const w of Object.keys(WP)){iv[1]={w,r:1,mag:WP[w].mag};sel=1;for(const m of[0,.007,.022]){P.mvs=m;try{xh()}catch(e){er++;console.log(e)}}}console.log('crosshair errors',er);ok(er==0,'xh')}
// ---------- 6. Shield Bubble still stops instant bullets
{keys();put();P.yaw=0;P.pitch=.05;BUBS.forEach(u=>S.remove(u.m));BUBS.length=0;throwG(new T.Vector3(P.x,P.y+2,P.z),new T.Vector3(0,0,-1),null,1,'bub');for(let i=0;i<300&&gz.length;i++)gzUpd(1/60);for(let i=0;i<30;i++)itUpd(1/60);const u=BUBS[0];
 const tb=bots.find(b=>b.a);const go=()=>{tb.bus=0;tb.jt=0;tb.veh=null;tb.air=0;tb.x=u?u.x:P.x;tb.z=u?u.z:P.z-15;tb.y=th(tb.x,tb.z);tb.g.position.set(tb.x,tb.y,tb.z);tb.hp=100;tb.sh=0;let dm=0;for(let n=0;n<10;n++){C.position.set(P.x,P.y+1.6,P.z+.1);C.lookAt(tb.x,tb.y+1.2,tb.z);C.updateMatrixWorld();iv[1]={w:'ar',r:1,mag:30};sel=1;P.fire=0;P.rel=0;P.bloom=0;P.mvs=0;const h=tb.hp+tb.sh;shoot(iv[1]);dm+=h-tb.hp-tb.sh;tb.hp=100;tb.sh=0}tb.bus=1;tb.jt=1e9;return dm};
 const inB=go();const sv=BUBS.slice();BUBS.length=0;const noB=go();BUBS.push(...sv);console.log('bubble made',!!u,u?'at '+Math.hypot(u.x-P.x,u.z-P.z).toFixed(1)+' m':'','| 10 AR shots at a bot inside the bubble: damage',inB,'| same shots with no bubble: damage',noB);ok(u&&inB==0&&noB>0,'bubble blocks instant bullets')}
console.log(bad.length?'FAILED: '+bad.join('; '):'ALL CHECKS PASSED');
