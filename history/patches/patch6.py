import sys,re
f='/mnt/user-data/outputs/storm-island.html'
s=open(f).read()
def rep(o,n):
    global s
    assert s.count(o)==1,('BAD',o[:80],s.count(o))
    s=s.replace(o,n,1)

# CSS + HTML
rep(r"""#mm{position:fixed;left:calc(16px + env(safe-area-inset-left));top:calc(52px + env(safe-area-inset-top));width:130px;height:130px;border-radius:50%;border:3px solid #fff;background:rgba(60,150,70,.85);pointer-events:none}""",
r"""#mm{position:fixed;left:calc(16px + env(safe-area-inset-left));top:calc(52px + env(safe-area-inset-top));width:150px;height:150px;border-radius:50%;border:3px solid #fff;background:rgba(60,150,70,.85);pointer-events:auto;opacity:var(--ho,1)}
#mm.big{left:50%;top:50%;width:min(78vh,78vw);height:min(78vh,78vw);translate:none!important;scale:1!important;transform:translate(-50%,-50%);border-radius:14px;z-index:6;opacity:1}
.b,#hb{opacity:var(--ho,1)}
.hedit #L,.hedit #Rz{pointer-events:none}
.hedit .b,.hedit #hb,.hedit #mm,.hedit #bars,.hedit #am,.hedit #top,.hedit #sm,.hedit #mt,.hedit #feed,.hedit #pl{pointer-events:auto!important;outline:2px dashed #ffd23f;min-width:24px;min-height:20px}
.hedit #op,.hedit #pu,.hedit #pn{display:flex!important}
.hedit #pl:empty::before{content:"Item name"}.hedit #feed:empty::before{content:"Kill feed"}
.chip.kb{font-size:15px;height:32px}
#hbar{display:none;position:fixed;left:50%;top:10px;transform:translateX(-50%);z-index:9;gap:10px;align-items:center;background:rgba(27,19,64,.92);padding:8px 14px;border-radius:12px;border:3px solid #ffd23f;font-size:18px}""")
rep(r"""<canvas id="mm" width="130" height="130"></canvas>""", r"""<canvas id="mm" width="150" height="150"></canvas><div id="hbar">Drag any button or panel to move it <button class="chip" id="hres">Reset</button><button class="chip" id="hdone">Done</button></div>""")
rep(r"""<button data-t="set">Settings</button>""", r"""<button data-t="ctl">Controls</button><button data-t="set">Settings</button>""")

# state
rep(r"""bm=0,CB=0,psel=0,PT=null,sprint=0,sprT=0,""", r"""bm=0,CB=0,psel=0,PT=null,sprint=0,sprT=0,SB=0,mapBig=false,""")
rep(r"""tok:0};""", r"""tok:0,stats:{m:0,w:0,k:0,b:0},keys:{},hud:{},hs:1,ho:1};""")
rep(r"""function loadSet(){try{Object.assign(SET,JSON.parse(localStorage.ssSet||'{}'))}catch(e){}applySet()}""", r"""function loadSet(){try{Object.assign(SET,JSON.parse(localStorage.ssSet||'{}'))}catch(e){}KB=Object.assign({},DK,SET.keys);applySet()}""")
rep(r"""function applySet(){C.fov=SET.fov;""", r"""function applySet(){applyHud();C.fov=SET.fov;""")
rep(r"""function menu(tab){menuOld(tab);if(tab=='locker')lockerUI()}""", r"""function menu(tab){rebind=null;menuOld(tab);if(tab=='locker')lockerUI();if(tab=='ctl')ctlUI();if(tab=='play'){const q=SET.stats;$('mp').insertAdjacentHTML('beforeend','<div class="rw"><b>Career (saved on this device)</b><span>Matches '+q.m+' · Wins '+q.w+' · Eliminations '+q.k+' · Best placement '+(q.b?'#'+q.b:'-')+' · Pirate tokens '+(SET.tok||0)+'</span></div>')}}""")
rep(r"""function end(w){run=0;const n=bots.filter(b=>b.a).length+1;""", r"""function end(w){run=0;const n=bots.filter(b=>b.a).length+1;{const q=SET.stats;q.m++;q.k+=kills;if(w)q.w++;if(!q.b||n<q.b)q.b=n;save()}""")

