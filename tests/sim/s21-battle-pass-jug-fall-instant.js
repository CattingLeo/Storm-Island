// Patch 20: instant bullets, Jug, fall damage 1 HP, item in hand, battle pass, emotes, pickaxes, wraps.
let bad=[];const ok=(c,m)=>{if(!c){bad.push(m);console.log('  FAIL:',m)}};
SET.bp=null;SET.skin=0;SET.em=0;SET.pk=0;SET.wr=0;
// ---------- 1. battle pass data
{console.log('tiers',BPR.length,'unique rewards',Object.keys(BPL).length,'pass outfits',SK.length-SK0);ok(BPR.length==50&&Object.keys(BPL).length==50,'50 unique tiers');
 const types={};for(const r of BPR){types[r[0]]=(types[r[0]]||0)+1;const n=bpName(r);ok(n&&typeof n=='string','name '+r);ok(bpIcon(r).includes('<svg'),'icon '+r);ok(BTN[r[0]],'type label '+r[0])}
 console.log('reward types',JSON.stringify(types));
 ok(HT.length==15&&PK.length==9&&GS.length==5&&TC.length==11&&GC.length==10&&OC.length==11&&EMS.length==7&&PKX.length==5&&WRP.length==7,'list sizes');
 for(const r of BPR){const arr={skin:SK,hat:HT,pack:PK,gs:GS,tr:TC,gl:GC,oc:OC,em:EMS,pk:PKX,wr:WRP}[r[0]];ok(r[1]<arr.length,'index in range '+r)}}
// ---------- 2. ownership and tiers
{console.log('tier at start',bpTier(),'own tier-1 outfit',own('skin',SK0),'own tier-8 outfit',own('skin',SK0+1),'own free emote',own('em',0),'own pass emote',own('em',1),'old outfit 0',own('skin',0));
 ok(bpTier()==1&&own('skin',SK0)&&!own('skin',SK0+1)&&own('em',0)&&!own('em',1)&&own('skin',0),'start ownership');
 bpAdd(7000);console.log('after +7000 XP tier',bpTier(),'own Coral Queen',own('skin',SK0+1),'own Mini Jug back bling (tier 9)',own('pack',5),'own tier-10 emote',own('em',2));ok(bpTier()==8&&own('skin',SK0+1)&&!own('pack',5)&&!own('em',2),'tier 8 ownership');bpAdd(1000);ok(own('pack',5),'tier 9 back bling');
 bpAdd(1e6);ok(bpTier()==50&&own('skin',SK0+8),'max tier');SET.bp.xp=7000}
// ---------- 3. quests
{const b=bpS();console.log('daily quests today',b.dq.map(q=>qName(QD[q.i])).join(' | '));ok(b.dq.length==3&&new Set(b.dq.map(q=>q.i)).size==3,'3 different dailies');
 const same=pickDaily(b.d).map(q=>q.i).join();ok(same==b.dq.map(q=>q.i).join(),'daily pick is stable for the day');
 const other=pickDaily(b.d+1).map(q=>q.i).join();console.log('tomorrow',pickDaily(b.d+1).map(q=>QD[q.i].id).join(','));
 const x0=b.xp;for(const q of b.dq){const d=QD[q.i];qev(d.id,d.g)}console.log('all dailies done',b.dq.every(q=>q.c),'XP gained',b.xp-x0);ok(b.dq.every(q=>q.c)&&b.xp-x0>=1500,'dailies give XP');
 const k0=b.sq.s2||0;qev('kill',2);console.log('season kill quest',b.sq.s2,'/25');ok((b.sq.s2||0)==k0+2,'season progress');
 b.d=-5;bpS();console.log('new day resets dailies',b.dq.every(q=>!q.c&&q.p==0));ok(b.dq.every(q=>!q.c&&q.p==0),'daily reset')}
// ---------- 4. lobby UI
{menu('pass');passUI();lockerUI();lobbyUI();menu('play');
 for(const r of BPR){bpPrev(r);for(let i=0;i<5;i++){tmL+=.1;lobbyCam()}}bpPrevEnd();console.log('previewed all 50 rewards; skin still',SET.skin,'glider attached',GL.parent===P.g);ok(SET.skin==0&&GL.parent!==P.g,'preview restores')}
// ---------- 5. models
{for(let i=SK0;i<SK.length;i++){const g=mk(0xffffff);dress(g,SK[i],SK[i].b);ok(g.userData.xt.children.length>=0,'dress '+SK[i].n);S.remove(g)}
 for(let t=8;t<=13;t++){const g=new T.Group();const m=addHat(g,t,0xff0000);ok(m&&(m.isMesh||m.children.length),'hat '+t)}
 for(let t=1;t<=8;t++){const g=new T.Group();const m=addPack(g,t,0xff0000);ok(m.children.length>0,'pack '+t)}
 for(let k=0;k<PKX.length;k++)ok(pickMesh(k).children.length>2,'pickaxe '+k);
 for(let k=1;k<WRP.length;k++){const m=gunMesh('ar',0xffffff);wrapG(m,k);let w=0;m.traverse(o=>{if(o.isMesh&&o.material===wrapMat(k))w++});ok(w>0,'wrap '+k)}
 for(const gs of[3,4]){SET.gs=gs;applySkin();ok(GL.children[0].geometry,'glider style '+gs)}SET.gs=0;applySkin();console.log('outfits, hats 8-13, packs 1-8, pickaxes, wraps, glider styles built')}
