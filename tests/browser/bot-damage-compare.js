let tot=0,hits=0,secs=0;const rk={};
for(let r=0;r<4;r++){MD=mdFor('solo');SET.mode='solo';init();for(let f=0;f<2400&&(P.bus||P.drop);f++){if(f==40)jump=1;upd(1/60)}
 for(let f=0;f<60*90&&run;f++){const h=P.hp+P.sh;upd(1/60);const d=h-(P.hp+P.sh);if(d>0){tot+=d;hits++}P.hp=100;P.sh=0;secs+=1/60}
 for(const b of bots)if(b.wp){rk[b.wp.w]=(rk[b.wp.w]||0)+1}}
console.log('damage taken per minute',(tot/secs*60).toFixed(0),'hits/min',(hits/secs*60).toFixed(1),'| bot weapons',JSON.stringify(rk));
