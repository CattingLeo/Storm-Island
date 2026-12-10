import sys
F='/home/user/storm-island-project/game/storm-island.html'
s=open(F).read()
def rep(o,n,cnt=1):
    global s
    c=s.count(o)
    if c!=cnt:
        print('BAD',c,repr(o[:90]));sys.exit(1)
    s=s.replace(o,n)

# ---------- new items: classic weapons (Reload / Blitz) and the Shockwave Grenade
rep(",ex:{n:'Storm Rifle'",
    ",hvy:{n:'Heavy Assault Rifle',s:'Heavy AR',dm:36,rate:.2,mag:25,rl:2.6,v:175,sp:.004,bl:.009,pel:1,a:'m'},drum:{n:'Drum Gun',s:'Drum',dm:19,rate:.085,mag:40,rl:2.8,v:155,sp:.011,bl:.004,pel:1,a:'l'},dbsg:{n:'Double Barrel',s:'Double',dm:11,rate:.3,mag:2,rl:2.6,v:125,sp:.012,bl:.02,pel:9,a:'s',life:.3},ex:{n:'Storm Rifle'")
rep("gren:{n:'Grenade',t:.35,th:1,st:6,q:3}}","gren:{n:'Grenade',t:.35,th:1,st:6,q:3},shock:{n:'Shockwave Grenade',t:.35,th:1,st:6,q:2}}")
rep("gren:'#7f9f55'};","gren:'#7f9f55',shock:'#7f8cff'};IC.hvy=IC.ar+'<rect x=\"14\" y=\"3\" width=\"10\" height=\"4\"/>';IC.drum=IC.smg+'<circle cx=\"22\" cy=\"20\" r=\"5\"/>';IC.dbsg=IC.sg+'<rect x=\"10\" y=\"3\" width=\"32\" height=\"3\"/>';IC.shock='<circle cx=\"22\" cy=\"13\" r=\"7\"/><circle cx=\"22\" cy=\"13\" r=\"10.5\" fill=\"none\" stroke=\"#9fe0ff\" stroke-width=\"2.5\"/>';")
rep("const w={burst:'ar',tac:'sg',hr:'sn',rev:'pistol',ex:'ar'}[w0]||w0;","const w={burst:'ar',tac:'sg',hr:'sn',rev:'pistol',ex:'ar',hvy:'ar',drum:'smg',dbsg:'sg'}[w0]||w0;")
rep("const CHT={pistol:'pi',ar:'ar',ex:'ar',","const CHT={pistol:'pi',ar:'ar',ex:'ar',hvy:'ar',drum:'sm',dbsg:'sg',")
rep("else if(c=='spl'||c=='gren'){","else if(c=='shock'){const q=new T.Mesh(new T.SphereGeometry(.24,10,8),L(0x5a6bff,0x5a6bff)),r=new T.Mesh(new T.TorusGeometry(.32,.045,6,18),L(0x9fe0ff,0x9fe0ff));r.rotation.x=Math.PI/2;g.add(q,r)}else if(c=='spl'||c=='gren'){")