// ---------- 6. in a match: held item, emote, instant bullets, jug, fall damage
MD=mdFor('solo');SET.mode='solo';init();for(let f=0;f<2400&&(P.bus||P.drop);f++){if(f==40)jump=1;upd(1/60)}run=1;
const flat=()=>{for(let n=0;n<4000;n++){const x=rnd(-260,260),z=rnd(-260,260);if(th(x,z)>.2&&th(x,z)<8&&!blk(x,z,th(x,z))&&!cellO(x,z).length){let f=1;for(let a=0;a<6.28;a+=.4)for(const r of[2,5,9])if(blk(x+Math.cos(a)*r,z+Math.sin(a)*r,th(x,z))||Math.abs(th(x+Math.cos(a)*r,z+Math.sin(a)*r)-th(x,z))>1.2)f=0;for(let d=0;d<31;d+=.5)if(Math.abs(th(x,z-d)-th(x,z))>.25||blk(x,z-d,th(x,z)))f=0;if(f)return[x,z]}}};
for(const b of bots){b.bus=1;b.jt=1e9}
const fp=flat();const put=()=>{P.x=fp[0];P.z=fp[1];P.y=th(P.x,P.z);P.vy=0;P.on=1;P.drop=0;P.bus=0;P.veh=null;P.hp=100;P.sh=0};put();
{sel=0;upd(1/60);console.log('holding pickaxe ->',HLDK,'arm has item',!!HLD&&HLD.parent===P.g.children[6],'box gun hidden',!P.g.children[3].visible);ok(HLDK=='p0'&&HLD.parent===P.g.children[6]&&!P.g.children[3].visible,'held pickaxe');
 SET.pk=2;upd(1/60);ok(HLDK=='p2','pickaxe style');SET.pk=0;
 iv[1]={w:'ar',r:3,mag:30};sel=1;SET.wr=1;upd(1/60);console.log('holding AR with wrap ->',HLDK);ok(HLDK=='gar3w1','held gun');SET.wr=0;
 swing.t=0;sel=0;upd(1/60);P.fire=0;swing();const a0=P.g.children[6].rotation.x;for(let i=0;i<8;i++)upd(1/60);const a1=P.g.children[6].rotation.x;console.log('pickaxe swing arm angle',a0.toFixed(2),'->',a1.toFixed(2));ok(Math.abs(a1-a0)>.3,'swing anim')}
{put();sel=0;SET.em=0;emote();console.log('emote started',!!P.em);ok(P.em,'emote start');for(let i=0;i<60;i++){upd(1/60);P.hp=100}console.log('emote still on after 1s standing',!!P.em,'held hidden',HLDK=='');ok(P.em&&HLDK=='','emote runs');
 for(let id=0;id<EMS.length;id++)for(let t=0;t<3;t+=.37){const o=emPose(P.g,id,t);ok(isFinite(o.y)&&isFinite(o.ry)&&isFinite(o.rz),'pose '+id)}
 k.w=1;for(let i=0;i<20;i++)upd(1/60);k.w=0;console.log('moving stops emote',!P.em,'arm back',P.g.children[6].rotation.x.toFixed(2));ok(!P.em,'emote stops');
 put();SET.em=3;emote();ok(P.em&&P.em.id==0,'locked emote falls back to free one');SET.em=0;P.em=null;emReset(P.g)}
{put();const tb=bots.find(b=>b.a&&!b.team);const shootAt=w=>{st.forEach(s=>S.remove(s.m));st=[];bl.forEach(q=>S.remove(q.m));bl.length=0;tb.wd=0;tb.hu=0;tb.x=P.x;tb.z=P.z-20;tb.y=th(tb.x,tb.z);tb.air=0;tb.bus=0;tb.veh=null;tb.a=true;tb.hp=100;tb.sh=0;tb.g.position.set(tb.x,tb.y,tb.z);P.yaw=0;P.pitch=.06;upd(1/60);tb.x=P.x;tb.z=P.z-20;tb.y=th(tb.x,tb.z);tb.hp=100;C.position.set(P.x,P.y+1.6,P.z+.1);C.lookAt(tb.x,tb.y+1.2,tb.z);C.updateMatrixWorld();iv[1]={w,r:1,mag:WP[w].mag};sel=1;P.fire=0;P.rel=0;P.bloom=0;const h0=tb.hp;shoot(iv[1]);return[h0-tb.hp,bl.length]};
 const res={};for(const w of['ar','sar','asr','sg','ksg','slug','smg','rsmg','psmg','pistol','fsr','rev','dmr','burst','hvy','tar','drum','mini','tac','dbsg','ex','sn','hr','rpg']){const r=shootAt(w);res[w]=r;const sniper=w=='sn'||w=='hr'||w=='rpg';if(sniper)ok(r[0]==0&&r[1]>=1,w+' still travels');else ok(r[1]==0,w+' instant (no bullet left flying)')}
 console.log('damage on the same frame at 20 m:',Object.entries(res).map(e=>e[0]+' '+e[1][0]).join(', '));
 // bot shots are instant too
 bl.length=0;const b=bots.find(q=>q.a&&q!==tb);b.wp={w:'ar',r:1,mag:30};b.ar=90;b.x=P.x+15;b.z=P.z;b.y=th(b.x,b.z);P.hp=100;P.sh=0;P.mvx=P.mvz=0;let hits=0;for(let i=0;i<40;i++){const h0=P.hp;P.dwT=-9;botShot(b,15,P);if(P.hp<h0)hits++;P.hp=100}console.log('bot AR shots at a still player: hits',hits,'/40, bullets left flying',bl.length);ok(bl.length==0&&hits>5,'bot instant');
 hits=0;P.mvx=7;for(let i=0;i<40;i++){const h0=P.hp;P.dwT=-9;botShot(b,60,P);if(P.hp<h0)hits++;P.hp=100}P.mvx=0;console.log('bot AR shots at 60 m at a player running 7 m/s sideways: hits',hits,'/40 (aims where you were)')}
