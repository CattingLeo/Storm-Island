#!/usr/bin/env python3
"""Patch 20a: instant bullets (except snipers), a proper Jug, fall damage leaves 1 HP,
and the item you hold is shown in your hand.

Instant bullets:
- Every gun except the Bolt Sniper and Hunting Rifle now hits instantly (hitscan), for you
  and for the bots. The hit is worked out the moment you fire, along the whole range,
  with the same collision checks as before (walls, builds, trees, cars, Shield Bubbles,
  heads). A fast tracer streak still flies to the hit point so you can see the shot.
- Snipers and rockets still travel.
- Bots used to miss a moving target because their bullets were slow (95 m/s). To keep
  them as hard as before, they now aim where the target was a moment ago (the same
  amount their slow bullets used to lag), so a strafing player is still hard to hit.

Jug:
- Both health and shield go up together: +10 health and +10 shield every second.
- After 10 seconds you always end at 100 health and 100 shield; it stops early when
  both are full. No more lost overflow (it used to waste the bit above 100).
- You see it: the Jug is in your hand, your character lifts it to drink, and a ring
  in the middle of the screen counts down the seconds.
- Bots drink a Jug over 10 seconds too (they used to be fully healed the moment they
  picked one up). A bot stops drinking when it sees an enemy.
- New Jug model: a round bottle with a handle and cap.

Fall damage: a fall can never eliminate you, in every mode. It stops at 1 HP.

Item in hand: you now hold the real model of your selected gun, pickaxe or item
(it used to be a black box). The pickaxe swings when you hit.
"""
import sys
p = sys.argv[1] if len(sys.argv) > 1 else '/home/user/storm-island-project/game/storm-island.html'
s = open(p, encoding='utf8').read()


def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:120])
    s = s.replace(a, b)


# ------------------------------------------------------------------ instant bullets
rep("const q={m,p:o.clone(),v:d.clone().multiplyScalar(v),t:life||1.4,own,by,dm:dm||10,ex,sid:SID};",
    "const q={m,p:o.clone(),v:d.clone().multiplyScalar(v),t:life||1.4,own,by,dm:dm||10,ex,c,sid:SID};")

INST = r"""
const SNP={sn:1,hr:1},CTR=[];
function inst(b,mz){const i=bl.indexOf(b);if(i<0)return;const vl=b.v.length()||1,dir=b.v.clone().divideScalar(vl),R=vl*b.t,o=b.p.clone(),L=rayL(o,dir,0,R),n=Math.ceil(R/.18),q=R/n;let h=null;
for(let j=0;j<n&&!h;j++){b.p.addScaledVector(dir,q);h=bhit(b.p,b.own,b.by,0,L)}bl.splice(i,1);
const a=mz||o,l=a.distanceTo(b.p);if(l>3&&CTR.length<160){const d=b.p.clone().sub(a).divideScalar(l);b.m.position.copy(a).addScaledVector(d,1.5);b.m.lookAt(b.p);CTR.push({m:b.m,p:a.clone(),d,l,g:1.5})}else S.remove(b.m);
if(h){hit(h,b);if(b.fr)frag(b)}}
function ctrUpd(dt){for(let i=CTR.length-1;i>=0;i--){const c=CTR[i];c.g+=dt*520;if(c.g>=c.l-1){S.remove(c.m);CTR.splice(i,1)}else c.m.position.copy(c.p).addScaledVector(c.d,c.g)}}
function ctrClear(){CTR.forEach(c=>S.remove(c.m));CTR.length=0}
function updB(dt){ctrUpd(dt);"""
rep("\nfunction updB(dt){", INST)
rep("function init(){bl.forEach(b=>S.remove(b.m));bl=[];", "function init(){bl.forEach(b=>S.remove(b.m));bl=[];ctrClear();")

# player shots: instant unless sniper or rocket
rep("if(W.km&&it.r==5){B.rf=1;B.it=it}}flash(o,", "if(W.km&&it.r==5){B.rf=1;B.it=it}if(!SNP[it.w]&&!W.ex)inst(B,o)}flash(o,")
# slug fragments are instant too
rep("const f=shot(o.clone(),d,85,0xffc070,b.own,Math.max(4,Math.round(b.dm*.16)),.16,b.by);f.sid=b.sid}",
    "const f=shot(o.clone(),d,85,0xffc070,b.own,Math.max(4,Math.round(b.dm*.16)),.16,b.by);f.sid=b.sid;inst(f)}")
