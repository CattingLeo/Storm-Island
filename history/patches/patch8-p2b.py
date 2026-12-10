exec(open('/tmp/claude-0/s/028643980534/scratchpad/patches/pp.py').read())
def span(a0,b0,new):
    global s
    a=s.index(a0);b=s.index(b0,a)
    s=s[:a]+new+s[b:]
span("function rollR(){","function resetLoot(){","""function rollR(src){const r=Math.random()*100;if(src==2)return r<18.1?1:r<83.7?2:r<95.1?3:4;if(src==1)return r<71.5?1:r<98?2:r<99.4?3:4;return r<38?0:r<78?1:r<95?2:r<99?3:4}
function rollC(){let t=0;for(const c of CW)t+=c[1];let r=Math.random()*t;for(const c of CW){r-=c[1];if(r<0)return c[0]}return 'band'}
function mkW(src){const w=WS[Math.random()*WS.length|0];let r=rollR(src);if(w=='rpg'||w=='mini')r=Math.max(r,2);return{w,r,mag:WP[w].mag}}
function loot(x,z,n,gw,cy){let i=0;const put=it=>{const an=i*2.1+rnd(0,.6),rr=n>1||gw?1.8:0,px=x+Math.cos(an)*rr,pz=z+Math.sin(an)*rr;i++;spawn(px,pz,it,cy);return[px,pz]};
if(gw){const sp=Math.random()*100<(gw==2?.685:.369),W=sp?{w:'ex',r:5,mag:WP.ex.mag}:mkW(gw);put(W);put({a:WP[W.w].a,n:AQ[WP[W.w].a]});const c=rollC();put({c,n:HL[c].q});if(gw==2){const c2=rollC();put({c:c2,n:HL[c2].q});if(Math.random()<.5)put(mkW(2))}if(Math.random()<.25)put({c:'gren',n:HL.gren.q});put({mt:Math.random()*3|0,n:gw==2?50:30});if(Math.random()<.01)put({tok:1});if(sp&&Math.hypot(x-P.x,z-P.z)<20)banner('EXOTIC!',WP.ex.n,'gold');return}
for(let q=0;q<n;q++){const r=Math.random();let it;if(r<.42)it=mkW(0);else if(r<.72){const c=Math.random()<.12?'gren':rollC();it={c,n:HL[c].q}}else if(r<.8)it={mt:Math.random()*3|0,n:20};else{const a2=['l','m','s','h','l','m','r'][Math.random()*7|0];it={a:a2,n:AQ[a2]}}const p=put(it);if(it.w&&n==1)spawn(p[0]+1.5,p[1]+1,{a:WP[it.w].a,n:AQ[WP[it.w].a]},cy)}}
""")
rep("loot(c.x,c.z,3,1)","loot(c.x,c.z,0,c.rare?2:1,c.g.position.y)",2)
rep("loot(b.x,b.z,2);if(b.wp)spawn(b.x+.8,b.z,b.wp);","loot(b.x,b.z,2,0,b.y);if(b.wp)spawn(b.x+.8,b.z,b.wp,b.y);")
rep("function spawn(x,z,it,y){const c=it.card?0x40e0ff:it.w?","function spawn(x,z,it,y){const c=it.card?0x40e0ff:it.mt!=null?BC[it.mt][0]:it.w?")
# rare chests
rep("function mkChest(p){const g=new T.Group(),M=(c,e)=>new T.MeshLambertMaterial({color:c,emissive:e}),base=new T.Mesh(new T.BoxGeometry(1.4,.8,.9),M(0xd4a017,0x664400)),lid=new T.Mesh(new T.BoxGeometry(1.4,.4,.9),M(0xffc933,0x886600)),glow=new T.Mesh(new T.CylinderGeometry(.15,.15,9,6,1,true),new T.MeshBasicMaterial({color:0xffd23f,",
    "function mkChest(p,rare){const g=new T.Group(),M=(c,e)=>new T.MeshLambertMaterial({color:c,emissive:e}),base=new T.Mesh(new T.BoxGeometry(1.4,.8,.9),rare?M(0x3a5fd8,0x102a6a):M(0xd4a017,0x664400)),lid=new T.Mesh(new T.BoxGeometry(1.4,.4,.9),rare?M(0x8fb8ff,0x2a4aa0):M(0xffc933,0x886600)),glow=new T.Mesh(new T.CylinderGeometry(rare?.25:.15,rare?.25:.15,rare?14:9,6,1,true),new T.MeshBasicMaterial({color:rare?0x7fb8ff:0xffd23f,")
