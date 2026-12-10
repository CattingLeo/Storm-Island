#!/usr/bin/env python3
"""Patch 20b: Battle Pass (Season 1: Storm Surge), emotes, pickaxes and weapon wraps.

Battle Pass:
- New "Battle Pass" tab in the lobby. 50 tiers, free for everyone, 1,000 XP per tier.
  Tier 1 is unlocked straight away.
- Rewards: 9 outfits, 6 emotes, 4 pickaxes, 6 weapon wraps, 6 headgear, 5 back blings,
  5 glider colors, 2 glider styles, 5 bullet trails, 2 outfit colors.
  All original designs.
- Tap a tier to see it on your character in the lobby (outfits, headgear, back bling,
  gliders, pickaxes, wraps, emotes). Unlocked rewards can be equipped there or in the
  Locker. Locked ones show the tier they unlock at.
- XP: the match XP you already got (eliminations, placement, time, win), plus chests
  opened and storm circles survived, plus quests.
- Quests: 3 daily quests (new ones every day at midnight, 500 XP each) and 8 season
  quests (1,500 to 3,000 XP). Progress counts during the match and a message pops up in
  the feed when one is done.
- The level box in the top right of the lobby now shows your Battle Pass tier and the
  next reward; tap it to open the pass.
- End of match: XP, new tier and any rewards unlocked.
- Progress is saved with the rest of your save (device and account).

Emotes: key T (can be changed in Controls) or the new Emote button. "Hello There" is free;
6 more are in the pass. Moving, jumping, shooting or switching slots stops the emote.
Pickaxes: the pickaxe you hold now shows in your hand (patch 20a) and has 4 pass styles.
Weapon wraps: change the color/pattern of the gun in your hand.
"""
import sys
p = sys.argv[1] if len(sys.argv) > 1 else '/home/user/storm-island-project/game/storm-island.html'
s = open(p, encoding='utf8').read()


def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:120])
    s = s.replace(a, b)


# ------------------------------------------------------------------ saved settings
rep("keys:{},hud:{},hs:1,ho:1};", "keys:{},hud:{},hs:1,ho:1,em:0,pk:0,wr:0,bp:null};")

# ------------------------------------------------------------------ new outfit parts
DRESS = r"""
if(s.gog){const m=L(s.gog),gm=new T.MeshPhongMaterial({color:0x9fe0ff,shininess:90});A(new T.TorusGeometry(.285,.03,6,20),m,0,2.0,0).rotation.x=Math.PI/2;[-1,1].forEach(k=>{A(new T.CylinderGeometry(.075,.075,.07,12),m,k*.1,2.03,.23).rotation.x=Math.PI/2;A(new T.CylinderGeometry(.06,.06,.075,12),gm,k*.1,2.03,.245).rotation.x=Math.PI/2})}
if(s.scarf){const m=L(s.scarf);A(new T.TorusGeometry(.25,.075,8,18),m,0,1.62,0).rotation.x=Math.PI/2;A(bx(.14,.42,.05),m,.13,1.38,.27).rotation.z=.15}
if(s.hood){const m=L(s.hood),h=A(new T.SphereGeometry(.35,16,12,0,Math.PI*2,0,Math.PI*.6),m,0,1.86,-.04);h.rotation.x=-.55;A(new T.ConeGeometry(.12,.28,8),m,0,1.86,-.38).rotation.x=-1.9}
if(s.ears){const m=L(s.ears),w=L(0xffffff);[-1,1].forEach(k=>{A(new T.ConeGeometry(.09,.24,4),m,k*.16,2.15,0).rotation.z=-k*.25;A(new T.ConeGeometry(.045,.13,4),w,k*.16,2.13,.045).rotation.z=-k*.25});A(bx(.28,.12,.03),w,0,1.76,.265)}
if(s.tail){const m=L(s.tail),t=A(new T.SphereGeometry(.16,12,9),m,0,.86,-.45);t.scale.set(.8,.8,2.2);t.rotation.x=.6;A(new T.SphereGeometry(.09,8,6),L(0xffffff),0,.63,-.7)}
g.add(x);u.xt=x;u.xl=xl}"""
rep("\ng.add(x);u.xt=x;u.xl=xl}", DRESS)

# ------------------------------------------------------------------ new headgear (t 8..13; 7 is the pirate hat)
HATS = r"""else if(t==8){m=new T.Group();const k=new T.MeshLambertMaterial({color:0x222222}),b=new T.Mesh(new T.TorusGeometry(.31,.035,6,18,Math.PI),k);b.position.y=1.9;m.add(b);for(const s of[-1,1]){const e=new T.Mesh(new T.CylinderGeometry(.12,.12,.09,14),M);e.position.set(s*.3,1.86,0);e.rotation.z=Math.PI/2;m.add(e)}}
else if(t==9){m=new T.Group();const a=new T.Mesh(new T.ConeGeometry(.2,.5,16),new T.MeshLambertMaterial({color:0xff4dc4})),b=new T.Mesh(new T.SphereGeometry(.07,8,6),new T.MeshLambertMaterial({color:0xffd23f})),r=new T.Mesh(new T.TorusGeometry(.15,.025,6,16),new T.MeshLambertMaterial({color:0x4cd9ff}));a.position.y=2.36;b.position.y=2.63;r.position.y=2.3;r.rotation.x=Math.PI/2;m.add(a,b,r);m.rotation.z=.12}
else if(t==10){m=new T.Group();const w=new T.MeshLambertMaterial({color:0xf4f4f4}),pk=new T.MeshLambertMaterial({color:0xff9fc0});for(const s of[-1,1]){const e=new T.Mesh(new T.SphereGeometry(.08,10,8),w),i=new T.Mesh(new T.SphereGeometry(.045,8,6),pk);e.scale.set(1,3.2,.5);e.position.set(s*.12,2.38,0);e.rotation.z=-s*.15;i.scale.set(1,3.2,.4);i.position.set(s*.12,2.36,.03);i.rotation.z=-s*.15;m.add(e,i)}}
else if(t==11){m=new T.Group();const a=new T.Mesh(new T.TorusGeometry(.29,.05,6,22),M);a.rotation.x=Math.PI/2;a.position.y=2.0;const b=new T.Mesh(new T.BoxGeometry(.06,.18,.04),M);b.position.set(.08,1.92,-.3);b.rotation.z=.4;m.add(a,b)}
else if(t==12){m=new T.Group();const c2=new T.MeshLambertMaterial({color:0x3a2a8a}),a=new T.Mesh(new T.CylinderGeometry(.48,.48,.04,22),c2),b=new T.Mesh(new T.ConeGeometry(.27,.72,18),c2),r=new T.Mesh(new T.TorusGeometry(.27,.03,6,18),new T.MeshLambertMaterial({color:0xffd23f}));a.position.y=2.1;b.position.set(.04,2.47,0);b.rotation.z=-.22;r.position.y=2.14;r.rotation.x=Math.PI/2;m.add(a,b,r)}
else if(t==13){m=new T.Group();const gd=new T.MeshLambertMaterial({color:0xffc02e}),fl=new T.MeshBasicMaterial({color:0xff7a1c}),a=new T.Mesh(new T.TorusGeometry(.26,.035,6,20),gd);a.rotation.x=Math.PI/2;a.position.y=2.12;m.add(a);for(let i=0;i<7;i++){const q=new T.Mesh(new T.ConeGeometry(.055,.24-(i%2)*.06,6),i%2?new T.MeshBasicMaterial({color:0xffd23f}):fl),an=i/7*Math.PI*2;q.position.set(Math.cos(an)*.26,2.24,Math.sin(an)*.26);m.add(q)}}
else{m=new T.Mesh(new T.SphereGeometry(.32,8,6,0,6.28,0,1.6),M);m.position.y=1.9}
g.add(m);return m}"""
rep("else{m=new T.Mesh(new T.SphereGeometry(.32,8,6,0,6.28,0,1.6),M);m.position.y=1.9}\ng.add(m);return m}", HATS)

