// ---------- bullet audit ----------
MD=mdFor('solo');init();P.bus=0;P.drop=0;P.gl=0;P.on=1;P.hp=100;P.sh=0;P.cr=0;P.sl=0;
for(const b of bots){b.a=0;b.g.visible=false}
const T0=bots[0];Object.assign(T0,{a:1,bus:0,air:0,veh:null,hp:1e5,sh:0,wp:null});T0.tm=999;
const realTh=th;
function cam(){const hp=T0.hp,tx=T0.x,tz=T0.z;upd(1e-4);T0.x=tx;T0.z=tz;T0.hp=hp;P.hp=100}
function aimAt(tx,ty,tz){for(let i=0;i<12;i++){cam();C.updateMatrixWorld(true);const c=C.position,d=C.getWorldDirection(new THREE.Vector3());const u=new THREE.Vector3(tx-c.x,ty-c.y,tz-c.z).normalize();
 const yd=Math.atan2(-u.x,-u.z)-Math.atan2(-d.x,-d.z),pd=Math.asin(-u.y)-Math.asin(-d.y);P.yaw+=Math.atan2(Math.sin(yd),Math.cos(yd));P.pitch+=pd}cam()}
const CAP=[];{const oi=inst;inst=function(b,mz){CAP.push({p:b.p.clone(),v:b.v.clone(),m:b.m});return oi(b,mz)}}
function fire(w,opt){opt=opt||{};const it={w,r:1,mag:99};P.fire=0;P.rel=0;P.bloom=0;const sp0=WP[w].sp;if(!opt.spread)WP[w].sp=0;const h0=T0.hp;const n0=bl.length,c0=CAP.length;shoot(it);WP[w].sp=sp0;
 const mine=CAP.slice(c0).concat(bl.slice(n0));const start=mine.map(b=>b.p.clone());let f=0;while(bl.length&&f<600){updB(1/60);f++}return {dmg:h0-T0.hp,start,mine}}
// flat test range far away from the island
th=function(){return 0};
const X0=3000,Z0=3000;
function setup(d,crouch){P.x=X0;P.z=Z0;P.y=0;P.vy=0;P.on=1;P.cr=crouch?1:0;P.cq=crouch?1:0;T0.x=X0;T0.z=Z0-d;T0.y=0;}
const rows=[];
for(const w of ['pistol','ar','smg','sg','rev','hr','sn','hvy','drum','dbsg','ex']){const W=WP[w];const rng=(W.v*(W.life||1.4)).toFixed(0);let out=[];
 for(const d of [1.2,3,10,40,90,140,200,260]){setup(d);aimAt(T0.x,T0.y+1.1,T0.z);const r1=fire(w);setup(d);aimAt(T0.x,T0.y+1.85,T0.z);const r2=fire(w);out.push(d+':'+r1.dmg+'/'+r2.dmg)}
 rows.push(w.padEnd(6)+' dm '+String(W.dm).padStart(3)+' x'+W.pel+' range '+rng.padStart(3)+' | '+out.join(' '))}
console.log('body/head damage at distance (0 = miss):\n'+rows.join('\n'));
// crouched muzzle height
setup(20,1);aimAt(T0.x,T0.y+1.1,T0.z);let r=fire('ar');console.log('crouched: muzzle y',r.start[0].y.toFixed(2),'(standing muzzle 1.25, crouched gun is ~0.45 lower)');
// shotgun spread: angle of pellets around the aim, facing north vs north-east vs looking down
function spreadAt(yaw,pitch){setup(400);P.yaw=yaw;P.pitch=pitch;cam();C.updateMatrixWorld(true);const n0=bl.length,c0=CAP.length;P.fire=0;P.bloom=0;const sp0=WP.sg.sp;WP.sg.sp=0;shoot({w:'sg',r:1,mag:9});WP.sg.sp=sp0;const ps=CAP.slice(c0).concat(bl.slice(n0));
 const c=ps.reduce((a,b)=>a.add(b.v.clone().normalize()),new THREE.Vector3()).normalize();const up=new THREE.Vector3(0,1,0),rt=new THREE.Vector3().crossVectors(c,up).normalize(),u2=new THREE.Vector3().crossVectors(rt,c);
 let h=0,v=0;for(const b of ps){const d=b.v.clone().normalize();h=Math.max(h,Math.abs(d.dot(rt)));v=Math.max(v,Math.abs(d.dot(u2)))}for(const b of ps)S.remove(b.m);bl.length=n0;return 'horiz '+(Math.asin(h)*57.3).toFixed(1)+' deg, vert '+(Math.asin(v)*57.3).toFixed(1)+' deg'}