# ---------- loot pools
LPDEF=r"""var LPK='br';const LP={
br:{n:'Battle Royale',d:'The standard pool with the chest odds from your screenshot. 80% of chest spots have a chest and 14% of chests are rare.',ws:['pistol','pistol','ar','ar','ar','burst','burst','smg','smg','sg','sg','sg','tac','tac','sn','hr','rev','mini','rpg'],rr:[[38,78,95,99],[0,71.5,98,99.4],[0,18.1,83.7,95.1]],cw:[['band',13.1],['ssh',15],['med',10.9],['pot',36.7],['chug',4],['fizz',4.5],['spl',4]],fu:[['gren',.12]],cu:[['gren',.25]],cr:.8,rc:.14,fl:1,ex:1},
zb:{n:'Zero Build',d:'Same weapons, but more shields and utility, Shockwave Grenades for mobility and no building materials. You drop in with a Pistol, a Small Shield Potion and 2 Shockwave Grenades, and fall damage can not eliminate you.',ws:['pistol','pistol','ar','ar','ar','burst','burst','smg','smg','sg','sg','sg','tac','tac','sn','hr','rev','mini','rpg'],rr:[[38,78,95,99],[0,71.5,98,99.4],[0,18.1,83.7,95.1]],cw:[['band',11],['ssh',20],['med',10],['pot',36],['chug',5],['fizz',5],['spl',7]],fu:[['shock',.1],['gren',.08]],cu:[['shock',.4],['gren',.2]],cr:.8,rc:.14,fl:1,ex:1,nm:1,nofall:1,start:[{w:'pistol',r:0},{c:'ssh',n:1},{c:'shock',n:2}]},
reload:{n:'Reload (classic)',d:'A classic pool with the Heavy Assault Rifle, Drum Gun and Double Barrel. Every chest spot has a chest, more chests are rare, there is more floor loot, rarity is higher and Shockwave Grenades are in the pool.',ws:['ar','ar','ar','hvy','hvy','hvy','burst','sg','sg','sg','dbsg','dbsg','tac','tac','drum','drum','smg','pistol','rev','hr','sn','rpg'],rr:[[20,55,85,96],[0,45,85,95],[0,10,60,88]],cw:[['band',12],['ssh',16],['med',10],['pot',30],['chug',6],['fizz',6],['spl',6]],fu:[['shock',.1],['gren',.08]],cu:[['shock',.3],['gren',.15]],cr:1,rc:.18,fl:1.3,ex:2},
blitz:{n:'Blitz (top tier)',d:'Mostly rare, epic and legendary weapons and faster heals. Every chest spot has a chest, a quarter of them are rare, and there is extra floor loot.',ws:['ar','ar','ar','hvy','hvy','burst','burst','smg','smg','smg','drum','sg','sg','sg','tac','tac','rev','rev','pistol','sn','hr','rpg','mini'],rr:[[5,25,60,85],[0,15,55,82],[0,0,30,70]],cw:[['band',8],['ssh',18],['med',14],['pot',25],['chug',10],['fizz',10],['spl',15]],fu:[['shock',.1],['gren',.1]],cu:[['shock',.3],['gren',.25]],cr:1,rc:.25,fl:1.4,ex:3}};
function poolKeyFor(k,zb){return k=='reload'?'reload':k=='blitz'?'blitz':zb?'zb':'br'}
function poolKey(){return MD.n=='Reload'?'reload':MD.n=='Blitz'?'blitz':(SET.zb||MD.zb)?'zb':'br'}
function rollU(list){for(const u of list)if(Math.random()<u[1])return u[0];return null}
function startKit(){const L=LP[LPK];if(!L||!L.start)return;L.start.forEach((it,i)=>{const o=Object.assign({},it);if(o.w){o.mag=WP[o.w].mag;o.ga=1;am[WP[o.w].a]=(am[WP[o.w].a]||0)+WP[o.w].mag*2}iv[i+1]=o})}
function lootInfo(){const L=LP[poolKeyFor(SET.mode,SET.zb)],rn=['Common','Uncommon','Rare','Epic','Legendary'],t=L.rr[1],pc=[t[0],t[1]-t[0],t[2]-t[1],t[3]-t[2],100-t[3]];
return `<div class="rw"><b>Loot pool · ${L.n}</b></div><div class="rw lp">${[...new Set(L.ws)].map(w=>`<span>${WP[w].n}</span>`).join('')}${[...new Set([...L.cw.map(c=>c[0]),...L.cu.map(c=>c[0])])].map(c=>`<span class="h">${HL[c].n}</span>`).join('')}</div><div class="rw"><small>${L.d} Chest weapon: ${pc.map((v,i)=>v>0?rn[i]+' '+(+v.toFixed(1))+'%':'').filter(Boolean).join(', ')}.</small></div>`}
function shockAt(x,y,z,own){snd('boom',.3);burst(x,y+.5,z,0x7f8cff,30,10);burst(x,y+.5,z,0xffffff,10,6);flash(new T.Vector3(x,y+.5,z),0x9fb0ff,3);const R=6.5;
{const dx=P.x-x,dz=P.z-z,d=Math.hypot(dx,P.y+1-y,dz);if(d<R&&P.hp>0&&!P.veh&&!P.bus&&!P.wait&&!P.drop){const h=Math.hypot(dx,dz),ux=h>.3?dx/h:-Math.sin(P.yaw),uz=h>.3?dz/h:-Math.cos(P.yaw);P.vy=29;P.on=0;P.y+=.05;P.kx=ux*14;P.kz=uz*14;P.sw=1;P.sl=0;feed('Shockwave! No fall damage on this landing')}}
for(const b of bots){if(!b.a||b.veh||b.bus||b.air)continue;if(Math.hypot(b.x-x,b.y+1-y,b.z-z)<R){b.vy=20;b.on=0;b.y+=.05}}}
"""
rep("function rollR(src){const r=Math.random()*100;if(src==2)return r<18.1?1:r<83.7?2:r<95.1?3:4;if(src==1)return r<71.5?1:r<98?2:r<99.4?3:4;return r<38?0:r<78?1:r<95?2:r<99?3:4}",
    LPDEF+"function rollR(src){const t=(LP[LPK]||LP.br).rr[src==2?2:src==1?1:0],r=Math.random()*100;let i=0;while(i<4&&r>=t[i])i++;return i}")