# ------------------------------------------------------------------ new back bling (t 4..8)
rep("else{for(const s of[-1,1]){const j=new T.Mesh(new T.CylinderGeometry(.13,.15,.8,8),M);",
    "else if(t==3){for(const s of[-1,1]){const j=new T.Mesh(new T.CylinderGeometry(.13,.15,.8,8),M);")
PACKS = r"""m.add(j)}}
else if(t==4){const d=new T.Mesh(new T.CylinderGeometry(.42,.42,.08,26),M),r=new T.Mesh(new T.TorusGeometry(.42,.04,8,26),new T.MeshLambertMaterial({color:0xffd23f})),c=new T.Mesh(new T.CylinderGeometry(.14,.14,.1,14),new T.MeshLambertMaterial({color:0xffd23f}));d.rotation.x=c.rotation.x=Math.PI/2;d.position.set(0,1.15,-.33);r.position.set(0,1.15,-.37);c.position.set(0,1.15,-.38);m.add(d,r,c)}
else if(t==5){const j=consMesh('chug');j.scale.setScalar(.95);j.position.set(0,1.1,-.52);j.rotation.z=.25;m.add(j)}
else if(t==6){const gm=new T.Group(),wd=new T.MeshLambertMaterial({color:0xd0402a}),dk=new T.MeshLambertMaterial({color:0x2b1a10});const b1=new T.Mesh(new T.SphereGeometry(.24,14,10),wd),b2=new T.Mesh(new T.SphereGeometry(.19,14,10),wd),nk=new T.Mesh(new T.BoxGeometry(.08,.7,.05),dk),hd=new T.Mesh(new T.BoxGeometry(.13,.16,.05),dk),ho=new T.Mesh(new T.CylinderGeometry(.06,.06,.1,12),dk);b1.scale.z=b2.scale.z=.35;b1.position.y=-.12;b2.position.y=.16;nk.position.y=.6;hd.position.y=1.0;ho.rotation.x=Math.PI/2;ho.position.set(0,.02,.06);gm.add(b1,b2,nk,hd,ho);gm.position.set(0,.95,-.42);gm.rotation.z=.75;m.add(gm)}
else if(t==7){const gm=new T.Group(),bl=new T.Mesh(new T.BoxGeometry(.09,1.1,.03),new T.MeshLambertMaterial({color:0xdde6ee})),gd=new T.Mesh(new T.BoxGeometry(.36,.07,.08),new T.MeshLambertMaterial({color:0xffd23f})),hl=new T.Mesh(new T.CylinderGeometry(.035,.035,.24,8),new T.MeshLambertMaterial({color:0x4a2f1f})),pm=new T.Mesh(new T.SphereGeometry(.05,8,6),new T.MeshLambertMaterial({color:0xffd23f}));bl.position.y=.55;hl.position.y=-.12;pm.position.y=-.26;gm.add(bl,gd,hl,pm);gm.position.set(0,1.05,-.34);gm.rotation.z=-.6;m.add(gm)}
else if(t==8){const o=new T.Mesh(new T.SphereGeometry(.2,16,12),new T.MeshBasicMaterial({color:0x9a6aff})),r1=new T.Mesh(new T.TorusGeometry(.3,.03,6,24),new T.MeshLambertMaterial({color:0xffd23f})),r2=r1.clone(),b=new T.Mesh(new T.ConeGeometry(.06,.22,4),new T.MeshBasicMaterial({color:0xffd23f}));o.position.set(0,1.25,-.48);r1.position.copy(o.position);r2.position.copy(o.position);r1.rotation.y=.6;r2.rotation.x=Math.PI/2;r2.rotation.y=-.5;b.position.set(0,1.25,-.26);b.rotation.x=Math.PI/2;m.add(o,r1,r2,b)}
g.add(m);return m}"""
rep("m.add(j)}}\ng.add(m);return m}", PACKS)

# glider styles 3 (Saucer) and 4 (Kite)
rep("new T.ConeGeometry(2.6,1.1,14)][SET.gs||0];",
    "new T.ConeGeometry(2.6,1.1,14),new T.CylinderGeometry(2.9,1.2,.5,26),new T.ConeGeometry(2.8,.8,4)][SET.gs||0];")

