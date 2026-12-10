import sys
f='/mnt/user-data/outputs/storm-island.html'
s=open(f).read()
R=[]
def rep(o,n):R.append((o,n))
rep(r"""bm=0,streak=0,lastK=-99;""", r"""bm=0,CB=0,streak=0,lastK=-99;""")
rep(r"""FK+=((P.sl?7:0)-FK)*Math.min(1,dt*8);""", r"""FK+=((P.sl?7:0)+(P.bus?9:P.drop?4:0)-FK)*Math.min(1,dt*8);CB+=((P.bus?1:P.drop?.45:0)-CB)*Math.min(1,dt*4);""")
rep(r"""sp=Math.sin(P.pitch),FP=""", r"""sp=Math.sin(P.pitch),CD=5-2.2*AIM+CB*14,FP=""")
rep(r"""camPos(px,py,pz,-fx*(5-2.2*AIM)*cp,(5-2.2*AIM)*sp,-fz*(5-2.2*AIM)*cp)""", r"""camPos(px,py,pz,-fx*CD*cp,CD*sp+CB*3,-fz*CD*cp)""")
rep(r"""if(vehs.length>=36)return;""", r"""if(vehs.length>=60)return;""")
rep(r"""function nearVeh(){""", r"""function pruneCars(){for(let i=vehs.length-1;i>=0;i--){const v=vehs[i];let bad=0;for(let a=0;a<8;a++)if(blk(v.x+Math.cos(a*.785)*3.2,v.z+Math.sin(a*.785)*3.2,v.y))bad=1;if(bad){S.remove(v.g);vehs.splice(i,1)}}}
function nearVeh(){""")
rep(r"""G.receiveShadow=true;mkEnv()}""", r"""G.receiveShadow=true;for(let i=0;i<40;i++){const x=rnd(-W,W),z=rnd(-W,W);if(th(x,z)>-.2&&th(x,z)<3&&free(x,z,10))vcar(x,z)}pruneCars();mkEnv()}""")
bad=[(i,s.count(o),o[:60]) for i,(o,n) in enumerate(R) if s.count(o)!=1]
if bad:print('BAD',bad);sys.exit(1)
for o,n in R:s=s.replace(o,n,1)
open(f,'w').write(s);print('applied',len(R))
