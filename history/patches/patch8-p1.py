exec(open('/tmp/claude-0/s/028643980534/scratchpad/patches/pp.py').read())
# ---- storm: moving circles, phase damage, 1s ticks ----
rep("const sr=t=>Math.max(8,sr0(t*MD.spd)*MD.sz/290),sr0=t=>t<45?290:t<110?290-120*(t-45)/65:t<140?170:t<200?170-80*(t-140)/60:t<225?90:t<275?90-50*(t-225)/50:t<295?40:t<335?40-32*(t-295)/40:8;",
"""const STP=[[55,55,.6,1],[40,45,.36,2],[35,40,.2,4],[30,35,.11,6],[25,30,.055,8],[20,25,.025,10],[15,25,.006,12]];let SC=[],STM={x:0,z:0,r:9999,i:0,nx:0,nz:0,nr:9999,cl:0,left:99,dm:1};
function stormPlan(){SC=[{x:0,z:0,r:MD.sz*1.05,dm:1}];let t=0;for(const p of STP){const pr=SC[SC.length-1],r=Math.max(3,MD.sz*p[2]);let x=pr.x,z=pr.z;for(let n=0;n<30;n++){const a=rnd(0,6.28),d=Math.sqrt(Math.random())*Math.max(0,pr.r-r)*.92;x=pr.x+Math.cos(a)*d;z=pr.z+Math.sin(a)*d;if(Math.abs(x)<MD.sz*.9&&Math.abs(z)<MD.sz*.9&&th(x,z)>-.5)break}SC.push({x,z,r,w:t+p[0],e:t+p[0]+p[1],dm:p[3]});t+=p[0]+p[1]}}
function storm(t){t*=MD.spd;let c=SC[0];for(let i=1;i<SC.length;i++){const n=SC[i];if(t<n.w)return{x:c.x,z:c.z,r:c.r,i:i-1,nx:n.x,nz:n.z,nr:n.r,cl:0,left:n.w-t,dm:c.dm};if(t<n.e){const k=(t-n.w)/(n.e-n.w);return{x:c.x+(n.x-c.x)*k,z:c.z+(n.z-c.z)*k,r:c.r+(n.r-c.r)*k,i,nx:n.x,nz:n.z,nr:n.r,cl:1,left:n.e-t,dm:n.dm}}c=n}return{x:c.x,z:c.z,r:c.r,i:SC.length-1,nx:c.x,nz:c.z,nr:c.r,cl:0,left:0,dm:c.dm+4}}
const inSt=e=>Math.hypot(e.x-STM.x,e.z-STM.z)>STM.r;""")
rep(",NZ={x:0,z:0,t:0},SDM=t=>{const u=t*MD.spd;return u<110?2:u<200?4:u<275?7:11};",",NZ={x:0,z:0,t:0};")
rep("const SM=new T.Mesh(new T.CylinderGeometry(1,1,120,56,1,true),new T.MeshBasicMaterial({color:0x7b3cff,transparent:true,opacity:.35,side:T.DoubleSide,fog:false}));SM.position.y=60;",
    "const SM=new T.Mesh(new T.CylinderGeometry(1,1,700,72,1,true),new T.MeshBasicMaterial({color:0x7b3cff,transparent:true,opacity:.33,side:T.DoubleSide,fog:false,depthWrite:false}));SM.position.y=300;")
rep("function upd(dt){tm+=dt;const R0=sr(tm);busUpd();fxUpd(dt);SM.scale.set(R0,1,R0);",
    "function upd(dt){tm+=dt;STM=storm(tm);const R0=STM.r;busUpd();fxUpd(dt);SM.scale.set(R0,1,R0);SM.position.x=STM.x;SM.position.z=STM.z;")
rep("if(Math.hypot(P.x,P.z)>R0)P.hp-=SDM(tm)*dt;",
    "if(inSt(P)&&!P.bus&&!P.wait&&P.hp>0){P.stT=(P.stT||.9)+dt;if(P.stT>=1){P.stT-=1;P.hp-=STM.dm;hurt(STM.dm)}}else P.stT=0;")