# ------------------------------------------------------------------ pickaxe styles, wraps, emotes, pass data
rep("const PKX=[{n:'Trusty Pick',t:0,h:0x8a5a2b,c:0x9aa0a6}];",
    "const PKX=[{n:'Trusty Pick',t:0,h:0x8a5a2b,c:0x9aa0a6},{n:'Frost Fang',t:1,h:0xe8f4ff,c:0x7fdcff,e:0x1a5a7a},{n:'Ember Axe',t:2,h:0x2a1610,c:0xff7a1c,e:0x7a2a00},{n:'Neon Wrench',t:3,h:0x15151f,c:0x2ff3ff,e:0x0a6a7a},{n:'Storm Hammer',t:4,h:0x3a1a80,c:0x7b3cff,e:0x2a0a60}];")
rep("function wrapG(m){}",
    r"""const WRP=[{n:'None'},{n:'Arctic Camo',p:'camo',c:[0xeef3f7,0xb8c4cc,0x8a96a3]},{n:'Lava Flow',p:'vein',c:[0x2a0a00,0xff5a00],e:0x3a0a00},{n:'Toxic Glow',c:0x4a7a18,e:0x2a6a00},{n:'Royal Gold',c:0xffc02e,e:0x4a3000},{n:'Galaxy',p:'star',c:[0x1c1640,0xffffff],e:0x120a30},{n:'Candy Stripe',p:'strp',c:[0xffffff,0xff4d6d]}],WRT={};
function wrapTex(k){if(WRT[k])return WRT[k];const w=WRP[k],cv=document.createElement('canvas');cv.width=cv.height=64;const x=cv.getContext('2d'),c=w.c,h=v=>'#'+v.toString(16).padStart(6,'0');x.fillStyle=h(c[0]);x.fillRect(0,0,64,64);
if(w.p=='camo'){for(let i=0;i<16;i++){x.fillStyle=h(c[1+i%2]);x.beginPath();x.ellipse(Math.random()*64,Math.random()*64,5+Math.random()*9,3+Math.random()*6,Math.random()*3,0,6.3);x.fill()}}
else if(w.p=='vein'){x.strokeStyle=h(c[1]);x.lineWidth=3;for(let i=0;i<6;i++){x.beginPath();let px=Math.random()*64,py=0;x.moveTo(px,py);while(py<64){px+=Math.random()*16-8;py+=8;x.lineTo(px,py)}x.stroke()}}
else if(w.p=='star'){x.fillStyle=h(c[1]);for(let i=0;i<24;i++)x.fillRect(Math.random()*64,Math.random()*64,1.6,1.6)}
else{x.fillStyle=h(c[1]);for(let i=-64;i<64;i+=16){x.beginPath();x.moveTo(i,0);x.lineTo(i+8,0);x.lineTo(i+72,64);x.lineTo(i+64,64);x.fill()}}
const t=new T.CanvasTexture(cv);t.wrapS=t.wrapT=T.RepeatWrapping;return WRT[k]=t}
function wrapMat(k){const w=WRP[k];if(!w||!k)return null;return w.m||(w.m=w.p?new T.MeshLambertMaterial({map:wrapTex(k),emissive:w.e||0}):new T.MeshLambertMaterial({color:w.c,emissive:w.e||0}))}
function wrapG(m,k){const W=wrapMat(k==null?SET.wr|0:k);if(!W)return;m.traverse(o=>{if(o.isMesh&&o.material&&o.material.color&&o.material.color.getHex()===0x2b2f3a)o.material=W})}
const EMS=[{n:'Hello There'},{n:'Victory Flex'},{n:'Robot Groove'},{n:'Spin Cycle'},{n:'Jumping Jacks'},{n:'Cheer Squad'},{n:'Disco Point'}];
function emReset(g){const c=g.children;for(const i of[2,4,5,6])c[i].rotation.set(0,0,0);c[6].rotation.x=-1.25;g.rotation.z=0}
function emPose(g,id,t){const c=g.children,aL=c[5],aR=c[6],lL=c[2],lR=c[4],S=Math.sin;for(const q of[aL,aR,lL,lR])q.rotation.set(0,0,0);let y=0,ry=0,rz=0;
if(id==0){aR.rotation.z=2.5+.35*S(t*9);aL.rotation.z=-.08;y=.02*S(t*9)}
else if(id==1){const p=S(t*6);aL.rotation.z=-2.1-.3*p;aR.rotation.z=2.1+.3*p;aL.rotation.x=aR.rotation.x=-.4;lL.rotation.z=-.14;lR.rotation.z=.14;y=.08*Math.abs(p)}
else if(id==2){const s=S(t*4)>0?1:-1,u=S(t*8)>0?1:0;aL.rotation.x=s>0?-1.55:-.2;aR.rotation.x=s>0?-.2:-1.55;aL.rotation.z=-.15;aR.rotation.z=.15;ry=.35*s;lL.rotation.x=u?-.35:0;lR.rotation.x=u?0:-.35;y=.03*u}
else if(id==3){ry=t*8;aL.rotation.z=-1.55;aR.rotation.z=1.55;y=.06*Math.abs(S(t*8))}
else if(id==4){const p=(1-Math.cos(t*7))/2;aL.rotation.z=-(.15+2.75*p);aR.rotation.z=.15+2.75*p;lL.rotation.z=-.38*p;lR.rotation.z=.38*p;y=.3*p}
else if(id==5){const j=Math.max(0,S(t*5));aL.rotation.z=-(2.5+.45*S(t*10));aR.rotation.z=2.5+.45*S(t*10+Math.PI);y=.28*j;lL.rotation.x=lR.rotation.x=-.25*j}
else{const u=S(t*4)>0;aR.rotation.z=u?2.6:.7;aR.rotation.x=u?-.3:-.5;aL.rotation.z=-.5;aL.rotation.x=.3;rz=.1*S(t*4);lL.rotation.x=u?-.4:0;lR.rotation.x=u?0:-.4;y=.04*Math.abs(S(t*4))}
return{y,ry,rz}}
function emote(id){if(!run||paused||P.hp<=0||P.bus||P.drop||P.veh||P.wait||!P.on||P.using)return;if(id==null)id=SET.em|0;if(!own('em',id))id=0;P.cr=0;aim=0;P.em={id,t:0,s:sel}}
function emUpd(dt,sp){if(!P.em)return;const e=P.em;e.t+=dt;if(sp>1.2||firing||k.f||!P.on||P.hp<=0||P.veh||P.drop||P.wait||P.using||sel!==e.s||e.t>20){P.em=null;emReset(P.g);return}const o=emPose(P.g,e.id,e.t);P.g.position.y+=o.y;P.g.rotation.y+=o.ry;P.g.rotation.z=o.rz}""")
rep("if(key[0]=='p')m=pickMesh(+key.slice(1));",
    "if(key[0]=='p')m=pickMesh(+key.slice(1));\nelse if(key[0]=='G'){m=gunMesh('ar',RA[3][1]);m.scale.setScalar(.42);m.position.set(.2,.03,0);wrapG(m,+key.slice(1))}")