# slide fixes
rep(r"""if(slide&&(P.on||P.y-gh(P.x,P.z,P.y)<.35)&&!P.drop&&!P.sl&&!P.wait&&!P.veh){""", r"""if(slide)SB=.35;slide=0;SB-=dt;if(SB>0&&(P.on||P.y-gh(P.x,P.z,P.y)<.35)&&!P.drop&&!P.sl&&!P.wait&&!P.veh){SB=0;""")
rep(r"""P.ss=Math.min(34,P.ss+(-sl*22-3.2)*dt);""", r"""P.ss=Math.min(34,P.ss+(-sl*22-7-P.ss*.55)*dt);""")
rep(r"""P.g.rotation.y=P.yaw+Math.PI;{const s3=""", r"""P.g.rotation.y=P.sl?Math.atan2(P.sx,P.sz):P.yaw+Math.PI;{const s3=""")

# minimap
a=s.index('function drawMM(){');b=s.index('\nfunction world(dt)',a)
MM=r"""function drawMM(){const cv=$('mm'),N=mapBig?460:150;if(cv.width!=N){cv.width=N;cv.height=N}const c=mmc,R0=sr(tm),h=N/2,big=mapBig,k=big?h/(MD.sz*1.1):h/115,fx0=-Math.sin(P.yaw),fz0=-Math.cos(P.yaw),rx0=Math.cos(P.yaw),rz0=-Math.sin(P.yaw);
const T2=(x,z)=>{if(big)return[h+x*k,h+z*k];const dx=x-P.x,dz=z-P.z;return[h+(dx*rx0+dz*rz0)*k,h-(dx*fx0+dz*fz0)*k]};
c.clearRect(0,0,N,N);c.fillStyle='#4f9a45';c.fillRect(0,0,N,N);
for(const b of HI){const p=T2(b[0],b[1]);c.fillStyle=b[3]<0?'rgba(40,140,220,.8)':'rgba(120,100,70,'+Math.min(.5,b[3]/50)+')';c.beginPath();c.arc(p[0],p[1],b[2]*k*(b[3]<0?1:.8),0,6.283);c.fill()}
c.fillStyle='#e8d9b5';for(const q of HS){const p=T2(q[0],q[1]),z=big?(q[2]?7:5):(q[2]?10:7);c.fillRect(p[0]-z/2,p[1]-z/2,z,z)}
c.fillStyle='#ffd23f';cs.forEach(o=>{if(!o.o){const p=T2(o.x,o.z);c.beginPath();c.arc(p[0],p[1],3.5,0,6.283);c.fill()}});
c.fillStyle='#9fe0ff';vehs.forEach(v=>{const p=T2(v.x,v.z);c.fillRect(p[0]-2,p[1]-2,4,4)});
c.fillStyle='#40e0ff';vans.forEach(v=>{const p=T2(v.x,v.z);c.fillRect(p[0]-4,p[1]-4,8,8)});pk.forEach(q=>{if(q.it.card){const p=T2(q.x,q.z);c.fillRect(p[0]-3,p[1]-3,6,6)}});
if(MD.rl){const bd=bots.find(b=>b.team&&b.a);if(bd){const p=T2(bd.x,bd.z);c.fillStyle='#2f7bff';c.beginPath();c.arc(p[0],p[1],4.5,0,6.283);c.fill()}}
if(BUS.visible){const p=T2(BU.x,BU.z);c.fillStyle='#fff';c.fillRect(p[0]-4,p[1]-4,8,8)}
const sc=T2(0,0);c.fillStyle='rgba(107,43,217,.55)';c.beginPath();c.rect(0,0,N,N);c.moveTo(sc[0]+R0*k,sc[1]);c.arc(sc[0],sc[1],R0*k,0,6.283,true);c.fill('evenodd');c.strokeStyle='#c9a6ff';c.lineWidth=2;c.beginPath();c.arc(sc[0],sc[1],R0*k,0,6.283);c.stroke();
const pp=T2(P.x,P.z);c.save();c.translate(pp[0],pp[1]);c.rotate(big?-P.yaw:0);c.fillStyle='#fff';c.strokeStyle='#000';c.lineWidth=1.5;c.beginPath();c.moveTo(0,-8);c.lineTo(6,6);c.lineTo(-6,6);c.closePath();c.fill();c.stroke();c.restore()}"""
s=s[:a]+MM+s[b:]

# disable old key handlers
rep(r"""addEventListener('keydown',e=>{const c=e.key.toLowerCase();k[c]=1;""", r"""addEventListener('keydown',e=>{if(1)return;const c=e.key.toLowerCase();k[c]=1;""")
rep(r"""addEventListener('keyup',e=>k[e.key.toLowerCase()]=0);""", r"""addEventListener('keyup',e=>{});""")

