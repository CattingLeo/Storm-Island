import sys
F='/home/user/storm-island-project/game/storm-island.html'
s=open(F).read()
def rep(o,n,cnt=1):
    global s
    c=s.count(o)
    if c!=cnt:
        print('BAD',c,repr(o[:90]));sys.exit(1)
    s=s.replace(o,n)

# ---------- 16 new outfits (old indices 0-8 stay the same so saves keep working)
NEW=",".join([
 "{n:'Shadow Ninja',b:0x1b1d26,l:0x14161c,h:0,hd:0x1b1d26,s:0x1b1d26,ey:0xffffff,st:0x0e0f14,band:0xd02030}",
 "{n:'Desert Scout',b:0xc9a66b,l:0x7a6040,h:1,s:0xc68e5e,hr:0x1b1208,st:0x5a4326,camo:0xa88850}",
 "{n:'Sakura',b:0xffc2d9,l:0xffffff,h:0,hr:0xff6fa8,fl:0xff8fbf,camo:0xff8fbf}",
 "{n:'Arctic Ops',b:0xe8eef2,l:0xb8c4cc,h:4,s:0x8d5a3b,st:0x6a7480,camo:0xb8c4cc}",
 "{n:'Shark Diver',b:0x5f86a6,l:0x2b3a4a,h:0,hd:0x5f86a6,fin:1}",
 "{n:'Cactus Kid',b:0x3f9a4a,l:0x7a5a2a,h:0,hd:0x3f9a4a,spk:1,fl:0xff6fa8}",
 "{n:'Astronaut',b:0xeef2f6,l:0xd0d6dc,h:0,gl:0xeef2f6,st:0x8a96a3,hel:1,lv:2}",
 "{n:'Pumpkin Head',b:0x2b2f3a,l:0x3a2a1a,h:0,hd:0xff8a1c,ey:0xffd23f,gl:0x2b2f3a,pmk:1,lv:3}",
 "{n:'Robo Unit',b:0x8a96a3,l:0x5a6470,h:0,hd:0x9aa6b3,gl:0x5a6470,st:0x3a4048,vis:0x4cd9ff,ant:1,lv:4}",
 "{n:'Neon Runner',b:0x15151f,l:0x15151f,h:0,hr:0xff2fd0,st:0x2ff3ff,neon:0x2ff3ff,lv:5}",
 "{n:'Toxic Hazard',b:0xe8d23a,l:0x3a3a2a,h:0,hd:0xe8d23a,gl:0x2a2a2a,gm:1,lv:6}",
 "{n:'Lava Lord',b:0x3a1a12,l:0x241010,h:3,e:0x7a2000,le:0x3a0a00,hd:0x2a1410,ey:0xffa020,crk:0xff6a00,lv:8}",
 "{n:'Galaxy Walker',b:0x1c1640,l:0x120e2a,h:0,e:0x1a0a40,hd:0x1c1640,ey:0xffffff,stars:1,lv:10}",
 "{n:'Royal Knight',b:0xb8c2cc,l:0x7a8590,h:0,hd:0xb8c2cc,gl:0x7a8590,vis:0x111111,cape:0xb0202a,plume:0xd02030,lv:12}",
 "{n:'Storm King',b:0x5a2bd8,l:0x241450,h:2,e:0x200a60,hr:0xeaeaea,cape:0x7b3cff,bolt:0xffd23f,w:1}",
 "{n:'Golden Legend',b:0xffc02e,l:0xb8860b,h:5,e:0x553300,gl:0xffd23f,st:0xffd23f,cape:0xffffff,w:3}"])
rep("{n:'Pirate Captain',b:0x7a1f1f,l:0x2b2f3a,h:7}]","{n:'Pirate Captain',b:0x7a1f1f,l:0x2b2f3a,h:7},"+NEW+"]")

