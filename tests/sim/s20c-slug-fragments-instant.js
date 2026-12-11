// Patch 19: rounded models, rocks, new loot pools, new weapon and item mechanics, storm tint.
const t0=Date.now();let bad=[];const ok=(c,m)=>{if(!c)bad.push(m)};
// 1. rbox geometry
{const g=rbox(.8,1,.5,.2,2),p=g.attributes.position,n=g.attributes.normal;let mx=[0,0,0],nb=0;for(let i=0;i<p.count;i++){mx[0]=Math.max(mx[0],Math.abs(p.getX(i)));mx[1]=Math.max(mx[1],Math.abs(p.getY(i)));mx[2]=Math.max(mx[2],Math.abs(p.getZ(i)));if(Math.abs(Math.hypot(n.getX(i),n.getY(i),n.getZ(i))-1)>1e-3)nb++}
console.log('rbox verts',p.count,'half extents',mx.map(v=>v.toFixed(3)).join(','),'bad normals',nb,'cached',rbox(.8,1,.5,.2,2)===g);ok(nb==0&&Math.abs(mx[0]-.4)<1e-6&&Math.abs(mx[1]-.5)<1e-6,'rbox shape');
const t=rbox(.32,.7,.34,.13,1,1);t.computeBoundingBox();console.log('limb rbox (moved down) y',t.boundingBox.min.y.toFixed(2),t.boundingBox.max.y.toFixed(2))}
// 2. characters keep their parts in the same order
{const g=mk(0xff0000),c=g.children;console.log('character parts',c.length,'body verts',c[0].geometry.attributes.position.count,'head verts',c[1].geometry.attributes.position.count,'leg->shoe',c[2].children.length,'arm->hand',c[5].children.length);ok(c.length>=11&&c[2].children.length>=1&&c[5].children.length>=1&&c[5].children[0].position.y<-.5,'char parts');dress(g,SK[3],SK[3].b);S.remove(g)}
MD=mdFor('solo');SET.mode='solo';init();
// 3. rocks
{const nr=BX.filter(b=>b[7]).length;console.log('rocks',nr,'rock mesh count',IR&&IR.count,'rock verts',IR.geometry.attributes.position.count);ok(IR&&IR.count==nr&&nr>200,'rock mesh');
// (three.js r187 decompose() reports scale 1 for a zero matrix, so hidden instances are found by their determinant)
const ro=ob.filter(o=>BX[o.bi][7]).slice(0,20),M=new T.Matrix4(),s=new T.Vector3(),q=new T.Quaternion(),v=new T.Vector3();ro.forEach(o=>breakBox(o));let hid=0;for(const o of ro){IR.getMatrixAt(RKI[o.bi],M);if(Math.abs(M.determinant())<1e-9)hid++}
init();let back=0,fit=0;for(const o of ro){IR.getMatrixAt(RKI[o.bi],M);M.decompose(v,q,s);if(s.x>0)back++;const b=BX[o.bi];if(Math.abs(v.x-b[0])<1e-3&&Math.abs(v.z-b[2])<1e-3)fit++}
let boxHid=0;const MB=new T.Matrix4();for(const o of ro){IB.getMatrixAt(o.bi,MB);if(Math.abs(MB.determinant())<1e-9)boxHid++}
console.log('broken rocks hidden',hid,'/20 | repaired next match',back,'/20 | at the collision box',fit,'| old box hidden',boxHid,'/20');ok(hid==20&&back==20&&fit==20&&boxHid==20,'rock break/repair')}
// 4. loot pools: every weapon and item exists and has an icon, crosshair, model
for(const k in LP){const L=LP[k];for(const w of[...L.ws,...(L.xw||[])]){ok(WP[w],k+' missing weapon '+w);ok(IC[w],'icon '+w);ok(CHT[w],'crosshair '+w);ok(AQ[WP[w].a],'ammo '+w)}for(const c of[...L.cw,...L.fu,...L.cu])ok(HL[c[0]]&&IC[c[0]]&&CCL[c[0]],k+' item '+c[0])}
for(const w in WP){const g=gunMesh(w,0xffffff);ok(g.children.length>0,'gun mesh '+w)}for(const c in HL){const g=consMesh(c);ok(g.children.length>0,'item mesh '+c)}
const realSpawn=spawn;let REC=null;spawn=function(x,z,it,y){if(REC){REC.push(it);return{x,z,it,g:{position:{y:0}},cd:0}}return realSpawn(x,z,it,y)};
for(const key of['br','zb','reload','blitz']){LPK=key;const w={},c={},a={},ex={};for(let n=0;n<20000;n++){REC=[];loot(0,0,0,n%5?1:2,0);if(n%2){loot(0,0,1,0,0)}for(const it of REC){if(it.w){w[it.w]=(w[it.w]||0)+1;if(it.r==5)ex[it.w]=(ex[it.w]||0)+1}else if(it.c)c[it.c]=(c[it.c]||0)+1;else if(it.a)a[it.a]=(a[it.a]||0)+1}}REC=null;
 const L=LP[key],extra=Object.keys(w).filter(x=>!L.ws.includes(x)&&!(L.xw||[]).includes(x));ok(!extra.length,key+' unexpected weapons '+extra);
 console.log(`[${key}] weapons`,Object.entries(w).sort((p,q)=>q[1]-p[1]).map(e=>e[0]+' '+e[1]).join(' '),'| exotic',JSON.stringify(ex),'| items',Object.entries(c).sort((p,q)=>q[1]-p[1]).map(e=>e[0]+' '+e[1]).join(' '),'| ammo',JSON.stringify(a))}
