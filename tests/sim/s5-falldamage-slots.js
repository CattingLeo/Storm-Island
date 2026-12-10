MD=MODES.solo;init();
for(let f=0;f<1800&&(P.bus||P.drop);f++){if(f==40)jump=1;upd(1/60)}
console.log('landed from bus: hp',P.hp,'drop',P.drop,'slots',iv.length);
// find flat-ish spot away from storm
const fall=(h)=>{P.hp=100;P.sh=50;P.drop=0;P.gl=0;P.veh=null;P.x=STM.x+3;P.z=STM.z+3;const g=th(P.x,P.z);P.y=g+h;P.vy=0;P.on=0;P.air=0;let f=0;for(;f<600&&!P.on;f++)upd(1/60);for(let i=0;i<3;i++)upd(1/60);return 'fall '+h+' -> hp '+Math.round(P.hp)+' sh '+P.sh+' frames '+f};
[3,8,12,13,14,16,20,24,30].forEach(h=>{run=1;console.log(fall(h))});
run=1;P.hp=100;P.on=1;P.y=th(P.x,P.z);P.vy=0;for(let i=0;i<200;i++){if(i%40==0)jump=1;upd(1/60)}console.log('normal jumps hp',P.hp);
// glide from high: redeploy glider avoids damage
run=1;P.hp=100;P.y=th(P.x,P.z)+60;P.vy=0;P.on=0;P.air=0;P.drop=0;for(let i=0;i<60;i++)upd(1/60);jump=1;upd(1/60);console.log('glider redeployed',P.drop,P.gl);for(let i=0;i<1200&&!P.on;i++)upd(1/60);console.log('glide landing hp',P.hp);
// slots
iv=[{w:'pick'},null,null,null,null,null];sel=0;const items=[{w:'ar',r:1,mag:30},{w:'sg',r:2,mag:5},{c:'pot',n:1},{c:'band',n:5},{w:'smg',r:1,mag:25},{w:'sn',r:3,mag:1}];let got=0;for(const it of items){spawn(P.x,P.z,it,P.y);const p=pk[pk.length-1];const r=pick(p);if(r===1){got++;pk.splice(pk.indexOf(p),1)}}
console.log('picked',got,'of 6 ->',iv.map(i=>i?(i.w||i.c):'-').join(','),'sel',sel);
act2('s6',true);console.log('key 6 -> sel',sel,iv[sel]&&(iv[sel].w||iv[sel].c));act2('s1',true);console.log('key 1 -> sel',sel,iv[sel].w);
hs2='';hud2();console.log('hotbar ok');
P.lives=0;MD=MODES.reload;P.lives=2;redeploy();console.log('redeploy slots',iv.length);
