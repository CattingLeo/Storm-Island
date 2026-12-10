f='/mnt/user-data/outputs/storm-island.html'
s=open(f).read()
def rep(o,n):
    global s
    assert s.count(o)==1,('BAD',o[:80],s.count(o))
    s=s.replace(o,n,1)

# ---- CSS ----
rep(r""".bar{height:16px;""", r""".bar{position:relative;height:22px;""")
rep(r""".bar i{display:block;height:100%}""", r""".bar i{display:block;height:100%}
.bar em{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-style:normal;font-size:15px;color:#fff;text-shadow:0 1px 2px #000;transform:skewX(14deg)}
#bars.low #hp{animation:lw .5s infinite alternate}@keyframes lw{to{filter:brightness(1.9)}}
#hf{inset:0;background:radial-gradient(ellipse at center,transparent 50%,rgba(255,0,0,.6));opacity:0}
#di{left:50%;top:50%;width:300px;height:300px;margin:-150px;border-radius:50%;opacity:0;background:conic-gradient(from -20deg,rgba(255,50,50,.9) 0 40deg,transparent 40deg);-webkit-mask:radial-gradient(circle,transparent 60%,#000 62%,#000 74%,transparent 76%);mask:radial-gradient(circle,transparent 60%,#000 62%,#000 74%,transparent 76%)}
.eb{position:fixed;width:72px;height:14px;margin:-8px 0 0 -36px;border:2px solid #fff;background:rgba(0,0,0,.55);pointer-events:none;display:none;z-index:1}
.eb i{position:absolute;left:0;height:50%}.eb .e1{top:0;background:#46b6ff}.eb .e2{top:50%;background:#6bdc4a}
.eb span{position:absolute;bottom:15px;left:50%;transform:translateX(-50%);white-space:nowrap;font-size:13px;text-shadow:0 1px 2px #000;color:#fff}
#pm{right:calc(14px + env(safe-area-inset-right));top:calc(10px + env(safe-area-inset-top));width:44px;height:44px;font-size:16px}
#pause{z-index:8}""")

# ---- HTML ----
rep(r"""<div class="hud" id="bars"><div class="bar"><i id="sh" style="width:50%"></i></div><div class="bar"><i id="hp" style="width:100%"></i></div></div>""",
r"""<div class="hud" id="hf"></div><div class="hud" id="di"></div><div class="hud" id="eb"></div><div class="hud" id="bars"><div class="bar"><i id="sh" style="width:50%"></i><em id="shn"></em></div><div class="bar"><i id="hp" style="width:100%"></i><em id="hpn"></em></div></div><div class="b" id="pm">II</div><div class="ov" id="pause" style="display:none"><h1>Paused</h1><button class="go" id="resume">Resume</button><button class="go" id="leave">Leave match</button></div>""")

# ---- state ----
rep(r"""SB=0,mapBig=false,""", r"""SB=0,mapBig=false,HF=0,HD={x:0,z:0,t:0},paused=false,SHn=0,HTn=0,""")
rep(r"""tr:0,sh:1,tok:0,""", r"""tr:0,sh:1,diff:1,snd:1,tok:0,""")

# ---- JS block ----
BLK=r"""let AC2=null;const SN={shot:[320,60,.1,'sawtooth',.2],hit:[1300,1300,.05,'square',.09],elim:[600,1100,.28,'triangle',.2],pick:[500,900,.1,'sine',.14],chest:[400,1200,.35,'triangle',.16],hurt:[140,60,.2,'sawtooth',.26]},ebs=[];
function initAudio(){try{if(!AC2)AC2=new(window.AudioContext||window.webkitAudioContext)();if(AC2.state=='suspended')AC2.resume()}catch(e){}}
function snd(t,v){if(!SET.snd||v===0||!AC2)return;try{const q=SN[t],n=AC2.currentTime,o=AC2.createOscillator(),g=AC2.createGain();o.type=q[3];o.frequency.setValueAtTime(q[0],n);o.frequency.exponentialRampToValueAtTime(Math.max(20,q[1]),n+q[2]);g.gain.setValueAtTime(Math.max(.0006,q[4]*(v===undefined?1:v)),n);g.gain.exponentialRampToValueAtTime(.0005,n+q[2]);o.connect(g);g.connect(AC2.destination);o.start(n);o.stop(n+q[2]+.02)}catch(e){}}
document.addEventListener('pointerdown',initAudio);document.addEventListener('keydown',initAudio);
function hurt(n){HF=Math.min(1,.3+n/45);snd('hurt')}
function hurtAt(x,z){HD.x=x;HD.z=z;HD.t=1.3}
function ebUpd(dt){let n=0;const v=new T.Vector3();for(const b of bots){if(!(b.hb>0))continue;b.hb-=dt;if(!b.a||!b.g.visible)continue;v.set(b.x,b.y+2.4,b.z).project(C);if(v.z>1||Math.abs(v.x)>1.1||Math.abs(v.y)>1.1)continue;let e=ebs[n];if(!e){const d=document.createElement('div'),sp=document.createElement('span'),a=document.createElement('i'),c=document.createElement('i');d.className='eb';a.className='e1';c.className='e2';d.appendChild(sp);d.appendChild(a);d.appendChild(c);$('eb').appendChild(d);ebs[n]=e={d,sp,a,c}}
e.d.style.display='block';e.d.style.left=((v.x*.5+.5)*innerWidth)+'px';e.d.style.top=((-v.y*.5+.5)*innerHeight)+'px';e.sp.textContent=b.n;e.a.style.width=Math.min(100,b.sh/50*100)+'%';e.c.style.width=Math.max(0,b.hp)+'%';n++}
for(let i=n;i<ebs.length;i++)ebs[i].d.style.display='none'}
function hudUpd(dt){$('hpn').textContent='HEALTH '+Math.ceil(Math.max(0,P.hp));$('shn').textContent='SHIELD '+Math.ceil(Math.max(0,P.sh));$('bars').classList.toggle('low',P.hp<30&&P.hp>0);
HF=Math.max(0,HF-dt*2.2);$('hf').style.opacity=Math.min(1,HF+(P.hp<30&&P.hp>0?.2+.15*Math.sin(tm*6):0));
HD.t-=dt;if(HD.t>0){const dx=HD.x-P.x,dz=HD.z-P.z,u=dx*Math.cos(P.yaw)-dz*Math.sin(P.yaw),w=-dx*Math.sin(P.yaw)-dz*Math.cos(P.yaw);$('di').style.transform='rotate('+Math.atan2(u,w)+'rad)';$('di').style.opacity=Math.min(1,HD.t/.8)}else $('di').style.opacity=0;ebUpd(dt)}
function setPause(on){paused=!!on;$('pause').style.display=on?'flex':'none';if(on){aim=0;firing=0;jx=jy=0;if(document.exitPointerLock)document.exitPointerLock()}}
$('resume').onclick=()=>setPause(0);$('leave').onclick=()=>{setPause(0);run=0;$('start').style.display='flex';menu(curTab)};bt('pm',()=>setPause(1));
document.addEventListener('pointerlockchange',()=>{if(!document.pointerLockElement&&run&&!HE&&!paused)setPause(1)});
function reload(){const it=iv[sel]"""
rep(r"""function reload(){const it=iv[sel]""", BLK)

