import re,sys
f='/mnt/user-data/outputs/storm-island.html'
s=open(f).read()
R=[]
def rep(old,new):R.append((old,new))

# ---------- CSS / HTML ----------
rep(r"""#end{display:none}""", r""".chip.lock{opacity:.35}
#el{left:50%;top:24%;transform:translateX(-50%);text-align:center;font-size:46px;color:#fff;letter-spacing:2px;opacity:0}
#el b{display:block;font-weight:400;color:var(--sun);font-size:24px;letter-spacing:0}
#el.pop{animation:pp 2s ease-out forwards}#el.gold{color:#ffd23f}
@keyframes pp{0%{opacity:0;transform:translateX(-50%) scale(2.4)}10%{opacity:1;transform:translateX(-50%) scale(1)}78%{opacity:1}100%{opacity:0;transform:translateX(-50%) translateY(-26px) scale(.92)}}
#sc{inset:0;display:none;background:radial-gradient(circle at 50% 50%,transparent 0,transparent 24vh,#000 25.5vh)}
#end{display:none}""")
rep(r"""#mt{right:calc(24px + env(safe-area-inset-right));bottom:calc(430px + env(safe-area-inset-bottom));font-size:20px}""", r"""#mt{right:calc(24px + env(safe-area-inset-right));bottom:calc(490px + env(safe-area-inset-bottom));font-size:20px}""")
rep(r"""<canvas id="mm" width="130" height="130"></canvas>""", r"""<div class="hud" id="el"></div><div class="hud" id="sc"></div><div class="b" id="aim" style="left:calc(24px + env(safe-area-inset-left));bottom:calc(110px + env(safe-area-inset-bottom));width:76px;height:76px;font-size:20px">Aim</div><canvas id="mm" width="130" height="130"></canvas>""")
rep(r"""<div class="b bd" id="br">Ramp</div>""", r"""<div class="b bd" id="br">Ramp</div><div class="b bd" id="bm" style="bottom:calc(400px + env(safe-area-inset-bottom))">Wood</div>""")
rep(r"""<div id="tabs">""", r"""<div id="vb" style="font-size:22px;color:var(--sun)"></div><div id="tabs">""")
rep(r"""<button data-t="locker">Locker</button>""", r"""<button data-t="locker">Locker</button><button data-t="shop">Shop</button>""")

# ---------- vars ----------
rep(r"""let iv=[],sel=0,am={},hs2='',slide=0;""", r"""let iv=[],sel=0,am={},hs2='',slide=0,aim=0,AIM=0,FK=0,bm=0,streak=0,lastK=-99;
const BC=[[0xc89b5a,0xb08040,0xd9b070],[0x9aa0a8,0x8a9098,0xaab0b8],[0x7f8fa6,0x6f7f96,0x93a3ba]],BH=[150,260,380],NZ={x:0,z:0,t:0};""")

