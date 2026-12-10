const {chromium}=require('playwright');const fs=require('fs');const FILE=process.argv[2],PRE=process.argv[3]||'B';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const D='/tmp/claude-0/s/028643980534/scratchpad/shots/';fs.mkdirSync(D,{recursive:true});
const page=async(w,h)=>{const ctx=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:1});const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push('PAGEERR '+e.message));pg.on('console',m=>{if(m.type()=='error')errs.push(m.text())});
await ctx.route('**/three.min.js',r=>r.fulfill({body:fs.readFileSync(__dirname+'/node_modules/three/build/three.min.js'),contentType:'text/javascript'}));await ctx.route('**fonts.googleapis.com**',r=>r.abort());
await pg.goto('file://'+FILE);await pg.waitForFunction(()=>document.getElementById('load').style.display=='none',null,{timeout:120000});pg.errs=errs;return pg};
// ---- lobby, tablet size
let pg=await page(1180,820);
await pg.evaluate(()=>{SET.gq=2;applySet();SET.bp=null;bpS().xp=14200;menu('pass')});await pg.waitForTimeout(1500);
await pg.screenshot({path:D+PRE+'1-pass-tab.png'});
await pg.click('[data-bpt="15"]');await pg.waitForTimeout(1500);await pg.screenshot({path:D+PRE+'2-pass-preview-outfit.png'});
await pg.evaluate(()=>{const t=document.getElementById('bpr');t.scrollLeft=t.scrollWidth});await pg.waitForTimeout(300);await pg.click('[data-bpt="50"]');await pg.waitForTimeout(1500);await pg.screenshot({path:D+PRE+'3-pass-tier50.png'});
await pg.click('[data-bpt="26"]');await pg.waitForTimeout(1200);await pg.screenshot({path:D+PRE+'4-pass-emote.png'});
await pg.click('[data-bpt="43"]');await pg.waitForTimeout(1500);await pg.screenshot({path:D+PRE+'5-pass-backbling.png'});
await pg.click('[data-bpt="45"]');await pg.waitForTimeout(1500);await pg.screenshot({path:D+PRE+'6-pass-pickaxe.png'});
await pg.click('[data-bpt="44"]');await pg.waitForTimeout(1500);await pg.screenshot({path:D+PRE+'7-pass-glider.png'});
await pg.evaluate(()=>{const p=document.getElementById('mp');p.scrollTop=p.scrollHeight});await pg.waitForTimeout(400);await pg.screenshot({path:D+PRE+'8-pass-quests.png'});
await pg.evaluate(()=>menu('locker'));await pg.waitForTimeout(800);await pg.evaluate(()=>{const p=document.getElementById('mp');p.scrollTop=p.scrollHeight});await pg.waitForTimeout(300);await pg.screenshot({path:D+PRE+'9-locker.png'});
// ---- in game
await pg.evaluate(()=>{menu('play');MD=mdFor('solo');init();paused=false;run=1;$('start').style.display='none';document.body.classList.remove('lobby');P.bus=0;P.drop=0;P.gl=0;P.on=1;BUS.visible=false;P.g.visible=true;for(const b of bots){b.bus=1;b.jt=1e9;b.g.visible=false}
 let f=null;for(let n=0;n<4000&&!f;n++){const x=rnd(-200,200),z=rnd(-200,200);if(th(x,z)>.5&&th(x,z)<6&&!cellO(x,z).length&&!blk(x,z,th(x,z))){let ok=1;for(let a=0;a<6.28;a+=.5)for(const r of[3,7])if(blk(x+Math.cos(a)*r,z+Math.sin(a)*r,th(x,z)))ok=0;if(ok)f=[x,z]}}P.x=f[0];P.z=f[1];P.y=th(P.x,P.z);P.vy=0;P.yaw=0;P.pitch=.12;window.SPOT=f});
const side=async(name,dx,dz,dy)=>{await pg.evaluate(([dx,dz,dy])=>{paused=true;C.position.set(P.x+dx,P.y+dy,P.z+dz);C.lookAt(P.x,P.y+1.3,P.z);C.fov=50;C.updateProjectionMatrix()},[dx,dz,dy]);await pg.waitForTimeout(500);await pg.screenshot({path:D+PRE+name});await pg.evaluate(()=>{paused=false})};
// jug drinking
await pg.evaluate(()=>{P.hp=30;P.sh=0;iv[2]={c:'chug',n:1};sel=2;firing=1;setTimeout(()=>firing=0,100)});await pg.waitForTimeout(3200);await pg.screenshot({path:D+PRE+'10-jug-ring.png'});
await side('11-jug-drinking-side.png',2.6,-2.2,1.9);
await pg.waitForTimeout(8000);await pg.evaluate(()=>console.log('after jug',P.hp,P.sh));
// pickaxe and wrapped gun
await pg.evaluate(()=>{SET.pk=4;sel=0});await pg.waitForTimeout(600);await side('12-pickaxe-in-hand.png',2.2,-2.4,1.8);
await pg.evaluate(()=>{SET.wr=6;iv[1]={w:'sar',r:4,mag:27};sel=1});await pg.waitForTimeout(600);await side('13-wrapped-gun.png',2.2,-2.4,1.7);
// instant bullet tracers at a target
await pg.evaluate(()=>{SET.wr=0;const t=bots[0];t.bus=0;t.jt=0;t.a=true;t.g.visible=true;t.air=0;t.x=P.x;t.z=P.z-25;t.y=th(t.x,t.z);t.hp=1e9;t.wp=null;t.fire=99;t.rx=99;t.g.position.set(t.x,t.y,t.z);P.yaw=0;P.pitch=.05;iv[1]={w:'ar',r:3,mag:30};sel=1;am.m=200});
await pg.evaluate(()=>{firing=1});await pg.waitForTimeout(450);await pg.screenshot({path:D+PRE+'14-ar-tracers.png'});await pg.evaluate(()=>{firing=0});
await pg.evaluate(()=>{const t=bots[0];t.bus=1;t.jt=1e9;t.g.visible=false});
// emote in game
await pg.evaluate(()=>{SET.em=0;sel=0;emote()});await pg.waitForTimeout(900);await side('15-emote-ingame.png',0,-4.5,1.8);
// fall from high: 1 hp
await pg.evaluate(()=>{P.em=null;emReset(P.g);P.hp=100;P.sh=0;P.y+=70;P.on=0;P.vy=0;P.sw=0});await pg.waitForFunction(()=>P.on&&P.hp<100,null,{timeout:60000});await pg.waitForTimeout(700);await pg.screenshot({path:D+PRE+'16-fall-1hp.png'});
await pg.evaluate(()=>console.log('after fall hp',P.hp));
// end screen
await pg.evaluate(()=>{kills=3;MQ.ch=4;MQ.ci=3;bpS().xp=14900;MQ.t0=bpTier();end(0)});await pg.waitForTimeout(800);await pg.screenshot({path:D+PRE+'17-end-screen.png'});
console.log('tablet errors',JSON.stringify(pg.errs));
// ---- phone landscape lobby
pg=await page(844,390);await pg.evaluate(()=>{SET.bp=null;bpS().xp=3300;menu('pass')});await pg.waitForTimeout(1500);await pg.screenshot({path:D+PRE+'18-phone-pass.png'});
await pg.evaluate(()=>{const p=document.getElementById('mp');p.scrollTop=400});await pg.waitForTimeout(300);await pg.screenshot({path:D+PRE+'19-phone-pass-scrolled.png'});
console.log('phone errors',JSON.stringify(pg.errs));
await b.close()})();