rep("heldSet(heldKey());armPose();", "heldSet(heldKey());armPose();emUpd(dt,s3);")

# ------------------------------------------------------------------ the pass itself
BP = r"""
const BPN='Season 1: Storm Surge',BPT=50,BPX=1000,SK0=SK.length;
SK.push({n:'Volt Rider',b:0x1a1d29,l:0x111318,h:0,hd:0x1a1d29,vis:0xffd23f,neon:0xffd23f,gl:0x111318,st:0xffd23f,bp:1},
{n:'Coral Queen',b:0xff7a6b,l:0x1f8a8a,h:0,hr:0x2fd0c0,fl:0xffd23f,gl:0xffb3a8,st:0x1f8a8a,bp:8},
{n:'Sky Pilot',b:0x7a4a2a,l:0x3a3a2a,h:0,hr:0x3a2414,gog:0x5a3a1a,scarf:0xf4f0e6,gl:0x3a2414,st:0x2a1a10,bp:15},
{n:'Frost Warden',b:0xbfe8ff,l:0x5a8ab0,h:0,e:0x10304a,hr:0xffffff,scarf:0xffffff,ey:0x2a8ab0,gl:0xe8f6ff,st:0x5a8ab0,bp:22},
{n:'Midnight Fox',b:0xff7a1c,l:0x1b1d26,h:0,hd:0xff7a1c,ears:0xff7a1c,tail:0xff7a1c,gl:0x1b1d26,st:0x1b1d26,bp:29},
{n:'Circuit Breaker',b:0x23262e,l:0x15171c,h:0,hd:0x3a3f4a,gl:0x15171c,st:0x15171c,vis:0x2ff3ff,neon:0x2ff3ff,ant:1,bp:35},
{n:'Bloom Warden',b:0x3f8a3a,l:0x5a3f22,h:0,hr:0x2a5a20,fl:0xff8fbf,camo:0x6aba50,gl:0x5a3f22,st:0x3a2814,bp:41},
{n:'Night Mage',b:0x2a1a5a,l:0x1a103a,h:0,hr:-1,hood:0x2a1a5a,e:0x0a0420,stars:1,ey:0x9fe0ff,gl:0x1a103a,st:0x120a28,bp:49},
{n:'Stormbreaker',b:0x5a2bd8,l:0x1c0e50,h:0,e:0x2a0a80,le:0x0a0430,hr:0xeaeaea,cape:0x3a1a90,bolt:0xffd23f,ey:0xfff2a0,gl:0xffd23f,st:0xffd23f,stars:1,bp:50});
HT.push('Pirate Hat','Headphones','Party Hat','Bunny Ears','Sweatband','Wizard Hat','Flame Crown');
PK.push('Shield Disc','Mini Jug','Guitar','Sword','Storm Cell');GS.push('Saucer','Kite');
GC.push(0x00e5ff,0xff7a1c,0x16161c,0xffffff,0xff2fd0);TC.push(0xff3b3b,0xffa020,0x30ffb0,0x9fe8ff,0xffd700);OC.push(0x00c8b0,0x1a1c48);
const TCN={6:'Red Streak',7:'Orange Blaze',8:'Mint Spark',9:'Ice Beam',10:'Gold Rush'},GCN={5:'Cyan Sky',6:'Sunset',7:'Shadow',8:'Cloud',9:'Magenta Pop'},OCN={9:'Teal',10:'Midnight'};
const BPR=[['skin',SK0],['em',1],['wr',1],['tr',6],['hat',9],['gl',5],['pk',1],['skin',SK0+1],['pack',5],['em',2],
['oc',9],['wr',2],['hat',10],['gs',3],['skin',SK0+2],['tr',7],['pack',4],['em',3],['pk',2],['gl',6],
['wr',3],['skin',SK0+3],['hat',11],['tr',8],['pack',6],['em',4],['gl',7],['oc',10],['skin',SK0+4],['wr',4],
['hat',12],['pk',3],['gs',4],['tr',9],['skin',SK0+5],['pack',7],['em',5],['gl',8],['wr',5],['hat',13],
['skin',SK0+6],['tr',10],['pack',8],['gl',9],['pk',4],['wr',6],['hat',14],['em',6],['skin',SK0+7],['skin',SK0+8]],BPL={};
BPR.forEach((r,i)=>BPL[r[0]+':'+r[1]]=i+1);
const BTN={skin:'Outfit',em:'Emote',wr:'Weapon wrap',tr:'Bullet trail',hat:'Headgear',gl:'Glider color',pk:'Pickaxe',pack:'Back bling',oc:'Outfit color',gs:'Glider style'};
const QD=[{id:'kill',n:'Eliminate {g} opponents',g:3},{id:'chest',n:'Open {g} chests',g:5},{id:'heal',n:'Use {g} healing items',g:4},{id:'dmg',n:'Deal {g} damage to opponents',g:600},{id:'circle',n:'Survive {g} storm circles',g:4},{id:'top25',n:'Finish in the top 25',g:1},{id:'drive',n:'Drive {g} m in a car',g:300},{id:'mats',n:'Gather {g} materials',g:200},{id:'head',n:'Hit {g} headshots',g:4},{id:'throw',n:'Throw {g} grenades or items',g:3},{id:'match',n:'Play {g} matches',g:3}],
QS=[{k:'s1',id:'win',n:'Win a match',g:1,x:3000},{k:'s2',id:'kill',n:'Eliminate {g} opponents',g:25,x:2500},{k:'s3',id:'chest',n:'Open {g} chests',g:40,x:2000},{k:'s4',id:'match',n:'Play {g} matches',g:10,x:2000},{k:'s5',id:'dmg',n:'Deal {g} damage to opponents',g:5000,x:2500},{k:'s6',id:'top10',n:'Finish in the top 10 ({g} times)',g:5,x:2500},{k:'s7',id:'circle',n:'Survive {g} storm circles',g:30,x:2000},{k:'s8',id:'jug',n:'Drink {g} Jugs (Reload)',g:2,x:1500}],QDX=500;
let MQ={ch:0,ci:0,t0:1,scl:0},BPSEL=0,LPV={};
const qName=d=>d.n.replace('{g}',d.g>=1000?d.g.toLocaleString('en-US'):d.g);
function dayN(){return Math.floor((Date.now()-new Date().getTimezoneOffset()*6e4)/864e5)}
function pickDaily(day){let a=(day*2654435761)>>>0;const r=()=>(a=(Math.imul(a,1664525)+1013904223)>>>0)/4294967296,ix=[...QD.keys()],o=[];while(o.length<3){const j=Math.floor(r()*ix.length);o.push({i:ix.splice(j,1)[0],p:0,c:0})}return o}
function bpS(){let b=SET.bp;if(!b||b.s!==1)b=SET.bp={s:1,xp:0,d:-1,dq:[],sq:{},sd:{}};const d=dayN();if(b.d!==d){b.d=d;b.dq=pickDaily(d)}return b}
function bpTier(){return Math.min(BPT,1+Math.floor(bpS().xp/BPX))}
function bpName(r){const k=r[0],v=r[1];return k=='skin'?SK[v].n:k=='em'?EMS[v].n:k=='wr'?WRP[v].n:k=='pk'?PKX[v].n:k=='hat'?HT[v]:k=='pack'?PK[v]:k=='gs'?GS[v]:k=='tr'?TCN[v]:k=='gl'?GCN[v]:k=='oc'?OCN[v]:''}
function bpAdd(n){const b=bpS(),t0=bpTier();b.xp+=Math.round(n);const t1=bpTier();if(t1>t0&&run)feed('Battle Pass tier '+t1+'! New: '+bpName(BPR[t1-1]));return t1-t0}
function qev(ev,n){if(!(n>0))return;const b=bpS(),done=[];
for(const q of b.dq){const d=QD[q.i];if(d.id!==ev||q.c)continue;q.p=Math.min(d.g,q.p+n);if(q.p>=d.g){q.c=1;done.push([qName(d),QDX])}}
for(const d of QS){if(d.id!==ev||b.sd[d.k])continue;b.sq[d.k]=Math.min(d.g,(b.sq[d.k]||0)+n);if(b.sq[d.k]>=d.g){b.sd[d.k]=1;done.push([qName(d),d.x])}}
for(const m of done){if(run)feed('Quest complete: '+m[0]+'  +'+m[1]+' XP');MQ.qd=(MQ.qd||0)+1;bpAdd(m[1])}if(done.length)save()}
function bpEnd(xp,n,w){qev('match',1);if(n<=25)qev('top25',1);if(n<=10)qev('top10',1);if(w)qev('win',1);bpAdd(xp);const t=bpTier(),nw=[];for(let i=MQ.t0+1;i<=t;i++)nw.push(bpName(BPR[i-1])+' ('+BTN[BPR[i-1][0]].toLowerCase()+')');return{t,up:t-MQ.t0,nw}}
function bpEq(r){return SET[r[0]]===r[1]}
function bpIcon(r){const k=r[0],v=r[1],h=hx;let c='#ffd23f',body='';
if(k=='skin'){const q=SK[v];body=`<circle cx="24" cy="11" r="7" fill="${h(q.hd||0xffd9b0)}"/><rect x="15" y="18" width="18" height="15" rx="5" fill="${h(q.b)}"/><rect x="16" y="32" width="7" height="12" rx="3" fill="${h(q.l)}"/><rect x="25" y="32" width="7" height="12" rx="3" fill="${h(q.l)}"/><rect x="9" y="19" width="6" height="13" rx="3" fill="${h(q.b)}"/><rect x="33" y="19" width="6" height="13" rx="3" fill="${h(q.b)}"/>`}
else if(k=='em')body='<circle cx="20" cy="10" r="5" fill="#ffd23f"/><path d="M20 15v15M20 30l-6 12M20 30l6 12M20 19l-9-7M20 19l9-7" stroke="#ffd23f" stroke-width="3.5" stroke-linecap="round" fill="none"/><path d="M34 8v12a3 3 0 1 1-2-3V6l8-2v4z" fill="#fff"/>';
else if(k=='wr'){const w=WRP[v],q=Array.isArray(w.c)?w.c:[w.c,w.c];body=`<rect x="4" y="17" width="34" height="9" rx="2" fill="${h(q[0])}" stroke="#fff" stroke-width="1.5"/><rect x="36" y="19" width="9" height="4" fill="${h(q[0])}"/><rect x="18" y="25" width="6" height="12" rx="2" fill="${h(q[1]||q[0])}"/><rect x="6" y="24" width="8" height="8" rx="2" fill="${h(q[1]||q[0])}"/>`}
else if(k=='tr'){c=h(TC[v]);body=`<path d="M6 40L30 16M14 42L38 18M22 44L44 22" stroke="${c}" stroke-width="4" stroke-linecap="round"/><circle cx="34" cy="12" r="5" fill="${c}"/>`}
else if(k=='hat')body='<path d="M8 30c0-12 7-20 16-20s16 8 16 20z" fill="#ffd23f"/><rect x="4" y="29" width="40" height="6" rx="3" fill="#fff"/>';
else if(k=='gl'||k=='gs'){c=k=='gl'?h(GC[v]):'#fff';body=`<path d="M4 22C10 8 38 8 44 22z" fill="${c}" stroke="#fff" stroke-width="1.5"/><path d="M8 22l14 18M40 22L26 40" stroke="#fff" stroke-width="2"/><circle cx="24" cy="40" r="3" fill="#ffd23f"/>`}
else if(k=='pk'){const q=PKX[v];body=`<path d="M12 42L32 14" stroke="${h(q.h)}" stroke-width="5" stroke-linecap="round"/><path d="M14 12C24 4 36 6 42 16L34 18C30 13 24 12 18 16z" fill="${h(q.c)}" stroke="#fff" stroke-width="1.2"/>`}
else if(k=='pack')body='<rect x="11" y="12" width="26" height="30" rx="7" fill="#ffd23f"/><rect x="16" y="24" width="16" height="10" rx="3" fill="#fff"/><path d="M17 12a7 7 0 0 1 14 0" stroke="#fff" stroke-width="3" fill="none"/>';
else if(k=='oc'){c=h(OC[v]);body=`<path d="M24 5C16 18 12 24 12 30a12 12 0 0 0 24 0c0-6-4-12-12-25z" fill="${c}" stroke="#fff" stroke-width="2"/>`}
return `<svg viewBox="0 0 48 48">${body}</svg>`}
function bpPrevEnd(){if(!P)return;if(LPV.k)applySkin();if(GL.parent===P.g&&!run){P.g.remove(GL);GL.position.y=0;GL.scale.setScalar(1)}if(LPV.em!=null)emReset(P.g);LPV={};if(!run)heldSet('')}
function bpPrev(r){if(!P)return;bpPrevEnd();const k=r[0],v=r[1];LPV={k};
if(k=='skin'||k=='hat'||k=='pack'||k=='oc'||k=='gl'||k=='gs'){const sv={skin:SET.skin,hat:SET.hat,pack:SET.pack,oc:SET.oc,gl:SET.gl,gs:SET.gs};if(k=='skin'){SET.skin=v;SET.oc=-1;SET.hat=0}else SET[k]=v;applySkin();Object.assign(SET,sv);if(k=='gl'||k=='gs'){P.g.add(GL);GL.scale.setScalar(.6);GL.position.y=1.1}}
else if(k=='em'){LPV.em=v;LPV.t0=tmL}
else if(k=='pk')LPV.held='p'+v;else if(k=='wr')LPV.held='G'+v}
function lbPrev(){heldSet(LPV.held||'');if(LPV.em==null)P.g.children[6].rotation.x=HLD?-1.25:-.15;if(GL.parent===P.g){GL.scale.setScalar(.6);GL.position.y=1.1}if(LPV.em!=null){const t=tmL-LPV.t0;if(t<8){const o=emPose(P.g,LPV.em,t);P.g.position.y+=o.y;P.g.rotation.y+=o.ry;P.g.rotation.z=o.rz}else{emReset(P.g);LPV.em=null}}}
const qRow=(n,p,g,x,d)=>`<div class="q${d?' done':''}"><span>${n}</span><i><u style="width:${Math.min(100,p/g*100)}%"></u></i><em>${d?'Done':Math.floor(p).toLocaleString('en-US')+'/'+g.toLocaleString('en-US')}</em><small>+${x.toLocaleString('en-US')} XP</small></div>`;
function passUI(){const b=bpS(),t=bpTier(),x=b.xp%BPX,mx=t>=BPT,old=$('bpr'),sl=old?old.scrollLeft:null;if(!BPSEL)BPSEL=Math.min(BPT,t+(t<BPT?1:0));
const r=BPR[BPSEL-1],ow=own(r[0],r[1]),eq=ow&&bpEq(r),nm=new Date(),mn=new Date(nm);mn.setHours(24,0,0,0);const ml=Math.max(0,mn-nm),hh=Math.floor(ml/36e5),mm=Math.floor(ml%36e5/6e4);
let h=`<div class="bp"><div class="bph"><div><b>${BPN}</b><span>Battle Pass · free for everyone · ${BPT} tiers · get XP from matches and quests</span></div><div class="bpt"><em>TIER</em><strong>${t}</strong></div></div>`;
h+=`<div class="bpx"><i style="width:${mx?100:x/BPX*100}%"></i><span>${mx?'Max tier! Every reward unlocked':x+' / '+BPX+' XP to tier '+(t+1)}</span></div>`;
h+=`<div class="bpd"><div class="ic">${bpIcon(r)}</div><div class="tx"><small>Tier ${BPSEL} · ${BTN[r[0]]}</small><b>${bpName(r)}</b><span>${ow?(eq?'Equipped':'Unlocked'):'Unlocks at tier '+BPSEL}</span></div><div class="bpb">${r[0]=='em'?'<button class="chip" data-bpv="1">Play</button>':'<button class="chip" data-bpv="1">Preview</button>'}${ow&&!eq?'<button class="chip done" data-bpe="1">Equip</button>':''}</div></div>`;
h+='<div class="bpr" id="bpr">'+BPR.map((q,i)=>{const n=i+1;return `<button class="bpc${n<=t?' ow':''}${n==BPSEL?' on':''}${n==t?' cur':''}${q[0]=='skin'?' big':''}" data-bpt="${n}"><small>${n}</small>${bpIcon(q)}<span>${bpName(q)}</span></button>`}).join('')+'</div>';
h+='<div class="bpq"><b>Daily quests</b><small>New quests in '+hh+'h '+mm+'m</small>'+b.dq.map(q=>{const d=QD[q.i];return qRow(qName(d),q.c?d.g:q.p,d.g,QDX,q.c)}).join('')+'<b>Season quests</b>'+QS.map(d=>qRow(qName(d),b.sd[d.k]?d.g:(b.sq[d.k]||0),d.g,d.x,b.sd[d.k])).join('')+'</div></div>';
$('mp').innerHTML=h;const tr=$('bpr');if(tr&&tr.querySelector){if(sl!=null)tr.scrollLeft=sl;else{const c=tr.querySelector('.on');if(c)tr.scrollLeft=c.offsetLeft-tr.clientWidth/2+c.offsetWidth/2}}}
$('mp').addEventListener('click',e=>{const t=e.target.closest('[data-bpt],[data-bpe],[data-bpv]');if(!t)return;
if(t.dataset.bpt){BPSEL=+t.dataset.bpt;bpPrev(BPR[BPSEL-1]);passUI();return}const r=BPR[BPSEL-1];
if(t.dataset.bpe&&own(r[0],r[1])){SET[r[0]]=r[1];if(r[0]=='skin')SET.oc=-1;save();bpPrev(r);passUI();return}if(t.dataset.bpv)bpPrev(r)});
"""
rep("let MD=MODES.solo,curTab='play';", "let MD=MODES.solo,curTab='play';" + BP)

