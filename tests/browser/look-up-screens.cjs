// Screenshots of looking up (built game in dist, served by vite preview on :4173).
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const pg=await b.newPage({viewport:{width:1180,height:820},deviceScaleFactor:1});
const errs=[];pg.on('pageerror',e=>errs.push('PAGEERR '+e.message));pg.on('console',m=>{if(m.type()=='error')errs.push(m.text())});
await pg.route('**fonts.googleapis.com**',r=>r.abort());
await pg.goto('http://localhost:4173/');
const D=process.env.SHOTS||'test-results/';
await pg.waitForFunction(()=>document.getElementById('load').style.display=='none',null,{timeout:120000});await pg.waitForTimeout(300);
await pg.click('#go');
await pg.waitForFunction(()=>document.getElementById('mload').style.display=='none',null,{timeout:120000});
await pg.evaluate(()=>{P.bus=0;P.drop=0;P.gl=0;P.g.remove(GL);P.x=STM.x+4;P.z=STM.z+6;P.y=th(P.x,P.z);P.vy=0;P.on=1;P.g.visible=true;P.yaw=2.6;P.pitch=0;iv[1]={w:'ar',r:3,mag:30};sel=1});
for(const [n,p] of [['U0-level',0],['U1-half-up',-.75],['U2-straight-up',-9]]){
  await pg.evaluate(p=>{P.pitch=Math.max(PMIN,p)},p);await pg.waitForTimeout(900);
  console.log(n,await pg.evaluate(()=>'pitch '+P.pitch.toFixed(2)+' cam above feet '+(C.position.y-P.y).toFixed(2)+' ground under cam '+(C.position.y-th(C.position.x,C.position.z)).toFixed(2)+' view dir y '+C.getWorldDirection(new THREE.Vector3()).y.toFixed(3)));
  await pg.screenshot({path:D+n+'.png'});}
// mouse: drag up a lot should stop at the limit
await pg.evaluate(()=>{P.pitch=0;for(let i=0;i<50;i++)dispatchEvent(new MouseEvent('mousemove',{movementY:-200}))});
console.log('after mouse (needs pointer lock, may be unchanged):',await pg.evaluate(()=>P.pitch.toFixed(2)));
console.log(errs.join('\n'));await b.close()})();