# ---------- dress(): colors + extra parts for any character made by mk()
DRESS=r"""function dress(g,s,bc){const c=g.children,u=g.userData,sk=0xffd9b0;[0,5,6].forEach(i=>{const m=c[i].material;m.color.set(bc);m.emissive.set(s.e||0)});[2,4].forEach(i=>{const m=c[i].material;m.color.set(s.l);m.emissive.set(s.le||0)});
c[1].material.color.set(s.hd||s.s||sk);c[5].children[0].material.color.set(s.gl||s.s||sk);c[2].children[0].material.color.set(s.st||0x1b1b24);c[8].visible=!(s.hr===-1||s.hd);c[8].material.color.set(s.hr||0x4a2f1f);c[9].material.color.set(s.ey||0x111111);
if(u.xt)g.remove(u.xt);if(u.xl)u.xl.forEach(m=>m.parent&&m.parent.remove(m));const x=new T.Group(),xl=[],L=(cl,o)=>new T.MeshLambertMaterial(Object.assign({color:cl},o||{})),Bm=cl=>new T.MeshBasicMaterial({color:cl}),bx=(w,h,d)=>new T.BoxGeometry(w,h,d),
A=(geo,m,px,py,pz,p)=>{const q=new T.Mesh(geo,m);q.position.set(px,py,pz);(p||x).add(q);if(p)xl.push(q);return q},up=new T.Vector3(0,1,0),
SP=(m,px,py,pz,dx,dy,dz,p)=>{const q=A(new T.ConeGeometry(.035,.15,4),m,px,py,pz,p);q.quaternion.setFromUnitVectors(up,new T.Vector3(dx,dy,dz).normalize());return q};
if(s.band){const m=L(s.band),t=A(new T.TorusGeometry(.29,.035,6,20),m,0,1.95,0);t.rotation.x=Math.PI/2;A(bx(.06,.26,.02),m,.06,1.82,-.3).rotation.z=.35}
if(s.camo){const m=L(s.camo);[[-.2,1.35,1],[.18,.95,1],[.05,1.25,-1],[-.15,.85,-1]].forEach(p=>A(bx(.2,.15,.02),m,p[0],p[1],p[2]*.26))}
if(s.fl){const m=L(s.fl),y=L(0xffd23f),f=new T.Group();[[.07,0],[-.07,0],[0,.07],[0,-.07]].forEach(p=>A(new T.SphereGeometry(.055,6,5),m,p[0],0,p[1],f));A(new T.SphereGeometry(.04,6,5),y,0,.02,0,f);f.position.set(.16,2.1,.06);x.add(f)}
if(s.hel){A(new T.SphereGeometry(.42,16,12),new T.MeshPhongMaterial({color:0xcfe8ff,transparent:true,opacity:.3,shininess:100,depthWrite:false}),0,1.87,0);A(new T.TorusGeometry(.3,.07,8,20),L(0xd0d6dc),0,1.58,0).rotation.x=Math.PI/2}
if(s.pmk){A(new T.CylinderGeometry(.04,.05,.16,6),L(0x3f7a2a),0,2.18,0);A(bx(.2,.05,.02),Bm(0xffd23f),0,1.76,.27)}
if(s.vis)A(bx(.46,.11,.1),Bm(s.vis),0,1.9,.23);
if(s.ant){A(new T.CylinderGeometry(.015,.015,.3,4),L(0x5a6470),0,2.25,0);A(new T.SphereGeometry(.05,6,5),Bm(0xff4d2e),0,2.42,0)}
if(s.neon){const m=Bm(s.neon);A(bx(.05,.9,.02),m,-.22,1.1,.26);A(bx(.05,.9,.02),m,.22,1.1,.26);A(bx(.82,.05,.52),m,0,1.45,0);[2,4,5,6].forEach(i=>A(bx(.05,.6,.02),m,0,-.33,.13,c[i]))}
if(s.gm){const m=L(0x2a2a2a);A(bx(.3,.2,.12),m,0,1.77,.25);[-1,1].forEach(k=>A(new T.CylinderGeometry(.07,.07,.1,8),L(0x666666),k*.14,1.73,.3).rotation.x=Math.PI/2);A(bx(.42,.1,.06),Bm(0x9fe870),0,1.92,.25)}
if(s.crk){const m=Bm(s.crk);[[-.15,1.3,.5],[.12,1.0,-.6],[.0,.8,.3]].forEach(p=>A(bx(.04,.3,.02),m,p[0],p[1],.26).rotation.z=p[2]);A(bx(.04,.25,.02),m,.1,1.25,-.26).rotation.z=.4}
if(s.stars){const m=Bm(0xffffff);for(let i=0;i<9;i++){const k=i%2?1:-1;A(new T.SphereGeometry(.025,4,3),m,Math.sin(i*2.4)*.33,.75+((i*.37)%1)*.8,k*.26)}A(new T.SphereGeometry(.03,4,3),m,.15,2.02,.2)}
if(s.fin){const f=A(new T.ConeGeometry(.2,.46,3),L(s.b),0,2.24,-.05);f.scale.x=.3;f.rotation.x=-.25;A(bx(.3,.05,.02),Bm(0xffffff),0,1.78,.27);A(bx(.5,.7,.02),L(0xeef2f6),0,1.05,.26)}
if(s.spk){const m=L(0xf5f0d0);[[-.2,1.35,1],[.2,1.15,1],[0,.85,1],[-.15,.95,-1],[.2,1.3,-1]].forEach(p=>SP(m,p[0],p[1],p[2]*.28,0,0,p[2]));[-1,1].forEach(k=>{SP(m,k*.41,1.2,0,k,0,0);SP(m,k*.2,2.08,.1,k,1,.3)});SP(m,0,1.9,-.3,0,.2,-1);[5,6].forEach(i=>SP(m,.13,-.35,0,1,0,0,c[i]))}
if(s.cape){const q=A(bx(.74,1.15,.04),L(s.cape),0,1.05,-.31);q.rotation.x=.12;A(bx(.8,.08,.08),L(0xffd23f),0,1.6,-.26)}
if(s.plume)A(bx(.08,.18,.45),L(s.plume),0,2.17,-.05);
if(s.bolt){const m=Bm(s.bolt);A(bx(.07,.26,.02),m,-.03,1.32,.26).rotation.z=-.5;A(bx(.07,.26,.02),m,.03,1.12,.26).rotation.z=-.5;A(bx(.14,.05,.02),m,0,1.22,.26)}
g.add(x);u.xt=x;u.xl=xl}
function teamMark(g){const m=new T.Mesh(new T.ConeGeometry(.17,.32,4),new T.MeshBasicMaterial({color:0x2f9bff}));m.rotation.x=Math.PI;m.position.y=2.85;g.add(m);g.userData.tm=m}
function applySkin(){const s=SK[SET.skin]||SK[0],g=P.g,bc=SET.oc>=0?OC[SET.oc]:s.b;dress(g,s,bc);"""
rep("function applySkin(){const s=SK[SET.skin]||SK[0],g=P.g,bc=SET.oc>=0?OC[SET.oc]:s.b;[0,5,6].forEach(i=>g.children[i].material.color.set(bc));[2,4].forEach(i=>g.children[i].material.color.set(s.l));",DRESS)

