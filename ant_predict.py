import random, subprocess, math
from mpmath import mp, zetazero
mp.dps=15
ts=[float(zetazero(n).imag) for n in range(201,401)]
znorm=[]
for i in range(len(ts)-1):
    avg=2*math.pi/math.log(ts[i]/(2*math.pi))
    znorm.append((ts[i+1]-ts[i])/avg)
def bins(vals):
    return [100*sum(1 for v in vals if lo<=v<hi)/len(vals) for lo,hi in [(0,0.5),(0.5,1.0),(1.0,1.5),(1.5,99)]]
zb=bins(znorm)
print("zeros 201-400: small=%.1f medium=%.1f big=%.1f huge=%.1f"%tuple(zb))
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
vals=[]
for s in range(20): vals+=run(s)
ab=bins(vals)
print("ants best    : small=%.1f medium=%.1f big=%.1f huge=%.1f"%tuple(ab))
err=sum(abs(a-b) for a,b in zip(ab,zb))
print("error vs unseen zeros: %.1f"%err)
with open("ANT_PREDICT.md","w") as f:
    f.write("# Prediction test: zeros 201-400 (never used in tuning)\n\n")
    f.write("| | Small | Medium | Big | Huge |\n|---|---|---|---|---|\n")
    f.write("| Zeros 201-400 | %.1f | %.1f | %.1f | %.1f |\n"%tuple(zb))
    f.write("| Ants dif0.15 sense2+0.6*3 jit0.5 | %.1f | %.1f | %.1f | %.1f |\n"%tuple(ab))
    f.write("\nTotal error: %.1f\n"%err)
subprocess.run(["git","add","ant_predict.py","ANT_PREDICT.md"])
subprocess.run(["git","commit","-m","prediction test on unseen zeros 201-400"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-200:])