# ---------- big function block (before reload) ----------
BLOCK = r"""const fxp=[],dying=[],vehs=[],RP=[],RG=new Map(),cellR=(x,z)=>RG.get(ck(x,z))||EM;
function burst(x,y,z,c,n,sp){for(let i=0;i<n;i++){const m=new T.Mesh(new T.SphereGeometry(.09+Math.random()*.07,5,4),new T.MeshBasicMaterial({color:c,fog:false}));m.position.set(x,y,z);const a=rnd(0,6.28),u=rnd(.3,1)*(sp||4);fxp.push({m,vx:Math.cos(a)*u,vy:rnd(2,7),vz:Math.sin(a)*u,t:rnd(.5,.9)});S.add(m)}}
function fxUpd(dt){NZ.t-=dt;for(let i=fxp.length-1;i>=0;i--){const f=fxp[i];f.t-=dt;f.vy-=14*dt;f.m.position.x+=f.vx*dt;f.m.position.y+=f.vy*dt;f.m.position.z+=f.vz*dt;f.m.scale.setScalar(Math.max(.05,f.t*1.6));if(f.t<=0||f.m.position.y<th(f.m.position.x,f.m.position.z)){S.remove(f.m);fxp.splice(i,1)}}
for(let i=dying.length-1;i>=0;i--){const d=dying[i],g=d[0];d[1]+=dt;g.rotation.order='YXZ';g.rotation.x=-Math.min(1.5,d[1]*3.2);if(d[1]>2.6){S.remove(g);g.rotation.x=0;dying.splice(i,1)}}
for(const c of cs)if(c.an>0){c.an-=dt;const t=1-Math.max(0,c.an)/.55;c.lid.rotation.x=-1.75*(1-Math.pow(1-t,3))}
if(!GL.parent)GL.scale.setScalar(.15);else GL.scale.setScalar(GL.scale.x+(1-GL.scale.x)*Math.min(1,dt*9));
const it=iv[sel],wp=it&&it.w&&it.w!='pick',sn=wp&&it.w=='sn';AIM+=((aim&&wp&&!P.drop&&!P.veh&&!P.wait&&P.hp>0?1:0)-AIM)*Math.min(1,dt*11);FK+=((P.sl?7:0)-FK)*Math.min(1,dt*8);
const tf=SET.fov-(SET.fov-(sn?20:52))*AIM+FK;if(Math.abs(C.fov-tf)>.05){C.fov=tf;C.updateProjectionMatrix()}$('sc').style.display=sn&&AIM>.85?'block':'none';$('aim').classList.toggle('on',!!aim)}
function banner(a,b,cls){const e=$('el');e.className='hud';e.innerHTML=a+(b?'<b>'+b+'</b>':'');void e.offsetWidth;e.className='hud pop '+(cls||'')}
function elim(b,head){const W=iv[sel]&&iv[sel].w&&iv[sel].w!='pick'?RA[iv[sel].r][0]+' '+WP[iv[sel].w].n:'Pickaxe';streak=tm-lastK<6?streak+1:1;lastK=tm;banner('ELIMINATED','<span style="color:#fff">'+b.n+'</span> · '+W+(head?' · Headshot':'')+(streak>1?' · x'+streak+' streak':''))}
function getTok(){SET.tok=(SET.tok||0)+1;SET.vb=(SET.vb||0)+500;save();banner('PIRATE TOKEN!','+500 coins · Pirate Captain outfit unlocked','gold');burst(P.x,P.y+1,P.z,0xffd23f,30,6)}
function tokMesh(){const g=new T.Group(),c=new T.Mesh(new T.CylinderGeometry(.55,.55,.12,20),new T.MeshLambertMaterial({color:0xffd23f,emissive:0xffb000,emissiveIntensity:.8})),r=new T.Mesh(new T.TorusGeometry(.5,.05,6,20),new T.MeshLambertMaterial({color:0xfff2a0,emissive:0xffd23f,emissiveIntensity:.6})),sk=new T.Mesh(new T.SphereGeometry(.2,8,6),new T.MeshLambertMaterial({color:0xf5efe0}));c.rotation.x=Math.PI/2;r.position.z=.07;sk.position.z=.1;sk.scale.set(1,1,.35);g.add(c,r,sk);g.scale.setScalar(1.3);return g}
function hitZ(p,u){const dy=p.y-u.y,d=Math.hypot(p.x-u.x,p.z-u.z);if(u===P&&P.sl)return dy>0&&dy<1.3&&d<.8?1:0;if(dy<0||dy>2.3)return 0;if(dy>1.55)return Math.hypot(d,dy-1.85)<.38?2:0;return d<(dy<.8?.42:.52)?1:0}
function gp(b,t){for(const h of HS){const wd=h[2]?8.2:4.6,dd=h[2]?5.8:4.6;if(Math.abs(t.x-h[0])<wd+.5&&Math.abs(t.z-h[1])<dd+.5){const dx=b.x-h[0],dz=b.z-h[1];if(Math.abs(dx)<wd&&Math.abs(dz)<dd)return[t.x,t.z];if(dz>dd&&Math.abs(dx)<(h[2]?2.4:1.3))return[h[0],h[1]];return[h[0],h[1]+dd+4]}}return[t.x,t.z]}
function stair(x,z,dx,dz,y,w,F,l,r){const s={x,z,dx,dz,y,hx:dx?F/2:w/2,hz:dz?F/2:w/2,f:F/2,l,r};RP.push(s);addG(RG,s,x-s.hx-1,x+s.hx+1,z-s.hz-1,z+s.hz+1)}
function house(x,z){const c=[0xe8d9b5,0xd9a384,0xb7c9d6,0xc9d6a0,0xe3b7a0][Math.random()*5|0],two=Math.random()<.7,fl=0x8a6b4a,gl=0x2a4a66,H=two?8.4:4;
box(x,0,z-5,10,4,.5,c);box(x-5,0,z,.5,4,10,c);box(x+5,0,z,.5,4,10,c);box(x-3.2,0,z+5,3.6,4,.5,c);box(x+3.2,0,z+5,3.6,4,.5,c);box(x,2.8,z+5,2.8,1.2,.5,c);deco(x,0,z,9.6,.05,9.6,0xb08a5a);
if(two){box(x,4.4,z-5,10,4,.5,c);box(x-5,4.4,z,.5,4,10,c);box(x+5,4.4,z,.5,4,10,c);box(x,4.4,z+5,10,4,.5,c);
box(x-1.5,4,z,7,.4,10,fl);box(x+3.5,4,z+2.2,3,.4,5.6,fl);box(x+3.5,4,z-4.8,3,.4,.4,fl);
stair(x+3.5,z-2.6,0,1,0,3,4,3.6,4.4);for(let i=0;i<8;i++)deco(x+3.5,0,z-4.375+.45*i,3,(i+1)*.55,.45,0x7a5a3a);
box(x-3.6,4.4,z-3,1.8,.6,3.2,0xc94a4a);deco(x-3.6,5,z-3,1.8,.25,3.2,0xf2f2f2);box(x-4.5,4.4,z+2.5,.6,2.4,2,0x6a4a2a);box(x-1,4.4,z+3.6,2,.8,1,0x7a5230);deco(x-1.2,4.4,z+.5,2.6,.05,2.2,0x3f6f8f);
for(const s of[-1,1]){deco(x+s*5.3,5.7,z-1.5,.12,1.2,1.6,gl);deco(x+s*5.3,5.7,z+2.5,.12,1.2,1.6,gl)}deco(x,5.7,z-5.3,2,1.2,.12,gl);deco(x,5.7,z+5.3,2,1.2,.12,gl);cpos.push([x-1.2,z-3.2,4.4])}
deco(x-1.8,.05,z+1,4,.05,3.2,0xa83a3a);box(x-1.8,0,z+1,1.4,.85,1.4,0x7a5230);deco(x-3.1,0,z+1,.5,.9,.5,0x6a4a2a);deco(x-.5,0,z+1,.5,.9,.5,0x6a4a2a);box(x-4.1,0,z-1,1,.9,3,0x3f5f8a);box(x-4.5,0,z+3,.5,2.2,2.2,0x6a4a2a);box(x,0,z-4.3,2.2,.6,.5,0x5a4a3a);deco(x,1,z-4.75,2,1.1,.12,0x111111);box(x+3.9,0,z+3,1,.9,3,0xdddddd);
for(const s of[-1,1]){deco(x+s*5.3,1.3,z-1.5,.12,1.2,1.6,gl);deco(x+s*5.3,1.3,z+2.5,.12,1.2,1.6,gl)}deco(x,1.3,z-5.3,2,1.2,.12,gl);
box(x,H,z,11,.4,11,0x9b3d3d);deco(x+3.4,H+.4,z-2,1,2.2,1,0x7a3a2a);cpos.push([x-2.2,z-3.2]);HS.push([x,z])}
function vcar(x,z){if(vehs.length>=36)return;const g=new T.Group(),c=[0xd9382e,0x2f7bff,0xeaeaea,0x2b2f3a,0xffd23f,0x57a64a][Math.random()*6|0],M=q=>new T.MeshLambertMaterial({color:q}),a=new T.Mesh(new T.BoxGeometry(2.2,.8,4.4),M(c)),b=new T.Mesh(new T.BoxGeometry(1.9,.75,2.2),M(0x9fd6ff)),w1=new T.Mesh(new T.BoxGeometry(2.4,.7,.7),M(0x151515)),w2=w1.clone(),hl=new T.Mesh(new T.BoxGeometry(1.7,.2,.1),new T.MeshBasicMaterial({color:0xfff2a0}));
a.position.y=.75;b.position.set(0,1.5,-.3);w1.position.set(0,.35,1.4);w2.position.set(0,.35,-1.4);hl.position.set(0,.8,2.2);a.castShadow=b.castShadow=true;g.add(a,b,w1,w2,hl);S.add(g);const yaw=rnd(0,6.28),y=th(x,z);vehs.push({g,x,z,x0:x,z0:z,yaw,y0:yaw,sp:0,y});g.position.set(x,y,z);g.rotation.y=yaw+Math.PI}
function nearVeh(){let m=4.5,r=null;for(const v of vehs){const d=Math.hypot(v.x-P.x,v.z-P.z);if(d<m){m=d;r=v}}return r}
function enterCar(v){P.veh=v;P.g.visible=false;v.sp=0;aim=0;feed('Driving: stick steers, Exit gets you out')}
function exitCar(){const v=P.veh;P.veh=null;P.g.visible=true;P.x=v.x-Math.cos(v.yaw)*2.6;P.z=v.z+Math.sin(v.yaw)*2.6;P.y=th(P.x,P.z);P.vy=0;v.sp=0}
function vehUpd(dt,mx,my){const v=P.veh;v.sp+=(my*26-(my?0:Math.sign(v.sp)*12)-v.sp*.12)*dt;if(!my&&Math.abs(v.sp)<.6)v.sp=0;v.sp=Math.max(-9,Math.min(34,v.sp));v.yaw-=mx*dt*1.9*Math.max(-1,Math.min(1,v.sp/7));
const fx=-Math.sin(v.yaw),fz=-Math.cos(v.yaw),nx=v.x+fx*v.sp*dt,nz=v.z+fz*v.sp*dt;
if(blk(nx+fx*1.9,nz+fz*1.9,v.y)||blk(nx-fz*.9,nz+fx*.9,v.y)||blk(nx+fz*.9,nz-fx*.9,v.y))v.sp*=-.25;else{v.x=nx;v.z=nz}
v.y=gh(v.x,v.z,v.y);for(const b of bots)if(b.a&&Math.abs(v.sp)>7&&Math.hypot(b.x-v.x,b.z-v.z)<2.4){dmg(b,Math.abs(v.sp)*3);v.sp*=.8;if(b.hp<=0)die(b,1)}
v.g.position.set(v.x,v.y,v.z);v.g.rotation.y=v.yaw+Math.PI;P.x=v.x;P.z=v.z;P.y=v.y+.9;P.yaw=v.yaw}
const FREE={skin:v=>v<2,oc:v=>1,hat:v=>v<2,pack:v=>v<1,gl:v=>v<2,gs:v=>v<1,tr:v=>v<2},own=(k,v)=>FREE[k](v)||(k=='skin'&&v==8&&SET.tok>0)||!!SET.own[k+v];
const SP=[['skin',2,500],['skin',3,500],['skin',4,800],['skin',5,500],['skin',6,800],['skin',7,1500],['hat',2,200],['hat',3,600],['hat',4,400],['hat',5,200],['hat',6,800],['hat',7,500],['pack',1,200],['pack',2,700],['pack',3,900],['gs',1,400],['gs',2,600],['gl',2,300],['gl',3,300],['gl',4,300],['tr',2,250],['tr',3,250],['tr',4,250],['tr',5,250]];
const nmOf=(k,v)=>k=='skin'?SK[v].n:k=='hat'?HT[v]:k=='pack'?PK[v]:k=='gs'?GS[v]+' glider':k=='gl'?'Glider color '+(v+1):'Bullet trail '+(v+1);
function shopUI(){const a=SP.filter(q=>!own(q[0],q[1]));$('mp').innerHTML='<div class="rw"><b>Item shop: '+(SET.vb||0)+' coins, '+(SET.tok||0)+' pirate tokens</b></div>'+(a.length?a.map(q=>`<div class="card" data-b="${q[0]}:${q[1]}:${q[2]}"><b>${nmOf(q[0],q[1])}</b><span>${q[2]} coins</span></div>`).join(''):'<div class="card"><b>You own everything</b></div>')}
$('mp').addEventListener('click',e=>{const t=e.target.closest('[data-b]');if(!t)return;const q=t.dataset.b.split(':');if((SET.vb||0)<+q[2]){t.style.borderColor='#f55';return}SET.vb-=+q[2];SET.own[q[0]+q[1]]=1;save();shopUI();$('vb').textContent=(SET.vb||0)+' coins'});
function reload(){const it=iv[sel]"""
rep(r"""function reload(){const it=iv[sel]""", BLOCK)