# ---------- unlocks: levels and wins
rep("const own=(k,v)=>!(k=='skin'&&v==8)||SET.tok>0;",
"const lvl=()=>1+Math.floor((SET.xp||0)/1000),req=s=>s.lv?'Level '+s.lv:s.w?(s.w>1?'Win '+s.w+' matches':'Win a match'):'Pirate Token',own=(k,v)=>{if(k!='skin')return true;const s=SK[v];if(!s)return false;if(v==8)return SET.tok>0;return!(s.lv&&lvl()<s.lv)&&!(s.w&&((SET.stats&&SET.stats.w)||0)<s.w)};")

# ---------- locker: swatches, lock labels, count
rep("row('Outfit','skin',SK.map(s=>({l:s.n})))",
"row('Outfits · '+SK.filter((q,i)=>own('skin',i)).length+'/'+SK.length+' unlocked','skin',SK.map((q,i)=>({l:'<i class=\"sw\" style=\"background:'+hx(q.b)+'\"></i>'+q.n+(own('skin',i)?'':'<small> · '+req(q)+'</small>')})))")
rep(".chip.lock{opacity:.35}",".chip.lock{opacity:.5}.chip .sw{display:inline-block;width:12px;height:12px;border-radius:4px;margin-right:7px;vertical-align:-1px;border:2px solid rgba(255,255,255,.85)}.chip small{font-size:12px;opacity:.9}#lvl small{display:block;font-size:13px;opacity:.85;margin-top:4px}#mtg{font:16px var(--f);height:34px;padding:0 14px;border-radius:17px;border:3px solid #fff;background:rgba(27,19,64,.6);color:#fff;white-space:nowrap}#mtg.off{opacity:.55}")

