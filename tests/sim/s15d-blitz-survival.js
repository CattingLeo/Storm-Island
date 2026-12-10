let res=[],tot=0;for(let run=0;run<10;run++){MD=mdFor('blitz');init();P.bus=0;P.drop=0;P.gl=0;const a=Math.random()*6.28,r=Math.sqrt(Math.random())*MD.sz*.95;P.x=Math.cos(a)*r;P.z=Math.sin(a)*r;P.y=th(P.x,P.z)+.1;P.vy=0;P.on=1;P.hp=100;P.sh=0;
 for(const b of bots){b.a=0;b.g.visible=false}
 let stDm=0,t=0,lx=P.x,lz=P.z,lt=0,side=0,sideT=0;const dt=1/30;
 for(let f=0;f<30*230;f++){const tx=STM.nx-P.x,tz=STM.nz-P.z,d=Math.hypot(tx,tz);const outN=d>STM.nr*.6;k.w=outN?1:0;sprint=outN?1:0;
  if(outN){P.yaw=Math.atan2(-tx,-tz)+(sideT>0?side:0);if(sideT>0&&Math.random()<.02)jump=1}sideT-=dt;
  const h0=P.hp;upd(dt);t+=dt;if(P.hp<h0)stDm+=h0-P.hp;P.hp=100;
  if(t-lt>=.5){if(k.w&&Math.hypot(P.x-lx,P.z-lz)<1){side=(Math.random()<.5?1:-1)*1.4;sideT=1.2}lx=P.x;lz=P.z;lt=t}}
 tot+=stDm;res.push('run '+run+' storm dmg '+stDm.toFixed(0))}
console.log(res.join(' | '));console.log('total storm damage over 10 Blitz matches',tot.toFixed(0));