rep("function rollC(){let t=0;for(const c of CW)t+=c[1];let r=Math.random()*t;for(const c of CW){",
    "function rollC(){const W=(LP[LPK]||LP.br).cw;let t=0;for(const c of W)t+=c[1];let r=Math.random()*t;for(const c of W){")
rep("function mkW(src){const w=WS[Math.random()*WS.length|0];","function mkW(src){const ws=(LP[LPK]||LP.br).ws,w=ws[Math.random()*ws.length|0];")
rep("function loot(x,z,n,gw,cy){let i=0;","function loot(x,z,n,gw,cy){const L=LP[LPK]||LP.br;let i=0;")
rep("const sp=Math.random()*100<(gw==2?.685:.369),","const sp=Math.random()*100<(gw==2?.685:.369)*(L.ex||1),")
rep("if(Math.random()<.25)put({c:'gren',n:HL.gren.q});put({mt:Math.random()*3|0,n:gw==2?50:30});",
    "for(const u of L.cu)if(Math.random()<u[1])put({c:u[0],n:HL[u[0]].q});if(!L.nm)put({mt:Math.random()*3|0,n:gw==2?50:30});")
rep("const c=Math.random()<.12?'gren':rollC();it={c,n:HL[c].q}}else if(r<.8)it={mt:",
    "const c=rollU(L.fu)||rollC();it={c,n:HL[c].q}}else if(r<.8&&!L.nm)it={mt:")
rep("cpos.forEach(p=>cs.push(mkChest(p,Math.random()<.14)));for(let i=0;i<Math.round(MD.sz*.75);i++)",
    "LPK=poolKey();const L=LP[LPK];cpos.forEach(p=>{if(Math.random()<L.cr)cs.push(mkChest(p,Math.random()<L.rc))});for(let i=0;i<Math.round(MD.sz*.75*L.fl);i++)")

# ---------- start kit (Zero Build) at match start and on reboot
rep("run=1;iv=[{w:'pick'},null,null,null,null,null];sel=0;am={l:0,m:0,s:0,h:0,r:0};P.use=0;P.rel=0;",
    "run=1;LPK=poolKey();iv=[{w:'pick'},null,null,null,null,null];sel=0;am={l:0,m:0,s:0,h:0,r:0};startKit();P.use=0;P.rel=0;P.kx=P.kz=0;P.sw=0;")
