import random, subprocess
def run(rad,seed):
    random.seed(seed); L,N=200,30
    ants=sorted(random.uniform(0,L) for _ in range(N)); smell=[0.0]*L
    for step in range(3000):
        for a in ants: smell[int(a)%L]+=0.2
        smell=[(smell[i]*0.7+0.15*smell[i-1]+0.15*smell[(i+1)%L])*0.90 for i in range(L)]
        moved=[]
        for a in ants:
            i=int(a)%L
            grad=smell[(i+rad)%L]-smell[i-rad]
            moved.append((a-max(-1,min(1,grad))+random.uniform(-0.2,0.2))%L)
        ants=sorted(moved)
    gaps=[ants[i+1]-ants[i] for i in range(N-1)]; avg=sum(gaps)/len(gaps)
    return [g/avg for g in gaps]
print("target zeros: small 5.0% medium 51.8% huge 0%")
rows=[]
for rad in [1,2,3,4,5,7]:
    vals=[]
    for s in range(5): vals+=run(rad,s)
    small=100*sum(1 for v in vals if v<0.5)/len(vals)
    med=100*sum(1 for v in vals if 0.5<=v<1.0)/len(vals)
    huge=100*sum(1 for v in vals if v>=2.0)/len(vals)
    print("sense radius=%d small=%.1f%% medium=%.1f%% huge=%.1f%%"%(rad,small,med,huge))
    rows.append((rad,small,med,huge))
with open("ANT_SENSE.md","w") as f:
    f.write("# Sensing radius test\n\nTarget zeros: small 5.0%, medium 51.8%, huge 0%\n\n| Radius | Small % | Medium % | Huge % |\n|---|---|---|---|\n")
    for rad,small,med,huge in rows:
        f.write("| %d | %.1f | %.1f | %.1f |\n"%(rad,small,med,huge))
subprocess.run(["git","add","ant_sense.py","ANT_SENSE.md"])
subprocess.run(["git","commit","-m","sensing radius test"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-200:])
