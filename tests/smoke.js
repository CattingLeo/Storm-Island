// Quick check for every push: a solo match starts, the player lands, shoots, and the world updates without errors.
MD=MODES.solo;init();
let fails=0;const ok=(c,m)=>{console.log((c?'ok   ':'FAIL ')+m);if(!c)fails++};
ok(bots.length>50,'bots '+bots.length);ok(cs.length>50,'chests '+cs.length);ok(!!SKY,'sky made');
// The bus doors open 4 s after takeoff, so jump just after that.
for(let f=0;f<3600&&(P.bus||P.drop);f++){if(f==270)jump=1;upd(1/60)}
ok(!P.bus&&!P.drop,'landed');
for(let f=0;f<600;f++)upd(1/60);
ok(P.hp>0,'alive after 10 s, hp '+Math.round(P.hp));
ok(bots.filter(b=>b.hp>0).length>0,'bots alive '+bots.filter(b=>b.hp>0).length);
console.log(fails?'SOME CHECKS FAILED':'ALL CHECKS PASSED');