rep("if(Math.hypot(b.x,b.z)>R0)b.hp-=SDM(tm)*dt;","if(inSt(b)){b.stT=(b.stT||0)+dt;if(b.stT>=1){b.stT-=1;b.hp-=STM.dm}}else b.stT=0;")
rep("out=Math.hypot(b.x,b.z)>R0-Math.min(40,R0*.25)","out=Math.hypot(b.x-STM.x,b.z-STM.z)>R0-Math.min(30,R0*.2)||((STM.cl||STM.left<30)&&Math.hypot(b.x-STM.nx,b.z-STM.nz)>STM.nr*.8)")
rep("if(out&&!(b.team&&(P.wait||b.card))){tx=-b.x;tz=-b.z;sp2=7.5}","if(out&&!(b.team&&(P.wait||b.card))){tx=STM.nx-b.x;tz=STM.nz-b.z;sp2=7.5}")
rep("const ph=[[45,110],[140,200],[225,275],[295,335]].find(p=>tm*MD.spd<p[1]);","")
rep(":!ph?'Final circle':tm*MD.spd<ph[0]?'Storm closing in '+Math.ceil((ph[0]-tm*MD.spd)/MD.spd)+'s':'Storm is closing';",
    ":STM.left<=0?'Final circle':STM.cl?'Storm is closing '+Math.ceil(STM.left/MD.spd)+'s':'Storm shrinks in '+Math.ceil(STM.left/MD.spd)+'s';")
rep("$('sm').textContent+=' · storm '+SDM(tm)+'/s';$('vg').style.opacity=Math.hypot(P.x,P.z)>R0?1:0;",
    "$('sm').textContent+=' · storm '+STM.dm+'/s';$('vg').style.opacity=inSt(P)&&!P.bus?1:0;")
rep("const c=mmc,R0=sr(tm),","const c=mmc,R0=STM.r,")
rep("const sc=T2(0,0);c.fillStyle='rgba(107,43,217,.55)';","const sc=T2(STM.x,STM.z),nc=T2(STM.nx,STM.nz);c.fillStyle='rgba(107,43,217,.55)';")
rep("c.beginPath();c.arc(sc[0],sc[1],R0*k,0,6.283);c.stroke();","c.beginPath();c.arc(sc[0],sc[1],R0*k,0,6.283);c.stroke();if(STM.nr<R0-1){c.strokeStyle='#fff';c.setLineDash&&c.setLineDash([5,4]);c.beginPath();c.arc(nc[0],nc[1],STM.nr*k,0,6.283);c.stroke();c.setLineDash&&c.setLineDash([])}")
# ---- no shield at spawn, shield max 100 ----
rep("pitch:.25,hp:100,sh:50,","pitch:.25,hp:100,sh:0,")
rep("e.a.style.width=Math.min(100,b.sh/50*100)+'%'","e.a.style.width=Math.min(100,b.sh)+'%'")
# ---- materials: separate wood/stone/metal, build costs 5 ----
rep("kills=0,mats=300,","kills=0,mats=[0,0,0],")
rep("tm=0;kills=0;SHn=0;HTn=0;mats=100;","tm=0;kills=0;SHn=0;HTn=0;mats=[0,0,0];")
rep("mats=Math.min(500,mats+25);dnum(new T.Vector3(t[0],P.y+2.5,t[1]),'+25 wood',1);","mats[0]=Math.min(999,mats[0]+25);dnum(new T.Vector3(t[0],P.y+2.5,t[1]),'+25 wood',1);")
rep("function build(kind){if(mats<10||P.hp<=0||!run||P.drop||P.veh)return;","function build(kind){if(SET.zb||MD.zb){feed('Zero Build: building is off');return}if(mats[bm]<5){if(run)feed('Not enough '+MN[bm].toLowerCase()+' (needs 5)');return}if(P.hp<=0||!run||P.drop||P.veh)return;")
rep("S.add(m);st.push(s);mats-=10}","S.add(m);st.push(s);mats[bm]-=5}")
rep("$('mt').textContent=['Wood','Stone','Metal'][bm]+' '+Math.floor(mats);","$('mt').innerHTML=SET.zb?'':MN.map((n,i)=>(i==bm?'<b style=\"color:#ffd23f\">':'<span style=\"opacity:.75\">')+n+' '+mats[i]+(i==bm?'</b>':'</span>')).join('<br>');")
rep("const RA=[","const MN=['Wood','Stone','Metal'],RA=[")
# ---- slide: no speed boost ----
rep("P.sl=1;P.ss=Math.max(20,sp0*1.9);","P.sl=1;P.ss=Math.max(5,m0>.2?sp0:7);")
rep("P.ss=Math.min(34,P.ss+(-sl*22-7-P.ss*.55)*dt);","P.ss=Math.min(16,P.ss+(-sl*18-2.5-P.ss*.22)*dt);")
# ---- auto sprint ----
rep("((sprint||k.shift)&&Math.hypot(mx,my)>.2&&AIM<.3&&!firing?11.5:7)","((sprint||k.shift||SET.as)&&Math.hypot(mx,my)>.2&&AIM<.3&&!firing&&!P.use?11.5:7)")
rep("((sprint||k.shift)&&mg>.1&&!P.drop?4:0)","((sprint||k.shift||SET.as)&&mg>.1&&!P.drop&&!firing&&AIM<.3?4:0)")
rep("$('spr').classList.toggle('on',!!sprint);","$('spr').classList.toggle('on',!!(sprint||SET.as));")
# ---- bigger map ----
rep("bots:99,spd:1,sz:440},blitz:","bots:99,spd:1,sz:620},blitz:")
rep("for(let n=0;n<900&&tw.length<14;n++){const x=rnd(-W*.8,W*.8),z=rnd(-W*.8,W*.8);if(!tw.some(t=>Math.hypot(t[0]-x,t[1]-z)<130))tw.push([x,z])}",
    "for(let n=0;n<1500&&tw.length<24;n++){const x=rnd(-W*.85,W*.85),z=rnd(-W*.85,W*.85);if(!tw.some(t=>Math.hypot(t[0]-x,t[1]-z)<130))tw.push([x,z])}")
