import random, math
from mpmath import mp, zetazero
mp.dps=15
ts=[]
for n in range(1,201):
    ts.append(float(zetazero(n).imag))
    if n%50==0: print("zero",n)
znorm=[]
for i in range(len(ts)-1):
    avg=2*math.pi/math.log(ts[i]/(2*math.pi))
    znorm.append((ts[i+1]-ts[i])/avg)
def corr(vals):
    x=vals[:-1]; y=vals[1:]
    mx=sum(x)/len(x); my=sum(y)/len(y)
    num=sum((a-mx)*(b-my) for a,b in zip(x,y))
    den=math.sqrt(sum((a-mx)**2 for a in x)*sum((b-my)**2 for b in y))
    return num/den
print("zeros 1-200 correlation: %.3f"%corr(znorm))
def run(seed):
    random.seed(seed); L,N=400,60
    ants=sorted(random.uniform(0,L) for _ in range(N)); smell=[0.0]*L
    for step in range(3000):
        for a in ants: smell[int(a)%L]+=0.2
        smell=[(smell[i]*0.7+0.15*smell[i-1]+0.15*smell[(i+1)%L])*0.90 for i in range(L)]
        moved=[]
        for a in ants:
            i=int(a)%L
            grad=(smell[(i+2)%L]-smell[i-2])+0.6*(smell[(i+3)%L]-smell[i-3])
            moved.append((a-max(-1,min(1,grad))+random.uniform(-0.5,0.5))%L)
        ants=sorted(moved)
    gaps=[ants[i+1]-ants[i] for i in range(N-1)]+[L-ants[-1]+ants[0]]
    avg=sum(gaps)/len(gaps)
    return [g/avg for g in gaps]
acs=[]
for s in range(10):
    acs.append(corr(run(s))); print("ant run",s)
print("ants correlation: %.3f"%(sum(acs)/len(acs)))
