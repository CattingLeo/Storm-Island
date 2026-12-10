const {chromium}=require('playwright');const fs=require('fs');const FILE=process.argv[2],PRE=process.argv[3]||'S';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const ctx=await b.newContext({viewport:{width:1180,height:820},deviceScaleFactor:1});const pg=await ctx.newPage();
const errs=[];pg.on('pageerror',e=>errs.push('PAGEERR '+e.message));pg.on('console',m=>{if(m.type()=='error')errs.push(m.text())});
await ctx.route('**/three.min.js',r=>r.fulfill({body:fs.readFileSync(__dirname+'/node_modules/three/build/three.min.js'),contentType:'text/javascript'}));
await ctx.route('**fonts.googleapis.com**',r=>r.abort());
const D='/tmp/claude-0/s/028643980534/scratchpad/shots/';
await pg.goto('file://'+FILE);await pg.waitForFunction(()=>document.getElementById('load').style.display=='none',null,{timeout:120000});
await pg.evaluate(()=>{SET.gq=2;applySet();MD=mdFor('solo');init();paused=false;run=1;$('start').style.display='none';document.body.classList.remove('lobby');P.bus=0;P.drop=0;P.gl=0;P.on=1;P.hp=1e9;BUS.visible=false;P.g.visible=true;for(const b of bots){b.bus=1;b.jt=1e9;b.g.visible=false}});
const at=async(name,x,z,yaw,pitch,wait,pre)=>{await pg.evaluate(([x,z,yaw,pitch])=>{P.x=x;P.z=z;P.y=gh(x,z,50);P.vy=0;P.yaw=yaw;P.pitch=pitch;paused=false},[x,z,yaw,pitch]);if(pre)await pg.evaluate(pre);await pg.waitForTimeout(wait||2500);await pg.screenshot({path:D+PRE+name})};
// 1. character next to a car, with a bot posing in front
const car=await pg.evaluate(()=>{const v=vehs.find(v=>Math.abs(v.x)<250&&Math.abs(v.z)<250);return[v.x,v.z,v.yaw]});
await at('1-character-car.png',car[0]+Math.cos(car[2])*3.2,car[1]-Math.sin(car[2])*3.2,car[2]+Math.PI/2+.5,.05,3000,()=>{const b=bots[0];b.a=true;b.g.visible=true;b.air=0;b.bus=0;b.jt=0;b.x=P.x-Math.sin(P.yaw)*4.5+Math.cos(P.yaw)*1.2;b.z=P.z-Math.cos(P.yaw)*4.5-Math.sin(P.yaw)*1.2;b.y=gh(b.x,b.z,50);b.hp=1e9;b.wp={w:'sar',r:3,mag:27};b.fire=99;b.lt=null;b.wt=99;b.wx=0;b.wz=0;b.g.position.set(b.x,b.y,b.z);b.g.rotation.y=P.yaw;const s=SK[5];dress(b.g,s,s.b)});
await pg.evaluate(()=>{const b=bots[0];b.bus=1;b.jt=1e9;b.g.visible=false});
// 2. rocks and trees
const rk=await pg.evaluate(()=>{let best=null,bn=0;for(const o of ob){const b=BX[o.bi];if(!b[7]||b[3]<3)continue;let n=0;for(const t of trees)if(Math.hypot(t[0]-o.x,t[1]-o.z)<25)n++;if(n>bn&&Math.abs(o.x)<400&&Math.abs(o.z)<400){bn=n;best=[o.x,o.z,b[3]]}}return best});
await at('2-rocks-trees.png',rk[0]+rk[2]/2+6,rk[1]+rk[2]/2+6,Math.PI/4,.12,3000);
// 3. new loot on the ground next to a chest
const ch=await pg.evaluate(()=>{const c=cs.find(c=>!c.o&&!c.rare&&c.g.position.y<3&&Math.abs(c.x)<250);return[c.x,c.z]});
await at('3-new-loot.png',ch[0],ch[1]+5.5,0,.32,3000,()=>{const c=cs.find(q=>Math.abs(q.x-P.x)<.1);const L=[{w:'sar',r:2},{w:'asr',r:3},{w:'ksg',r:4},{w:'slug',r:5},{w:'rsmg',r:1},{w:'fsr',r:3},{w:'dmr',r:2},{w:'psmg',r:1},{c:'stk',n:3},{c:'pad',n:2},{c:'wcl',n:1},{c:'keg',n:1},{c:'chili',n:2},{c:'bub',n:1}];L.forEach((it,i)=>{if(it.w)it.mag=WP[it.w].mag;const a=-Math.PI*.95+i/(L.length-1)*Math.PI*.9,r=i%2?2.4:3.4;spawn(P.x+Math.cos(a)*r,P.z-3+Math.sin(a)*r*.6,it)})});
// 4. items in use: bounce pad, shield bubble, shield barrel; hotbar with new things
const fl=await pg.evaluate(()=>{for(let n=0;n<4000;n++){const x=rnd(-250,250),z=rnd(-250,250);if(th(x,z)>.5&&th(x,z)<6&&!cellO(x,z).length){let f=1;for(let a=0;a<6.28;a+=.5)for(const r of[3,7,12])if(blk(x+Math.cos(a)*r,z+Math.sin(a)*r,th(x,z)))f=0;if(f)return[x,z]}}});
await at('4-items-hotbar.png',fl[0],fl[1]+9,0,.18,3500,'('+(()=>{iv=[{w:'pick'},{w:'sar',r:4,mag:27},{w:'ksg',r:5,mag:12},{w:'fsr',r:3,mag:5},{c:'pad',n:2},{c:'wcl',n:1}];sel=1;mkPad({x:fl0[0]-4,y:th(fl0[0]-4,fl0[1]),z:fl0[1]});mkBub({x:fl0[0]+3,y:th(fl0[0]+3,fl0[1]-2),z:fl0[1]-2});const k={x:P.x,z:P.z,yaw:P.yaw};P.x=fl0[0]+1.4;P.z=fl0[1]+5;P.yaw=0;mkKeg();P.x=k.x;P.z=k.z;P.yaw=k.yaw}).toString().replace(/fl0/g,JSON.stringify(fl))+')()');
// 5. final circle: player inside (camera inside), then at the edge (camera in the storm -> tint)
await pg.evaluate(()=>{tm=5000;const s=storm(tm);window.__s=s});
const s=await pg.evaluate(()=>[__s.x,__s.z,__s.r]);
await at('5-final-circle-inside.png',s[0],s[1],0,.15,2500,()=>{itClear();iv=[{w:'pick'},{w:'sn',r:2,mag:4},null,null,null,null];sel=1});
await at('6-final-circle-camera-in-storm.png',s[0],s[1]+s[2]-1.5,0,.15,2500);
// 7. loot info in match settings
const li=await pg.evaluate(()=>lootInfo());fs.writeFileSync(D+PRE+'-lootinfo.html',li);
console.log(JSON.stringify({car,rk,ch,fl,s}),'errors:',errs.length?errs.join(' | '):'none');await b.close()})();
