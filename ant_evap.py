import random, subprocess
def run(evap,seed):
    random.seed(seed); L,N=400,60
    ants=sorted(random.uniform(0,L) for _ in range(N)); smell=[0.0]*L
    for step in range(3000):
        for a in ants: smell[int(a)%L]+=0.2
        smell=[(smell[i]*0.7+0.15*smell[i-1]+0.15*smell[(i+1)%L])*evap for i in range(L)]
        moved=[]
        for a in ants:
            i=int(a)%L
            grad=(smell[(i+2)%L]-smell[i-2])+0.6*(smell[(i+3)%L]-smell[i-3])
            moved.append((a-max(-1,min(1,grad))+random.uniform(-0.5,0.5))%L)
        ants=sorted(moved)
    gaps=[ants[i+1]-ants[i] for i in range(N-1)]+[L-ants[-1]+ants[0]]
    avg=sum(gaps)/len(gaps)
    return [a/(L/N) for a in ants], [g/avg for g in gaps]
def numvar(p,L):
    counts=[]; x=0.0
    while x+L<=p[-1]:
        counts.append(sum(1 for v in p if x<=v<x+L)); x+=0.5
    m=sum(counts)/len(counts)
    return sum((c-m)**2 for c in counts)/len(counts)
print("target zeros: var5=0.254 var10=0.244 small=5.0%")
rows=[]
for evap in [0.85,0.90,0.95,0.97,0.99]:
    v5=[]; v10=[]; small=[]
    for s in range(10):
        p,g=run(evap,s)
        v5.append(numvar(p,5)); v10.append(numvar(p,10))
        small.append(100*sum(1 for v in g if v<0.5)/len(g))
    print("evap=%.2f var5=%.3f var10=%.3f small=%.1f%%"%(evap,sum(v5)/10,sum(v10)/10,sum(small)/10))
    rows.append((evap,sum(v5)/10,sum(v10)/10,sum(small)/10))
with open("ANT_EVAP.md","w") as f:
    f.write("# Evaporation and long-range rigidity\n\nTarget zeros: var5 0.254, var10 0.244, small 5.0%\n\n| Evap | Var5 | Var10 | Small % |\n|---|---|---|---|\n")
    for evap,a,b,c in rows: f.write("| %.2f | %.3f | %.3f | %.1f |\n"%(evap,a,b,c))
subprocess.run(["git","add","ant_number_var.py","ant_evap.py","ANT_EVAP.md"])
subprocess.run(["git","commit","-m","number variance and evaporation test"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-200:])
