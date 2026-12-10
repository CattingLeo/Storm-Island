const {chromium}=require('playwright');const fs=require('fs');const FILE=process.argv[2];
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const D='/tmp/claude-0/s/028643980534/scratchpad/shots/';
const ctx=await b.newContext({viewport:{width:1180,height:820},deviceScaleFactor:2});const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push('PAGEERR '+e.message));pg.on('console',m=>{if(m.type()=='error')errs.push(m.text());else console.log('LOG',m.text())});
await ctx.route('**/three.min.js',r=>r.fulfill({body:fs.readFileSync(__dirname+'/node_modules/three/build/three.min.js'),contentType:'text/javascript'}));await ctx.route('**fonts.googleapis.com**',r=>r.abort());
await pg.goto('file://'+FILE);await pg.waitForFunction(()=>document.getElementById('load').style.display=='none',null,{timeout:120000});
await pg.evaluate(()=>{SET.gq=2;applySet();menu('play');MD=mdFor('solo');init();paused=false;run=1;$('start').style.display='none';document.body.classList.remove('lobby');P.bus=0;P.drop=0;P.gl=0;P.on=1;BUS.visible=false;P.g.visible=true;for(const b of bots){b.bus=1;b.jt=1e9;b.g.visible=false}
 let f=null;for(let n=0;n<4000&&!f;n++){const x=rnd(-200,200),z=rnd(-200,200);if(th(x,z)>.5&&th(x,z)<6&&!cellO(x,z).length&&!blk(x,z,th(x,z))){let ok=1;for(let a=0;a<6.28;a+=.5)for(const r of[3,7,12])if(blk(x+Math.cos(a)*r,z+Math.sin(a)*r,th(x,z)))ok=0;for(let d=0;d<40;d+=1)if(blk(x,z-d,th(x,z))||Math.abs(th(x,z-d)-th(x,z))>1.5)ok=0;if(ok)f=[x,z]}}P.x=f[0];P.z=f[1];P.y=th(P.x,P.z);P.vy=0;P.yaw=0;P.pitch=.1;iv[1]={w:'ar',r:3,mag:30};sel=1;am.m=200});
const clip={x:590-150,y:410-110,width:300,height:220};
const snap=async(name)=>{await pg.evaluate(()=>{paused=true});await pg.waitForTimeout(250);await pg.screenshot({path:D+'X-'+name+'.png',clip});const g=await pg.evaluate(()=>[$('ch').style.getPropertyValue('--g'),P.mvs.toFixed(4)]);console.log(name,g);await pg.evaluate(()=>{paused=false})};
await pg.waitForTimeout(1500);await snap('1-still');
await pg.evaluate(()=>{k.w=1});await pg.waitForTimeout(900);await snap('2-walk');
await pg.evaluate(()=>{k.shift=1});await pg.waitForTimeout(900);await snap('3-sprint');
await pg.evaluate(()=>{jump=1});await pg.waitForFunction(()=>P.air>.3,null,{timeout:20000});await snap('4-jump');
await pg.evaluate(()=>{paused=true});await pg.waitForTimeout(250);await pg.screenshot({path:D+'X-jump-full.png'});await pg.evaluate(()=>{paused=false;k.w=0;k.shift=0});
await pg.waitForFunction(()=>P.on&&P.mvs<.0005,null,{timeout:30000});await pg.waitForTimeout(300);
await pg.evaluate(()=>{slide=1});await pg.waitForFunction(()=>P.cr,null,{timeout:10000});await pg.waitForTimeout(800);await snap('5-crouch');
await pg.evaluate(()=>{slide=1});await pg.waitForTimeout(500);
await pg.evaluate(()=>{firing=1});await pg.waitForTimeout(700);await snap('6-firing');await pg.evaluate(()=>{firing=0});
console.log('errors',JSON.stringify(errs));
// compose
const imgs=['1-still','2-walk','3-sprint','4-jump','5-crouch','6-firing'],lab=['Standing still','Walking','Sprinting','Jumping','Crouched','Holding fire'];
const p2=await ctx.newPage();await p2.setViewportSize({width:960,height:560});
await p2.setContent('<body style="margin:0;background:#1b1340;font:20px sans-serif;color:#fff;display:grid;grid-template-columns:repeat(3,300px);gap:16px;padding:16px">'+imgs.map((n,i)=>`<div><img src="data:image/png;base64,${fs.readFileSync(D+'X-'+n+'.png').toString('base64')}" style="width:300px;height:220px;display:block;border-radius:8px"><div style="padding:6px 2px">${lab[i]}</div></div>`).join('')+'</body>');
await p2.waitForTimeout(300);await p2.screenshot({path:D+'X-crosshair-states.png',fullPage:true});
await b.close()})();