# real quest hook replaces the 20a stub
rep("\nfunction qev(){}\n", "\n")

# ownership + requirement text
rep("own=(k,v)=>{if(k!='skin')return true;", "own=(k,v)=>{const bt=BPL[k+':'+v];if(bt)return bpTier()>=bt;if(k!='skin')return true;")
rep("req=s=>s.lv?'Level '+s.lv:", "req=s=>s.bp?'Battle Pass tier '+s.bp:s.lv?'Level '+s.lv:")

# locker: tier label on locked chips, and rows for emotes, pickaxes and wraps
rep("data-c=\"${k}\" data-v=\"${v}\"${it.c!=null?` style=\"background:${hx(it.c)}\"`:''}>${it.l||''}</button>`",
    "data-c=\"${k}\" data-v=\"${v}\"${it.c!=null?` style=\"background:${hx(it.c)}\"`:''}>${it.l||''}${k!='skin'&&!own(k,v)&&BPL[k+':'+v]?'<small> tier '+BPL[k+':'+v]+'</small>':''}</button>`")
rep("+row('Bullet trail','tr',TC.map(c=>({c})))}",
    "+row('Bullet trail','tr',TC.map(c=>({c})))+row('Emote (key T or the Emote button)','em',EMS.map(e=>({l:e.n})))+row('Pickaxe','pk',PKX.map(q=>({l:q.n})))+row('Weapon wrap','wr',WRP.map(q=>({l:q.n})))}")

