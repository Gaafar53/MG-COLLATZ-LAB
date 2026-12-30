import random, math, subprocess
from mpmath import mp, zetazero
mp.dps=15
ts=[]
for n in range(1,201):
    ts.append(float(zetazero(n).imag))
    if n%50==0: print("zero",n)
# تحويل الأصفار لمواضع منتظمة المتوسط = 1
pos=[0.0]
for i in range(len(ts)-1):
    avg=2*math.pi/math.log(ts[i]/(2*math.pi))
    pos.append(pos[-1]+(ts[i+1]-ts[i])/avg)
def numvar(p, L):
    counts=[]
    x=0.0
    while x+L <= p[-1]:
        counts.append(sum(1 for v in p if x<=v<x+L))
        x+=0.5
    m=sum(counts)/len(counts)
    return sum((c-m)**2 for c in counts)/len(counts)
print("zeros number variance L=5 : %.3f"%numvar(pos,5))
print("zeros number variance L=10: %.3f"%numvar(pos,10))
print("random (Poisson) would be 5 and 10")
def run(seed):
    random.seed(seed); LL,N=400,60
    ants=sorted(random.uniform(0,LL) for _ in range(N)); smell=[0.0]*LL
    for step in range(3000):
        for a in ants: smell[int(a)%LL]+=0.2
        smell=[(smell[i]*0.7+0.15*smell[i-1]+0.15*smell[(i+1)%LL])*0.90 for i in range(LL)]
        moved=[]
        for a in ants:
            i=int(a)%LL
            grad=(smell[(i+2)%LL]-smell[i-2])+0.6*(smell[(i+3)%LL]-smell[i-3])
            moved.append((a-max(-1,min(1,grad))+random.uniform(-0.5,0.5))%LL)
        ants=sorted(moved)
    avg=LL/N
    return [a/avg for a in ants]
for L in [5,10]:
    vals=[numvar(run(s),L) for s in range(10)]
    print("ants number variance L=%d: %.3f"%(L,sum(vals)/len(vals)))