# ---------- die / hit / hitboxes ----------
rep(r"""function die(b,by,k){b.a=false;S.remove(b.g);loot(b.x,b.z,2);if(b.wp)spawn(b.x+.8,b.z,b.wp);if(by){kills++;feed('You eliminated '+b.n)}else""", r"""function die(b,by,k){b.a=false;dying.push([b.g,0]);burst(b.x,b.y+1,b.z,by?0xffffff:0xff6a4d,14,5);loot(b.x,b.z,2);if(b.wp)spawn(b.x+.8,b.z,b.wp);if(by){kills++;feed('You eliminated '+b.n);elim(b,by==2)}else""")
rep(r"""const head=p.y>h.y+1.65,n=""", r"""const head=hitZ(p,h)==2,n=""")
rep(r"""die(h,b.own?1:0,b.by)""", r"""die(h,b.own?(head?2:1):0,b.by)""")
rep(r"""Math.hypot(p.x-b.x,p.z-b.z)<.55&&p.y>b.y&&p.y<b.y+2.1)return b;""", r"""hitZ(p,b))return b;""")
rep(r"""Math.hypot(p.x-P.x,p.z-P.z)<.5&&p.y>P.y&&p.y<P.y+2.1)return P;""", r"""hitZ(p,P))return P;""")