rep("P.g.visible=true;iv=[{w:'pick'},null,null,null,null,null];sel=0;$('wt')","P.g.visible=true;iv=[{w:'pick'},null,null,null,null,null];sel=0;startKit();$('wt')")

# ---------- Shockwave Grenade behaviour
rep("function throwG(o,d,by,own){const m=consMesh('gren');m.position.copy(o);S.add(m);gz.push({m,p:o.clone(),v:d.clone().multiplyScalar(24).add(new T.Vector3(0,5,0)),t:2.2,by,own})}",
    "function throwG(o,d,by,own,k){k=k||'gren';const m=consMesh(k);m.position.copy(o);S.add(m);gz.push({m,p:o.clone(),v:d.clone().multiplyScalar(24).add(new T.Vector3(0,5,0)),t:k=='shock'?3:2.2,by,own,k})}")
rep("if(bhit(np,g.own,g.by,1)){g.v.multiplyScalar(-.3)}","if(bhit(np,g.own,g.by,1)){if(g.k=='shock')g.t=0;g.v.multiplyScalar(-.3)}")
rep("if(g.p.y<gy+.2){g.p.y=gy+.2;","if(g.p.y<gy+.2){if(g.k=='shock')g.t=0;g.p.y=gy+.2;")
rep("if(g.t<=0){S.remove(g.m);gz.splice(i,1);boom(g.p.x,g.p.y,g.p.z,6,75,g.by,g.own)}",
    "if(g.t<=0){S.remove(g.m);gz.splice(i,1);if(g.k=='shock')shockAt(g.p.x,g.p.y,g.p.z,g.own);else boom(g.p.x,g.p.y,g.p.z,6,75,g.by,g.own)}")
rep("throwG(new T.Vector3(P.x,P.y+1.7,P.z),rc.ray.direction,null,1)","throwG(new T.Vector3(P.x,P.y+1.7,P.z),rc.ray.direction,null,1,it.c)")
# knockback from the shockwave, and no fall damage after one
rep("if(!P.drop&&(jump||k[' '])&&P.on)P.vy=9;",
    "if(P.kx||P.kz){mv(P,P.kx*dt,P.kz*dt);const f=P.on?Math.max(0,1-dt*8):Math.max(0,1-dt*.5);P.kx*=f;P.kz*=f;if(Math.abs(P.kx)+Math.abs(P.kz)<.3)P.kx=P.kz=0}if(!P.drop&&(jump||k[' '])&&P.on)P.vy=9;")
rep("if(fh>12.5){const d=Math.round((fh-12.5)*8.7);P.hp-=d;hurt(d);P.fd=(P.fd||0)+d;feed(P.hp<=0?'You fell to your death':'Fall damage: '+d)}}}",
    "if(fh>12.5&&!P.sw){let d=Math.round((fh-12.5)*8.7);if(LP[LPK].nofall)d=Math.min(d,Math.max(0,Math.ceil(P.hp)-1));if(d>0){P.hp-=d;hurt(d);P.fd=(P.fd||0)+d;feed(P.hp<=0?'You fell to your death':'Fall damage: '+d)}}}if(P.on)P.sw=0;}")
# bots do not treat throwables as heals
rep("it.c=='gren'?0:b.hl<3","HL[it.c].th?0:b.hl<3")
rep("else if(it.c!='gren')b.hl=Math.min(5,","else if(!HL[it.c].th)b.hl=Math.min(5,")

# ---------- show the loot pool in Match settings
rep("<div class=\"rw\"><small>Normal ${m.n}: ${o.def} players.","${lootInfo()}<div class=\"rw\"><small>Normal ${m.n}: ${o.def} players.")
rep(".msv{",".lp{gap:5px}.lp span{font-size:13px;padding:3px 8px;border-radius:9px;background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.4)}.lp span.h{border-color:#57e389}.msv{")

open(F,'w').write(s);print('ok')
