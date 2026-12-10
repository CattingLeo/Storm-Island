import sys
F='/home/user/storm-island-project/game/storm-island.html'
s=open(F).read()
def rep(o,n,cnt=1):
    global s
    c=s.count(o)
    if c!=cnt:
        print('BAD',c,repr(o[:90]));sys.exit(1)
    s=s.replace(o,n)

# ---------- Duos + player-count placeholders in descriptions
rep("MODES={solo:{n:'Solo',d:'100 players, every player for themselves. Last one standing wins.',bots:99,ts:1,spd:1,sz:620},trios:{n:'Trios',d:'99 players in 33 teams of 3. Two bot teammates carry your Reboot Card to a van.',bots:98,ts:3,spd:1,sz:620,rl:1},squads:{n:'Squads',d:'100 players in 25 teams of 4. Three bot teammates and Reboot Vans.',bots:99,ts:4,spd:1,sz:620,rl:1},reload:{n:'Reload',d:'40 players, solo, small map. Die and you drop back in from the sky, 2 times per match, until the endgame.',bots:39,ts:1,spd:1.15,sz:240,re:2},blitz:{n:'Blitz',d:'50 players, solo. The storm closes more than twice as fast.',bots:49,ts:1,spd:2.3,sz:620}}",
"MODES={solo:{n:'Solo',d:'{p} players, every player for themselves. Last one standing wins.',bots:99,ts:1,spd:1,sz:620},duos:{n:'Duos',d:'{p} players in {t} teams of 2. Your bot teammate can carry your Reboot Card to a van.',bots:99,ts:2,spd:1,sz:620,rl:1},trios:{n:'Trios',d:'{p} players in {t} teams of 3. Two bot teammates carry your Reboot Card to a van.',bots:98,ts:3,spd:1,sz:620,rl:1},squads:{n:'Squads',d:'{p} players in {t} teams of 4. Three bot teammates and Reboot Vans.',bots:99,ts:4,spd:1,sz:620,rl:1},reload:{n:'Reload',d:'{p} players, solo, small map. Die and you drop back in from the sky, 2 times per match, until the endgame.',bots:39,ts:1,spd:1.15,sz:240,re:2},blitz:{n:'Blitz',d:'{p} players, solo. The storm closes more than twice as fast.',bots:49,ts:1,spd:2.3,sz:620}}")