# ---------- spawn / pick / nm / loot ----------
rep(r"""m=it.w?gunMesh(it.w,c):""", r"""m=it.tok?tokMesh():it.w?gunMesh(it.w,c):""")
rep(r"""function pick(p){const it=p.it;let ok=0;if(it.card){""", r"""function pick(p){const it=p.it;let ok=0;if(it.tok){getTok();S.remove(p.g);return 1}if(it.card){""")
rep(r"""nm=it=>it.w?""", r"""nm=it=>it.tok?'Pirate Token':it.card?'Reboot Card':it.w?""")
rep(r"""spawn(px,pz,it,cy)}}""", r"""spawn(px,pz,it,cy);if(it.w&&(n==1||(gw&&i==0)))spawn(px+1.5,pz+1,{a:WP[it.w].a,n:{l:30,m:30,s:8,h:5}[WP[it.w].a]},cy);if(gw&&i==0&&Math.random()<.01)spawn(px-1.5,pz+1,{tok:1},cy)}}""")

# ---------- chests / interact ----------
rep(r"""return;c.o=1;c.lid.rotation.x=-1;c.lid.position.set(0,1.1,-.5);""", r"""return;c.o=1;c.an=.55;burst(c.x,c.g.position.y+1,c.z,0xffd23f,22,4);c.lid.position.set(0,1.1,-.5);""")
rep(r"""function openCh(c){c.o=1;c.lid.rotation.x=-1;c.lid.position.set(0,1.1,-.5);""", r"""function openCh(c){c.o=1;c.an=.55;burst(c.x,c.g.position.y+1,c.z,0xffd23f,22,4);c.lid.position.set(0,1.1,-.5);""")
rep(r"""function interact(){const v=nearV();""", r"""function interact(){if(P.veh){exitCar();return}if(!nearC()&&!nearV()){const cv=nearVeh();if(cv&&!P.drop&&!P.wait&&!P.bus){enterCar(cv);return}}const v=nearV();""")
rep(r"""$('op').textContent=nc?'Open':'Reboot';$('op').style.display=(nc||nv)&&!P.drop&&!P.wait?'flex':'none';""", r"""const nvh=P.veh||nearVeh();$('op').textContent=P.veh?'Exit':nc?'Open':nv?'Reboot':'Drive';$('op').style.display=(nc||nv||nvh)&&!P.drop&&!P.wait?'flex':'none';""")

