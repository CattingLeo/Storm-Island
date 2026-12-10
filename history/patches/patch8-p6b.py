exec(open('/tmp/claude-0/s/028643980534/scratchpad/patches/pp.py').read())
def span(a0,b0,new):
    global s
    a=s.index(a0);b=s.index(b0,a)
    s=s[:a]+new+s[b:]
rep("<script>\nconst T=THREE,","<script>\nif(!window.THREE){document.getElementById('ltx').textContent='Could not load the 3D engine. Check your internet connection and reload.';throw new Error('three.js missing')}\nconst T=THREE,")
rep("SET={sens:1,fov:70,gfx:1,","SET={sens:1,fov:70,gfx:1,gq:3,as:0,zb:0,xp:0,ts:0,")
rep("function save(){try{localStorage.ssSet=JSON.stringify(SET)}catch(e){}}","""let DB=null,DBOK=0,dbBusy=0,dbDirty=0,GRS=null;
function saveLocal(){try{localStorage.ssSet=JSON.stringify(SET)}catch(e){}}
function save(){SET.ts=Date.now();saveLocal();clearTimeout(save.t);save.t=setTimeout(cloudSave,1200)}
function cloudSave(){if(!DB)return;if(dbBusy){dbDirty=1;return}dbBusy=1;dbDirty=0;Promise.resolve().then(()=>DB.set({set:JSON.stringify(SET),v:1})).catch(()=>{}).then(()=>{dbBusy=0;if(dbDirty)setTimeout(cloudSave,1500)})}
async function cloudInit(){try{if(!window.claude||!claude.use)return;const db=await claude.use('db'),u=db&&await claude.use('user');if(!db||!u)return;const id=await u.id();if(!id)return;const ref=db.collection('data/users/'+id).doc('save');let sn=null;for(let i=0;i<3&&!sn;i++){try{sn=await Promise.race([ref.get(),new Promise((_,j)=>setTimeout(()=>j(0),10000))])}catch(e){}}if(!sn)return;DB=ref;DBOK=1;
let o=null;if(sn.exists){try{const d=sn.data();o=d&&d.set?JSON.parse(d.set):null}catch(e){}}if(o&&(o.ts||0)>(SET.ts||0)){Object.assign(SET,o);KB=Object.assign({},DK,SET.keys);saveLocal();applySet();if(P)applySkin();if(!run&&!HE)menu(curTab)}else if((SET.ts||0)>((o&&o.ts)||0))cloudSave();if(!run)lobbyUI()}catch(e){}}
function svText(){return DBOK?'Progress, outfits and settings are saved to your account':'Progress, outfits and settings are saved on this device'}
function gfxApply(){const q=Math.max(0,Math.min(3,SET.gq??3)),dpr=devicePixelRatio||1;R.setPixelRatio(Math.min(dpr,[.75,1,1.5,2][q]));S.fog.near=[110,130,170,230][q];S.fog.far=[380,520,720,980][q];const ms=[512,1024,2048,4096][q];if(sun.shadow.mapSize.x!==ms){sun.shadow.mapSize.set(ms,ms);if(sun.shadow.map){sun.shadow.map.dispose();sun.shadow.map=null}}const ex=[50,62,80,95][q],sc=sun.shadow.camera;if(sc.right!==ex){sc.left=sc.bottom=-ex;sc.right=sc.top=ex;sc.updateProjectionMatrix()}if(GRS)GRS.visible=q>0;return !!SET.sh&&q>0}""")
rep("R.setPixelRatio(+SET.gfx);rs();if(applySet.sh!==SET.sh){applySet.sh=SET.sh;R.shadowMap.enabled=!!SET.sh;sun.castShadow=!!SET.sh;",
    "const shq=gfxApply();rs();if(applySet.sh!==shq){applySet.sh=shq;R.shadowMap.enabled=shq;sun.castShadow=shq;")
