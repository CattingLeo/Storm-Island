import sys
F='/home/user/storm-island-project/game/storm-island.html'
s=open(F).read()
def rep(o,n,cnt=1):
    global s
    c=s.count(o)
    if c!=cnt:
        print('BAD',c,repr(o[:90]));sys.exit(1)
    s=s.replace(o,n)

# ---------- crouch: Slide button crouches when you stand still, slides when you move, stands you up when crouched
rep("if(SB>0&&(P.on||P.y-gh(P.x,P.z,P.y)<.35)&&!P.drop&&!P.sl&&!P.wait&&!P.veh){SB=0;const m0=Math.hypot(vx,vz);P.sl=1;P.ss=Math.max(5,m0>.2?sp0:7);P.st=0;P.sx=m0>.2?vx/m0:fx;P.sz=m0>.2?vz/m0:fz}",
    "if(SB>0&&(P.on||P.y-gh(P.x,P.z,P.y)<.35)&&!P.drop&&!P.sl&&!P.wait&&!P.veh){SB=0;const m0=Math.hypot(vx,vz);if(P.cr)P.cr=0;else if(m0<=.2)P.cr=1;else{P.sl=1;P.ss=Math.max(5,sp0);P.st=0;P.sx=vx/m0;P.sz=vz/m0}}"
    "if(P.cr){if(sprint||k.shift||P.drop||P.veh||P.wait||P.sl||P.hp<=0)P.cr=0;else sp0=Math.min(sp0,4.2)}")
rep("if(!P.drop&&(jump||k[' '])&&P.on)P.vy=9;","if(!P.drop&&(jump||k[' '])&&P.on){P.vy=9;P.cr=0}")
# pose: lower the body and bend the legs, smooth in and out
rep("anim(P.g,P.on&&!P.sl?s3:0)}","anim(P.g,P.on&&!P.sl?s3:0);P.cq=(P.cq||0)+((P.cr?1:0)-(P.cq||0))*Math.min(1,dt*12);if(P.cq>.01){const c=P.g.children,q=P.cq,w=Math.sin(tm*9)*.25*Math.min(1,s3/3);P.g.position.y-=.45*q;c[2].rotation.x+=(-1.2+w-c[2].rotation.x)*q;c[4].rotation.x+=(1-w-c[4].rotation.x)*q}}")
rep("py=FP.y+(P.sl?1.1:1.8)","py=FP.y+(P.sl?1.1:1.8-.6*(P.cq||0))")
rep("if(u===P&&P.sl)return dy>0&&dy<1.3&&d<.8?1:0;","if(u===P&&P.sl)return dy>0&&dy<1.3&&d<.8?1:0;if(u===P&&P.cr){if(dy<0||dy>1.75)return 0;if(dy>1.15)return Math.hypot(d,dy-1.4)<.38?2:0;return d<.52?1:0}")
# steadier aim while crouched
rep("const sp=(W.sp+P.bloom)*(1-.55*AIM);","const sp=(W.sp+P.bloom)*(1-.55*AIM)*(P.cr?.7:1);")
rep("Math.max(8,(W.sp+P.bloom)*(1-.55*AIM)*innerHeight/2+4)","Math.max(8,(W.sp+P.bloom)*(1-.55*AIM)*(P.cr?.7:1)*innerHeight/2+4)")
# resets
rep("P.kx=P.kz=0;P.sw=0;","P.kx=P.kz=0;P.sw=0;P.cr=0;P.cq=0;")
rep("P.rg=0;P.sl=0;P.g.visible=true;","P.rg=0;P.sl=0;P.cr=0;P.g.visible=true;")
rep("function enterCar(v){if(v.dead||v.drv)return;","function enterCar(v){if(v.dead||v.drv)return;P.cr=0;")
# button label follows what it will do
rep("if(firing||AIM>.3||P.drop||P.veh)sprint=0;","if(firing||AIM>.3||P.drop||P.veh)sprint=0;{const t=P.cr?'Stand':mg>.1?'Slide':'Crouch',e=$('sd');if(e.textContent!==t)e.textContent=t}")
rep("slide:'Slide'","slide:'Crouch / slide'")