# ---------- shooting / ADS / crosshair ----------
rep(r"""it.mag--;P.fire=W.rate;""", r"""it.mag--;P.fire=W.rate;NZ.x=P.x;NZ.z=P.z;NZ.t=2.5;""")
rep(r"""const sp=W.sp+P.bloom;P.bloom=Math.min(.035,P.bloom+W.bl);""", r"""const sp=(W.sp+P.bloom)*(1-.55*AIM);P.bloom=Math.min(.035,P.bloom+W.bl*(1-.5*AIM));""")
rep(r"""(W.sp+P.bloom)*innerHeight/2+4""", r"""(W.sp+P.bloom)*(1-.55*AIM)*innerHeight/2+4""")
rep(r"""e.style.display=P.drop?'none':'block'""", r"""e.style.display=P.drop||P.veh?'none':'block'""")
rep(r"""if(!it||P.hp<=0||P.drop)return;const f=firing||k.f;""", r"""if(!it||P.hp<=0||P.drop||P.veh)return;const f=firing||k.f;""")

# ---------- building ----------
rep(r"""function build(kind){if(mats<10||P.hp<=0||!run||P.drop)return;const L=Math.round(Math.max(0,P.y-.4)/4)*4,fx=-Math.sin(P.yaw),fz=-Math.cos(P.yaw);""", r"""function build(kind){if(mats<10||P.hp<=0||!run||P.drop||P.veh)return;const fx=-Math.sin(P.yaw),fz=-Math.cos(P.yaw);""")
rep(r"""const x=Math.round((P.x+fx*4)/4)*4,z=Math.round((P.z+fz*4)/4)*4,ax=Math.abs(fx)>Math.abs(fz),""", r"""const x=Math.round((P.x+fx*4)/4)*4,z=Math.round((P.z+fz*4)/4)*4,b0=th(x,z),L=b0+Math.round(Math.max(0,P.y-b0-.4)/4)*4,ax=Math.abs(fx)>Math.abs(fz),""")
rep(r"""const mat=new T.MeshLambertMaterial({color:kind=='w'?0xc89b5a:kind=='f'?0xb08040:0xd9b070}),s={k:kind,x,z,y:L,hp:150,""", r"""const mat=new T.MeshLambertMaterial({color:BC[bm][kind=='w'?0:kind=='f'?1:2]}),s={k:kind,x,z,y:L,hp:BH[bm],""")
rep(r"""else{const q=new T.Mesh(new T.BoxGeometry(4,.3,5.66),mat);q.rotation.x=-Math.PI/4;q.position.y=L+1.85;m=new T.Group();m.add(q);m.rotation.y=Math.atan2(dx,dz)}""", r"""else{m=new T.Group();for(let i=0;i<8;i++){const q=new T.Mesh(new T.BoxGeometry(4,(i+1)*.5,.5),mat);q.position.set(0,L+(i+1)*.25,-1.75+i*.5);m.add(q)}m.rotation.y=Math.atan2(dx,dz)}""")
rep(r"""m.position.x=x;m.position.z=z;m.userData.s=s;s.m=m;S.add(m);st.push(s);mats-=10}""", r"""m.position.x=x;m.position.z=z;m.userData.s=s;s.m=m;m.traverse(o=>o.castShadow=true);S.add(m);st.push(s);mats-=10}""")
rep(r"""$('mt').textContent='Wood '+Math.floor(mats)""", r"""$('mt').textContent=['Wood','Stone','Metal'][bm]+' '+Math.floor(mats)""")

