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
zeros=[float(zetazero(k).imag) for k in range(1,401)]
base=[]
for p in ps:
    pk=p; k=1
    while pk<=500000:
        base.append((pk,k*math.log(p),1.0/(k*math.sqrt(pk))))
        pk*=p; k+=1

def std_for(idxs,P):
    lP=math.log(P)
    terms=[(f,amp*math.exp(-(math.log(pk)/lP)**2)) for pk,f,amp in base if pk<P*50]
    vals=[]
    for i in idxs:
        t=zeros[i]
        W=sum(amp*math.sin(t*f) for f,amp in terms)
        smooth=t/(2*math.pi)*math.log(t/(2*math.pi*math.e))+7/8
        vals.append(smooth-W/math.pi-(i+1)+0.5)
    mean=sum(vals)/len(vals)
    return math.sqrt(sum((v-mean)**2 for v in vals)/len(vals))

groups=[("zeros 1-100",range(0,100)),("zeros 101-200",range(100,200)),
        ("zeros 201-300",range(200,300)),("zeros 301-400",range(300,400))]
for name,idxs in groups:
    idxs=list(idxs)
    res=[(std_for(idxs,P),P) for P in [100,150,200,300,450,650,1000,1500]]
    print(name," ".join("P%d:%.4f"%(P,s) for s,P in res)," BEST P=%d"%min(res)[1],flush=True)

with open("RIEMANN_SMOOTH3.md","w") as f:
    f.write("# Riemann smoothing width vs height\n\na=1 clean. Checking optimal P per height band.\n")
subprocess.run(["git","add","riemann_smooth3.py","RIEMANN_SMOOTH3.md"])
subprocess.run(["git","commit","-m","riemann smoothing vs height"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-300:])