# input / controls / hud block
BLK=r"""const DK={fwd:'w',back:'s',left:'a',right:'d',jump:' ',sprint:'shift',slide:'control',fire:'mouse0',aim:'mouse2',reload:'r',use:'e',pick:'g',next:'h',wall:'z',floor:'x',ramp:'c',mat:'b',map:'m',s1:'1',s2:'2',s3:'3',s4:'4',s5:'5',lookL:'arrowleft',lookR:'arrowright',lookU:'arrowup',lookD:'arrowdown'};
const AN2={fwd:'Move forward',back:'Move back',left:'Move left',right:'Move right',jump:'Jump / glider',sprint:'Sprint (hold)',slide:'Slide',fire:'Fire / use item',aim:'Aim',reload:'Reload',use:'Open / drive / reboot',pick:'Pick up',next:'Next item',wall:'Build wall',floor:'Build floor',ramp:'Build ramp',mat:'Switch material',map:'Big map',s1:'Slot 1',s2:'Slot 2',s3:'Slot 3',s4:'Slot 4',s5:'Slot 5',lookL:'Look left',lookR:'Look right',lookU:'Look up',lookD:'Look down'};
const HOLD={fwd:'w',back:'s',left:'a',right:'d',fire:'f',sprint:'shift',lookL:'lkL',lookR:'lkR',lookU:'lkU',lookD:'lkD'},HIDS=['fire','jump','rl','sd','spr','aim','op','pu','pn','bw','bf','br','bm','hb','mm','bars','am','top','sm','mt','feed','pl'];
let KB=Object.assign({},DK),rebind=null,HE=0,hd=null,lastPT='';
const kname=c=>!c?'None':c=='mouse0'?'Left click':c=='mouse1'?'Middle click':c=='mouse2'?'Right click':c==' '?'Space':c=='control'?'Ctrl':c.startsWith('arrow')?'Arrow '+c.slice(5):c.length==1?c.toUpperCase():c[0].toUpperCase()+c.slice(1);
function cycMat(){bm=(bm+1)%3;$('bm').textContent=['Wood','Stone','Metal'][bm]}
function toggleMap(){mapBig=!mapBig;$('mm').classList.toggle('big',mapBig)}
function act2(a,down,code){const h=HOLD[a];if(h)k[h]=down?1:0;if(a=='jump')k[' ']=down?1:0;
if(a=='aim'&&code&&code.startsWith('mouse')){aim=down?1:0;return}
if(!down)return;
if(a=='jump')jump=1;else if(a=='slide')slide=1;else if(a=='aim')aim=aim?0:1;else if(a=='reload')reload();else if(a=='use')interact();else if(a=='pick')pickIt();else if(a=='next')psel++;else if(a=='wall')build('w');else if(a=='floor')build('f');else if(a=='ramp')build('r');else if(a=='mat')cycMat();else if(a=='map')toggleMap();else if(a.length==2&&a[0]=='s')sel=+a[1]-1}
function keyAct(code,down){if(!run&&down)return;for(const a in KB)if(KB[a]===code)act2(a,down,code)}
function setBind(a,c){for(const o in KB)if(KB[o]===c)KB[o]='';KB[a]=c;SET.keys=Object.assign({},KB);save();rebind=null;ctlUI()}
function ctlUI(){const rows=Object.keys(DK).map(a=>`<button class=\"chip kb${rebind==a?' on':''}\" data-r=\"${a}\">${AN2[a]}: ${rebind==a?'press a key or mouse button':kname(KB[a])}</button>`).join('');
$('mp').innerHTML='<div class=\"rw\"><b>HUD</b><button class=\"chip\" data-h=\"edit\">Edit HUD layout</button><button class=\"chip\" data-h=\"reset\">Reset layout</button><label>Button size <output>'+SET.hs+'</output><input type=\"range\" data-k=\"hs\" min=\".7\" max=\"1.5\" step=\".05\" value=\"'+SET.hs+'\"></label><label>HUD opacity <output>'+SET.ho+'</output><input type=\"range\" data-k=\"ho\" min=\".3\" max=\"1\" step=\".05\" value=\"'+SET.ho+'\"></label></div><div class=\"rw\"><b>Keyboard and mouse (tap an action, then press the new key)</b>'+rows+'<button class=\"chip\" data-h=\"kreset\">Reset keys</button></div>'}
function applyHud(){document.documentElement.style.setProperty('--ho',SET.ho);for(const id of HIDS){const e=$(id);if(!e)continue;const o=SET.hud[id]||[0,0];e.style.translate=o[0]+'px '+o[1]+'px';if(e.classList.contains('b')||id=='hb'||id=='mm')e.style.scale=SET.hs}}
function hudEdit(on){HE=on;document.body.classList.toggle('hedit',!!on);$('start').style.display=on?'none':'flex';$('hbar').style.display=on?'flex':'none';if(!on)menu('ctl')}
$('hdone').onclick=()=>hudEdit(0);$('hres').onclick=()=>{SET.hud={};save();applyHud()};
$('mp').addEventListener('click',e=>{const r=e.target.closest('[data-r]');if(r){rebind=r.dataset.r;ctlUI();return}const h=e.target.closest('[data-h]');if(!h)return;const v=h.dataset.h;if(v=='edit')hudEdit(1);else if(v=='reset'){SET.hud={};save();applyHud()}else if(v=='kreset'){KB=Object.assign({},DK);SET.keys={};save();ctlUI()}});
$('mm').addEventListener('pointerdown',e=>{if(HE)return;e.stopPropagation();toggleMap()});
document.addEventListener('pointerdown',e=>{lastPT=e.pointerType;if(!HE)return;const t=e.target.closest('.b,#hb,#mm,#bars,#am,#top,#sm,#mt,#feed,#pl');if(!t||!HIDS.includes(t.id))return;e.stopPropagation();e.preventDefault();const o=SET.hud[t.id]||[0,0];hd={id:t.id,x:e.clientX,y:e.clientY,ox:o[0],oy:o[1]};if(t.setPointerCapture)t.setPointerCapture(e.pointerId)},true);
document.addEventListener('pointermove',e=>{if(!HE||!hd)return;e.stopPropagation();const nx=hd.ox+e.clientX-hd.x,ny=hd.oy+e.clientY-hd.y;SET.hud[hd.id]=[Math.round(nx),Math.round(ny)];$(hd.id).style.translate=Math.round(nx)+'px '+Math.round(ny)+'px'},true);
document.addEventListener('pointerup',()=>{if(HE&&hd){hd=null;save()}},true);
addEventListener('keydown',e=>{const c=e.key.toLowerCase();if(rebind){e.preventDefault();setBind(rebind,c=='escape'?KB[rebind]:c);return}if(e.target&&/INPUT|SELECT/.test(e.target.tagName))return;if(e.repeat)return;if([' ','arrowup','arrowdown','arrowleft','arrowright','control','tab'].includes(c))e.preventDefault();keyAct(c,true)});
addEventListener('keyup',e=>keyAct(e.key.toLowerCase(),false));
addEventListener('mousedown',e=>{if(lastPT==='touch')return;if(rebind){e.preventDefault();setBind(rebind,'mouse'+e.button);return}if(!run||HE||(e.target.closest&&e.target.closest('#mp,#start,#end,#hbar,#mm')))return;if(!document.pointerLockElement&&R.domElement.requestPointerLock&&e.button==0){R.domElement.requestPointerLock();return}keyAct('mouse'+e.button,true)});
addEventListener('mouseup',e=>{if(lastPT!=='touch')keyAct('mouse'+e.button,false)});
addEventListener('contextmenu',e=>e.preventDefault());
addEventListener('wheel',e=>{if(run&&!(e.target.closest&&e.target.closest('#mp')))sel=(sel+(e.deltaY>0?1:4))%5},{passive:true});
addEventListener('mousemove',e=>{if(document.pointerLockElement&&run&&!HE){const m=.0022*SET.sens*(1-.45*AIM);P.yaw-=e.movementX*m;P.pitch=Math.max(-.5,Math.min(1,P.pitch+e.movementY*m))}});
addEventListener('pagehide',save);document.addEventListener('visibilitychange',save);
function reload(){const it=iv[sel]"""
rep(r"""function reload(){const it=iv[sel]""", BLK)
# arrow-key look (runs every frame in fxUpd)
rep(r"""FK+=((P.sl?7:0)""", r"""{const lk=dt*2.4*SET.sens*(1-.45*AIM);if(k.lkL)P.yaw+=lk;if(k.lkR)P.yaw-=lk;if(k.lkU)P.pitch=Math.max(-.5,P.pitch-lk*.6);if(k.lkD)P.pitch=Math.min(1,P.pitch+lk*.6)}FK+=((P.sl?7:0)""")
open(f,'w').write(s);print('ok')