# ---------- Pirate Token removed (Pirate Captain is free now)
rep("if(Math.random()<.01)put({tok:1});","")
rep("+' · Pirate tokens '+(SET.tok||0)","")
rep("if(v==8)return SET.tok>0;","")
rep(":'Pirate Token',own=(k,v)",":'',own=(k,v)")

# ---------- match loading screen (original art in the style of the reference: red, speed lines, glowing scope ring, your outfit with a rocket launcher)
rep('<div id="load">','<div id="mload"><div class="spd" id="mlspd"></div><svg class="ret" viewBox="0 0 200 200"><circle cx="100" cy="100" r="78"/><line x1="-40" y1="130" x2="255" y2="60"/><line x1="80" y1="-30" x2="124" y2="236"/></svg><canvas id="mlcv" width="900" height="900"></canvas><div class="mlv"></div><div class="mlb"><b id="mlt">Solo</b><span id="mls"></span><div class="mlbr"><i id="mlbar"></i></div><em id="mltx">Loading...</em><small id="mltip"></small></div></div><div id="load">')
rep("#ltx{font-size:22px}","#mload{position:fixed;inset:0;z-index:21;display:none;overflow:hidden;background:radial-gradient(ellipse at 36% 38%,#ff3326 0,#d0070e 34%,#7a0208 72%,#2a0003 100%);transition:opacity .35s}#mload.out{opacity:0}"
    "#mload .spd{position:absolute;inset:-25% -10%;transform:rotate(-9deg)}#mload .spd i{position:absolute;left:0;height:2px;background:linear-gradient(90deg,transparent,rgba(255,255,255,.75) 30%,rgba(255,255,255,.25));border-radius:2px;animation:mlst linear infinite}#mload .spd i.k{background:linear-gradient(90deg,transparent,rgba(30,0,0,.8) 30%,rgba(30,0,0,.2));height:3px}"
    "@keyframes mlst{from{transform:translate3d(115vw,0,0)}to{transform:translate3d(-70vw,0,0)}}"
    "#mload .ret{position:absolute;left:3%;top:4%;width:min(52vh,42vw);overflow:visible;fill:none;stroke:#fff;stroke-width:3.5;stroke-linecap:round;filter:drop-shadow(0 0 5px #fff) drop-shadow(0 0 16px #ff4a4a);animation:mlret 2.4s ease-in-out infinite alternate}@keyframes mlret{from{transform:rotate(-4deg) scale(.98)}to{transform:rotate(5deg) scale(1.03)}}"
    "#mlcv{position:absolute;right:0;bottom:-4%;height:min(112vh,96vw);width:auto;filter:drop-shadow(0 0 18px rgba(255,70,70,.9))}#mload .mlv{position:absolute;inset:0;background:radial-gradient(ellipse at 40% 42%,transparent 48%,rgba(0,0,0,.6) 100%);pointer-events:none}"
    "#mload .mlb{position:absolute;left:calc(26px + env(safe-area-inset-left));bottom:calc(24px + env(safe-area-inset-bottom));width:min(470px,62vw);display:flex;flex-direction:column;gap:7px;text-shadow:0 2px 0 #000,0 0 12px rgba(0,0,0,.6)}"
    "#mlt{font:italic 400 clamp(40px,8vw,72px)/1 var(--f);text-transform:uppercase;transform:skewX(-8deg);transform-origin:left}#mls{font-size:17px;opacity:.95}#mltx{font-style:normal;font-size:17px}#mltip{font-size:14px;opacity:.85}"
    ".mlbr{height:12px;border:2px solid #fff;border-radius:7px;overflow:hidden;background:rgba(0,0,0,.45)}#mlbar{display:block;height:100%;width:0;background:#fff;box-shadow:0 0 10px #fff;transition:width .2s}#ltx{font-size:22px}")

