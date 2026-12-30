import random, subprocess, csv
def run(dif, seed):
    random.seed(seed)
    L,N=200,30
    ants=sorted(random.uniform(0,L) for _ in range(N))
    smell=[0.0]*L
    for step in range(3000):
        for a in ants: smell[int(a)%L]+=0.2
        smell=[(smell[i]*(1-2*dif)+dif*smell[i-1]+dif*smell[(i+1)%L])*0.90 for i in range(L)]
        ants=sorted((a-max(-1,min(1,smell[(int(a)+1)%L]-smell[int(a)-1]))+random.uniform(-0.2,0.2))%L for a in ants)
    gaps=[ants[i+1]-ants[i] for i in range(N-1)]
    avg=sum(gaps)/len(gaps)
    return min(gaps)/avg, max(gaps)/avg
rows=[]
for dif in [0.01,0.05,0.1,0.2,0.3,0.45]:
    res=[run(dif,s) for s in range(3)]
    mn=sum(r[0] for r in res)/3
    mx=sum(r[1] for r in res)/3
    print("diffusion=%.2f smallest/avg=%.3f largest/avg=%.3f"%(dif,mn,mx))
    rows.append((dif,mn,mx))
with open("ant_speed.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["diffusion","smallest_over_avg","largest_over_avg"]); w.writerows(rows)
with open("ANT_SPEED.md","w") as f:
    f.write("# Ant diffusion speed test\n\n| Diffusion | Smallest/Avg | Largest/Avg |\n|---|---|---|\n")
    for dif,mn,mx in rows: f.write("| %.2f | %.3f | %.3f |\n"%(dif,mn,mx))
subprocess.run(["git","add","ant_speed_test.py","ant_speed.csv","ANT_SPEED.md","ant_mediator.py","ant_mediator_v2.py","ANT_MODEL.md","zero_screening.py"])
subprocess.run(["git","commit","-m","ant diffusion speed test"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-200:])
