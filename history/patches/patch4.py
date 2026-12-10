import sys
f='/mnt/user-data/outputs/storm-island.html'
s=open(f).read()
o="const dd=Math.hypot(p.x-P.x,p.z-P.z);if(dd<2.8)nr.push([dd,p])}}"
n="const dd=Math.hypot(p.x-P.x,p.z-P.z);if(p.it.a){if(dd<1.8&&pick(p))pk.splice(i,1)}else if(dd<2.8)nr.push([dd,p])}}"
assert s.count(o)==1
open(f,'w').write(s.replace(o,n,1));print('ok')