# tab, level box, menu hooks
rep('<button data-t="play">Play</button><button data-t="locker">Locker</button>',
    '<button data-t="play">Play</button><button data-t="pass">Battle Pass</button><button data-t="locker">Locker</button>')
rep("function menu(tab){if(tab!==curTab)PLV=0;rebind=null;menuOld(tab);",
    "function menu(tab){if(tab!==curTab)PLV=0;if(tab!=='pass'){bpPrevEnd();BPSEL=0}rebind=null;menuOld(tab);if(tab=='pass')passUI();")
rep("$('lvn').textContent='Level '+lv;$('lvb').style.width=((SET.xp||0)%1000)/10+'%';{const nx=SK.map((q,i)=>[q,i]).filter(a=>a[0].lv&&!own('skin',a[1])).sort((a,b)=>a[0].lv-b[0].lv)[0];$('lvx').textContent=nx?'Next: '+nx[0].n+' at Level '+nx[0].lv:''}",
    "{const t=bpTier();$('lvn').textContent='Level '+lv+' · Tier '+t;$('lvb').style.width=(t>=BPT?100:bpS().xp%BPX/BPX*100)+'%';$('lvx').textContent=t<BPT?'Next: '+bpName(BPR[t])+' at tier '+(t+1):'Battle Pass complete!'}")
