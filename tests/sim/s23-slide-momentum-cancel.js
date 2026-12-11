// Slide keeps your momentum (fast run or knockback), slide again cancels it, and a slide-jump keeps the extra speed.
let bad=0;const ok=(c,t)=>{console.log((c?'ok   ':'FAIL ')+t);if(!c)bad=1};
MD=mdFor('solo');init();P.bus=0;P.drop=0;P.gl=0;P.hp=100;
let f=null;for(let n=0;n<4000&&!f;n++){const x=rnd(-300,300),z=rnd(-300,300);if(Math.abs(th(x,z)-th(x+30,z))<.2&&th(x,z)>.5&&!blk(x,z,th(x,z))&&!blk(x+15,z,th(x,z)+.5)&&!blk(x+30,z,th(x,z)+.5)&&![5,10,15,20,25,30].some(d=>blk(x+d,z,th(x,z)+2.5)||blk(x+d,z,th(x,z)+1.2)))f=[x,z]}
const reset=()=>{P.x=f[0];P.z=f[1];P.y=th(P.x,P.z);P.vy=0;P.on=1;P.sl=0;P.kx=P.kz=0;P.yaw=-Math.PI/2;for(let i=0;i<10;i++)upd(1/60)};
reset();k.w=1;sprint=1;for(let i=0;i<40;i++)upd(1/60);const run0=Math.hypot(P.mvx,P.mvz);slide=1;upd(1/60);console.log('run speed',run0.toFixed(1),'slide speed',P.ss.toFixed(1));ok(P.sl==1,'slide starts from a run');
// slide with momentum from a launch (knockback)
reset();k.w=1;sprint=1;for(let i=0;i<20;i++)upd(1/60);P.kx=14;for(let i=0;i<2;i++)upd(1/60);const m1=Math.hypot(P.mvx,P.mvz);slide=1;upd(1/60);console.log('speed with momentum',m1.toFixed(1),'slide speed',P.ss.toFixed(1));ok(P.sl==1&&P.ss>run0+2,'slide carries extra momentum');
for(let i=0;i<20;i++)upd(1/60);slide=1;upd(1/60);ok(P.sl==0,'pressing slide again cancels the slide');console.log('carried knockback after cancel',Math.hypot(P.kx,P.kz).toFixed(1));
// slide-jump keeps the extra speed in the air
reset();k.w=1;sprint=1;for(let i=0;i<20;i++)upd(1/60);P.kx=14;for(let i=0;i<2;i++)upd(1/60);slide=1;upd(1/60);for(let i=0;i<6;i++)upd(1/60);jump=1;upd(1/60);for(let i=0;i<10;i++)upd(1/60);const air=Math.hypot(P.mvx,P.mvz);console.log('air speed after slide jump',air.toFixed(1),'normal run',run0.toFixed(1));ok(!P.on&&air>run0+1,'slide jump keeps momentum');
k.w=0;sprint=0;console.log(bad?'PROBLEMS':'ALL CHECKS PASSED');
