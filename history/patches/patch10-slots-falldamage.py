import sys
F='/home/user/storm-island-project/game/storm-island.html'
s=open(F).read()
def rep(o,n,cnt=1):
    global s
    c=s.count(o)
    if c!=cnt:
        print('BAD',c,repr(o[:90]));sys.exit(1)
    s=s.replace(o,n)

# ---------- 5 item slots + the pickaxe (6 in total)
rep("iv=[{w:'pick'},null,null,null,null]","iv=[{w:'pick'},null,null,null,null,null]",3)
rep("function redeploy(){for(let i=1;i<5;i++)if(iv[i])","function redeploy(){for(let i=1;i<iv.length;i++)if(iv[i])")
rep("sel=(sel+(e.deltaY>0?1:4))%5","sel=(sel+(e.deltaY>0?1:iv.length-1))%iv.length")
# keys: 1 = pickaxe, 2-6 = slots 1-5 (the Fortnite PC default)
rep("s1:'1',s2:'2',s3:'3',s4:'4',s5:'5',","s1:'1',s2:'2',s3:'3',s4:'4',s5:'5',s6:'6',")
rep("s1:'Slot 1',s2:'Slot 2',s3:'Slot 3',s4:'Slot 4',s5:'Slot 5',","s1:'Pickaxe',s2:'Slot 1',s3:'Slot 2',s4:'Slot 3',s5:'Slot 4',s6:'Slot 5',")
rep("'Inventory full: pick slot 2-5 to swap, then pick up'","'Inventory full: select a slot to swap, then pick up'")
# hotbar: pickaxe tile set apart, labels show the bound key
rep('return `<div class="sl${i==sel?\' on\':\'\'}" data-i="${i}" style="border-color:${col}"><u>${i+1}</u>',
    'const kk=KB[\'s\'+(i+1)]||\'\';return `<div class="sl${i==sel?\' on\':\'\'}${i?\'\':\' pk\'}" data-i="${i}" style="border-color:${col}"><u>${kk.length==1?kk.toUpperCase():\'\'}</u>')
rep(".sl.on{",".sl.pk{width:clamp(38px,4.6vw,52px);height:clamp(38px,4.6vw,52px);margin-right:8px;align-self:flex-end}.sl.on{")

# ---------- fall damage (Fortnite-style: about 3 walls is free, about 6 walls is lethal, health only)
rep("jump=0;phys(P,dt);",
"jump=0;{const v0=P.vy,o0=P.on;phys(P,dt);if(P.on&&!o0&&v0<0&&!P.drop&&!P.veh&&!P.bus&&!P.wait&&P.hp>0&&run){const vi=v0-28*dt,fh=vi*vi/56;if(fh>12.5){const d=Math.round((fh-12.5)*8.7);P.hp-=d;hurt(d);P.fd=(P.fd||0)+d;feed(P.hp<=0?'You fell to your death':'Fall damage: '+d)}}}")

open(F,'w').write(s);print('ok')
# loading-screen tips about fall damage and slots were added by hand after this patch