ML=r"""
(function(){const e=$('mlspd');let h='';for(let i=0;i<34;i++){const k=i%4==3;h+=`<i class="${k?'k':''}" style="top:${(i*2.97+Math.random()*2)%100}%;width:${80+Math.random()*340}px;animation-duration:${(.35+Math.random()*.55).toFixed(2)}s;animation-delay:-${Math.random().toFixed(2)}s;opacity:${(.45+Math.random()*.55).toFixed(2)}"></i>`}e.innerHTML=h})();
let HR=null;function heroArt(cv){try{const r=new T.WebGLRenderer({canvas:cv,alpha:true,antialias:true});r.setPixelRatio(1);r.setSize(cv.width,cv.height,false);r.setClearColor(0,0);
const sc=new T.Scene(),g=mk(0xffffff);S.remove(g);const s=SK[SET.skin]||SK[0],bc=SET.oc>=0?OC[SET.oc]:s.b;dress(g,s,bc);const ht=SET.hat==0?s.h:SET.hat==1?0:SET.hat-1;if(ht)addHat(g,ht,ht==2?0xffd23f:ht==6?0x222222:bc);if(SET.pack)addPack(g,SET.pack,s.l);
const c=g.children;c[3].visible=false;c[2].rotation.x=-1.15;c[4].rotation.x=.55;c[5].rotation.set(-1.7,0,-.1);c[6].rotation.set(-1.45,0,.5);c[1].rotation.x=-.25;
const rl=gunMesh('rpg',0xd8b48a),rp=new T.Group();rl.rotation.y=-Math.PI/2;rp.add(rl);rp.scale.setScalar(.62);rp.position.set(-.36,1.88,.1);rp.rotation.x=-.32;g.add(rp);
const pv=new T.Group();pv.add(g);g.rotation.y=-1.05;pv.rotation.z=-.16;pv.rotation.x=.08;sc.add(pv);
sc.add(new T.AmbientLight(0x662222,.7));const k1=new T.DirectionalLight(0xff2a2a,1.7);k1.position.set(-4,2.5,2);const k2=new T.DirectionalLight(0xffffff,1);k2.position.set(3,2,4);const k3=new T.DirectionalLight(0xff8a6a,.6);k3.position.set(0,-3,3);sc.add(k1,k2,k3);
const cm=new T.PerspectiveCamera(27,1,.1,60);cm.position.set(2.2,.1,8.6);cm.lookAt(-.75,1.1,0);r.render(sc,cm);HR={r,sc}}catch(e){cv.style.display='none'}}
function heroFree(){if(!HR)return;try{HR.sc.traverse(o=>{if(o.geometry)o.geometry.dispose()});HR.r.dispose();HR.r.forceContextLoss()}catch(e){}HR=null}
function matchLoad(fn){const L=$('mload'),m=MD,lp=LP[poolKey()];$('mlt').textContent=m.n;$('mls').textContent=[(SET.zb||m.zb)?'Zero Build':'Build',(m.bots+1)+' players',m.ts>1?'teams of '+m.ts:'solo',lp.n+' loot'].join(' · ');$('mltip').textContent='Tip: '+TIPS[Math.random()*TIPS.length|0];$('mltx').textContent='Loading '+m.n+'...';$('mlbar').style.width='4%';L.classList.remove('out');L.style.display='block';$('mlcv').style.display='';heroArt($('mlcv'));
let p=0;const st=()=>{p++;$('mlbar').style.width=Math.min(96,p*11)+'%';if(p==3)$('mltx').textContent='Placing loot and players...';if(p==6){$('mltx').textContent='Warming up the bus...';setTimeout(()=>{fn();paused=true;st()},30);return}if(p<9){setTimeout(st,210);return}$('mlbar').style.width='100%';$('mltx').textContent='Get ready!';setTimeout(()=>{L.classList.add('out');paused=false;setTimeout(()=>{L.style.display='none';heroFree()},380)},450)};setTimeout(st,250)}
"""
rep("$('go').onclick=()=>{MD=mdFor(SET.mode);$('start').style.display='none';loading('Loading '+MD.n+(SET.zb?' · Zero Build':'')+'...',init)};",
    ML+"$('go').onclick=()=>{MD=mdFor(SET.mode);$('start').style.display='none';matchLoad(init)};")

open(F,'w').write(s);print('ok')
