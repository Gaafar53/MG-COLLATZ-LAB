import random, subprocess, math
from mpmath import mp, zetazero
mp.dps=15
# الأصفار الحقيقية
ts=[float(zetazero(n).imag) for n in range(1,201)]
znorm=[]
for i in range(len(ts)-1):
    avg=2*math.pi/math.log(ts[i]/(2*math.pi))
    znorm.append((ts[i+1]-ts[i])/avg)
# النمل بأحسن تركيبة، مرات كتير عشان نجمع مسافات كفاية
def run(seed):
    random.seed(seed); L,N=200,30
    ants=sorted(random.uniform(0,L) for _ in range(N)); smell=[0.0]*L
    for step in range(3000):
        for a in ants: smell[int(a)%L]+=0.2
        smell=[(smell[i]*(1-0.3)+0.15*smell[i-1]+0.15*smell[(i+1)%L])*0.90 for i in range(L)]
        ants=sorted((a-max(-1,min(1,smell[(int(a)+1)%L]-smell[int(a)-1]))+random.uniform(-0.2,0.2))%L for a in ants)
    gaps=[ants[i+1]-ants[i] for i in range(N-1)]; avg=sum(gaps)/len(gaps)
    return [g/avg for g in gaps]
anorm=[]
for s in range(10): anorm+=run(s)
bins=[(0,0.5),(0.5,1.0),(1.0,1.5),(1.5,2.0),(2.0,99)]
print("bin        zeros%   ants%")
rows=[]
for lo,hi in bins:
    zp=100*sum(1 for v in znorm if lo<=v<hi)/len(znorm)
    ap=100*sum(1 for v in anorm if lo<=v<hi)/len(anorm)
    print("%.1f-%.1f   %5.1f   %5.1f"%(lo,hi,zp,ap))
    rows.append((lo,hi,zp,ap))
with open("ANT_DISTRIBUTION.md","w") as f:
    f.write("# Gap distribution: zeros vs ants dif=0.15 jit=0.2\n\n| Bin | Zeros % | Ants % |\n|---|---|---|\n")
    for lo,hi,zp,ap in rows: f.write("| %.1f-%.1f | %.1f | %.1f |\n"%(lo,hi,zp,ap))
subprocess.run(["git","add","ant_distribution.py","ANT_DISTRIBUTION.md"])
subprocess.run(["git","commit","-m","gap distribution zeros vs ants"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-200:])