# ---------- movement / slide / camera / vehicles ----------
rep(r"""sp0=P.drop?(P.gl?15:24):7;""", r"""sp0=P.drop?(P.gl?15:24):(Math.hypot(mx,my)>.92?10.5:7);""")
rep(r"""!P.drop&&!P.sl&&!P.wait){""", r"""!P.drop&&!P.sl&&!P.wait&&!P.veh){""")
rep(r"""P.sl=1;P.ss=17;""", r"""P.sl=1;P.ss=Math.max(20,sp0*1.9);""")
rep(r"""P.ss=Math.min(32,P.ss+(-sl*34-5.5)*dt);vx=P.sx;vz=P.sz;sp0=P.ss;if(P.ss<3.5||P.st>2.6)P.sl=0}}""", r"""P.ss=Math.min(34,P.ss+(-sl*22-3.2)*dt);vx=P.sx;vz=P.sz;sp0=P.ss;if(Math.random()<dt*22)burst(P.x,P.y+.1,P.z,0xc8b48a,1,1.4);if(P.ss<4||P.st>3.4)P.sl=0}}""")
rep(r"""mv(P,vx*sp0*dt,vz*sp0*dt);""", r"""mv(P,vx*sp0*dt*(1-.4*AIM),vz*sp0*dt*(1-.4*AIM));""")
rep(r"""if(P.wait||P.bus){mx=my=0}""", r"""if(P.veh)vehUpd(dt,mx,my);if(P.wait||P.bus||P.veh){mx=my=0}""")
rep(r"""P.g.rotation.order='YXZ';P.g.rotation.x=P.sl?-1.05:0;if(P.bus){P.x=BU.x;P.y=BU.y;P.z=BU.z;P.vy=0}""", r"""P.g.rotation.order='YXZ';P.g.rotation.x=P.sl?-1.05:0;if(P.bus){P.x=BU.x;P.y=BU.y;P.z=BU.z;P.vy=0}if(P.veh){P.x=P.veh.x;P.y=P.veh.y+.9;P.z=P.veh.z;P.vy=0}""")
rep(r"""camPos(px,py,pz,-fx*5*cp,5*sp,-fz*5*cp)""", r"""camPos(px,py,pz,-fx*(5-2.2*AIM)*cp,(5-2.2*AIM)*sp,-fz*(5-2.2*AIM)*cp)""")
rep(r"""function upd(dt){tm+=dt;const R0=sr(tm);busUpd();""", r"""function upd(dt){tm+=dt;const R0=sr(tm);busUpd();fxUpd(dt);""")
rep(r"""(e.clientX-lp[0])*.006*SET.sens""", r"""(e.clientX-lp[0])*.006*SET.sens*(1-.45*AIM)""")
rep(r"""(e.clientY-lp[1])*.005*SET.sens""", r"""(e.clientY-lp[1])*.005*SET.sens*(1-.45*AIM)""")
rep(r"""(e.clientX-fp[0])*.006*SET.sens""", r"""(e.clientX-fp[0])*.006*SET.sens*(1-.45*AIM)""")
rep(r"""(e.clientY-fp[1])*.005*SET.sens""", r"""(e.clientY-fp[1])*.005*SET.sens*(1-.45*AIM)""")
rep(r"""bt('sd',()=>slide=1);""", r"""bt('sd',()=>slide=1);bt('aim',()=>{aim=aim?0:1});bt('bm',()=>{bm=(bm+1)%3;$('bm').textContent=['Wood','Stone','Metal'][bm]});""")
rep(r"""if(c=='q')slide=1;if(c==' ')jump=1;""", r"""if(c=='q')slide=1;if(c==' ')jump=1;if(c=='v')aim=aim?0:1;""")
rep(r"""<o.hz)h=o.y1;""", r"""<o.hz)h=o.y1;for(const s of cellR(x,z))if(Math.abs(x-s.x)<s.hx&&Math.abs(z-s.z)<s.hz){const yy=s.y+Math.min(s.r,((x-s.x)*s.dx+(z-s.z)*s.dz+s.f)*s.r/s.l);if(yy>h&&yy<=py+.75)h=yy}""")