rep("$('tabs').onclick=e=>{const t=e.target.dataset.t;if(t)menu(t)};",
    "$('tabs').onclick=e=>{const t=e.target.dataset.t;if(t)menu(t)};$('lvl').onclick=()=>menu('pass');")
rep("$('go').onclick=()=>{MD=mdFor(SET.mode);", "$('go').onclick=()=>{bpPrevEnd();MD=mdFor(SET.mode);")

# lobby: base spin kept separately so emote spins do not add up; preview each frame
rep("P.g.rotation.x=0;P.g.rotation.y+=.006;", "P.g.rotation.x=0;lobbyCam.ry=(lobbyCam.ry||0)+.006;P.g.rotation.y=lobbyCam.ry;P.g.rotation.z=0;")
rep("const ox=w?-1.8:0;if(C.fov!==50)", "lbPrev();const ox=w?-1.8:0;if(C.fov!==50)")

# emote key and button
rep("lookL:'arrowleft',lookR:'arrowright',lookU:'arrowup',lookD:'arrowdown'};",
    "lookL:'arrowleft',lookR:'arrowright',lookU:'arrowup',lookD:'arrowdown',emote:'t'};")
rep("lookU:'Look up',lookD:'Look down'};", "lookU:'Look up',lookD:'Look down',emote:'Emote'};")
rep("else if(a=='map')toggleMap();", "else if(a=='map')toggleMap();else if(a=='emote')emote();")
rep('width:76px;height:76px;font-size:18px">Sprint</div>',
    'width:76px;height:76px;font-size:18px">Sprint</div><div class="b" id="emb" style="left:calc(30px + env(safe-area-inset-left));bottom:calc(290px + env(safe-area-inset-bottom));width:64px;height:64px;font-size:15px">Emote</div>')
rep("bt('spr',()=>{sprint=sprint?0:1});", "bt('spr',()=>{sprint=sprint?0:1});bt('emb',()=>emote());")

# ------------------------------------------------------------------ XP hooks
rep("tm=0;kills=0;SHn=0;HTn=0;", "tm=0;kills=0;MQ={ch:0,ci:0,t0:bpTier(),scl:0,qd:0};SHn=0;HTn=0;")
rep("startKit();P.use=0;P.rel=0;", "startKit();P.use=0;P.rel=0;P.em=null;emReset(P.g);")
rep("STM=storm(tm);const R0=STM.r;", "STM=storm(tm);if(STM.cl!==MQ.scl){if(MQ.scl&&!STM.cl&&P.hp>0&&!P.bus&&!P.wait){MQ.ci++;qev('circle',1)}MQ.scl=STM.cl}const R0=STM.r;")
rep("if(by){kills++;feed('You eliminated '+b.n);elim(b,by==2)}", "if(by){kills++;qev('kill',1);feed('You eliminated '+b.n);elim(b,by==2)}")
rep("if(!c||P.drop||P.hp<=0)return;snd('chest');", "if(!c||P.drop||P.hp<=0)return;snd('chest');MQ.ch++;qev('chest',1);")
rep("function useDone(it){P.use=0;P.using=0;P.usI=null;", "function useDone(it){P.use=0;P.using=0;P.usI=null;{const h=HL[it.c];if(h.th)qev('throw',1);else if(!h.wc)qev('heal',1)}")
rep("n=sxd(h,Math.round(b.dm*(head?(b.hm||2):1)*(b.own?1:.55)),b.sx);dmg(h,n);",
    "n=sxd(h,Math.round(b.dm*(head?(b.hm||2):1)*(b.own?1:.55)),b.sx);dmg(h,n);if(b.own){qev('dmg',n);if(head&&qev.hs!==b.sid){qev.hs=b.sid;qev('head',1)}}")
