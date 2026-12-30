import random, math, subprocess
def force_law(mode,d):
    ad=abs(d)
    if mode=="log": return 1.0/ad
    if mode=="newton": return 1.0/(d*d)
    a0=20.0; gbar=1.0/(d*d)
    g=gbar/(1-math.exp(-math.sqrt(gbar/a0)))
    g1=1.0/(1-math.exp(-math.sqrt(1.0/a0)))  # القيمة عند مسافة 1
    return g/g1
def run(mode,jit,seed):
    random.seed(seed); L,N=60,60
    ants=sorted(random.uniform(0,L) for _ in range(N))
    for step in range(1500):
        moved=[]
        for i,a in enumerate(ants):
            force=0.0
            for j,b in enumerate(ants):
                if i==j: continue
                d=a-b
                if d>L/2: d-=L
                if d<-L/2: d+=L
                if abs(d)<0.05: d=0.05 if d>=0 else -0.05
                force+=(1 if d>0 else -1)*force_law(mode,d)
            moved.append((a+max(-0.2,min(0.2,force*0.05))+random.uniform(-jit,jit))%L)
        ants=sorted(moved)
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
    for jit in [0.03,0.05,0.07,0.09]:
        small=[];med=[];v5=[];v10=[]
        for s in range(5):
            p,g=run(mode,jit,s)
            small.append(100*sum(1 for v in g if v<0.5)/len(g))
            med.append(100*sum(1 for v in g if 0.5<=v<1.0)/len(g))
            v5.append(numvar(p,5)); v10.append(numvar(p,10))
        err=abs(sum(small)/5-5)+abs(sum(med)/5-51.8)+10*abs(sum(v10)/5-0.244)
        print("%s jit=%.2f small=%.1f%% medium=%.1f%% var5=%.3f var10=%.3f err=%.1f"%(mode,jit,sum(small)/5,sum(med)/5,sum(v5)/5,sum(v10)/5,err))
        rows.append((mode,jit,sum(small)/5,sum(med)/5,sum(v5)/5,sum(v10)/5,err))
with open("GRAVITY_NORM.md","w") as f:
    f.write("# Normalized laws on zeros\n\nForce fixed to 1 at distance 1. Target: small 5.0, medium 51.8, var5 0.254, var10 0.244\n\n| Law | Jitter | Small | Medium | Var5 | Var10 | Error |\n|---|---|---|---|---|---|---|\n")
    for mode,jit,a,b,c,d,e in rows: f.write("| %s | %.2f | %.1f | %.1f | %.3f | %.3f | %.1f |\n"%(mode,jit,a,b,c,d,e))
subprocess.run(["git","add","gravity_norm.py","GRAVITY_NORM.md"])
subprocess.run(["git","commit","-m","normalized force laws on zeros"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-200:])
