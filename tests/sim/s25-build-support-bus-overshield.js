// Builds need support (ground or another build) and fall when cut off; the bus doors open after 4 s; Overshield (50, takes damage first, recharges after 6.5 s).
let bad=0;const ok=(c,t)=>{console.log((c?'ok   ':'FAIL ')+t);if(!c)bad=1};
MD=mdFor('solo');SET.mode='solo';SET.zb=0;init();
// 1. bus doors
{let f=0;for(;f<60*2;f++){jump=1;upd(1/60)}console.log('after 2 s pressing jump: on bus',!!P.bus,'time',tm.toFixed(1));ok(P.bus,'cannot jump in the first seconds');
 for(;f<60*6&&P.bus;f++){jump=1;upd(1/60)}console.log('dropped at',tm.toFixed(1),'s');ok(!P.bus&&tm>=BUDO,'can jump once the doors open');ok(P.os==OSM,'overshield on drop ('+P.os+')')}
for(let f=0;f<2400&&(P.drop);f++)upd(1/60);run=1;for(const b of bots){b.bus=1;b.jt=1e9;b.air=0;b.a=0;b.g.visible=false}
// 2. overshield takes damage first and recharges
{P.hp=100;P.sh=100;P.os=OSM;P.osT=0;dmg(P,30);console.log('after 30 damage: overshield',P.os,'shield',P.sh,'health',P.hp);ok(P.os==20&&P.sh==100&&P.hp==100,'overshield absorbs first');
 dmg(P,40);console.log('after 40 more: overshield',P.os,'shield',P.sh);ok(P.os==0&&P.sh==80,'then shield');
 for(let i=0;i<60*5;i++)upd(1/60);const a=P.os;for(let i=0;i<60*4;i++)upd(1/60);console.log('overshield after 5 s',a.toFixed(1),'after 9 s',P.os.toFixed(1));ok(a==0&&P.os>15,'recharges only after the delay');
 for(let i=0;i<60*6;i++)upd(1/60);ok(P.os==OSM,'recharges to full ('+P.os.toFixed(0)+')')}
// 3. building support
{let fp=null;for(let n=0;n<20000&&!fp;n++){const x=Math.round(rnd(-200,200)/4)*4,z=Math.round(rnd(-200,200)/4)*4,h=th(x,z);let f=h>.3;for(let a=-10;a<=10&&f;a+=2)for(let c=-6;c<=6&&f;c+=2)if(Math.abs(th(x+a,z+c)-h)>.8||blk(x+a,z+c,h)||cellO(x+a,z+c).length)f=0;if(f)fp=[x,z]}
 ok(!!fp,'found flat ground');run=1;st.forEach(s=>S.remove(s.m));st=[];mats[0]=mats[1]=mats[2]=999;bm=0;
 // stand on flat ground facing +x, place floor in the air while standing 9 m up
 P.x=fp[0]-4;P.z=fp[1];P.yaw=-Math.PI/2;P.y=th(P.x,P.z)+9;P.on=0;P.drop=0;P.vy=0;build('f');console.log('builds after air floor',st.length);ok(st.length==0,'cannot build a floor in the air');
 P.y=th(P.x,P.z);P.on=1;build('w');ok(st.length==1,'wall on the ground');P.y=th(P.x,P.z)+4;build('f');ok(st.length==2,'floor on top of the wall');P.y=th(P.x,P.z)+8;build('w');ok(st.length==3,'second wall on that floor');
 const base=st[0];hitS(base,1e4);console.log('builds after breaking the bottom wall',st.length);ok(st.length==0,'unsupported builds fall');
 P.y=th(P.x,P.z);build('f');build('r');console.log('floor + ramp on the ground',st.length);ok(st.length>=1,'ground floor and ramp ok')}
// 4. screen shake runs
{SHK=0;hurt(40);ok(SHK>.5,'shake when hurt ('+SHK.toFixed(2)+')');for(let i=0;i<30;i++){upd(1/60);draw()}ok(SHK<.1,'shake fades')}
console.log(bad?'PROBLEMS':'ALL CHECKS PASSED');