spawn=realSpawn;LPK='br';
// 5. start kits
for(const m of['blitz','solo']){MD=mdFor(m);SET.mode=m;SET.zb=0;init();console.log(m,'start kit',JSON.stringify(iv.slice(1).filter(Boolean)))}
MD=mdFor('solo');SET.mode='solo';SET.zb=1;init();console.log('zero build start kit',JSON.stringify(iv.slice(1).filter(Boolean)));SET.zb=0;init();
// land the player
for(let f=0;f<2400&&(P.bus||P.drop);f++){if(f==40)jump=1;upd(1/60)}run=1;
const flat=()=>{for(let n=0;n<4000;n++){const x=rnd(-260,260),z=rnd(-260,260);if(th(x,z)>.2&&th(x,z)<8&&!blk(x,z,th(x,z))&&!cellO(x,z).length){let f=1;for(let a=0;a<6.28;a+=.4)for(const r of[2,5,9])if(blk(x+Math.cos(a)*r,z+Math.sin(a)*r,th(x,z))||Math.abs(th(x+Math.cos(a)*r,z+Math.sin(a)*r)-th(x,z))>1.2)f=0;for(let d=0;d<11;d+=.5)if(Math.abs(th(x,z-d)-th(x,z))>.25||blk(x,z-d,th(x,z)))f=0;if(f)return[x,z]}}};
const put=(x,z)=>{P.x=x;P.z=z;P.y=th(x,z);P.vy=0;P.on=1;P.drop=0;P.bus=0;P.veh=null;P.hp=100;P.sh=0};
// 6. shield bonus
{const e={sh:50,hp:100};const n=sxd(e,14,1.6);console.log('Anti-Shield 14 dmg vs 50 shield ->',n,'(no bonus would be 14) | vs 10 shield ->',sxd({sh:10,hp:100},14,1.6),'| no shield ->',sxd({sh:0,hp:100},14,1.6));ok(n==22&&sxd({sh:10,hp:100},14,1.6)==18,'sxd')}
// 7. shooting mechanics on a target bot
const fp=flat();console.log('test spot',fp&&fp.map(v=>v.toFixed(0)).join(','));put(fp[0],fp[1]);const tb=bots.find(b=>b.a&&!b.team);const aimAt=b=>{st.forEach(s=>S.remove(s.m));st=[];bl.forEach(q=>S.remove(q.m));bl.length=0;tb.wd=0;tb.hu=0;tb.x=P.x;tb.z=P.z-8;tb.y=th(tb.x,tb.z);tb.air=0;tb.bus=0;tb.veh=null;tb.a=true;tb.hp=100;tb.sh=0;tb.g.position.set(tb.x,tb.y,tb.z);P.yaw=0;P.pitch=.06;upd(1/60);C.position.set(P.x,P.y+1.6,P.z+.1);C.lookAt(tb.x,tb.y+1.2,tb.z);C.updateMatrixWorld()};
const fireOnce=(w,r,extra)=>{iv[1]=Object.assign({w,r:r||1,mag:WP[w].mag},extra||{});sel=1;P.fire=0;P.rel=0;P.bloom=0;aimAt();const h0=tb.hp+tb.sh,n0=bl.length;shoot(iv[1]);const made=bl.slice(n0);for(let i=0;i<60;i++)updB(1/60);return{dmg:h0-(tb.hp+tb.sh),made}};
{tb.sh=0;let r=fireOnce('fsr',1,{mag:5});console.log('Final Shot Revolver shot 1 dmg',r.dmg);const d1=r.dmg;iv[1].mag=1;P.fire=0;aimAt();const h0=tb.hp;shoot(iv[1]);for(let i=0;i<60;i++)updB(1/60);console.log('last shot dmg',h0-tb.hp,'mag now',iv[1].mag);ok(h0-tb.hp>d1*2,'final shot')}
{const r=fireOnce('slug',1);console.log('Slug Shotgun hit dmg',r.dmg,'bullets made',r.made.length,'frag bullets now',bl.length);}
{put(fp[0],fp[1]);const n0=bl.length;const B=shot(new T.Vector3(P.x,P.y+1,P.z),new T.Vector3(0,-1,0),190,0xffffff,1,62,.55);B.fr=4;let nf=0;const of=shot;shot=function(...a){const r=of(...a);if(a[2]==85)nf++;return r};for(let i=0;i<3;i++)updB(1/60);shot=of;console.log('slug into the ground -> fragments made',nf,'left flying',bl.length-n0);ok(nf>=4,'slug fragments');for(let i=0;i<30;i++)updB(1/60)}
{iv[1]={w:'ksg',r:1,mag:12};sel=1;tb.hp=1;elim(tb,0);console.log('Auto Shotgun after elim: mag',iv[1].mag,'cap',mcap(iv[1]));ok(mcap(iv[1])==14,'auto sg grows');iv[1].mag=0;am.s=50;reload();P.rel=0;P.ri=1;fin();console.log('reload fills to',iv[1].mag);ok(iv[1].mag==14,'reload to grown cap')}
{iv[1]={w:'ksg',r:5,mag:3};sel=1;aimAt();P.fire=0;shoot(iv[1]);for(let i=0;i<60;i++)updB(1/60);console.log('Exotic Auto Shotgun after a hit: mag',iv[1].mag,'(was 3, one shot used)');ok(iv[1].mag==3,'exotic refill')}
{iv[1]={w:'rsmg',r:1,mag:30};sel=1;P.rsT=0;P.fire=0;shoot(iv[1]);const a=P.fire;P.rsT=1;P.fire=0;shoot(iv[1]);console.log('Rush SMG fire delay normal',a.toFixed(3),'after sprint',P.fire.toFixed(3));ok(P.fire<a,'rush')}
{iv[1]={w:'psmg',r:1,mag:25};sel=1;NZ.t=0;P.fire=0;shoot(iv[1]);const q=NZ.t;iv[1]={w:'smg',r:1,mag:25};P.fire=0;shoot(iv[1]);console.log('noise for bots: Precision SMG',q,'SMG',NZ.t);ok(q==0&&NZ.t>0,'quiet smg')}
{const r=fireOnce('asr',1);tb.sh=100;tb.hp=100;P.fire=0;aimAt();tb.sh=100;const h0=tb.sh+tb.hp;shoot(iv[1]);for(let i=0;i<60;i++)updB(1/60);console.log('Anti-Shield dmg no shield',r.dmg,'with shield',h0-tb.sh-tb.hp)}
{iv[1]={w:'sar',r:1,mag:27};sel=1;aim=1;for(let i=0;i<60;i++)upd(1/60);const f1=C.fov;iv[1]={w:'ar',r:1,mag:27};for(let i=0;i<60;i++)upd(1/60);console.log('aim fov Scoped AR',f1.toFixed(1),'AR',C.fov.toFixed(1));ok(f1<C.fov-5,'scope');aim=0;for(let i=0;i<30;i++)upd(1/60)}
// 8. items
put(fp[0],fp[1]);P.fd=0;
{throwG(new T.Vector3(P.x,P.y+2,P.z),new T.Vector3(1,0,0),null,1,'pad');for(let i=0;i<300&&gz.length;i++)gzUpd(1/60);console.log('bounce pads',PADS.length);ok(PADS.length==1,'pad made');const q=PADS[0];P.x=q.x;P.z=q.z;P.y=q.y+.2;P.vy=0;itUpd(1/60);console.log('on pad -> vy',P.vy,'no fall damage flag',P.sw);ok(P.vy==25,'pad launch');let mxy=P.y;for(let i=0;i<300;i++){upd(1/60);mxy=Math.max(mxy,P.y)}console.log('pad jump height',(mxy-q.y).toFixed(1),'hp after landing',P.hp,'fall damage total',P.fd||0)}
put(fp[0],fp[1]);
{throwG(new T.Vector3(P.x,P.y+2,P.z),new T.Vector3(0,0,-1),null,1,'bub');for(let i=0;i<300&&gz.length;i++)gzUpd(1/60);ok(BUBS.length==1,'bubble made');const u=BUBS[0];for(let i=0;i<30;i++)itUpd(1/60);
 const o=new T.Vector3(u.x+12,u.y+1.5,u.z),n0=bl.length;const B=shot(o,new T.Vector3(-1,0,0),150,0xffffff,0,30,1.4,bots[1]);let t=0;const oh=hit;hit=function(h,b){if(b===B)console.log('bubble test bullet hit',typeof h=='string'?h:(h&&h.hp!=null?'a player/bot':'object'),h&&h.x!=null?'at '+(h.x-u.x).toFixed(1)+','+(h.z-u.z).toFixed(1):'');return oh(h,b)};while(bl.includes(B)&&t<120){updB(1/60);t++}hit=oh;console.log('tb at',(tb.x-u.x).toFixed(1),(tb.z-u.z).toFixed(1),'P at',(P.x-u.x).toFixed(1),(P.z-u.z).toFixed(1));console.log('bubbles',BUBS.length,'bullet stopped at distance from centre',Math.hypot(B.p.x-u.x,B.p.z-u.z).toFixed(2),'(radius',u.r,')');ok(Math.abs(Math.hypot(B.p.x-u.x,B.p.z-u.z)-u.r)<.6,'bubble blocks');
 for(let i=0;i<13*60;i++)itUpd(1/60);console.log('bubble gone after 13s',BUBS.length==0)}
