const t0=Date.now();
for(const _ of ctx_to_run());function ctx_to_run(){return []}
MD=MODES.solo;init();console.log('bots',bots.length,'trees',trees.length,'boxes',ob.length,'cars',vehs.length,'chests',cs.length,'rare',cs.filter(c=>c.rare).length);
for(let f=0;f<1800&&(P.bus||P.drop);f++){if(f==40)jump=1;upd(1/60)}console.log('landed',P.drop,P.bus,'y',P.y.toFixed(1),'sh',P.sh,'storm',STM.r.toFixed(0),STM.dm);
// chest
const c=cs.find(c=>!c.o);P.x=c.x+1;P.z=c.z;P.y=c.g.position.y;interact();console.log('chest opened, items on ground',pk.length);
// pickup heals when full
iv=[{w:'pick'},{w:'ar',r:1,mag:30},{w:'sg',r:1,mag:5},{w:'smg',r:1,mag:30},{w:'sn',r:1,mag:4}];sel=2;const o=spawn(P.x,P.z,{c:'pot',n:1});console.log('pick heal when full ->',pick(o),JSON.stringify(iv[2]));
// use heal tap
P.sh=0;firing=1;act(1/60);firing=0;for(let i=0;i<400;i++)act(1/60);console.log('shield after potion',P.sh,'slot',JSON.stringify(iv[2]));
iv[3]={c:'chug',n:1};sel=3;P.hp=30;P.sh=20;firing=1;act(1/60);firing=0;for(let i=0;i<800;i++)act(1/60);console.log('jug ->hp',P.hp,'sh',P.sh,'slot',iv[3]);
// build cost
mats=[12,0,0];bm=0;build('w');console.log('mats after wall',mats);
// pickaxe a house wall
const h=HS.find(q=>!q[2]);P.x=h[0]+3.2;P.z=h[1]+8;P.y=th(P.x,P.z);P.yaw=0;sel=0;C.position.set(P.x,P.y+2,P.z+4);C.lookAt(P.x,P.y+1.5,P.z-10);C.updateMatrixWorld();
let n0=mats[0];for(let i=0;i<10;i++){P.fire=0;swing()}console.log('wood from pickaxe',mats[0]-n0,'broken boxes',ob.filter(o=>o.dead).length);
// car
const v=vehs[0];P.x=v.x+2;P.z=v.z;enterCar(v);k.w=1;for(let i=0;i<300;i++){upd(1/60)}k.w=0;console.log('car moved',Math.hypot(v.x-v.x0,v.z-v.z0).toFixed(1),'hp',v.hp);
hit(v,{p:new T.Vector3(v.x,v.y+1,v.z),own:0,by:bots[1],dm:800});console.log('car dead',v.dead,'player in car',!!P.veh,'P hp',P.hp);
// grenade + rocket
throwG(new T.Vector3(P.x,P.y+2,P.z),new T.Vector3(1,0,0),null,1);for(let i=0;i<200;i++)gzUpd(1/60);console.log('grenade ok',gz.length);
for(let f=0;f<60*200&&run;f++){upd(1/60)}console.log('sim ok run',run,'tm',tm.toFixed(0),'alive',bots.filter(b=>b.a).length,'driving',bots.filter(b=>b.veh).length,'storm',STM.r.toFixed(0),STM.dm,'hp',P.hp.toFixed(0));
for(const m of ['trios','squads','reload','blitz']){MD=MODES[m];init();for(let f=0;f<60*150&&run;f++){if(f==30)jump=1;upd(1/60);if(P.hp<=0&&m=='reload'&&f<60*60)P.hp=0}console.log(m,'run',run,'alive',bots.filter(b=>b.a).length,'teams',new Set(bots.filter(b=>b.a).map(b=>b.tm)).size,'lives',P.lives,'deaths',P.dth,'mates',bots.filter(b=>b.team).length)}
console.log('ms',Date.now()-t0);