# ---------- helpers: player count per mode, match settings screen, crosshairs
HELP=r"""var PLV=0;
function pcOpts(k){const m=MODES[k]||MODES.solo,t=m.ts;return{mn:t*2,mx:Math.floor(100/t)*t,st:t,def:m.bots+1}}
function pcount(k){const o=pcOpts(k),v=(SET.pc||{})[k];if(!v)return o.def;return Math.max(o.mn,Math.min(o.mx,Math.round(v/o.st)*o.st))}
function mdFor(k){const m=Object.assign({},MODES[k]||MODES.solo);m.bots=pcount(k)-1;return m}
function dsc(k){const m=MODES[k]||MODES.solo,p=pcount(k);return m.d.replace('{p}',p).replace('{t}',Math.ceil(p/m.ts))}
function setPC(v){SET.pc=Object.assign({},SET.pc);SET.pc[SET.mode]=v;save();lobbyUI();menu('play')}
function msUI(){const k=SET.mode,m=MODES[k]||MODES.solo,o=pcOpts(k),p=pcount(k),ch=[...new Set([o.mn,10,20,50,80,100].map(v=>Math.max(o.mn,Math.min(o.mx,Math.round(v/o.st)*o.st))))];
return `<div class="msv"><div class="rw"><b>&#9881; Match settings · ${m.n}</b></div><div class="rw"><b>How many players? <span id="pcv">${p}</span>${m.ts>1?' <small id="pct">('+Math.ceil(p/m.ts)+' teams of '+m.ts+')</small>':''}</b>${ch.map(v=>`<button class="chip${v==p?' on':''}" data-pc="${v}">${v}</button>`).join('')}</div><input type="range" id="pcr" min="${o.mn}" max="${o.mx}" step="${o.st}" value="${p}"><div class="rw"><b>Building</b><button class="chip${SET.zb?'':' on'}" data-zb2="0">Build</button><button class="chip${SET.zb?' on':''}" data-zb2="1">Zero Build</button></div><div class="rw"><small>Normal ${m.n}: ${o.def} players. Fewer players means faster matches and smoother play on older devices.</small></div><div class="rw"><button class="chip done" data-ms="0">&#10003; Done</button></div></div>`}
const CHT={pistol:'pi',ar:'ar',ex:'ar',burst:'bu',smg:'sm',mini:'mi',sg:'sg',tac:'tc',rev:'rv',hr:'hr',sn:'sn',rpg:'rp'};
function chHTML(t){const L=(a,l,w)=>{w=w||2;return `<i style="width:${w}px;height:${l}px;left:${-w/2}px;top:0;transform-origin:${w/2}px 0;transform:rotate(${a}deg) translateY(var(--g))"></i>`},
D=(a,z)=>`<i style="width:${z}px;height:${z}px;left:${-z/2}px;top:0;border-radius:50%;transform-origin:${z/2}px 0;transform:rotate(${a}deg) translateY(calc(var(--g) - ${z/2}px))"></i>`,
R=(k,w,ds)=>`<i style="background:none;left:calc(-1*${k} - ${w}px);top:calc(-1*${k} - ${w}px);width:calc(2*${k});height:calc(2*${k});border:${w}px ${ds?'dashed':'solid'} #fff;border-radius:50%;box-shadow:0 0 2px #000,inset 0 0 2px #000"></i>`,
C='<b></b>',X=[0,90,180,270],Y=[45,135,225,315],G='var(--g)';
switch(t){case 'ar':return X.map(a=>L(a,10)).join('')+C;
case 'bu':return Y.map(a=>L(a,9)).join('')+C;
case 'pi':return [0,90,270].map(a=>L(a,7)).join('')+C;
case 'sm':return X.map(a=>D(a,5)).join('')+C;
case 'mi':return R(G,2,1)+C;
case 'sg':return R(G,2)+X.map(a=>L(a,7)).join('');
case 'tc':return R(G,2,1)+Y.map(a=>L(a,7)).join('');
case 'rv':return L(90,13)+L(270,13)+R('4px',1.5);
case 'hr':return X.map(a=>L(a,18,1.5)).join('')+C;
case 'sn':return R('7px',1.5)+C;
case 'rp':return R(G,2)+C+[0,1,2].map(i=>{const w=14-i*4;return `<i style="height:2px;width:${w}px;left:${-w/2}px;top:calc(var(--g) + ${8+i*7}px)"></i>`}).join('');
case 'pk':return R('8px',2);
case 'th':return C+'<i style="width:14px;height:2px;left:-7px;top:9px"></i><i style="width:8px;height:2px;left:-4px;top:15px"></i>';
default:return C}}
function xh(){const it=iv[sel],W=it&&it.w&&it.w!='pick'?WP[it.w]:null,e=$('ch'),t=W?CHT[it.w]||'ar':it&&it.w=='pick'?'pk':it&&it.c&&HL[it.c]&&HL[it.c].th?'th':'dot';e.style.display=P.drop||P.veh||(t=='sn'&&AIM>.85)?'none':'block';if(xh.t!==t){xh.t=t;e.innerHTML=chHTML(t)}
if(W)e.style.setProperty('--g',(W.pel>1?Math.max(12,(W.sp+P.bloom+.045)*innerHeight/2/Math.tan(C.fov*Math.PI/360)):Math.max(8,(W.sp+P.bloom)*(1-.55*AIM)*innerHeight/2+4))+'px')}
"""
rep("function xh(){const it=iv[sel],W=it&&it.w&&it.w!='pick'?WP[it.w]:null,e=$('ch');e.style.display=P.drop||P.veh?'none':'block';e.classList.toggle('nw',!W);if(W)e.style.setProperty('--g',Math.max(8,(W.sp+P.bloom)*(1-.55*AIM)*innerHeight/2+4)+'px')}\n",HELP)

# crosshair CSS: drop the old fixed 4-line layout, add a scope cross for the sniper
rep("#ch i:nth-child(1){left:-1px;top:calc(-1 * var(--g) - 10px);width:2px;height:10px}\n","")
rep("#ch i:nth-child(2){left:-1px;top:var(--g);width:2px;height:10px}\n","")
rep("#ch i:nth-child(3){top:-1px;left:calc(-1 * var(--g) - 10px);height:2px;width:10px}\n","")
rep("#ch i:nth-child(4){top:-1px;left:var(--g);height:2px;width:10px}\n","")
rep("#ch.nw i{display:none}\n","")
rep('id="ch"><i></i><i></i><i></i><i></i><b></b></div>','id="ch"><b></b></div>')
rep("#sc{inset:0;display:none;background:radial-gradient(circle at 50% 50%,transparent 0,transparent 24vh,#000 25.5vh)}",
    "#sc{inset:0;display:none;background:linear-gradient(#000,#000) 50% 50%/2px 48vh no-repeat,linear-gradient(#000,#000) 50% 50%/48vh 2px no-repeat,radial-gradient(circle at 50% 50%,transparent 0,transparent 24vh,#000 25.5vh)}")