rep("KB=Object.assign({},DK,SET.keys);applySet()}","if(!MODES[SET.mode])SET.mode='solo';KB=Object.assign({},DK,SET.keys);applySet()}")
span("else{p.innerHTML=[['sens','Look sensitivity'","\n$('mp').addEventListener('click',e=>{const t=e.target.closest('[data-m]",
"""else{p.innerHTML=[['sens','Look sensitivity',.4,2,.1],['fov','Field of view',60,95,1]].map(a=>`<label>${a[1]} <output>${SET[a[0]]}</output><input type="range" data-k="${a[0]}" min="${a[2]}" max="${a[3]}" step="${a[4]}" value="${SET[a[0]]}"></label>`).join('')+'<label>Graphics <select data-k="gq"><option value="0">Low</option><option value="1">Medium</option><option value="2">High</option><option value="3">Ultra</option></select></label><label>Shadows <input type="checkbox" data-k="sh"'+(SET.sh?' checked':'')+'></label><label>Auto sprint <input type="checkbox" data-k="as"'+(SET.as?' checked':'')+'></label><label>Damage numbers <input type="checkbox" data-k="dn"'+(SET.dn?' checked':'')+'></label><label>Bot difficulty <select data-k="diff"><option value="0">Easy</option><option value="1">Normal</option><option value="2">Hard</option></select></label><label>Sound <input type="checkbox" data-k="snd"'+(SET.snd?' checked':'')+'></label><div class="rw"><span style="font-size:15px;opacity:.8">'+svText()+'</span></div>';const ss=p.querySelectorAll('select');if(ss[0])ss[0].value=SET.gq??3;if(ss[1])ss[1].value=SET.diff}}""")
rep("$('mp').addEventListener('input',e=>{const k=e.target.dataset.k;","const onSet=e=>{const k=e.target.dataset.k;")
rep("if(o)o.textContent=SET[k];save();applySet()});","if(o)o.textContent=SET[k];save();applySet()};$('mp').addEventListener('input',onSet);$('mp').addEventListener('change',onSet);")
rep("'<div class=\"rw\"><b>Career (saved on this device)</b><span>Matches '","'<div class=\"rw\"><b>Career</b><span>Level '+(1+Math.floor((SET.xp||0)/1000))+' · Matches '")
rep("Pirate tokens '+(SET.tok||0)+'</span></div>')}}","Pirate tokens '+(SET.tok||0)+'</span></div>')}lobbyUI()}")
rep("addEventListener('pagehide',save);document.addEventListener('visibilitychange',save);","addEventListener('pagehide',()=>{save();cloudSave()});document.addEventListener('visibilitychange',()=>{if(document.hidden){save();cloudSave()}});")
rep("if(w)q.w++;if(!q.b||n<q.b)q.b=n;save()}","if(w)q.w++;if(!q.b||n<q.b)q.b=n;end.xp=kills*100+Math.max(0,MD.bots+1-n)*4+(w?600:0)+Math.round(tm/2);SET.xp=(SET.xp||0)+end.xp;save()}")
rep("'% accuracy.'}","'% accuracy.';$('es').textContent+='  +'+end.xp+' XP'}")
# lobby stage + loop
rep("let last=performance.now();(function loop(n){requestAnimationFrame(loop);const dt=Math.min((n-last)/1000,.05);last=n;if(run&&!paused)upd(dt);else if(P&&!run){const gy=th(P.x,P.z);P.g.visible=true;P.g.position.set(P.x,gy,P.z);P.g.rotation.y+=.012;P.g.rotation.x=0;C.position.set(P.x,gy+1.9,P.z+4.2);C.lookAt(P.x,gy+1.3,P.z);SKY.position.copy(C.position)}R.render(S,C)})(last);",
"""const STG={x:0,y:320,z:0},STGM=new T.Group();let LBM=[],tmL=0;
{const pl=new T.Mesh(new T.CylinderGeometry(2.6,2.9,.5,40),new T.MeshLambertMaterial({color:0x3b2a8a})),top=new T.Mesh(new T.CylinderGeometry(2.45,2.45,.06,40),new T.MeshLambertMaterial({color:0x6b4bff,emissive:0x2a1a80})),ring=new T.Mesh(new T.TorusGeometry(2.7,.07,8,48),new T.MeshBasicMaterial({color:0xffd23f}));pl.position.y=-.27;top.position.y=-.02;ring.rotation.x=Math.PI/2;ring.position.y=-.02;pl.receiveShadow=top.receiveShadow=true;STGM.add(pl,top,ring);for(let i=0;i<16;i++){const c=new T.Mesh(new T.SphereGeometry(rnd(.05,.12),6,5),new T.MeshBasicMaterial({color:[0xffd23f,0x7b3cff,0x46b6ff][i%3]}));c.position.set(rnd(-6,6),rnd(.5,5),rnd(-7,-1.5));STGM.add(c)}STGM.position.set(STG.x,STG.y,STG.z);S.add(STGM)}
function lobbyCam(){if(!LBM.length)for(let i=0;i<3;i++){const g=mk(0x2f7bff);addHat(g,1+i,[0xffd23f,0x57e389,0xff7ad9][i]);LBM.push(g)}
const m=MODES[SET.mode]||MODES.solo,w=innerWidth/innerHeight>1.15;STGM.visible=true;STGM.rotation.y=tmL*.05;P.g.visible=true;P.g.position.set(STG.x,STG.y,STG.z);P.g.rotation.x=0;P.g.rotation.y+=.006;
LBM.forEach((g,i)=>{g.visible=i<m.ts-1;g.position.set(STG.x+[-1.7,1.7,0][i],STG.y,STG.z-[.9,.9,1.8][i]);g.rotation.set(0,Math.sin(tmL*.6+i)*.4,0)});
const ox=w?-1.8:0;if(C.fov!==50){C.fov=50;C.updateProjectionMatrix()}C.position.set(STG.x+ox,STG.y+1.7,STG.z+6.4);C.lookAt(STG.x+ox,STG.y+1.1,STG.z);SKY.position.copy(C.position);sun.position.set(STG.x+30,STG.y+60,STG.z+40);sun.target.position.set(STG.x,STG.y,STG.z)}
function lobbyUI(){const m=MODES[SET.mode]||MODES.solo,lv=1+Math.floor((SET.xp||0)/1000);$('mname').textContent=m.n;$('mpl').textContent=(m.bots+1)+' players'+(m.ts>1?' · teams of '+m.ts:' · solo');$('mdesc').textContent=m.d;document.querySelectorAll('#bzb button').forEach(b=>b.classList.toggle('on',+b.dataset.zb==(SET.zb?1:0)));$('lvn').textContent='Level '+lv;$('lvb').style.width=((SET.xp||0)%1000)/10+'%';
$('party').innerHTML='<div class="me"><span>You</span><em>Level '+lv+'</em></div>'+(m.ts>1?['Ace','Bolt','Nova'].slice(0,m.ts-1).map(n=>'<div><span>'+n+'</span><em>bot teammate</em></div>').join(''):'');$('sv').textContent=svText()}
$('bzb').onclick=e=>{const b=e.target.closest('[data-zb]');if(!b)return;SET.zb=+b.dataset.zb;save();lobbyUI()};
$('unst').onclick=()=>{setPause(0);if(P.veh)exitCar();if(!P.bus&&!P.drop&&!P.wait){unstick(P);feed('Moved you to a free spot')}};
let last=performance.now();(function loop(n){requestAnimationFrame(loop);const dt=Math.min((n-last)/1000,.05);last=n;tmL+=dt;const lb=!run&&!HE;if(lb!==loop.lb){loop.lb=lb;document.body.classList.toggle('lobby',lb)}if(run){if(STGM.visible){STGM.visible=false;LBM.forEach(g=>g.visible=false)}if(!paused)upd(dt)}else if(P)lobbyCam();if(P)R.render(S,C)})(last);""")
rep("""loadSet();genWorld();init();run=0;menu('play');
$('go').onclick=()=>{MD=MODES[SET.mode]||MODES.solo;$('start').style.display='none';init()};
$('again').onclick=()=>{$('end').style.display='none';init()};$('mn').onclick=()=>{$('end').style.display='none';$('start').style.display='flex';run=0};""",
"""const TIPS=['Tap Use once to drink a potion. Switching slots cancels it.','Rare chests glow blue and drop better loot.','Hit walls, rocks, trees and cars with the pickaxe to collect materials.','Cars have 700 health. Jump out before yours explodes!','The storm hurts more every time it closes, once every second.','Shield Potions give 65 shield and Small Shield Potions 20, up to 100.','Zero Build turns building off for you and the bots.','In Reload you drop back in from the sky twice per match, until the endgame.','Stuck? Pause and tap Unstuck.','Building costs 5 materials: Wood, Stone or Metal.','The Jug heals 10 at a time until your health and shield are full.'];
function setLoad(p,t){$('lbar').style.width=Math.round(p*100)+'%';if(t)$('ltx').textContent=t}
function loading(t,fn){const L=$('load');L.style.display='flex';$('ltip').textContent='Tip: '+TIPS[Math.random()*TIPS.length|0];setLoad(.08,t);let p=.08;const st=()=>{p+=.22;setLoad(Math.min(.9,p));if(p<.7)setTimeout(st,110);else{fn();setLoad(1);setTimeout(()=>L.style.display='none',260)}};setTimeout(st,90)}
$('ltip').textContent='Tip: '+TIPS[Math.random()*TIPS.length|0];loadSet();setLoad(.12,'Building the island...');
setTimeout(()=>{genWorld();applySet();setLoad(.8,'Placing loot and players...');setTimeout(()=>{MD=MODES[SET.mode]||MODES.solo;init();run=0;menu('play');setLoad(1,'Ready!');setTimeout(()=>$('load').style.display='none',350);cloudInit()},40)},60);
$('go').onclick=()=>{MD=MODES[SET.mode]||MODES.solo;$('start').style.display='none';loading('Loading '+MD.n+(SET.zb?' · Zero Build':'')+'...',init)};
$('again').onclick=()=>{$('end').style.display='none';loading('Loading '+MD.n+'...',init)};$('mn').onclick=()=>{$('end').style.display='none';$('start').style.display='flex';run=0;menu('play')};""")
# pacing + structure health
rep("nd=al.length>40?rnd(.5,1.2):al.length>12?rnd(2,4):rnd(5,9)","nd=al.length>40?rnd(2.2,4):al.length>12?rnd(5,9):rnd(10,18)")
rep("hp:Math.min(400,Math.max(60,w*h*d*8))","hp:Math.min(600,Math.max(120,w*h*d*10))")
done()
