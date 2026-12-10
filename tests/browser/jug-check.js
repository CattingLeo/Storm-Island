MD=mdFor('solo');SET.mode='solo';init();
for(let f=0;f<2400&&(P.bus||P.drop);f++){if(f==40)jump=1;upd(1/60)}run=1;
P.hp=30;P.sh=0;iv[2]={c:'chug',n:1};sel=2;
firing=1;
for(let i=0;i<60*14;i++){upd(1/60);if(i%60==0)console.log('t',(i/60).toFixed(0),'hp',P.hp,'sh',P.sh,'use',P.use.toFixed(2),'using',P.using,'slot',JSON.stringify(iv[2]))}