rep("for(let n=0;n<900&&HI.length<44;n++)","for(let n=0;n<1600&&HI.length<80;n++)")
rep("for(let n=0;n<400&&lk.length<5;n++)","for(let n=0;n<700&&lk.length<9;n++)")
rep("for(let i=0;i<8;i++){const x=rnd(-W,W),z=rnd(-W,W);if(free(x,z,12)&&th(x,z)<.2)tower(x,z,th(x,z))}","for(let i=0;i<14;i++){const x=rnd(-W,W),z=rnd(-W,W);if(free(x,z,12)&&th(x,z)<.2)tower(x,z,th(x,z))}")
rep("for(let i=0;i<240;i++){const x=rnd(-W,W)","for(let i=0;i<460;i++){const x=rnd(-W,W)")
rep("for(let i=0;i<45;i++){const x=rnd(-W,W),z=rnd(-W,W);if(free(x,z,12))cpos.push([x,z])}","for(let i=0;i<90;i++){const x=rnd(-W,W),z=rnd(-W,W);if(free(x,z,12))cpos.push([x,z])}")
rep("for(let n=0;n<9000&&tp.length<950;n++)","for(let n=0;n<16000&&tp.length<1800;n++)")
rep("for(let n=0;n<3000&&bp.length<500;n++)","for(let n=0;n<5000&&bp.length<900;n++)")
rep("for(let n=0;n<4000&&fl.length<800;n++)","for(let n=0;n<7000&&fl.length<1400;n++)")
rep("for(let n=0;n<7000&&gr.length<3500;n++)","for(let n=0;n<14000&&gr.length<6500;n++)")
rep("const gm=new T.PlaneGeometry(W*2+80,W*2+80,200,200)","const gm=new T.PlaneGeometry(W*2+80,W*2+80,260,260)")
rep("for(let i=0;i<40;i++){const x=rnd(-W,W),z=rnd(-W,W);if(th(x,z)>-.2&&th(x,z)<3&&free(x,z,10))vcar(x,z)}","for(let i=0;i<70;i++){const x=rnd(-W,W),z=rnd(-W,W);if(th(x,z)>-.2&&th(x,z)<3&&free(x,z,10))vcar(x,z)}")
rep("function vcar(x,z){if(vehs.length>=60)return;","function vcar(x,z){if(vehs.length>=90)return;")
rep("for(let i=0;i<260;i++)loot(rnd(-430,430),rnd(-430,430),1)}","for(let i=0;i<Math.round(MD.sz*.75);i++)loot(rnd(-MD.sz*.95,MD.sz*.95),rnd(-MD.sz*.95,MD.sz*.95),1)}")
rep("const BU={x:0,y:190,z:0,x0:0,z0:0,dx:1,dz:0,v:40,T:20}","const BU={x:0,y:190,z:0,x0:0,z0:0,dx:1,dz:0,v:40,T:28}")
done()