# bot shots: instant, but they aim where the target was (same lag their 95 m/s bullets had)
rep("t=new T.Vector3(tg.x+rnd(-e,e),tg.y+1.1+rnd(-e,e)*.6,tg.z+rnd(-e,e)),d0=t.sub(c0).normalize();SID++;",
    "ins=!SNP[b.wp.w]&&!W.ex,lg=ins?Math.min(d,140)/95:0,cl=v=>Math.max(-14,Math.min(14,v||0)),t=new T.Vector3(tg.x-cl(tg.mvx)*lg+rnd(-e,e),tg.y+1.1-cl(tg.on?0:tg.vy)*lg+rnd(-e,e)*.6,tg.z-cl(tg.mvz)*lg+rnd(-e,e)),d0=t.sub(c0).normalize();SID++;")
rep("B.sx=W.sx;B.fr=W.fr}flash(o)}", "B.sx=W.sx;B.fr=W.fr;if(ins)inst(B,o)}flash(o)}")
# remember how fast everyone moves (for the bot aim lag)
rep("b.g.position.set(b.x,b.y,b.z);b.g.rotation.y=see?",
    "b.mvx=(b.x-ox)/dt;b.mvz=(b.z-oz)/dt;b.g.position.set(b.x,b.y,b.z);b.g.rotation.y=see?")
rep("const s3=Math.hypot(P.x-(P.px||P.x),P.z-(P.pz||P.z))/dt;P.px=P.x;P.pz=P.z;",
    "const s3=Math.hypot(P.x-(P.px||P.x),P.z-(P.pz||P.z))/dt;P.mvx=(P.x-(P.px??P.x))/dt;P.mvz=(P.z-(P.pz??P.z))/dt;P.px=P.x;P.pz=P.z;")

# ------------------------------------------------------------------ fall damage: at least 1 HP left
rep("let d=Math.round((fh-12.5)*8.7);if(LP[LPK].nofall)d=Math.min(d,Math.max(0,Math.ceil(P.hp)-1));if(d>0){P.hp-=d;hurt(d);P.fd=(P.fd||0)+d;feed(P.hp<=0?'You fell to your death':'Fall damage: '+d)}",
    "let d=Math.round((fh-12.5)*8.7);if(d>P.hp-1)d=P.hp-1;if(d>0){P.hp-=d;hurt(d);P.fd=(P.fd||0)+d;feed(P.hp<=1?'Big fall! 1 HP left':'Fall damage: '+Math.round(d))}")
rep("'Falling more than 3 walls hurts, 6 walls is deadly. Press Jump in the air to open your glider.'",
    "'Falling more than 3 walls hurts, but a fall always leaves you with at least 1 HP. Press Jump in the air to open your glider.'")

# ------------------------------------------------------------------ Jug
rep("chug:{n:'Jug',t:10,tk:10,st:1,q:1}", "chug:{n:'Jug',t:10,jug:1,st:1,q:1}")
rep("P.use+=dt;if(h.tk){P.tk+=dt;while(P.tk>=.5){P.tk-=.5;if(P.hp<100)P.hp=Math.min(100,P.hp+10);else P.sh=Math.min(100,P.sh+10)}if((P.hp>=100&&P.sh>=100)||P.use>=h.t)useDone(it);return}",
    "P.use+=dt;if(h.jug){P.tk+=dt;while(P.tk>=1){P.tk-=1;const a=Math.min(10,100-P.hp),b=Math.min(10,100-P.sh);P.hp+=a;P.sh+=b;if(a+b>0)snd('pick')}if(P.use>=h.t){P.hp=100;P.sh=100}if((P.hp>=100&&P.sh>=100)||P.use>=h.t){qev('jug',1);useDone(it)}return}")
