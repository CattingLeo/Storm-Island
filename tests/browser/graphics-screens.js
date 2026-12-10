const {chromium}=require('playwright');const fs=require('fs');const FILE=process.argv[2],PRE=process.argv[3]||'G';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const D='/tmp/claude-0/s/028643980534/scratchpad/shots/';
const ctx=await b.newContext({viewport:{width:1180,height:820},deviceScaleFactor:1});const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push('PAGEERR '+e.message));pg.on('console',m=>{if(m.type()=='error')errs.push(m.text())});
await ctx.route('**/three.min.js',r=>r.fulfill({body:fs.readFileSync(__dirname+'/node_modules/three/build/three.min.js'),contentType:'text/javascript'}));await ctx.route('**fonts.googleapis.com**',r=>r.abort());
await pg.goto('file://'+FILE);await pg.waitForFunction(()=>document.getElementById('load').style.display=='none',null,{timeout:120000});
await pg.evaluate(()=>{SET.gq=3;SET.sh=1;applySet();menu('play');MD=mdFor('solo');init();paused=false;run=1;$('start').style.display='none';document.body.classList.remove('lobby');P.bus=0;P.drop=0;P.gl=0;P.on=1;BUS.visible=false;P.g.visible=true;for(const b of bots){b.bus=1;b.jt=1e9;b.g.visible=false}
 const lk=HI.filter(h=>h[3]<0&&!h.fz&&!h.sw&&Math.hypot(h[0],h[1])<260).sort((a,b)=>b[2]-a[2])[0];window.LK=lk;
 let f=null;for(let n=0;n<4000&&!f;n++){const x=rnd(-150,150),z=rnd(-150,150);if(bioAt(x,z)==0&&th(x,z)>.5&&th(x,z)<4&&!cellO(x,z).length&&!blk(x,z,th(x,z))){let ok=1;for(let a=0;a<6.28;a+=.5)for(const r of[3,7])if(blk(x+Math.cos(a)*r,z+Math.sin(a)*r,th(x,z)))ok=0;if(ok)f=[x,z]}}window.SP=f;P.x=f[0];P.z=f[1];P.y=th(P.x,P.z);P.yaw=.6;P.pitch=.08;iv[1]={w:'ar',r:3,mag:30};sel=1});
const go=async(name,fn)=>{await pg.evaluate(fn);await pg.waitForTimeout(2500);await pg.evaluate(()=>{paused=true});await pg.waitForTimeout(600);await pg.screenshot({path:D+PRE+name+'.png'});await pg.evaluate(()=>{paused=false})};
const cam=(x,y,z,lx,ly,lz)=>`(()=>{paused=true;C.position.set(${x},${y},${z});C.lookAt(${lx},${ly},${lz});C.updateMatrixWorld();R.render(S,C)})()`;
await go('1-meadow',()=>{});
await go('2-lake',()=>{const l=LK;P.x=l[0]+l[2]*1.25;P.z=l[1]+l[2]*.4;P.y=th(P.x,P.z);P.yaw=Math.atan2(P.x-l[0],P.z-l[1]);P.pitch=.18});
await go('3-city',()=>{P.x=6;P.z=40;P.y=th(6,40);P.yaw=0;P.pitch=.02});
await go('4-air',()=>{P.x=SP[0];P.z=SP[1];P.y=th(P.x,P.z)+70;P.on=0;P.drop=1;P.gl=1;P.vy=0;P.yaw=2.2;P.pitch=.45});
await go('5-storm',()=>{const a=.8,r=STM.r-30;P.x=STM.x+Math.cos(a)*r;P.z=STM.z+Math.sin(a)*r;P.y=th(P.x,P.z);P.on=1;P.drop=0;P.gl=0;P.yaw=Math.atan2(-(Math.cos(a)),-(Math.sin(a)));P.pitch=.05});
await go('6-frost',()=>{let f=null;for(let n=0;n<6000&&!f;n++){const x=rnd(-560,560),z=rnd(-560,560);if(bioAt(x,z)==1&&th(x,z)>.5&&th(x,z)<8&&!blk(x,z,th(x,z))&&Math.hypot(x-STM.x,z-STM.z)<STM.r-20)f=[x,z]}if(f){P.x=f[0];P.z=f[1];P.y=th(P.x,P.z);P.yaw=1;P.pitch=.1}});
// frame time at a fixed view
const ft=await pg.evaluate(async()=>{P.drop=0;P.gl=0;P.x=SP[0];P.z=SP[1];P.y=th(P.x,P.z);P.on=1;paused=false;await new Promise(r=>setTimeout(r,1500));const t0=performance.now();let n=0;await new Promise(r=>{const f=()=>{n++;if(performance.now()-t0<4000)requestAnimationFrame(f);else r()};requestAnimationFrame(f)});return (4000/n).toFixed(1)+' ms per frame ('+n+' frames), draw calls '+R.info.render.calls+', triangles '+R.info.render.triangles});
console.log('frame',ft);console.log('errors',JSON.stringify(errs));await b.close()})();