rep("S.add(g);return{x:p[0],z:p[1],g,lid,glow,o:0}}","S.add(g);return{x:p[0],z:p[1],g,lid,glow,o:0,rare}}")
rep("cpos.forEach(p=>cs.push(mkChest(p)));","cpos.forEach(p=>cs.push(mkChest(p,Math.random()<.14)));")
rep("c.fillStyle='#ffd23f';cs.forEach(o=>{if(!o.o){const p=T2(o.x,o.z);","cs.forEach(o=>{if(!o.o){c.fillStyle=o.rare?'#7fb8ff':'#ffd23f';const p=T2(o.x,o.z);")
# pickup
span("function pick(p){","const vans=[]","""function pick(p){const it=p.it;let ok=0;if(it.tok){getTok();S.remove(p.g);return 1}if(it.card){if(MD.rl&&!P.card&&P.hp>0){P.card=it;S.remove(p.g);feed('Picked up a Reboot Card');return 1}return 0}
if(it.a){am[it.a]=(am[it.a]||0)+it.n;ok=1}
else if(it.mt!=null){if(mats[it.mt]>=999)return 0;mats[it.mt]=Math.min(999,mats[it.mt]+it.n);ok=1}
else if(it.c){const H=HL[it.c];let left=it.n;for(const q of iv)if(q&&q.c==it.c&&q.n<H.st&&left>0){const a=Math.min(H.st-q.n,left);q.n+=a;left-=a}
while(left>0){const e=iv.indexOf(null,1);if(e<0)break;const a=Math.min(H.st,left);iv[e]={c:it.c,n:a};left-=a}
if(left==it.n&&sel>0&&iv[sel]&&iv[sel].c!=it.c){spawn(P.x+1,P.z+1,iv[sel],P.y).cd=2;const a=Math.min(H.st,left);iv[sel]={c:it.c,n:a};left-=a}
if(left==it.n)return 0;if(left>0){it.n=left;snd('pick');feed('Picked up '+H.n+' (stack is full)');return -1}ok=1}
else{let e=iv.indexOf(null,1);if(e<0&&sel>0&&iv[sel])e=sel;
if(e>0){if(iv[e])spawn(P.x+1,P.z+1,iv[e],P.y).cd=2;if(!it.ga){am[WP[it.w].a]=(am[WP[it.w].a]||0)+WP[it.w].mag;it.ga=1}iv[e]=it;if(sel!=e&&(!iv[sel]||iv[sel].w=='pick'))sel=e;ok=1}}
if(ok){S.remove(p.g);snd('pick');feed('Picked up '+nm(it))}return ok}
""")
rep("function pickIt(){if(!PT||!pk.includes(PT)||P.hp<=0)return;if(pick(PT)){const i=pk.indexOf(PT);if(i>=0)pk.splice(i,1);psel=0}else feed('Inventory full: select the slot to replace, then pick up')}",
    "function pickIt(){if(!PT||!pk.includes(PT)||P.hp<=0)return;const r=pick(PT);if(r===1){const i=pk.indexOf(PT);if(i>=0)pk.splice(i,1);psel=0}else if(!r)feed(PT.it.mt!=null?'Max 999 '+MN[PT.it.mt].toLowerCase():'Inventory full: pick slot 2-5 to swap, then pick up')}")