# ---------- end / coins / locker / shop ----------
rep(r"""function end(w){run=0;const n=bots.filter(b=>b.a).length+1;""", r"""function end(w){run=0;const n=bots.filter(b=>b.a).length+1,gain=kills*15+(w?250:Math.max(0,Math.round((MD.bots+1-n)/(MD.bots+1)*100)));SET.vb=(SET.vb||0)+gain;save();""")
rep(r"""' with '+kills+' eliminations.'}""", r"""' with '+kills+' eliminations. +'+gain+' coins'}""")
rep(r"""tr:0,sh:1};""", r"""tr:0,sh:1,vb:500,own:{},tok:0};""")
rep(r"""{n:'Golden',b:0xffb02e,l:0x8a5a14,h:2}],""", r"""{n:'Golden',b:0xffb02e,l:0x8a5a14,h:2},{n:'Pirate Captain',b:0x7a1f1f,l:0x2b2f3a,h:7}],""")
rep(r"""m.add(a,b)}else{m=new T.Mesh(new T.SphereGeometry(.32""", r"""m.add(a,b)}else if(t==7){m=new T.Group();const a=new T.Mesh(new T.CylinderGeometry(.55,.55,.09,3),M),b=new T.Mesh(new T.SphereGeometry(.3,8,6,0,6.28,0,1.5),M);a.position.y=2.12;a.rotation.y=.5;b.position.y=2.02;m.add(a,b)}else{m=new T.Mesh(new T.SphereGeometry(.32""")
rep(r"""class="chip${SET[k]==v?' on':''}\"""".replace('\\"','"'), r"""class="chip${SET[k]==v?' on':''}${own(k,v)?'':' lock'}\"""".replace('\\"','"'))
rep(r"""const t=e.target.closest('[data-c]');if(!t)return;""", r"""const t=e.target.closest('[data-c]');if(!t||t.classList.contains('lock'))return;""")
rep(r"""menuOld(tab);if(tab=='locker')lockerUI()}""", r"""menuOld(tab);if(tab=='locker')lockerUI();if(tab=='shop')shopUI();$('vb').textContent=(SET.vb||0)+' coins'}""")

