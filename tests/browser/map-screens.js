const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const ctx=await b.newContext({viewport:{width:1180,height:820},deviceScaleFactor:1});const pg=await ctx.newPage();
const errs=[];pg.on('pageerror',e=>errs.push('PAGEERR '+e.message));pg.on('console',m=>{if(m.type()=='error')errs.push(m.text())});
await ctx.route('**/three.min.js',r=>r.fulfill({body:fs.readFileSync(__dirname+'/node_modules/three/build/three.min.js'),contentType:'text/javascript'}));
await ctx.route('**fonts.googleapis.com**',r=>r.abort());
const D='/tmp/claude-0/s/028643980534/scratchpad/shots/';
await pg.goto('file:///home/user/storm-island-project/game/storm-island.html');await pg.waitForFunction(()=>document.getElementById('load').style.display=='none',null,{timeout:120000});
await pg.evaluate(()=>{SET.gq=2;applySet();MD=mdFor('solo');init();paused=false;run=1;$('start').style.display='none';document.body.classList.remove('lobby');P.bus=0;P.drop=0;P.gl=0;P.on=1;P.hp=1e9;BUS.visible=false});
// 1. location label + city street view
await pg.evaluate(()=>{P.x=14;P.z=40;P.y=0;P.yaw=0;P.pitch=.05});await pg.waitForTimeout(2500);await pg.screenshot({path:D+'M3-city-street.png'});
console.log('label:',await pg.evaluate(()=>document.getElementById('loc').textContent));
// 2. big map
await pg.evaluate(()=>{toggleMap()});await pg.waitForTimeout(800);await pg.screenshot({path:D+'M4-big-map.png'});await pg.evaluate(()=>{toggleMap()});
// aerial shots with the game paused and the HUD hidden
await pg.addStyleTag({content:'body.shot > *:not(canvas){visibility:hidden!important}'});
const aerial=async(name,cx,cz,dist,h,ang)=>{await pg.evaluate(([cx,cz,dist,h,ang])=>{P.x=cx+Math.cos(ang)*dist*.6;P.z=cz+Math.sin(ang)*dist*.6;P.y=th(P.x,P.z);paused=false},[cx,cz,dist,h,ang]);await pg.waitForTimeout(1200);
 await pg.evaluate(([cx,cz,dist,h,ang])=>{paused=true;document.body.classList.add('shot');const y=th(cx,cz);C.fov=55;C.updateProjectionMatrix();C.position.set(cx+Math.cos(ang)*dist,y+h,cz+Math.sin(ang)*dist);C.lookAt(cx,y+2,cz);R.render(S,C)},[cx,cz,dist,h,ang]);await pg.waitForTimeout(700);await pg.screenshot({path:D+name});await pg.evaluate(()=>document.body.classList.remove('shot'))};
await aerial('A1-neon-heights.png',0,0,95,60,.75);
const sp=await pg.evaluate(()=>SPEC.map(s=>[s.k,s.x,s.z]).concat(LOC.filter(l=>/Harbor|Pump|Pit/.test(l.n)).map(l=>[l.n,l.x,l.z])));console.log(JSON.stringify(sp));
await aerial('A2-rustworks.png',sp[1][1],sp[1][2],62,34,2.2);
await aerial('A3-stonewatch-keep.png',sp[2][1],sp[2][2],62,36,1.1);
await aerial('A4-beacon-point.png',sp[3][1],sp[3][2],48,20,-.6);
await aerial('A5-gull-harbor.png',sp[4][1],sp[4][2],55,30,0.4);
await aerial('A6-gas-station.png',sp[5][1],sp[5][2],34,18,1.0);
// a road between towns at player level
await pg.evaluate(()=>{const s=RDS.find(s=>!s[5]&&Math.hypot(s[2]-s[0],s[3]-s[1])>150);const t=.4,x=s[0]+(s[2]-s[0])*t,z=s[1]+(s[3]-s[1])*t;P.x=x;P.z=z;P.y=th(x,z);P.yaw=Math.atan2(-(s[2]-s[0]),-(s[3]-s[1]));P.pitch=.08;paused=false});await pg.waitForTimeout(2500);await pg.screenshot({path:D+'M5-road.png'});
console.log(errs.join('\n')||'no page errors');await b.close()})();