rep("if(p.it.a){if(dd<1.8&&pick(p))pk.splice(i,1)}","if(p.it.a||p.it.mt!=null){if(dd<1.8&&pick(p)===1)pk.splice(i,1)}")
# using heals / throwing / bursts
span("function act(dt){","function amTxt","""function act(dt){const it=iv[sel];if(P.rg>0){P.rgt=(P.rgt||0)+dt;while(P.rgt>=.25&&P.rg>0){P.rgt-=.25;P.rg--;if(P.hp<100)P.hp++;else if(P.sh<100)P.sh++}}
if(P.rel>0&&P.ri!=sel)P.rel=0;if(!it||!it.c||P.usI!==it){P.use=0;P.using=0;P.usI=null}const f=firing||k.f,tap=f&&!P.fp;P.fp=f;if(!it||P.hp<=0||P.drop||P.veh){P.using=0;return}
if(P.bq>0&&P.fire<=0&&it.w&&WP[it.w]&&WP[it.w].bu){shoot(it,1);return}
if(it.w=='pick'){if(f)swing()}else if(it.w){if(f)shoot(it)}
else if(it.c){const h=HL[it.c];if(!P.using){if(tap){if(canUse(h)){P.using=1;P.usI=it;P.use=0;P.tk=0}else feed(h.sh?'Shield is full':'Health is full')}return}
P.use+=dt;if(h.tk){P.tk+=dt;while(P.tk>=.5){P.tk-=.5;if(P.hp<100)P.hp=Math.min(100,P.hp+10);else P.sh=Math.min(100,P.sh+10)}if((P.hp>=100&&P.sh>=100)||P.use>=h.t)useDone(it);return}
if(P.use>=h.t){if(h.hp)P.hp=Math.min(h.mx||100,P.hp+h.hp);if(h.sh)P.sh=Math.min(100,P.sh+h.sh);if(h.ov){const a=Math.min(h.ov,100-P.hp);P.hp+=a;P.sh=Math.min(100,P.sh+h.ov-a)}if(h.rg)P.rg=(P.rg||0)+h.rg;if(h.th){rc.setFromCamera({x:0,y:0},C);throwG(new T.Vector3(P.x,P.y+1.7,P.z),rc.ray.direction,null,1)}useDone(it)}}}
function useDone(it){P.use=0;P.using=0;P.usI=null;snd(HL[it.c].th?'pick':'heal');if(--it.n<=0)iv[sel]=null}
function canUse(h){if(h.th)return 1;if(h.tk||h.rg||h.ov)return P.hp<100||P.sh<100;return(h.hp&&P.hp<(h.mx||100))||(h.sh&&P.sh<100)}
const gz=[];function throwG(o,d,by,own){const m=consMesh('gren');m.position.copy(o);S.add(m);gz.push({m,p:o.clone(),v:d.clone().multiplyScalar(24).add(new T.Vector3(0,5,0)),t:2.2,by,own})}
function gzUpd(dt){for(let i=gz.length-1;i>=0;i--){const g=gz[i];g.t-=dt;g.v.y-=22*dt;const np=g.p.clone().addScaledVector(g.v,dt);if(bhit(np,g.own,g.by,1)){g.v.multiplyScalar(-.3)}else g.p.copy(np);const gy=th(g.p.x,g.p.z);if(g.p.y<gy+.2){g.p.y=gy+.2;g.v.y=Math.abs(g.v.y)*.35;g.v.x*=.6;g.v.z*=.6}g.m.position.copy(g.p);g.m.rotation.x+=dt*8;if(g.t<=0){S.remove(g.m);gz.splice(i,1);boom(g.p.x,g.p.y,g.p.z,6,75,g.by,g.own)}}}
const foe=(a,b)=>a!==b&&!(a&&b&&a.tm!=null&&a.tm===b.tm);
function boom(x,y,z,r,dm,by,own){snd('boom',Math.max(.15,1-Math.hypot(x-P.x,z-P.z)/120));burst(x,y+.5,z,0xff8a2a,26,9);burst(x,y+.5,z,0x555555,14,5);flash(new T.Vector3(x,y+.5,z),0xffb040,r*.45);
const amt=e=>{const d=Math.hypot(e.x-x,e.y+1-y,e.z-z);return d>r?0:Math.round(dm*(1-.5*d/r))},src=own?P:by;
if(P.hp>0&&!P.bus&&!P.drop&&!P.wait&&!own&&foe(src||{},P)){if(P.veh)vdmg(P.veh,amt(P)*2,src);else{const n=amt(P);if(n){dmg(P,n);if(by)hurtAt(by.x,by.z)}}}
for(const b of bots)if(b.a&&!b.air&&!b.bus&&b!==by&&foe(src||{},b)){const n=amt(b);if(!n)continue;if(b.veh){vdmg(b.veh,n*2,src);continue}dmg(b,n);if(own){b.hb=3;HTn++;if(SET.dn)dnum(new T.Vector3(b.x,b.y+1.6,b.z),n)}if(b.hp<=0&&b.a)die(b,own?1:0,by)}
for(const s of st.slice())if(Math.hypot(s.x-x,s.y+2-y,s.z-z)<r+2)hitS(s,dm*4);
for(const v of vehs)if(!v.dead&&Math.hypot(v.x-x,v.y+1-y,v.z-z)<r+2)vdmg(v,dm*2,src);breakAt(x,y,z,r,dm*3)}
""")
rep("function shoot(it){const W=WP[it.w],q=1+it.r*.1;if(P.fire>0||P.rel>0||P.hp<=0||P.drop)return;if(it.mag<=0){reload();return}it.mag--;P.fire=W.rate;",
    "function shoot(it,au){const W=WP[it.w],q=1+it.r*.1;if(P.fire>0||P.rel>0||P.hp<=0||P.drop)return;if(it.mag<=0){P.bq=0;reload();return}it.mag--;if(W.bu){P.bq=au?P.bq-1:W.bu-1;P.fire=P.bq>0?.07:W.rate}else P.fire=W.rate;")