let a1=[],a2=[],a3=[];for(let i=0;i<20;i++){a1.push(spreadAt(0,.1));a2.push(spreadAt(Math.PI/4,.1));a3.push(spreadAt(0,1.4))}
console.log('pump spread facing N:',a1[0],'| facing NE:',a2[0],'| looking down:',a3[0]);
// point-blank threshold (player shooting a bot, and a bot shooting the player)
th=function(){return 0};for(const [yo,lab] of [[1.1,'chest'],[1.85,'head']]){let o=[];for(const d of [.85,1,1.2,1.4,1.6,1.8,2.1,2.5]){setup(d);P.yaw=0;P.pitch=.25;aimAt(T0.x,T0.y+yo,T0.z);C.updateMatrixWorld(true);rc.setFromCamera({x:0,y:0},C);const on=hitZ(aimPt(rc.ray),T0);const r=fire('ar');o.push(d+':'+(on?'':'(crosshair off) ')+(r.dmg>40?'HEAD':r.dmg>0?'body':'MISS'))}console.log('player AR point blank aiming at '+lab+':',o.join(' '))}
{let o=[];for(const d of [.85,1,1.2,1.4,1.6,2,3]){setup(d);T0.wp={w:'ar',r:1,mag:30};T0.ar=99;T0.g.rotation.y=Math.atan2(P.x-T0.x,P.z-T0.z);const h0=P.hp;P.sh=0;const n0=bl.length;let tot=0;for(let k2=0;k2<6;k2++){P.hp=100;botShot(T0,d,P);let f=0;while(bl.length>n0&&f<200){updB(1/60);f++}tot+=100-P.hp}o.push(d+':'+(tot>0?'hit':'MISS'))}console.log('bot AR point blank:',o.join(' '))}
// wall hugging with a build wall, target behind the wall at an angle
for(const deg of [0,15,30,45,60,75]){th=function(){return 0};st.length=0;setup(0);P.yaw=0;P.pitch=.1;mats[0]=999;bm=0;SET.zb=0;MD.zb=0;const oldRun=run;run=1;build('w');run=oldRun;const s=st[st.length-1];
 P.x=s.x+.8;P.z=s.z+3;for(let i=0;i<300;i++){mv(P,0,-.01)}const a=deg/57.3;T0.x=P.x-Math.tan(a)*6;T0.z=s.z-6;T0.y=0;
 aimAt(T0.x,T0.y+1.1,T0.z);const r=fire('ar');console.log('build wall angle',deg,'player to wall',(P.z-s.z).toFixed(2),'bullet start z vs wall',(r.start[0].z-s.z).toFixed(2),'| hit target THROUGH wall:',r.dmg>0)}
// house wall (north wall at z-5), standing in the corner area away from furniture
th=realTh;st.length=0;{const H=HS.find(h=>h[2]==null);for(const [ox,deg] of [[-3.8,0],[-3.8,30],[-3.8,-30],[3.8,0],[3.8,45],[3.8,-45]]){P.x=H[0]+ox;P.z=H[1]-2;P.y=th(P.x,P.z);for(let i=0;i<500;i++)mv(P,0,-.01);T0.x=P.x+Math.tan(deg/57.3)*5;T0.z=H[1]-10;T0.y=th(T0.x,T0.z);aimAt(T0.x,T0.y+1.1,T0.z);const r=fire('ar');console.log('house wall angle',deg,'player to wall',(P.z-(H[1]-5)).toFixed(2),'| hit target THROUGH wall:',r.dmg>0)}}
// GPU objects: count geometries made per shot and disposed
let made=0,disp=0;const BG=THREE.BufferGeometry.prototype.dispose;THREE.BufferGeometry.prototype.dispose=function(){disp++;return BG.call(this)};
const before=bl.length;th=function(){return 0};setup(30);aimAt(T0.x,T0.y+1.1,T0.z);const ids=new Set();const S0=S.children.length;for(let i=0;i<50;i++){const r=fire('sg');for(const b of r.mine)ids.add(b.m.geometry.uuid)}
console.log('50 pump shots: unique bullet geometries',ids.size,'geometries disposed',disp,'(each one stays in GPU memory if never disposed)');
