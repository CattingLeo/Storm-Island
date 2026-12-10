MD=mdFor('solo');init();P.bus=0;P.drop=0;P.gl=0;P.hp=100;P.x=STM.x+3;P.z=STM.z+3;P.y=th(P.x,P.z);P.vy=0;P.on=1;for(let f=0;f<10;f++)upd(1/60);
slide=1;upd(1/60);console.log('still + slide key -> crouch',P.cr,'slide',P.sl);for(let f=0;f<30;f++)upd(1/60);console.log('pose cq',P.cq.toFixed(2),'body y offset',(P.g.position.y-P.y).toFixed(2));
// crouch walk speed
const x0=P.x,z0=P.z;k.w=1;for(let f=0;f<60;f++)upd(1/60);k.w=0;console.log('crouch walk 1s distance',Math.hypot(P.x-x0,P.z-z0).toFixed(2),'still crouched',P.cr);
// hitbox: head lower
console.log('hit at y+1.85 (standing head height)',hitZ({x:P.x,y:P.y+1.85,z:P.z},P),'hit at y+1.4',hitZ({x:P.x,y:P.y+1.4,z:P.z},P));
slide=1;upd(1/60);console.log('slide key again -> stand',P.cr);
slide=1;upd(1/60);jump=1;upd(1/60);console.log('crouch then jump -> stand',P.cr,'vy',P.vy.toFixed(1));for(let f=0;f<60;f++)upd(1/60);
k.w=1;for(let f=0;f<10;f++)upd(1/60);slide=1;upd(1/60);console.log('moving + slide key -> slide',P.sl,'crouch',P.cr);k.w=0;for(let f=0;f<240;f++)upd(1/60);
slide=1;upd(1/60);sprint=1;upd(1/60);console.log('crouch then sprint -> stand',P.cr);sprint=0;
// pirate token gone
let tok=0;for(let i=0;i<3000;i++){const n0=pk.length;loot(0,0,1,1);for(let j=n0;j<pk.length;j++)if(pk[j].it.tok)tok++}console.log('tokens in 3000 chests',tok,'| pirate captain owned with 0 tokens',(SET.tok=0,own('skin',8)),'| AN2 slide',AN2.slide);