# ---------- bots wear outfits, teammates get a blue marker instead of a blue body
rep("if(Math.random()<.5)addHat(b.g,1+(Math.random()*4|0),Math.random()*0xffffff|0)}",
"if(Math.random()<.72){const s=SK[Math.random()*SK.length|0];dress(b.g,s,s.b);if(s.h)addHat(b.g,s.h,s.h==2?0xffd23f:s.h==6?0x222222:s.b)}else if(Math.random()<.5)addHat(b.g,1+(Math.random()*4|0),Math.random()*0xffffff|0)}")
rep("b.g.children[0].material.color.set(0x2f7bff)","teamMark(b.g)")
# far bots hide outfit extras (cheaper draw calls)
rep("function upd(dt){tm+=dt;","function upd(dt){tm+=dt;if((tm*2|0)!==upd.xv){upd.xv=tm*2|0;for(const b of bots){const u=b.g.userData;if(!u.xt)continue;const v=Math.abs(b.x-P.x)+Math.abs(b.z-P.z)<95;if(u.xt.visible!==v){u.xt.visible=v;u.xl.forEach(m=>m.visible=v)}}}")

# ---------- lobby teammates wear outfits
rep("const g=mk(0x2f7bff);addHat(g,1+i,[0xffd23f,0x57e389,0xff7ad9][i]);LBM.push(g)",
"const s=SK[[15,17,13][i]],g=mk(s.b);dress(g,s,s.b);if(s.h)addHat(g,s.h,s.b);LBM.push(g)")

# ---------- level box: next unlock + music toggle
rep('<div id="lvl"><b id="lvn" style="font-weight:400">Level 1</b><i><u id="lvb"></u></i></div>',
'<div id="lvl"><b id="lvn" style="font-weight:400">Level 1</b><i><u id="lvb"></u></i><small id="lvx"></small></div><button id="mtg">&#9835; Music</button>')
rep("$('lvb').style.width=((SET.xp||0)%1000)/10+'%';",
"$('lvb').style.width=((SET.xp||0)%1000)/10+'%';{const nx=SK.map((q,i)=>[q,i]).filter(a=>a[0].lv&&!own('skin',a[1])).sort((a,b)=>a[0].lv-b[0].lv)[0];$('lvx').textContent=nx?'Next: '+nx[0].n+' at Level '+nx[0].lv:''}mtgUI();")
rep("$('bzb').onclick=","function mtgUI(){const b=$('mtg'),on=SET.mus&&SET.snd;b.innerHTML='&#9835; Music '+(on?'On':'Off');b.classList.toggle('off',!on)}\n$('mtg').onclick=()=>{initAudio();if(SET.mus&&SET.snd)SET.mus=0;else{SET.mus=1;SET.snd=1}save();applySet();mtgUI()};\n$('bzb').onclick=")

# ---------- end of match: level up + new outfit notice
rep("function end(w){run=0;","function end(w){run=0;const ow0=SK.map((q,i)=>own('skin',i)),lv0=lvl();")
rep("$('es').textContent+='  +'+end.xp+' XP'}",
"$('es').textContent+='  +'+end.xp+' XP';if(lvl()>lv0)$('es').textContent+='  ·  Level up! You are Level '+lvl();const nu=SK.filter((q,i)=>!ow0[i]&&own('skin',i)).map(q=>q.n);if(nu.length)$('es').textContent+='  ·  New outfit unlocked: '+nu.join(', ')+'!'}")