for(const q of bots){q.bus=1;q.jt=1e9;q.air=0}
{put();P.hp=30;P.sh=0;iv[2]={c:'chug',n:1};sel=2;firing=1;upd(1/60);firing=0;const seen=[];for(let i=0;i<60*11;i++){upd(1/60);if(i%60==59)seen.push(P.hp+'/'+P.sh)}console.log('Jug from 30/0, each second:',seen.join(' '));ok(P.hp==100&&P.sh==100&&!iv[2],'jug full');
 put();P.hp=95;P.sh=0;iv[2]={c:'chug',n:1};sel=2;firing=1;upd(1/60);firing=0;for(let i=0;i<60*10.5;i++)upd(1/60);console.log('Jug from 95/0 ends at',P.hp,P.sh);ok(P.hp==100&&P.sh==100,'jug no waste');
 const b=bots.find(q=>q.a);b.hp=20;b.sh=0;b.jug=0;b.dk=0;botPick(b,{it:{c:'chug',n:1},g:new T.Group()});console.log('bot picked a Jug: hp',b.hp,'jugs',b.jug);ok(b.hp==20&&b.jug==1,'bot no instant heal');for(let i=0;i<60*11;i++)brain(b,1/60,false);console.log('bot after drinking: hp',b.hp,'sh',b.sh,'jugs',b.jug);ok(b.hp==100&&b.sh==100&&b.jug==0,'bot drinks')}
{put();P.fd=0;P.y+=60;P.on=0;P.vy=0;P.sw=0;for(let i=0;i<400&&!P.on;i++)upd(1/60);upd(1/60);console.log('fell 60 m: hp',P.hp,'fall damage',P.fd);ok(P.hp==1&&P.fd==99,'big fall -> 1 hp');
 put();P.hp=1;P.y+=40;P.on=0;P.vy=0;P.fd=0;for(let i=0;i<400&&!P.on;i++)upd(1/60);upd(1/60);console.log('fell 40 m at 1 hp: hp',P.hp);ok(P.hp==1,'stays 1');
 put();P.y+=20;P.on=0;P.vy=0;P.fd=0;for(let i=0;i<400&&!P.on;i++)upd(1/60);upd(1/60);console.log('fell 20 m: hp',P.hp,'damage',P.fd);ok(P.hp>1&&P.hp<100,'small fall hurts')}
// ---------- 7. a match feeds the pass
{SET.bp=null;bpS();MD=mdFor('solo');SET.mode='solo';init();const x0=bpS().xp;for(let f=0;f<2400&&(P.bus||P.drop);f++){if(f==40)jump=1;upd(1/60)}
 put();const c=cs.find(q=>!q.o);if(c){P.x=c.x+1;P.z=c.z;P.y=c.g.position.y;interact()}iv[2]={c:'band',n:2};sel=2;P.hp=40;firing=1;upd(1/60);firing=0;for(let i=0;i<300;i++)upd(1/60);
 const tb=bots.find(b=>b.a);tb.hp=1;tb.sh=0;die(tb,1);console.log('match counters: chests',MQ.ch,'kills',kills,'season kill quest',bpS().sq.s2||0,'heals used daily/season tracked');ok(MQ.ch>=1&&(bpS().sq.s2||0)==1,'events counted');
 for(let i=0;i<60*120&&run;i++){upd(1/60);P.hp=100}end(0);console.log('end: XP',end.xp,'pass',JSON.stringify(end.bp),'| saved bp in local save',/"bp":\{/.test(localStorage.ssSet||''));ok(end.bp&&end.bp.t>=1&&bpS().xp-x0>=end.xp,'end gives pass XP');ok(/"bp":\{/.test(localStorage.ssSet||''),'saved')}
console.log(bad.length?'FAILED: '+bad.join('; '):'ALL CHECKS PASSED');