# ---------- bots: storm, brain, doors, loot ----------
rep(r"""out=Math.hypot(b.x,b.z)>R0-6""", r"""out=Math.hypot(b.x,b.z)>R0-Math.min(40,R0*.25)""")
rep(r"""if(!out===false)b.hp-=3*dt;""", r"""if(Math.hypot(b.x,b.z)>R0)b.hp-=3*dt;""")
rep(r"""{tx=-b.x;tz=-b.z}else if(see&&(b.wp||d<5)&&!(b.team&&(b.card||P.wait)&&d>8)){""", r"""{tx=-b.x;tz=-b.z;sp2=7.5}else if(see&&b.hp<35&&b.hl>0&&d>3){tx=-dx;tz=-dz;sp2=6.5}else if(see&&(b.wp||d<5)&&!(b.team&&(b.card||P.wait)&&d>8)){""")
rep(r"""else if(b.lt){tx=b.lt.x-b.x;tz=b.lt.z-b.z;sp2=5}""", r"""else if(b.lt){const gq=gp(b,b.lt);tx=gq[0]-b.x;tz=gq[1]-b.z;sp2=5}""")
rep(r"""if(!b.lt&&b.team&&Math.hypot(P.x-b.x,P.z-b.z)>9)b.lt=P}""", r"""if(!b.lt&&b.team&&Math.hypot(P.x-b.x,P.z-b.z)>9)b.lt=P;if(!b.lt&&NZ.t>0&&b.wp&&!b.team&&Math.hypot(NZ.x-b.x,NZ.z-b.z)<80)b.lt={x:NZ.x+rnd(-10,10),z:NZ.z+rnd(-10,10)}}""")
rep(r"""cpos.push([x,z-4.5]);HS.push([x,z])}""", r"""cpos.push([x,z-4.5]);HS.push([x,z,1])}""")
rep(r"""function house(x,z){const c=[0xe8d9b5,0xd9a384,0xb7c9d6,0xc9d6a0][Math.random()*4|0];""", r"""function houseOld(x,z){const c=[0xe8d9b5,0xd9a384,0xb7c9d6,0xc9d6a0][Math.random()*4|0];""")

# ---------- world gen / graphics / init ----------
rep(r"""if(r<.25)car(x,z,Math.random()<.5);""", r"""if(r<.25)vcar(x,z);""")
rep(r"""const ib=new T.InstancedMesh(new T.BoxGeometry(1,1,1),new T.MeshLambertMaterial({color:0xffffff}),BX.length);""", r"""const gr=[];for(let n=0;n<7000&&gr.length<3500;n++){const x=rnd(-W,W),z=rnd(-W,W),h=th(x,z);if(h>-.1&&h<14&&!cellO(x,z).length)gr.push([x,z,h])}const gi=new T.InstancedMesh(new T.ConeGeometry(.1,.7,3),new T.MeshLambertMaterial({color:0x6fcf4f}),gr.length);gi.frustumCulled=false;S.add(gi);gr.forEach((p,i)=>{M4.compose(v0.set(p[0],p[2]+.3,p[1]),q0,s0.set(1,rnd(.7,1.5),1));gi.setMatrixAt(i,M4);if(gi.setColorAt)gi.setColorAt(i,cc.setHSL(.27+rnd(-.03,.05),.55,.3+rnd(0,.14)))});
const ib=new T.InstancedMesh(new T.BoxGeometry(1,1,1),new T.MeshLambertMaterial({color:0xffffff}),BX.length);""")
rep(r"""P.card=null;P.wait=0;busInit();""", r"""P.card=null;P.wait=0;P.veh=null;dying.length=0;vehs.forEach(v=>{v.x=v.x0;v.z=v.z0;v.yaw=v.y0;v.sp=0;v.y=th(v.x,v.z);v.g.position.set(v.x,v.y,v.z);v.g.rotation.y=v.yaw+Math.PI});busInit();""")
rep(r"""R.shadowMap.type=T.PCFSoftShadowMap;""", r"""R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.3;R.shadowMap.type=T.PCFSoftShadowMap;""")
rep(r"""h.position.y=1.85;h.castShadow=true;aR.rotation.x=-1.25;g.add(b,h,lL,u,lR,aL,aR);""", r"""h.position.y=1.85;h.castShadow=true;aR.rotation.x=-1.25;g.add(b,h,lL,u,lR,aL,aR);{const ey=new T.MeshBasicMaterial({color:0x111111});for(const s of[-1,1]){const e=new T.Mesh(new T.BoxGeometry(.07,.1,.04),ey);e.position.set(s*.1,1.9,.26);g.add(e)}}""")

bad=[]
for i,(o,n) in enumerate(R):
    c=s.count(o)
    if c!=1:bad.append((i,c,o[:90]))
if bad:
    for b in bad:print('BAD',b)
    sys.exit(1)
for o,n in R:s=s.replace(o,n,1)
open(f,'w').write(s)
print('applied',len(R))
