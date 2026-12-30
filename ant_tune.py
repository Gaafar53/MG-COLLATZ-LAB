import random, subprocess
def run(dif,jit,seed):
    random.seed(seed); L,N=200,30
    ants=sorted(random.uniform(0,L) for _ in range(N)); smell=[0.0]*L
    for step in range(3000):
        for a in ants: smell[int(a)%L]+=0.2
        smell=[(smell[i]*(1-2*dif)+dif*smell[i-1]+dif*smell[(i+1)%L])*0.90 for i in range(L)]
        ants=sorted((a-max(-1,min(1,smell[(int(a)+1)%L]-smell[int(a)-1]))+random.uniform(-jit,jit))%L for a in ants)
    gaps=[ants[i+1]-ants[i] for i in range(N-1)]; avg=sum(gaps)/len(gaps)
    return min(gaps)/avg, max(gaps)/avg
target=(0.324,1.954)
rows=[]
for dif in [0.1,0.15,0.2,0.3]:
    for jit in [0.2,0.5,1.0]:
        res=[run(dif,jit,s) for s in range(3)]
        mn=sum(r[0] for r in res)/3; mx=sum(r[1] for r in res)/3
        err=abs(mn-target[0])+abs(mx-target[1])
        print("dif=%.2f jit=%.1f smallest=%.3f largest=%.3f err=%.3f"%(dif,jit,mn,mx,err))
        rows.append((err,dif,jit,mn,mx))
rows.sort()
print("BEST dif=%.2f jit=%.1f smallest=%.3f largest=%.3f"%(rows[0][1],rows[0][2],rows[0][3],rows[0][4]))
with open("ANT_TUNE.md","w") as f:
    f.write("# Tuning ant mediator to real zeros\n\nTarget zeros: smallest/avg 0.324, largest/avg 1.954\n\n| Diffusion | Jitter | Smallest | Largest | Error |\n|---|---|---|---|---|\n")
    for err,dif,jit,mn,mx in rows:
        f.write("| %.2f | %.1f | %.3f | %.3f | %.3f |\n"%(dif,jit,mn,mx,err))
subprocess.run(["git","add","ant_tune.py","ANT_TUNE.md"])
subprocess.run(["git","commit","-m","tune ant mediator to real zeros"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-200:])