rep("if(h.tk||h.rg||h.ov)return P.hp<100||P.sh<100;", "if(h.jug||h.rg||h.ov)return P.hp<100||P.sh<100;")
# bots: drink it over 10 s instead of an instant full heal on pickup
rep("else if(it.c=='chug'){b.hp=100;b.sh=100}", "else if(it.c=='chug')b.jug=(b.jug||0)+1;")
rep("if(!see&&b.hl>0&&b.hp<75){",
    "if(b.dk>0){if(see)b.dk=0;else{b.dk-=dt;b.dkt=(b.dkt||0)+dt;while(b.dkt>=1){b.dkt-=1;b.hp=Math.min(100,b.hp+10);b.sh=Math.min(100,b.sh+10)}if(b.dk<=0){b.hp=100;b.sh=100;b.dk=0}else if(b.hp>=100&&b.sh>=100)b.dk=0}}else if(!see&&b.jug>0&&(b.hp<70||b.sh<50)){b.jug--;b.dk=10;b.dkt=0}\nif(!see&&b.hl>0&&b.hp<75&&!(b.dk>0)){")
rep("b.ar=0;b.hl=0;b.lt=null;b.te=null;b.veh=null;const di=dying.findIndex", "b.ar=0;b.hl=0;b.jug=0;b.dk=0;b.lt=null;b.te=null;b.veh=null;const di=dying.findIndex")
# Jug model: round bottle, neck, cap, handle
rep("else{const k=c=='chug',sm=c=='ssh'",
    "else if(c=='chug'){const gl=L(0x3fd0ff,0x1880b0),wh=L(0xeeeeee),bd=new T.Mesh(new T.SphereGeometry(.3,18,14),gl),bn=new T.Mesh(new T.CylinderGeometry(.305,.305,.1,18),wh),nk=new T.Mesh(new T.CylinderGeometry(.11,.17,.2,14),gl),cp=new T.Mesh(new T.CylinderGeometry(.13,.13,.09,14),wh),hd=new T.Mesh(new T.TorusGeometry(.14,.035,8,16,Math.PI*1.3),wh);bd.scale.y=1.1;nk.position.y=.38;cp.position.y=.51;hd.position.set(.25,.14,0);hd.rotation.z=-1.2;g.add(bd,bn,nk,cp,hd)}\nelse{const k=c=='chug',sm=c=='ssh'")
# countdown text for all heals, and a progress ring
rep("if(it.c)return P.use>0?HL[it.c].n+' '+Math.round(P.use/HL[it.c].t*100)+'%':HL[it.c].n+' x'+it.n;",
    "if(it.c)return P.use>0?(HL[it.c].jug?'Drinking ':'')+HL[it.c].n+' '+Math.max(0,HL[it.c].t-P.use).toFixed(1)+'s':HL[it.c].n+' x'+it.n;")
rep("#hm{left:50%;top:50%;width:0;height:0;opacity:0}",
    "#hm{left:50%;top:50%;width:0;height:0;opacity:0}#ur{left:50%;top:50%;width:78px;height:78px;margin:42px 0 0 -39px;display:none}#ur svg{width:100%;height:100%;transform:rotate(-90deg)}#ur circle{fill:none;stroke-width:5}#ur .r0{stroke:rgba(0,0,0,.35)}#ur .r1{stroke:#57e389;stroke-dasharray:113.1;stroke-linecap:round}#ur b{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-weight:400;font-size:17px;text-shadow:0 0 3px #000}")
rep('<div class="hud" id="hm"><i></i><i></i><i></i><i></i></div>',
    '<div class="hud" id="hm"><i></i><i></i><i></i><i></i></div><div class="hud" id="ur"><svg viewBox="0 0 44 44"><circle class="r0" cx="22" cy="22" r="18"/><circle class="r1" id="urc" cx="22" cy="22" r="18"/></svg><b id="urt"></b></div>')
rep("function hudUpd(dt){",
    "function hudUpd(dt){{const it=iv[sel],h=it&&it.c&&HL[it.c],on=!!(P.using&&h&&!h.th&&P.hp>0);if(on!==hudUpd.u){hudUpd.u=on;$('ur').style.display=on?'block':'none'}if(on){$('urc').style.strokeDashoffset=(113.1*(1-Math.min(1,P.use/h.t))).toFixed(1);$('urt').textContent=Math.max(0,h.t-P.use).toFixed(1)}}")