rep("shot(o,d,W.v,TC[SET.tr]||0xfff2a0,1,Math.round(W.dm*q),W.life)}","shot(o,d,W.v,it.w=='ex'?0x40f0e0:TC[SET.tr]||0xfff2a0,1,Math.round(W.dm*q),W.life,undefined,W.ex)}")
rep("function shot(o,d,v,c,own,dm,life,by){const m=new T.Mesh(new T.BoxGeometry(.08,.08,own?3.2:1.8)","function shot(o,d,v,c,own,dm,life,by,ex){const m=new T.Mesh(ex?new T.BoxGeometry(.3,.3,1.2):new T.BoxGeometry(.08,.08,own?3.2:1.8)")
rep("t:life||1.4,own,by,dm:dm||10})}","t:life||1.4,own,by,dm:dm||10,ex})}")
rep("b.m.position.copy(b.p);if(h||b.t<=0){S.remove(b.m);bl.splice(i,1);if(h)hit(h,b)}}}",
    "b.m.position.copy(b.p);if(b.ex&&Math.random()<.6)burst(b.p.x,b.p.y,b.p.z,0xaaaaaa,1,.4);if(h||b.t<=0){S.remove(b.m);bl.splice(i,1);if(b.ex)boom(b.p.x,b.p.y,b.p.z,b.ex,b.dm,b.by,b.own);else if(h)hit(h,b)}}}")
rep("Math.round(W.dm*(1+b.wp.r*.1)*.5),W.life,b)}","Math.round(W.dm*(1+b.wp.r*.1)*BDM()),W.life,b,W.ex)}")
rep("const ex={pistol:1,ar:1,smg:1.5,sg:1.4,sn:.3}[b.wp.w]","const ex={pistol:1,ar:1,burst:.9,smg:1.5,mini:1.7,sg:1.4,tac:1.5,rev:1,hr:.4,sn:.3,rpg:.6,ex:.8}[b.wp.w]")
rep("d<(b.wp&&b.wp.w=='sg'?7:b.wp&&b.wp.w=='sn'?30:14)","d<(b.wp&&/sg|tac/.test(b.wp.w)?7:b.wp&&/sn|hr|rpg/.test(b.wp.w)?30:14)")
rep("else if(it.c){if(it.c=='pot'||it.c=='chug')b.sh=Math.min(50,b.sh+25*(it.n||1));else b.hl=Math.min(5,b.hl+(it.n||1))}else if(it.a&&b.wp",
    "else if(it.c){const H=HL[it.c];if(H.sh)b.sh=Math.min(100,b.sh+H.sh*(it.n||1));else if(it.c=='chug'){b.hp=100;b.sh=100}else if(it.c!='gren')b.hl=Math.min(5,b.hl+(it.n||1))}else if(it.mt!=null)b.wd=Math.min(300,(b.wd||0)+it.n);else if(it.a&&b.wp")
rep("it.c?b.hl<3:b.wp&&WP[b.wp.w].a==it.a&&b.ar<90","it.c?(HL[it.c].sh?b.sh<100:it.c=='gren'?0:b.hl<3):it.mt!=null?(b.wd||0)<120:b.wp&&WP[b.wp.w].a==it.a&&b.ar<90")
rep("if(s==hs2)return;hs2=s;","if(s==hs2)return;hs2=s;{const it=iv[sel];$('fire').textContent=it&&it.c?(HL[it.c].th?'Throw':'Use'):it&&it.w=='pick'?'Hit':'Fire'}")
rep("hurt:[140,60,.2,'sawtooth',.26]}","hurt:[140,60,.2,'sawtooth',.26],boom:[110,28,.6,'sawtooth',.4],heal:[600,1200,.25,'sine',.14]}")
rep("mv(P,vx*sp0*dt*(1-.4*AIM),vz*sp0*dt*(1-.4*AIM));","{const us=P.using?.6:1;mv(P,vx*sp0*dt*(1-.4*AIM)*us,vz*sp0*dt*(1-.4*AIM)*us)}")
rep("updB(dt);for(let i=tr.length-1;","updB(dt);gzUpd(dt);for(let i=tr.length-1;")
rep("function init(){bl.forEach(b=>S.remove(b.m));bl=[];","function init(){bl.forEach(b=>S.remove(b.m));bl=[];gz.forEach(g=>S.remove(g.m));gz.length=0;")
rep("sx:0,sz:0,drop:1});","sx:0,sz:0,drop:1,using:0,use:0,rg:0,bq:0,stT:0});")
rep("am={l:0,m:0,s:0,h:0};","am={l:0,m:0,s:0,h:0,r:0};")
rep("am.l+am.m+am.s+am.h;","am.l+am.m+am.s+am.h+am.r;")
done()
