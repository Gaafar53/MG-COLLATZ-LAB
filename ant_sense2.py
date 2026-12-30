import random, subprocess
def run(w2,w3,seed):
    random.seed(seed); L,N=200,30
    ants=sorted(random.uniform(0,L) for _ in range(N)); smell=[0.0]*L
    for step in range(3000):
        for a in ants: smell[int(a)%L]+=0.2
        smell=[(smell[i]*0.7+0.15*smell[i-1]+0.15*smell[(i+1)%L])*0.90 for i in range(L)]
        moved=[]
        for a in ants:
            i=int(a)%L
            grad=(smell[(i+1)%L]-smell[i-1]) + w2*(smell[(i+2)%L]-smell[i-2]) + w3*(smell[(i+3)%L]-smell[i-3])
            moved.append((a-max(-1,min(1,grad))+random.uniform(-0.2,0.2))%L)
        ants=sorted(moved)
    gaps=[ants[i+1]-ants[i] for i in range(N-1)]; avg=sum(gaps)/len(gaps)
    return [g/avg for g in gaps]
print("target zeros: small 5.0% medium 51.8% big 33.2% huge10 10.1%")
rows=[]
for w2,w3 in [(0.5,0),(1.0,0),(1.5,0),(1.0,0.5),(1.0,1.0),(0.5,0.5)]:
    vals=[]
    for s in range(5): vals+=run(w2,w3,s)
    small=100*sum(1 for v in vals if v<0.5)/len(vals)
    med=100*sum(1 for v in vals if 0.5<=v<1.0)/len(vals)
    big=100*sum(1 for v in vals if 1.0<=v<1.5)/len(vals)
    err=abs(small-5.0)+abs(med-51.8)+abs(big-33.2)
    print("w2=%.1f w3=%.1f small=%.1f%% medium=%.1f%% big=%.1f%% err=%.1f"%(w2,w3,small,med,big,err))
    rows.append((err,w2,w3,small,med,big))
rows.sort()
print("BEST w2=%.1f w3=%.1f"%(rows[0][1],rows[0][2]))
with open("ANT_SENSE2.md","w") as f:
    f.write("# Weighted sensing\n\nTarget: small 5.0, medium 51.8, big 33.2\n\n| w2 | w3 | Small | Medium | Big | Error |\n|---|---|---|---|---|---|\n")
    for err,w2,w3,small,med,big in rows:
        f.write("| %.1f | %.1f | %.1f | %.1f | %.1f | %.1f |\n"%(w2,w3,small,med,big,err))
subprocess.run(["git","add","ant_sense2.py","ANT_SENSE2.md"])
subprocess.run(["git","commit","-m","weighted sensing radius"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-200:])
