console.log('blitz sz',MODES.blitz.sz,'desc',MODES.blitz.d);
for(const tag of ['blitz','solo']){
MD=mdFor(tag);init();
// storm edge speed per stage (shrink + center move) vs player speed
let mx=0;for(let i=1;i<SC.length;i++){const a=SC[i-1],b=SC[i],tc=(b.e-b.w)/MD.spd,sh=(a.r-b.r+Math.hypot(a.x-b.x,a.z-b.z));mx=Math.max(mx,sh/tc)}
console.log(tag,'start radius',SC[0].r.toFixed(0),'fastest storm edge',mx.toFixed(1),'u/s');
}
// survival sims: player lands at a random spot in the zone and runs to the safe circle when outside it
let res=[];for(let run=0;run<6;run++){MD=mdFor('blitz');init();P.bus=0;P.drop=0;P.gl=0;P.g.remove&&P.g.remove(GL);const a=Math.random()*6.28,r=Math.sqrt(Math.random())*MD.sz*.95;P.x=Math.cos(a)*r;P.z=Math.sin(a)*r;P.y=th(P.x,P.z)+.1;P.vy=0;P.on=1;P.hp=100;P.sh=0;
 for(const b of bots){b.a=0;b.g.visible=false}
 let dmg=0,lastHp=100,t=0,stDm=0;const dt=1/30;let hx=P.x,hz=P.z,stk=0,side=1;
 for(let f=0;f<30*260&&run;f++){const tx=STM.nx-P.x,tz=STM.nz-P.z,d=Math.hypot(tx,tz);const outN=d>STM.nr*.7;k.w=outN?1:0;sprint=outN?1:0;if(outN)P.yaw=Math.atan2(-tx,-tz)+(stk>0?side*1.4:0);if(f%15==0){if(outN&&Math.hypot(P.x-hx,P.z-hz)<1.5&&stk<=0){stk=30;side=-side}hx=P.x;hz=P.z}if(stk>0){stk--;jump=1}P.hp=Math.max(P.hp,1);const h0=P.hp;upd(dt);if(P.hp<h0)stDm+=h0-P.hp;P.hp=100;if(P.hp<=0)break;t+=dt}
 res.push('run '+run+' storm damage taken '+stDm.toFixed(0)+' time '+t.toFixed(0)+'s final r '+STM.r.toFixed(0))}
console.log('(walker turns and jumps when it gets stuck, like a person would)');console.log(res.join('\n'));
