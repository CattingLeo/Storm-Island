const {chromium}=require('playwright');const fs=require('fs');const FILE=process.argv[2];
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const ctx=await b.newContext({viewport:{width:1024,height:700},deviceScaleFactor:1});const pg=await ctx.newPage();
const errs=[];pg.on('pageerror',e=>errs.push('PAGEERR '+e.message));
await ctx.route('**/three.min.js',r=>r.fulfill({body:fs.readFileSync(__dirname+'/node_modules/three/build/three.min.js'),contentType:'text/javascript'}));await ctx.route('**fonts.googleapis.com**',r=>r.abort());
await pg.goto('file://'+FILE);await pg.waitForFunction(()=>document.getElementById('load').style.display=='none',null,{timeout:120000});
await pg.evaluate(()=>{SET.gq=2;applySet();MD=mdFor('solo');init();paused=false;run=1;$('start').style.display='none';document.body.classList.remove('lobby');P.bus=0;P.drop=0;P.gl=0;P.on=1;P.hp=1e9;BUS.visible=false;
 window.__ft=[];let last=performance.now();const f=()=>{const n=performance.now();__ft.push(n-last);last=n;requestAnimationFrame(f)};requestAnimationFrame(f)});
const out=[];for(const [x,z] of[[10,30],[-300,-300],[350,-350],[-350,350],[350,300]]){await pg.evaluate(([x,z])=>{P.x=x;P.z=z;P.y=gh(x,z,60);P.yaw=.7;__ft.length=0},[x,z]);await pg.waitForTimeout(4000);
 out.push(await pg.evaluate(()=>{const f=__ft.slice(5).sort((a,b)=>a-b);return 'at '+Math.round(P.x)+','+Math.round(P.z)+' calls '+R.info.render.calls+' tris '+(R.info.render.triangles/1000|0)+'k geos '+R.info.memory.geometries+' median frame '+f[f.length>>1].toFixed(0)+'ms'}))}
console.log(out.join('\n'));console.log(errs.join('\n')||'no page errors');await b.close()})();
