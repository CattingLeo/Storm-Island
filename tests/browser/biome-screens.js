const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const ctx=await b.newContext({viewport:{width:1180,height:820},deviceScaleFactor:1});const pg=await ctx.newPage();
const errs=[];pg.on('pageerror',e=>errs.push('PAGEERR '+e.message));pg.on('console',m=>{if(m.type()=='error')errs.push(m.text())});
await ctx.route('**/three.min.js',r=>r.fulfill({body:fs.readFileSync(__dirname+'/node_modules/three/build/three.min.js'),contentType:'text/javascript'}));
await ctx.route('**fonts.googleapis.com**',r=>r.abort());
const D='/tmp/claude-0/s/028643980534/scratchpad/shots/';
await pg.goto('file:///home/user/storm-island-project/game/storm-island.html');await pg.waitForFunction(()=>document.getElementById('load').style.display=='none',null,{timeout:120000});
await pg.evaluate(()=>{SET.gq=2;applySet();MD=mdFor('solo');init();paused=false;run=1;$('start').style.display='none';document.body.classList.remove('lobby');P.bus=0;P.drop=0;P.gl=0;P.on=1;P.hp=1e9;BUS.visible=false});
const info=await pg.evaluate(()=>{const o={};for(const l of LOC){const b=bioAt(l.x,l.z);if(!l.sp&&!o[b])o[b]=[l.n,l.x,l.z]}const mesa=ob.find(q=>q.col==0xd9844e);o.mesa=mesa&&[mesa.x,mesa.z];o.ice=FZ[0];o.pond=HI.find(h=>h.sw);return o});console.log(JSON.stringify(info));
const ground=async(name,x,z,yaw,wait)=>{await pg.evaluate(([x,z,yaw])=>{P.x=x;P.z=z;P.y=gh(x,z,50);P.vy=0;P.yaw=yaw;P.pitch=.12;paused=false},[x,z,yaw]);await pg.waitForTimeout(wait||3000);await pg.screenshot({path:D+name})};
// big map
await pg.evaluate(()=>{P.x=-60;P.z=40;P.y=th(P.x,P.z)});await pg.waitForTimeout(600);await pg.evaluate(()=>{toggleMap()});await pg.waitForTimeout(800);await pg.screenshot({path:D+'B0-big-map-biomes.png'});await pg.evaluate(()=>{toggleMap()});
await ground('B1-frostlands-ground.png',info[1][1]+30,info[1][2]+30,.8);
await ground('B2-dunes-ground.png',info.mesa[0]-30,info.mesa[1]-30,-2.4+Math.PI/2*0,3000);
await ground('B3-ember-woods-ground.png',info[3][1]+25,info[3][2]-25,2.3);
await ground('B4-marsh-ground.png',info.pond[0]+info.pond[2]*.9+6,info.pond[1],Math.PI/2);
await ground('B5-frozen-lake.png',info.ice[0]+info.ice[2]*.5,info.ice[1],-Math.PI/2);
await pg.addStyleTag({content:'body.shot > *:not(canvas){visibility:hidden!important}'});
const aerial=async(name,cx,cz,dist,h,ang)=>{await pg.evaluate(([cx,cz,dist,h,ang])=>{P.x=cx+Math.cos(ang)*dist*.6;P.z=cz+Math.sin(ang)*dist*.6;P.y=gh(P.x,P.z,60);paused=false},[cx,cz,dist,h,ang]);await pg.waitForTimeout(1500);
 await pg.evaluate(([cx,cz,dist,h,ang])=>{paused=true;document.body.classList.add('shot');const y=th(cx,cz);C.fov=55;C.updateProjectionMatrix();C.position.set(cx+Math.cos(ang)*dist,y+h,cz+Math.sin(ang)*dist);C.lookAt(cx,y+2,cz);R.render(S,C)},[cx,cz,dist,h,ang]);await pg.waitForTimeout(700);await pg.screenshot({path:D+name});await pg.evaluate(()=>{document.body.classList.remove('shot');C.fov=SET.fov||70;C.updateProjectionMatrix()})};
await aerial('C1-frostlands.png',info[1][1],info[1][2],80,45,.6);
await aerial('C2-sunscorch-dunes.png',info.mesa[0],info.mesa[1],90,45,2.4);
await aerial('C3-ember-woods.png',info[3][1],info[3][2],80,45,-.8);
await aerial('C4-murkwater-marsh.png',info.pond[0],info.pond[1],70,40,.3);

console.log(errs.join('\n')||'no page errors');await b.close()})();
