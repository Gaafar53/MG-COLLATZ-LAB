import random, math, subprocess
def run(jit,seed,A0=2.0):
    random.seed(seed); L,N=60,60; a0=A0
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
                g=gbar/(1-math.exp(-math.sqrt(gbar/a0)))
                force+=(1 if d>0 else -1)*g
            moved.append((a+max(-0.2,min(0.2,force*0.01))+random.uniform(-jit,jit))%L)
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
for jit in [0.18]:
    small=[];med=[];v5=[];v10=[]
    for s in range(5):
        p,g=run(jit,s)
        small.append(100*sum(1 for v in g if v<0.5)/len(g))
        med.append(100*sum(1 for v in g if 0.5<=v<1.0)/len(g))
        v5.append(numvar(p,5)); v10.append(numvar(p,10))
    print("jit=%.2f small=%.1f%% medium=%.1f%% var5=%.3f var10=%.3f"%(jit,sum(small)/5,sum(med)/5,sum(v5)/5,sum(v10)/5))
for A0 in [0,2,5,10,20,50]:
    small=[];med=[];v5=[];v10=[]
    for s in range(5):
        p,g=run(0.18,s,A0) if A0>0 else run(0.18,s,1e9)
        small.append(100*sum(1 for v in g if v<0.5)/len(g))
        med.append(100*sum(1 for v in g if 0.5<=v<1.0)/len(g))
        v5.append(numvar(p,5)); v10.append(numvar(p,10))
    print("a0=%s small=%.1f%% medium=%.1f%% var5=%.3f var10=%.3f"%(A0,sum(small)/5,sum(med)/5,sum(v5)/5,sum(v10)/5))
