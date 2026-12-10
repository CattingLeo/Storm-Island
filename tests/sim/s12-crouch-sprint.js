MD=mdFor('solo');init();P.bus=0;P.drop=0;P.gl=0;P.hp=100;P.x=STM.x+3;P.z=STM.z+3;P.y=th(P.x,P.z);P.vy=0;P.on=1;for(let f=0;f<10;f++)upd(1/60);
slide=1;upd(1/60);console.log('crouched',P.cr);k.w=1;sprint=1;for(let f=0;f<5;f++)upd(1/60);console.log('move+sprint -> crouch',P.cr);k.w=0;sprint=0;
SET.as=1;for(let f=0;f<40;f++)upd(1/60);slide=1;upd(1/60);k.w=1;for(let f=0;f<30;f++)upd(1/60);console.log('auto sprint on, crouch-walk keeps crouch',P.cr);k.w=0;
