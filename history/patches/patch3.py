import sys
f='/mnt/user-data/outputs/storm-island.html'
s=open(f).read()
R=[]
def rep(o,n):R.append((o,n))
rep(r"""bm=0,CB=0,streak=0,lastK=-99;""", r"""bm=0,CB=0,psel=0,PT=null,sprint=0,sprT=0,streak=0,lastK=-99;""")
rep(r"""BH=[150,260,380],NZ={x:0,z:0,t:0};""", r"""BH=[150,260,380],NZ={x:0,z:0,t:0},SDM=t=>{const u=t*MD.spd;return u<110?2:u<200?4:u<275?7:11};""")
rep(r"""let np3=null,nm3=7;for(let i=pk.length-1;i>=0;i--){const p=pk[i];p.m.rotation.y+=dt*2;{const dd=Math.hypot(p.x-P.x,p.z-P.z);if(dd<nm3&&!p.it.card&&!P.drop){nm3=dd;np3=p}}p.m.position.y=.8+Math.sin(tm*3+p.x)*.15;if(p.cd>0){p.cd-=dt;continue}if(!P.drop&&Math.abs(P.y-p.g.position.y)<3&&Math.hypot(p.x-P.x,p.z-P.z)<1.6&&pick(p))pk.splice(i,1)}$('pl').innerHTML=np3?'<span style="color:'+(np3.it.w?hx(RA[np3.it.r][1]):'#fff')+'">'+nm(np3.it)+'</span>':'';""",
r"""const nr=[];for(let i=pk.length-1;i>=0;i--){const p=pk[i];p.m.rotation.y+=dt*2;p.m.position.y=.8+Math.sin(tm*3+p.x)*.15;if(p.cd>0){p.cd-=dt;continue}if(!P.drop&&!P.veh&&!P.wait&&P.hp>0&&Math.abs(P.y-p.g.position.y)<3){const dd=Math.hypot(p.x-P.x,p.z-P.z);if(dd<2.8)nr.push([dd,p])}}
nr.sort((a,b)=>a[0]-b[0]);if(psel>=nr.length)psel=0;PT=nr.length?nr[psel][1]:null;$('pu').style.display=PT?'flex':'none';$('pn').style.display=nr.length>1?'flex':'none';
$('pl').innerHTML=PT?'<span style="color:'+(PT.it.w?hx(RA[PT.it.r][1]):PT.it.tok?'#ffd23f':'#fff')+'">'+nm(PT.it)+'</span>'+(PT.it.w?'<br><small style="font-size:15px">damage '+Math.round(WP[PT.it.w].dm*(1+PT.it.r*.1))+' · magazine '+WP[PT.it.w].mag+'</small>':'')+(nr.length>1?'<br><small style="font-size:15px">'+(psel+1)+' of '+nr.length+' nearby</small>':''):'';""")
rep(r"""function pruneCars(){""", r"""function pickIt(){if(!PT||!pk.includes(PT)||P.hp<=0)return;if(pick(PT)){const i=pk.indexOf(PT);if(i>=0)pk.splice(i,1);psel=0}else feed('Inventory full: select the slot to replace, then pick up')}
function pruneCars(){""")
rep(r""">Aim</div>""", r""">Aim</div><div class="b" id="spr" style="left:calc(24px + env(safe-area-inset-left));bottom:calc(200px + env(safe-area-inset-bottom));width:76px;height:76px;font-size:18px">Sprint</div><div class="b" id="pu" style="display:none;right:calc(170px + env(safe-area-inset-right));bottom:calc(284px + env(safe-area-inset-bottom));width:80px;height:80px;font-size:17px">Pick up</div><div class="b" id="pn" style="display:none;right:calc(262px + env(safe-area-inset-right));bottom:calc(214px + env(safe-area-inset-bottom));width:58px;height:58px;font-size:15px">Next</div>""")
rep(r"""bt('aim',()=>{aim=aim?0:1});""", r"""bt('aim',()=>{aim=aim?0:1});bt('spr',()=>{sprint=sprint?0:1});bt('pu',pickIt);bt('pn',()=>{psel++});""")
rep(r"""if(c=='v')aim=aim?0:1;""", r"""if(c=='v')aim=aim?0:1;if(c=='g')pickIt();if(c=='h')psel++;""")
rep(r"""sp0=P.drop?(P.gl?15:24):(Math.hypot(mx,my)>.92?10.5:7);""", r"""sp0=P.drop?(P.gl?15:24):((sprint||k.shift)&&Math.hypot(mx,my)>.2&&AIM<.3&&!firing?11.5:7);""")
rep(r"""FK+=((P.sl?7:0)+(P.bus?9:P.drop?4:0)-FK)*Math.min(1,dt*8);""", r"""const mg=Math.hypot(jx,jy)+(k.w|0)+(k.a|0)+(k.s|0)+(k.d|0);if(mg<.1){sprT+=dt;if(sprT>.5)sprint=0}else sprT=0;if(firing||AIM>.3||P.drop||P.veh)sprint=0;$('spr').classList.toggle('on',!!sprint);FK+=((P.sl?7:0)+(P.bus?9:P.drop?4:0)+((sprint||k.shift)&&mg>.1&&!P.drop?4:0)-FK)*Math.min(1,dt*8);""")
rep(r"""P.hp-=3*dt""", r"""P.hp-=SDM(tm)*dt""")
rep(r"""b.hp-=3*dt""", r"""b.hp-=SDM(tm)*dt""")
rep(r"""$('vg').style.opacity=Math.hypot(P.x,P.z)>R0?1:0;""", r"""$('sm').textContent+=' · storm '+SDM(tm)+'/s';$('vg').style.opacity=Math.hypot(P.x,P.z)>R0?1:0;""")
bad=[(i,s.count(o),o[:70]) for i,(o,n) in enumerate(R) if s.count(o)!=1]
if bad:print('BAD',bad);sys.exit(1)
for o,n in R:s=s.replace(o,n,1)
open(f,'w').write(s);print('applied',len(R))