# ---- wire up ----
rep(r"""$('hp').style.width=Math.max(0,P.hp)+'%';$('sh').style.width=Math.max(0,P.sh)+'%';""", r"""$('hp').style.width=Math.max(0,P.hp)+'%';$('sh').style.width=Math.max(0,P.sh)+'%';hudUpd(dt);""")
rep(r"""function dmg(e,n){e.hu=1.6;""", r"""function dmg(e,n){e.hu=1.6;if(e===P)hurt(n);""")
rep(r"""if(h===P){dmg(P,b.dm);return}""", r"""if(h===P){dmg(P,b.dm);if(b.by)hurtAt(b.by.x,b.by.z);return}""")
rep(r"""dmg(h,n);if(b.own){if(SET.dn)dnum(p,n,head);hitm(head)}""", r"""dmg(h,n);if(b.own){HTn++;h.hb=3;if(SET.dn)dnum(p,n,head);hitm(head)}""")
rep(r"""if(run)upd(dt);else if(P){const gy=""", r"""if(run&&!paused)upd(dt);else if(P&&!run){const gy=""")
rep(r"""if(ok){S.remove(p.g);feed('Picked up '+nm(it))}""", r"""if(ok){S.remove(p.g);snd('pick');feed('Picked up '+nm(it))}""")
rep(r"""it.mag--;P.fire=W.rate;NZ.x=P.x;NZ.z=P.z;NZ.t=2.5;""", r"""it.mag--;P.fire=W.rate;NZ.x=P.x;NZ.z=P.z;NZ.t=2.5;SHn+=W.pel;snd('shot');""")
rep(r"""b.wp.mag--;""", r"""b.wp.mag--;snd('shot',Math.max(0,1-Math.hypot(b.x-P.x,b.z-P.z)/90)*.6);""")
rep(r"""function hitm(h){const e=$('hm');""", r"""function hitm(h){snd('hit');const e=$('hm');""")
rep(r"""function elim(b,head){""", r"""function elim(b,head){snd('elim');""")
rep(r"""return;c.o=1;c.an=.55;""", r"""return;snd('chest');c.o=1;c.an=.55;""")
rep(r"""tm=0;kills=0;mats=100;""", r"""tm=0;kills=0;SHn=0;HTn=0;mats=100;""")
rep(r"""' with '+kills+' eliminations.'}""", r"""' with '+kills+' eliminations, '+Math.round(tm)+'s played, '+(SHn?Math.round(Math.min(1,HTn/SHn)*100):0)+'% accuracy.'}""")
rep(r"""+kills+' eliminations.':""", r"""+kills+' eliminations, '+Math.round(tm)+'s played.':""")
# difficulty
rep(r"""e=(.4+d*.04)*ex/b.sk,""", r"""e=(.4+d*.04)*ex/b.sk*[1.7,1,.65][SET.diff|0],""")
rep(r"""if(!see)b.rx=.7;""", r"""if(!see)b.rx=.7*[1.6,1,.6][SET.diff|0];""")
rep(r"""(SET.sh?' checked':'')+'></label>';p.querySelector('select').value=SET.gfx}}""", r"""(SET.sh?' checked':'')+'></label><label>Bot difficulty <select data-k="diff"><option value="0">Easy</option><option value="1">Normal</option><option value="2">Hard</option></select></label><label>Sound <input type="checkbox" data-k="snd"'+(SET.snd?' checked':'')+'></label>';const ss=p.querySelectorAll('select');if(ss[0])ss[0].value=SET.gfx;if(ss[1])ss[1].value=SET.diff}}""")
# pause keys and input guards
rep(r"""setBind(rebind,c=='escape'?KB[rebind]:c);return}""", r"""setBind(rebind,c=='escape'?KB[rebind]:c);return}if((c=='escape'||c=='p')&&run&&!HE){setPause(!paused);return}""")
rep(r"""function keyAct(code,down){if(!run&&down)return;""", r"""function keyAct(code,down){if((!run||paused)&&down)return;""")
rep(r"""'#mp,#start,#end,#hbar,#mm'""", r"""'#mp,#start,#end,#hbar,#mm,#pause,#pm'""")
open(f,'w').write(s);print('ok')
