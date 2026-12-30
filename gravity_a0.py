import random, math, subprocess
def run(a0,seed):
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
                gbar=1.0/(d*d)
                g=gbar/(1-math.exp(-math.sqrt(gbar/a0))) if a0>0 else gbar
                force+=(1 if d>0 else -1)*g
            moved.append((a+max(-0.2,min(0.2,force*0.01))+random.uniform(-0.1,0.1))%L)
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
print("target zeros: small 5.0 medium 51.8 var5 0.254 var10 0.244")
rows=[]
for a0 in [0,0.01,0.1,1.0,10.0]:
    small=[];med=[];v5=[];v10=[]
    for s in range(5):
        p,g=run(a0,s)
        small.append(100*sum(1 for v in g if v<0.5)/len(g))
        med.append(100*sum(1 for v in g if 0.5<=v<1.0)/len(g))
        v5.append(numvar(p,5)); v10.append(numvar(p,10))
    print("a0=%s small=%.1f%% medium=%.1f%% var5=%.3f var10=%.3f"%(a0,sum(small)/5,sum(med)/5,sum(v5)/5,sum(v10)/5))
    rows.append((a0,sum(small)/5,sum(med)/5,sum(v5)/5,sum(v10)/5))
with open("GRAVITY_A0.md","w") as f:
    f.write("# MG law a0 scan on zeros\n\nTarget: small 5.0, medium 51.8, var5 0.254, var10 0.244\n\n| a0 | Small | Medium | Var5 | Var10 |\n|---|---|---|---|---|\n")
    for a0,a,b,c,d in rows: f.write("| %s | %.1f | %.1f | %.3f | %.3f |\n"%(a0,a,b,c,d))
subprocess.run(["git","add","gravity_a0.py","GRAVITY_A0.md"])
subprocess.run(["git","commit","-m","a0 scan MG law on zeros"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-200:])