put(fp[0],fp[1]);
{iv[2]={c:'keg',n:1};sel=2;P.sh=0;firing=1;act(1/60);firing=0;for(let i=0;i<200;i++)act(1/60);console.log('barrels',KEGS.length,'slot',iv[2]);for(let i=0;i<4*60;i++)itUpd(1/60);console.log('shield after 4s near Shield Barrel',P.sh);ok(P.sh>=35,'keg')}
{iv[2]={c:'chili',n:2};sel=2;P.hp=60;firing=1;act(1/60);firing=0;for(let i=0;i<120;i++)act(1/60);console.log('Pepper Splash hp',P.hp,'speed boost',P.spd.toFixed(1));ok(P.spd>0&&P.hp==80,'pepper')}
// wall climbers: find a house wall and walk into it
{const h=HS.find(q=>!q[2]&&Math.abs(q[0])<250&&Math.abs(q[1])<250);let wx=null;for(let d=4;d<12&&!wx;d+=.25){const x=h[0],z=h[1]+d;if(!blk(x,z,th(x,z)))wx=[x,z]}
 put(wx[0],wx[1]+.4);P.yaw=0;iv[2]={c:'wcl',n:1};sel=2;firing=1;act(1/60);firing=0;for(let i=0;i<60;i++)act(1/60);console.log('wall climbers time',P.wc.toFixed(1));const y0=P.y;k.w=1;let my=y0;for(let i=0;i<300;i++){upd(1/60);my=Math.max(my,P.y)}k.w=0;console.log('climbed from',y0.toFixed(1),'to max',my.toFixed(1),'now y',P.y.toFixed(1),'hp',P.hp);ok(my-y0>3,'climb')}
