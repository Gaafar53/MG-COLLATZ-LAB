import random, subprocess
def run(dep,cap,seed):
    random.seed(seed); L,N=200,30
    ants=sorted(random.uniform(0,L) for _ in range(N)); smell=[0.0]*L
    for step in range(3000):
        for a in ants: smell[int(a)%L]+=dep
        smell=[(smell[i]*0.7+0.15*smell[i-1]+0.15*smell[(i+1)%L])*0.90 for i in range(L)]
        ants=sorted((a-max(-cap,min(cap,smell[(int(a)+1)%L]-smell[int(a)-1]))+random.uniform(-0.2,0.2))%L for a in ants)
    gaps=[ants[i+1]-ants[i] for i in range(N-1)]; avg=sum(gaps)/len(gaps)
    return [g/avg for g in gaps]
print("target zeros: small 5.0%  medium 51.8%  big 10.1%  huge 0%")
rows=[]
for dep in [0.2,0.5,1.0,2.0]:
    for cap in [1,2,3]:
        vals=[]
        for s in range(5): vals+=run(dep,cap,s)
        small=100*sum(1 for v in vals if v<0.5)/len(vals)
        med=100*sum(1 for v in vals if 0.5<=v<1.0)/len(vals)
        huge=100*sum(1 for v in vals if v>=2.0)/len(vals)
        print("dep=%.1f cap=%d small=%.1f%% medium=%.1f%% huge=%.1f%%"%(dep,cap,small,med,huge))
        rows.append((dep,cap,small,med,huge))
with open("ANT_STRONG.md","w") as f:
    f.write("# Stronger short-range repulsion\n\nTarget zeros: small 5.0%, medium 51.8%, huge 0%\n\n| Deposit | Cap | Small % | Medium % | Huge % |\n|---|---|---|---|---|\n")
    for dep,cap,small,med,huge in rows:
        f.write("| %.1f | %d | %.1f | %.1f | %.1f |\n"%(dep,cap,small,med,huge))
subprocess.run(["git","add","ant_strong.py","ANT_STRONG.md"])
subprocess.run(["git","commit","-m","stronger repulsion test"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-200:])
