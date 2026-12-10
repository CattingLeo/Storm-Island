let tot=0,hits=0,secs=0,moved=0;const R=+(process.env.RUNS||4);
for(let r=0;r<R;r++){MD=mdFor('solo');SET.mode='solo';init();for(let f=0;f<2400&&(P.bus||P.drop);f++){if(f==40)jump=1;upd(1/60)}
 for(let f=0;f<60*90&&run;f++){const side=((f/72)|0)%2;k.a=side?1:0;k.d=side?0:1;if(f%300==0)P.yaw=rnd(0,6.28);const x0=P.x,z0=P.z;const h=P.hp+P.sh;upd(1/60);moved+=Math.hypot(P.x-x0,P.z-z0);const d=h-(P.hp+P.sh);if(d>0){tot+=d;hits++}P.hp=100;P.sh=0;secs+=1/60}
 k.a=k.d=0}
console.log('moving player: damage taken per minute',(tot/secs*60).toFixed(0),'hits/min',(hits/secs*60).toFixed(1),'avg speed',(moved/secs).toFixed(1),'m/s');