put(fp[0],fp[1]);
{const b=tb;b.x=P.x+3;b.z=P.z;b.y=th(b.x,b.z);b.hp=100;b.sh=0;b.a=true;b.air=0;throwG(new T.Vector3(P.x,P.y+1.2,P.z),new T.Vector3(1,0,0),null,1,'stk');gzUpd(1/60);let st=0;for(let i=0;i<20;i++){gzUpd(1/60);if(gz[0]&&gz[0].at===b)st=1}console.log('sticky stuck to bot',!!st);for(let i=0;i<200&&gz.length;i++)gzUpd(1/60);console.log('bot hp after sticky',b.hp,b.a)}
// 9. bots with the new items
{const b=bots.find(q=>q.a);b.sh=0;b.hl=0;const p1=spawn(b.x,b.z,{c:'keg',n:1});botPick(b,p1);const p2=spawn(b.x,b.z,{c:'wcl',n:1});botPick(b,p2);console.log('bot after Shield Barrel sh',b.sh,'heals',b.hl)}
// 10. storm circles and camera tint
{MD=mdFor('solo');init();console.log('storm radii',SC.map(c=>c.r.toFixed(0)).join(' '));MD=mdFor('blitz');init();console.log('blitz storm radii',SC.map(c=>c.r.toFixed(0)).join(' '));ok(SC[SC.length-1].r>=6&&SC[SC.length-2].r>=10,'storm min')}
// 11. play matches in every mode
if(!(typeof process!='undefined'&&process.env.QUICK))for(const m of['solo','duos','squads','reload','blitz']){MD=mdFor(m);SET.mode=m;init();for(let f=0;f<60*120&&run;f++){if(f==30)jump=1;upd(1/60)}console.log(m,'ran 120s, run',run,'alive',bots.filter(b=>b.a).length,'bullets',bl.length,'pads',PADS.length)}
console.log(bad.length?'PROBLEMS: '+bad.join(' | '):'ALL CHECKS PASSED','ms',Date.now()-t0);
