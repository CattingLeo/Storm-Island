// bots shooting a player who bounces straight up and down (bounce pad style) and one standing still
MD=mdFor('solo');SET.mode='solo';init();for(let f=0;f<2400&&(P.bus||P.drop);f++){if(f==40)jump=1;upd(1/60)}run=1;
for(const b of bots){b.bus=1;b.jt=1e9;b.air=0}
const flat=()=>{for(let n=0;n<6000;n++){const x=rnd(-260,260),z=rnd(-260,260);if(th(x,z)>.2&&th(x,z)<8&&!blk(x,z,th(x,z))&&!cellO(x,z).length){let f=1;for(let a=0;a<6.28;a+=.4)for(const r of[2,5,9])if(blk(x+Math.cos(a)*r,z+Math.sin(a)*r,th(x,z))||Math.abs(th(x+Math.cos(a)*r,z+Math.sin(a)*r)-th(x,z))>1.2)f=0;for(let d=0;d<31;d+=.5)if(Math.abs(th(x+d,z)-th(x,z))>.6||blk(x+d,z,th(x,z)))f=0;if(f)return[x,z]}}};
const fp=flat();
const run1=(bounce,dist)=>{P.x=fp[0];P.z=fp[1];P.y=th(P.x,P.z);P.vy=0;P.on=1;P.drop=0;P.hp=100;P.sh=0;const b=bots.find(q=>q.a);b.wp={w:'ar',r:1,mag:1e6};b.ar=0;b.x=P.x+dist;b.z=P.z;b.y=th(b.x,b.z);b.sk=1;b.g.rotation.y=Math.atan2(P.x-b.x,P.z-b.z);
 let tot=0,hits=0,shots=0;for(let f=0;f<60*30;f++){if(bounce&&P.on){P.vy=25;P.on=0;P.sw=1}const h0=P.hp+P.sh;upd(1/60);if(f%9==0){P.dwT=-9;botShot(b,dist,P);shots++}const dd=h0-P.hp-P.sh;if(dd>0){tot+=dd;hits++}P.hp=100;P.sh=0}bl.forEach(q=>S.remove(q.m));bl.length=0;return (tot/shots*100/30).toFixed(0)+' dmg per 100 shots ('+hits+' hits / '+shots+' shots)'};
for(const d of[15,40])console.log('bot AR at',d,'m: player standing',run1(0,d),'| player bouncing up and down',run1(1,d));