# ---------- settings
rep("snd:1,tok:0,","snd:1,mus:1,mv:50,tok:0,")
rep("""<label>Sound <input type="checkbox" data-k="snd"'+(SET.snd?' checked':'')+'></label>""",
"""<label>Sound <input type="checkbox" data-k="snd"'+(SET.snd?' checked':'')+'></label><label>Lobby music <input type="checkbox" data-k="mus"'+(SET.mus?' checked':'')+'></label><label>Music volume <output>'+SET.mv+'</output><input type="range" data-k="mv" min="0" max="100" step="5" value="'+SET.mv+'"></label>""")
rep("function applySet(){applyHud();","function applySet(){musSync();applyHud();")

# ---------- lobby music: generated live with WebAudio (original tune, 112 BPM, Am-F-C-G)
MUS=r"""
var LOBBY=0;const MU={on:0,t:0,st:0,iv:0,g:null,dl:null,nb:null,vol:-1},mf=m=>440*Math.pow(2,(m-69)/12),
MEL=[[[0,76,3],[3,74,3],[6,72,2],[8,74,2],[10,76,6]],[[0,77,3],[3,76,3],[6,74,2],[8,72,8]],[[0,72,2],[2,74,2],[4,76,4],[8,79,4],[12,76,4]],[[0,74,6],[6,71,2],[8,74,4],[12,79,4]],[[0,81,4],[4,79,2],[6,76,2],[8,79,4],[12,76,4]],[[0,77,3],[3,76,3],[6,74,2],[8,72,4],[12,69,4]],[[0,72,3],[3,74,3],[6,76,2],[8,79,3],[11,76,3],[14,74,2]],[[0,74,3],[3,71,3],[6,67,2],[8,71,8]]];
function muInit(){if(MU.g)return;const c=AC2;MU.g=c.createGain();MU.g.gain.value=0;const cp=c.createDynamicsCompressor();cp.threshold.value=-20;cp.ratio.value=4;MU.g.connect(cp);cp.connect(c.destination);MU.dl=c.createDelay(1);MU.dl.delayTime.value=45/112;const fb=c.createGain(),f=c.createBiquadFilter(),w=c.createGain();fb.gain.value=.33;f.type='lowpass';f.frequency.value=2400;w.gain.value=.5;MU.dl.connect(f);f.connect(fb);fb.connect(MU.dl);f.connect(w);w.connect(MU.g);const n=c.createBuffer(1,c.sampleRate/2|0,c.sampleRate),d=n.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1;MU.nb=n}
function muV(t,m,d,o){const c=AC2,s=c.createOscillator(),g=c.createGain(),f=c.createBiquadFilter(),v=o.v,a=o.a||.006,r=o.r||.08,e=Math.max(d,a);s.type=o.w;s.frequency.value=mf(m);if(o.det)s.detune.value=o.det;f.type='lowpass';f.frequency.value=o.c||2000;g.gain.setValueAtTime(.0001,t);g.gain.linearRampToValueAtTime(v,t+a);if(d>a)g.gain.setTargetAtTime(v*(o.s==null?.6:o.s),t+a,Math.max(.02,d*.25));g.gain.setTargetAtTime(.0001,t+e,r/3);s.connect(f);f.connect(g);g.connect(MU.g);if(o.x){const x=c.createGain();x.gain.value=o.x;g.connect(x);x.connect(MU.dl)}s.start(t);s.stop(t+e+r+.1)}
function muK(t){const c=AC2,o=c.createOscillator(),g=c.createGain();o.frequency.setValueAtTime(150,t);o.frequency.exponentialRampToValueAtTime(45,t+.11);g.gain.setValueAtTime(.5,t);g.gain.exponentialRampToValueAtTime(.001,t+.3);o.connect(g);g.connect(MU.g);o.start(t);o.stop(t+.32)}
function muN(t,v,ty,fq,dc){const c=AC2,s=c.createBufferSource(),f=c.createBiquadFilter(),g=c.createGain();s.buffer=MU.nb;f.type=ty;f.frequency.value=fq;g.gain.setValueAtTime(v,t);g.gain.exponentialRampToValueAtTime(.0005,t+dc);s.connect(f);f.connect(g);g.connect(MU.g);s.start(t,Math.random()*.3,dc+.05)}
function muSn(t,v){muN(t,v,'bandpass',1800,.16);muV(t,55,.05,{w:'triangle',v:v*.6,c:3000,s:.2,r:.05})}
function muStep(n,t){const sp=15/112,s=n%16,br=n>>4,b=br%16,ch=b%4,rt=[45,41,48,43][ch],cd=[[57,60,64],[53,57,60],[55,60,64],[55,59,62]][ch],dr=br>=2,B=b>=8;
if(s==0)for(const m of cd)for(const dt of[-8,8])muV(t,m,sp*15.5,{w:'sawtooth',v:.014,c:1100,a:.35,s:1,r:.6,det:dt});
if(dr){if(s%4==0)muK(t);if(s==4||s==12)muSn(t,.2);muN(t,s%4==2?.06:.025,'highpass',7500,s%4==2?.08:.03);if((b==7||b==15)&&s>12)muSn(t,.1+.03*(s-12));const bo={0:0,3:0,6:12,8:0,10:0,11:12,14:7}[s];if(bo!=null)muV(t,rt+bo,sp*1.6,{w:'sawtooth',v:.12,c:480,s:.45,r:.06})}
if(s%2==0){const q=[0,1,2,3,4,3,2,1][s/2],tn=[cd[0],cd[1],cd[2],cd[0]+12,cd[1]+12][q]+12;muV(t,tn,sp*1.1,{w:'square',v:B?.018:.028,c:2400,s:.25,r:.05,x:.45})}
if(B)for(const q of MEL[b-8])if(q[0]==s){const d=q[2]*sp*.92;muV(t,q[1],d,{w:'sawtooth',v:.04,c:2600,a:.015,s:.7,r:.12,x:.3});muV(t,q[1]+12,d,{w:'square',v:.012,c:2000,a:.015,s:.7,r:.1,det:5})}}
function muTick(){if(!MU.on||!AC2)return;const sp=15/112,n=AC2.currentTime;if(MU.t<n-.2)MU.t=n+.05;while(MU.t<n+.15){try{muStep(MU.st,MU.t)}catch(e){}MU.st++;MU.t+=sp}}
function musSync(){try{if(!AC2)return;const want=LOBBY&&SET.snd&&SET.mus&&!document.hidden,vol=Math.max(0,Math.min(1,(SET.mv??50)/100))*.9,n=AC2.currentTime,G=()=>{MU.g.gain.cancelScheduledValues(n);MU.g.gain.setValueAtTime(MU.g.gain.value,n)};
if(want&&!MU.on){muInit();MU.on=1;MU.st=0;MU.t=n+.1;G();MU.g.gain.linearRampToValueAtTime(vol,n+1.5);clearInterval(MU.iv);MU.iv=setInterval(muTick,25);muTick()}
else if(!want&&MU.on){MU.on=0;clearInterval(MU.iv);G();MU.g.gain.linearRampToValueAtTime(0,n+.5)}
else if(MU.on&&MU.vol!==vol)MU.g.gain.setTargetAtTime(vol,n,.08);MU.vol=vol}catch(e){}}
document.addEventListener('visibilitychange',musSync);"""
rep("function initAudio(){try{if(!AC2)AC2=new(window.AudioContext||window.webkitAudioContext)();if(AC2.state=='suspended')AC2.resume()}catch(e){}}",
"function initAudio(){try{if(!AC2)AC2=new(window.AudioContext||window.webkitAudioContext)();if(AC2.state=='suspended')AC2.resume()}catch(e){}musSync()}"+MUS)
rep("if(lb!==loop.lb){loop.lb=lb;document.body.classList.toggle('lobby',lb)}","if(lb!==loop.lb){loop.lb=lb;LOBBY=lb;document.body.classList.toggle('lobby',lb);musSync()}")

open(F,'w').write(s);print('ok')
# follow-up tweaks (applied after the first run):
# Lava Lord darker: b:0x2a1610,l:0x1c0e0a,e:0x2e0a00,le:0x1a0500 ; music volume multiplier .9 -> 1.3
# Lava Lord gloves: gl:0x2a1610