# ------------------------------------------------------------------ item in your hand
HELD = r"""
function pickMesh(k){const g=new T.Group(),M=(c,e)=>new T.MeshLambertMaterial({color:c,emissive:e||0}),C=(r1,r2,h,m,x,y,z,rz)=>{const q=new T.Mesh(new T.CylinderGeometry(r1,r2,h,10),m);q.position.set(x,y,z);q.rotation.z=rz||0;g.add(q);return q},Bx=(w,h,d,m,x,y,z,rz)=>{const q=new T.Mesh(rbox(w,h,d,Math.min(w,h,d)*.35,1),m);q.position.set(x,y,z);q.rotation.z=rz||0;g.add(q);return q};
const st=PKX[k]||PKX[0];C(.04,.045,1.05,M(st.h),0,.3,0);
if(st.t==0){const m=M(st.c);C(.05,.012,.55,m,.26,.8,0,-Math.PI/2+.25);C(.05,.012,.38,m,-.18,.8,0,Math.PI/2-.25);Bx(.14,.14,.12,m,0,.8,0)}
else if(st.t==1){const m=M(st.c,st.e);for(let i=0;i<4;i++){const q=new T.Mesh(new T.OctahedronGeometry(.12+i*.02,0),m);q.position.set(.1+i*.09,.78+i*.02,0);q.scale.set(1.6,.7,.7);g.add(q)}Bx(.12,.16,.12,M(st.h),0,.8,0)}
else if(st.t==2){const m=M(st.c,st.e);Bx(.36,.34,.05,m,.2,.78,0);Bx(.1,.18,.1,M(0x2a1610),0,.8,0)}
else if(st.t==3){const m=M(st.c,st.e);const r=new T.Mesh(new T.TorusGeometry(.13,.045,8,14,Math.PI*1.45),m);r.position.set(0,.95,0);r.rotation.z=-.4;g.add(r);Bx(.09,.12,.09,m,0,.8,0)}
else{const m=M(st.c,st.e);Bx(.42,.24,.24,m,0,.86,0);const b=new T.Mesh(new T.ConeGeometry(.06,.24,4),M(0xffd23f,0x8a6a00));b.position.set(0,.86,.13);b.rotation.x=Math.PI/2;g.add(b)}
g.traverse(o=>{if(o.isMesh)o.castShadow=true});return g}
const PKX=[{n:'Trusty Pick',t:0,h:0x8a5a2b,c:0x9aa0a6}];
let HLDK='',HLD=null;
function heldMesh(key){if(!key)return null;let m;const it=iv[sel];
if(key[0]=='p')m=pickMesh(+key.slice(1));
else if(key[0]=='g'&&it&&it.w){m=gunMesh(it.w,RA[it.r][1]);m.scale.setScalar(.42);m.position.set(.2,.03,0);wrapG(m)}
else if(key[0]=='c'&&it&&it.c){m=consMesh(it.c);m.scale.setScalar(it.c=='chug'?.62:.5);m.position.y=.06}
if(!m)return null;m.traverse(o=>{if(o.isMesh)o.castShadow=true});const h=new T.Group();h.add(m);h.position.set(0,-.72,.04);h.rotation.set(1.25,-Math.PI/2,0);return h}
function wrapG(m){}
function heldKey(){const it=iv[sel];if(!it||P.veh||P.bus||P.wait||P.hp<=0||(P.drop&&!P.on)||P.em)return '';return it.w=='pick'?'p'+(SET.pk||0):it.w?'g'+it.w+it.r+'w'+(SET.wr||0):it.c?'c'+it.c:''}
function heldSet(key){const a=P.g.children[6];P.g.children[3].visible=false;if(key===HLDK)return;HLDK=key;if(HLD){a.remove(HLD);HLD=null}HLD=heldMesh(key);if(HLD)a.add(HLD)}
function armPose(){const a=P.g.children[6],it=iv[sel];let x=HLD||P.veh?-1.25:-.15;
if(it&&it.w=='pick'&&P.fire>0){const u=Math.min(1,1-P.fire/.45);x=u<.35?-1.25-1.4*u/.35:-2.65+2.1*(u-.35)/.65}
else if(P.using&&it&&it.c&&!HL[it.c].th)x=-2.5+.08*Math.sin(tm*9);
a.rotation.x+=(x-a.rotation.x)*Math.min(1,(P.fire>0&&it&&it.w=='pick'?1:.3))}
function qev(){}
"""
rep("\nfunction anim(g,sp,ph){", HELD + "function anim(g,sp,ph){")
rep("anim(P.g,P.on&&!P.sl?s3:0);", "anim(P.g,P.on&&!P.sl?s3:0);heldSet(heldKey());armPose();")

open(p, 'w', encoding='utf8').write(s)
print('patch20a ok')
