MD=mdFor('solo');init();P.bus=0;P.drop=0;P.gl=0;P.hp=100;P.x=STM.x+3;P.z=STM.z+3;P.y=th(P.x,P.z);P.vy=0;P.on=1;for(let f=0;f<10;f++)upd(1/60);
console.log('PMAX',PMAX,'deg',(PMAX*180/Math.PI).toFixed(1));
k.lkD=1;for(let f=0;f<200;f++)upd(1/60);k.lkD=0;console.log('arrow-down held -> pitch',P.pitch.toFixed(3));
for(let f=0;f<5;f++)upd(1/60);C.updateMatrixWorld(true);const d=C.getWorldDirection(new THREE.Vector3());console.log('cam above player',(C.position.y-P.y).toFixed(2),'look dir y',d.y.toFixed(3),'yaw kept',Number.isFinite(C.rotation.y));
const r=new THREE.Raycaster();r.setFromCamera({x:0,y:0},C);const a=aimPt(r.ray);console.log('aim point dist from feet',Math.hypot(a.x-P.x,a.z-P.z).toFixed(2),'height above ground',(a.y-th(a.x,a.z)).toFixed(2));
// moving forward still works while looking down
const x0=P.x,z0=P.z;k.w=1;for(let f=0;f<60;f++)upd(1/60);k.w=0;console.log('walk while looking down 1s',Math.hypot(P.x-x0,P.z-z0).toFixed(2));
// fire straight down with AR
iv[1]={w:'ar',r:1,mag:30};sel=1;const b0=(typeof bul!=='undefined'?bul.length:-1);P.ammo=30;let hz0=(typeof bl!=="undefined"?bl.length:-1);firing=1;for(let f=0;f<40;f++)upd(1/60);firing=0;console.log('ammo after shooting down',iv[1].mag,'errors none');
aim=1;for(let f=0;f<20;f++)upd(1/60);C.updateMatrixWorld(true);r.setFromCamera({x:0,y:0},C);const a2=aimPt(r.ray);console.log('aiming: cam above player',(C.position.y-P.y).toFixed(2),'aim pt height',(a2.y-th(a2.x,a2.z)).toFixed(2));aim=0;
P.cr=1;for(let f=0;f<30;f++)upd(1/60);C.updateMatrixWorld(true);r.setFromCamera({x:0,y:0},C);const a3=aimPt(r.ray);console.log('crouched: aim pt height',(a3.y-th(a3.x,a3.z)).toFixed(2));
