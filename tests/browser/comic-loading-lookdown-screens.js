const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const pg=await b.newPage({viewport:{width:1180,height:820},deviceScaleFactor:1});
const errs=[];pg.on('pageerror',e=>errs.push('PAGEERR '+e.message));pg.on('console',m=>{if(m.type()=='error')errs.push(m.text())});
await pg.route('**/three.min.js',r=>r.fulfill({body:fs.readFileSync('/tmp/claude-0/s/028643980534/scratchpad/p/node_modules/three/build/three.min.js'),contentType:'text/javascript'}));
await pg.route('**fonts.googleapis.com**',r=>r.abort());
await pg.goto('file:///home/user/storm-island-project/game/storm-island.html');
const D='/tmp/claude-0/s/028643980534/scratchpad/shots/';
await pg.waitForFunction(()=>document.getElementById('load').style.display=='none',null,{timeout:120000});await pg.waitForTimeout(300);
await pg.evaluate(()=>{SET.skin=+(window.SKIN||22);SET.mode='squads';applySkin();lobbyUI()});
await pg.click('#go');await pg.waitForTimeout(450);await pg.screenshot({path:D+'M1-comic-loading.png'});await pg.evaluate(()=>{SET.skin=18;});
await pg.waitForFunction(()=>document.getElementById('mload').style.display=='none',null,{timeout:120000});
console.log('after load: run',await pg.evaluate(()=>run+' paused '+paused+' bus '+P.bus+' HR '+(HR===null)));
// crouch screenshot
await pg.evaluate(()=>{SET.gq=0;applySet();const h=HS.find(q=>!q[2]);P.bus=0;P.drop=0;P.gl=0;P.g.remove(GL);P.x=h[0]+3;P.z=h[1]+30;P.y=th(P.x,P.z);P.vy=0;P.on=1;P.g.visible=true;P.yaw=2.6;P.pitch=.1;iv[1]={w:'ar',r:3,mag:30};sel=1});
await pg.waitForTimeout(600);await pg.evaluate(()=>{for(let i=0;i<400;i++)window.dispatchEvent(new KeyboardEvent('keydown',{code:'ArrowDown'}));});await pg.evaluate(()=>{P.pitch=PMAX});await pg.waitForTimeout(900);console.log('pitch',await pg.evaluate(()=>P.pitch+' cam y-P.y '+(C.position.y-P.y).toFixed(2)+' camdir y '+C.getWorldDirection(new THREE.Vector3()).y.toFixed(3)));await pg.screenshot({path:D+'M2-look-down.png'});
console.log(errs.join('\n'));await b.close()})();
