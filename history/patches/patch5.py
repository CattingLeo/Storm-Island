import re,sys
f='/mnt/user-data/outputs/storm-island.html'
s=open(f).read()
def rep(o,n):
    global s
    assert s.count(o)==1,('BAD',o[:70],s.count(o))
    s=s.replace(o,n,1)
rep('<div id="vb" style="font-size:22px;color:var(--sun)"></div>','')
rep('<button data-t="shop">Shop</button>','')
rep("menuOld(tab);if(tab=='locker')lockerUI();if(tab=='shop')shopUI();$('vb').textContent=(SET.vb||0)+' coins'}","menuOld(tab);if(tab=='locker')lockerUI()}")
a=s.index('const FREE={skin:')
e="$('vb').textContent=(SET.vb||0)+' coins'});"
b=s.index(e,a)+len(e)
s=s[:a]+"const own=(k,v)=>!(k=='skin'&&v==8)||SET.tok>0;"+s[b:]
rep(",gain=kills*15+(w?250:Math.max(0,Math.round((MD.bots+1-n)/(MD.bots+1)*100)));SET.vb=(SET.vb||0)+gain;save();",";")
rep("' eliminations. +'+gain+' coins'}","' eliminations.'}")
rep("SET.tok=(SET.tok||0)+1;SET.vb=(SET.vb||0)+500;save();banner('PIRATE TOKEN!','+500 coins · Pirate Captain outfit unlocked','gold')","SET.tok=(SET.tok||0)+1;save();banner('PIRATE TOKEN!','Pirate Captain outfit unlocked in the Locker','gold')")
rep("vb:500,own:{},tok:0};","tok:0};")
open(f,'w').write(s);print('ok')
