import sys
F='/home/user/storm-island-project/game/storm-island.html'
s=open(F).read()
def rep(o,n,cnt=1):
    global s
    c=s.count(o)
    if c!=cnt:
        print('BAD',c,repr(o[:90]));sys.exit(1)
    s=s.replace(o,n)
def done():
    open(F,'w').write(s);print('ok')
