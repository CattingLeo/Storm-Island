const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({args:['--autoplay-policy=user-gesture-required','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
for(const F of process.argv.slice(2)){
const ctx=await b.newContext({viewport:{width:1180,height:820},hasTouch:true,isMobile:true,deviceScaleFactor:1});const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push('PAGEERR '+e.message));
await ctx.addInitScript(()=>{window.__n={osc:0,buf:0};const A=window.AudioContext;const o=A.prototype.createOscillator,s=A.prototype.createBufferSource;A.prototype.createOscillator=function(){window.__n.osc++;return o.call(this)};A.prototype.createBufferSource=function(){window.__n.buf++;return s.call(this)}});
await ctx.route('**/three.min.js',r=>r.fulfill({body:fs.readFileSync(__dirname+'/node_modules/three/build/three.min.js'),contentType:'text/javascript'}));await ctx.route('**fonts.googleapis.com**',r=>r.abort());
await pg.goto('file://'+F);await pg.waitForFunction(()=>document.getElementById('load').style.display=='none',null,{timeout:120000});
const st=()=>pg.evaluate(()=>AC2?AC2.state:'no audio yet');
console.log('==',F.split('/').pop());console.log(' before any tap:',await st());
await pg.touchscreen.tap(700,300);await pg.waitForTimeout(600);console.log(' after one finger tap on the screen:',await st());
const r=await pg.evaluate(async()=>{const n0={...window.__n};snd('shot');snd('boom');snd('hit');await new Promise(r=>setTimeout(r,300));return {made:{osc:window.__n.osc-n0.osc,noise:window.__n.buf-n0.buf},time:AC2&&AC2.currentTime.toFixed(2),music:MU.on}});
console.log(' sounds after the tap:',JSON.stringify(r));
await pg.mouse.click(700,300);await pg.waitForTimeout(400);console.log(' after a mouse click too:',await st());
console.log(' errors',JSON.stringify(errs));await ctx.close()}
await b.close()})();
