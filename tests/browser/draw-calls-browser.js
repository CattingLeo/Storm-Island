const {chromium}=require('playwright');const fs=require('fs');const FILE=process.argv[2];
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const ctx=await b.newContext({viewport:{width:1024,height:700},deviceScaleFactor:1});const pg=await ctx.newPage();
await ctx.route('**/three.min.js',r=>r.fulfill({body:fs.readFileSync(__dirname+'/node_modules/three/build/three.min.js'),contentType:'text/javascript'}));await ctx.route('**fonts.googleapis.com**',r=>r.abort());
await pg.goto('file://'+FILE);await pg.waitForFunction(()=>document.getElementById('load').style.display=='none',null,{timeout:120000});
await pg.evaluate(()=>{SET.gq=2;applySet();MD=mdFor('solo');init();paused=false;run=1;$('start').style.display='none';document.body.classList.remove('lobby');P.bus=0;P.drop=0;P.gl=0;P.on=1;P.hp=1e9;BUS.visible=false});
for(const [x,z] of[[10,30],[350,300]]){await pg.evaluate(([x,z])=>{P.x=x;P.z=z;P.y=gh(x,z,60);P.yaw=.7},[x,z]);await pg.waitForTimeout(3000);
console.log(await pg.evaluate(()=>{const fr=new THREE.Frustum().setFromProjectionMatrix(new THREE.Matrix4().multiplyMatrices(C.projectionMatrix,C.matrixWorldInverse));const cat={};
const cnt=(o,k)=>{let n=0;o.traverseVisible(m=>{if(m.isMesh||m.isPoints||m.isLine){m.updateMatrixWorld();if(m.frustumCulled===false||(m.geometry.boundingSphere||m.geometry.computeBoundingSphere(),fr.intersectsSphere(m.geometry.boundingSphere.clone().applyMatrix4(m.matrixWorld))))n++}});cat[k]=(cat[k]||0)+n};
const known=new Map();pk.forEach(p=>known.set(p.g,'items'));cs.forEach(c=>known.set(c.g,'chests'));bots.forEach(b=>known.set(b.g,'bots'));vehs.forEach(v=>known.set(v.g,'cars'));bl.forEach(q=>known.set(q.m,'bullets'));
for(const o of S.children)cnt(o,known.get(o)||(o.isInstancedMesh?'instanced':o.type));
return 'at '+Math.round(P.x)+','+Math.round(P.z)+' visible draws by kind '+JSON.stringify(cat)+' | items total '+pk.length+' bots alive '+bots.filter(b=>b.a).length}))}
await b.close()})();