rep("dmg(b,20);b.hb=3;HTn++;", "dmg(b,20);qev('dmg',20);b.hb=3;HTn++;")
rep("function gain(m,n,p){n=Math.round(n*rnd(.8,1.3));", "function gain(m,n,p){n=Math.round(n*rnd(.8,1.3));qev('mats',n);")
rep("P.px=P.x;P.pz=P.z;anim(P.g", "P.px=P.x;P.pz=P.z;if(P.veh)qev('drive',Math.min(s3,60)*dt);anim(P.g")

# end of match: more XP sources, pass progress, rewards
rep("end.xp=kills*100+Math.max(0,MD.bots+1-n)*4+(w?600:0)+Math.round(tm/2);SET.xp=(SET.xp||0)+end.xp;save()}",
    "end.xp=kills*100+Math.max(0,MD.bots+1-n)*4+(w?600:0)+Math.round(tm/2)+MQ.ch*25+MQ.ci*40;SET.xp=(SET.xp||0)+end.xp;end.bp=bpEnd(end.xp,n,w);save()}")
rep("if(nu.length)$('es').textContent+='  ·  New outfit unlocked: '+nu.join(', ')+'!'}",
    "if(nu.length)$('es').textContent+='  ·  New outfit unlocked: '+nu.join(', ')+'!';{const q=end.bp;$('es').textContent+='  ·  Battle Pass tier '+q.t+(q.up?' (+'+q.up+')':'')+(MQ.qd?'  ·  Quests done: '+MQ.qd:'')+(q.nw.length?'  ·  Unlocked: '+q.nw.join(', '):'')}}")

# ------------------------------------------------------------------ styles
CSS = r"""
#lvl{cursor:pointer}
.bp{width:100%;display:flex;flex-direction:column;gap:8px;text-align:left}
.bph{display:flex;justify-content:space-between;align-items:center;gap:8px}
.bph b{display:block;font-weight:400;font-size:21px;color:var(--sun);line-height:1.1}.bph span{font-size:13px;opacity:.85}
.bpt{display:flex;flex-direction:column;align-items:center;background:var(--sun);color:var(--ink);border:3px solid var(--ink);border-radius:12px;padding:2px 14px;transform:skewX(-8deg);box-shadow:0 4px 0 var(--ink)}
.bpt em{font-style:normal;font-size:11px}.bpt strong{font-weight:400;font-size:30px;line-height:1}
.bpx{position:relative;height:20px;border:2px solid #fff;border-radius:10px;background:rgba(0,0,0,.45);overflow:hidden;flex:none}
.bpx i{position:absolute;left:0;top:0;bottom:0;background:linear-gradient(90deg,#7b3cff,#ffd23f)}
.bpx span{position:relative;display:block;text-align:center;font-size:13px;line-height:16px;text-shadow:0 0 3px #000}
.bpd{display:flex;align-items:center;gap:10px;background:rgba(0,0,0,.3);border:2px solid rgba(255,255,255,.6);border-radius:12px;padding:6px 8px}
.bpd .ic{width:58px;height:58px;flex:none;background:rgba(123,60,255,.35);border-radius:10px}.bpd .ic svg{width:100%;height:100%}
.bpd small{font-size:12px;opacity:.8;display:block}.bpd .tx b{display:block;font-weight:400;font-size:20px;color:#fff;line-height:1.1}.bpd .tx span{font-size:13px;color:var(--sun)}
.bpd .bpb{margin-left:auto;display:flex;flex-direction:column;gap:6px}
#mp .bpr,#mp .bpr *{touch-action:pan-x}
.chip[style]{text-shadow:0 0 3px #000,0 0 2px #000}
.bpr{display:flex;gap:6px;overflow-x:auto;overflow-y:hidden;padding:6px 2px 8px;flex:none;-webkit-overflow-scrolling:touch}
.bpc{flex:none;width:74px;height:100px;border:3px solid rgba(255,255,255,.45);border-radius:10px;background:rgba(27,19,64,.85);color:#fff;font:12px var(--f);display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:3px;position:relative;opacity:.6}
.bpc.ow{opacity:1;border-color:#fff}.bpc.big{background:linear-gradient(#4a2ab0,#1b1340)}
.bpc.on{border-color:var(--sun);transform:translateY(-4px);opacity:1}
.bpc small{font-size:11px;border-radius:6px;padding:0 6px;background:rgba(0,0,0,.45)}.bpc.cur small{background:var(--sun);color:var(--ink)}
.bpc svg{width:44px;height:44px}.bpc span{font-size:11px;line-height:1.05;height:24px;overflow:hidden;text-align:center}
.bpc.ow::after{content:"\2713";position:absolute;right:4px;top:2px;font-size:13px;color:#57e389}
.bpq{display:flex;flex-direction:column;gap:5px}
.bpq>b{font-weight:400;color:var(--sun);font-size:17px;margin-top:4px}.bpq>small{font-size:12px;opacity:.8;margin-top:-5px}
.q{display:grid;grid-template-columns:1fr 70px 58px 62px;gap:6px;align-items:center;font-size:14px;background:rgba(0,0,0,.25);border-radius:8px;padding:4px 8px}
.q i{height:9px;border:2px solid #fff;border-radius:5px;overflow:hidden;background:rgba(0,0,0,.4)}.q u{display:block;height:100%;background:#57e389}
.q em{font-style:normal;font-size:13px;text-align:right}.q small{font-size:12px;color:var(--sun);text-align:right}
.q.done{opacity:.6}.q.done span{text-decoration:line-through}
"""
rep("\n#panel{position:absolute;", CSS + "#panel{position:absolute;")

open(p, 'w', encoding='utf8').write(s)
print('patch20b ok')
