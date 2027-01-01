import random, math, subprocess
def potential(mode,d):
    d=max(abs(d),0.02)
    if mode=="log": return -math.log(d)
    if mode=="newton": return 1.0/d
    # MG: تكامل عددي للقوة المثبتة
    a0=1.0; g1=1.0/(1-math.exp(-1.0))
    total=0.0; x=d
    while x<3.0:
        g=1.0/(x*x); f=(g/(1-math.exp(-math.sqrt(g/a0))))/g1
        total+=f*0.02; x+=0.02
    return total
def run(mode,temp,seed):
    random.seed(seed); L,N=60,60
    ants=sorted(random.uniform(0,L) for _ in range(N))
    for step in range(30000):
        i=random.randrange(N)
        old=ants[i]; new=(old+random.uniform(-0.3,0.3))%L
        dE=0.0
        for j,b in enumerate(ants):
            if i==j: continue
            do=old-b; dn=new-b
            if do>L/2: do-=L
            if do<-L/2: do+=L
            if dn>L/2: dn-=L
            if dn<-L/2: dn+=L
            dE+=potential(mode,dn)-potential(mode,do)
        if dE<=0 or random.random()<math.exp(-dE/temp):
            ants[i]=new
    ants=sorted(ants)
    gaps=[ants[i+1]-ants[i] for i in range(N-1)]+[L-ants[-1]+ants[0]]
    avg=sum(gaps)/len(gaps)
    return ants,[g/avg for g in gaps]
def numvar(p,L):
    counts=[]; x=0.0
    while x+L<=max(p):
        counts.append(sum(1 for v in p if x<=v<x+L)); x+=0.5
    m=sum(counts)/len(counts)
    return sum((c-m)**2 for c in counts)/len(counts)
print("target: small 5.0 medium 51.8 var5 0.254 var10 0.244")
rows=[]
for mode in ["newton","log","mg"]:
    for temp in [0.3,0.5,0.8]:
        small=[];med=[];v5=[];v10=[]
        for s in range(3):
            p,g=run(mode,temp,s)
            small.append(100*sum(1 for v in g if v<0.5)/len(g))
            med.append(100*sum(1 for v in g if 0.5<=v<1.0)/len(g))
            v5.append(numvar(p,5)); v10.append(numvar(p,10))
        err=abs(sum(small)/3-5)+abs(sum(med)/3-51.8)+10*abs(sum(v10)/3-0.244)
        print("%s T=%.1f small=%.1f%% medium=%.1f%% var5=%.3f var10=%.3f err=%.1f"%(mode,temp,sum(small)/3,sum(med)/3,sum(v5)/3,sum(v10)/3,err))
        rows.append((mode,temp,sum(small)/3,sum(med)/3,sum(v5)/3,sum(v10)/3,err))
with open("MC_ZEROS.md","w") as f:
    f.write("# Monte Carlo laws on zeros\n\nTarget: small 5.0, medium 51.8, var5 0.254, var10 0.244\n\n| Law | Temp | Small | Medium | Var5 | Var10 | Error |\n|---|---|---|---|---|---|---|\n")
    for mode,temp,a,b,c,d,e in rows: f.write("| %s | %.1f | %.1f | %.1f | %.3f | %.3f | %.1f |\n"%(mode,temp,a,b,c,d,e))
subprocess.run(["git","add","mc_zeros.py","MC_ZEROS.md"])
subprocess.run(["git","commit","-m","monte carlo newton log MG on zeros"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-200:])
