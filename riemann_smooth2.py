import subprocess, math
from mpmath import mp, zetazero
mp.dps=15
def primes_upto(N):
    sieve=[True]*(N+1); ps=[]
    for i in range(2,N+1):
        if sieve[i]:
            ps.append(i)
            for j in range(i*i,N+1,i): sieve[j]=False
    return ps
ps=primes_upto(20000)
zeros=[float(zetazero(k).imag) for k in range(1,201)]
base=[]
for p in ps:
    pk=p; k=1
    while pk<=500000:
        base.append((pk,k*math.log(p),1.0/(k*math.sqrt(pk))))
        pk*=p; k+=1

def evaluate(P,a):
    lP=math.log(P)
    terms=[(f,amp*math.exp(-a*(math.log(pk)/lP)**2)) for pk,f,amp in base if pk<P*50]
    vals=[]
    for i,t in enumerate(zeros):
        W=sum(amp*math.sin(t*f) for f,amp in terms)
        smooth=t/(2*math.pi)*math.log(t/(2*math.pi*math.e))+7/8
        vals.append(smooth-W/math.pi-(i+1)+0.5)
    mean=sum(vals)/len(vals)
    std=math.sqrt(sum((v-mean)**2 for v in vals)/len(vals))
    return std,max(abs(v) for v in vals)

best=(9,None)
for a in [0.5,0.75,1.0,1.25,1.5,2.0,3.0]:
    row=[]
    for P in [100,200,350,500,800]:
        std,mx=evaluate(P,a)
        row.append("P%d:%.4f"%(P,std))
        if std<best[0]: best=(std,(P,a,mx))
    print("a=%.2f "%a+" ".join(row),flush=True)
print("BEST std %.4f at P=%d a=%.2f max %.4f"%(best[0],best[1][0],best[1][1],best[1][2]))

with open("RIEMANN_SMOOTH2.md","w") as f:
    f.write("# Riemann gausslog tuning\n\nbest std %.4f P=%d a=%.2f\n"%(best[0],best[1][0],best[1][1]))
subprocess.run(["git","add","riemann_smooth2.py","RIEMANN_SMOOTH2.md"])
subprocess.run(["git","commit","-m","riemann gausslog tuning"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-300:])