# ---------- use the chosen player count
rep("MD=MODES[SET.mode]||MODES.solo;","MD=mdFor(SET.mode);",2)
rep("$('mpl').textContent=(m.bots+1)+' players'","$('mpl').textContent=pcount(SET.mode)+' players'")
rep("$('mdesc').textContent=m.d;","$('mdesc').textContent=dsc(SET.mode);")
rep("function endgame(){return STM.i>=3||bots.filter(b=>b.a).length<10}","function endgame(){return STM.i>=3||bots.filter(b=>b.a).length<Math.min(10,Math.ceil((MD.bots+1)/4))}")
rep("if(nd<=0&&al.length>3){","if(nd<=0&&al.length>3&&MD.bots>=20){")

# ---------- play tab: pick a mode -> Match settings button -> pick players
rep("if(tab=='play')p.innerHTML=Object.keys(MODES).map(k=>`<div class=\"card${k==SET.mode?' on':''}\" data-m=\"${k}\"><b>${MODES[k].n}</b><span>${MODES[k].d}</span></div>`).join('');",
    "if(tab=='play')p.innerHTML=PLV?msUI():Object.keys(MODES).map(k=>`<div class=\"card${k==SET.mode?' on':''}\" data-m=\"${k}\"><b>${MODES[k].n}</b><span>${dsc(k)}</span>${k==SET.mode?'<button class=\"msb\" data-ms=\"1\">&#9881; Match settings</button>':''}</div>`).join('');")
rep("$('mp').addEventListener('click',e=>{const t=e.target.closest('[data-m],[data-s],[data-g]');if(!t)return;",
    "$('mp').addEventListener('click',e=>{const t=e.target.closest('[data-ms],[data-pc],[data-zb2],[data-m],[data-s],[data-g]');if(!t)return;if(t.dataset.ms!=null){PLV=+t.dataset.ms;menu('play');return}if(t.dataset.pc){setPC(+t.dataset.pc);return}if(t.dataset.zb2!=null){SET.zb=+t.dataset.zb2;save();lobbyUI();menu('play');return}")
rep("function menu(tab){rebind=null;","function menu(tab){if(tab!==curTab)PLV=0;rebind=null;")
rep("if(tab=='play'){const q=SET.stats;","if(tab=='play'&&!PLV){const q=SET.stats;")
rep("$('bzb').onclick=","$('mp').addEventListener('input',e=>{if(e.target.id!='pcr')return;const m=MODES[SET.mode]||MODES.solo,v=+e.target.value,t=document.getElementById('pct');$('pcv').textContent=v;if(t)t.textContent='('+Math.ceil(v/m.ts)+' teams of '+m.ts+')'});\n$('mp').addEventListener('change',e=>{if(e.target.id=='pcr')setPC(+e.target.value)});\n$('msb').onclick=()=>{PLV=1;menu('play')};\n$('bzb').onclick=")
rep('<div id="bzb"><button data-zb="0">Build</button><button data-zb="1">Zero Build</button></div>',
    '<div id="bzb"><button data-zb="0">Build</button><button data-zb="1">Zero Build</button></div><button id="msb">&#9881; Match settings</button>')
rep(".chip.lock{",".msv{width:100%;display:flex;flex-direction:column;gap:14px;align-items:center}.msv input[type=range]{width:86%}.msv small{font-size:14px;opacity:.85}.chip.done{background:var(--sun);color:var(--ink);border-color:var(--ink);padding:0 22px}.card .msb{margin-top:6px;align-self:flex-start;font:15px var(--f);padding:5px 12px;border-radius:10px;border:2px solid var(--sun);background:rgba(0,0,0,.3);color:#fff}#msb{font:15px var(--f);padding:6px;border-radius:10px;border:3px solid #fff;background:transparent;color:#fff;margin-top:2px}.chip.lock{")

open(F,'w').write(s);print('ok')
