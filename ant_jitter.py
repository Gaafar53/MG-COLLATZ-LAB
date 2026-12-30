import random, subprocess
def run(jit,seed):
    random.seed(seed); L,N=400,60
    ants=sorted(random.uniform(0,L) for _ in range(N)); smell=[0.0]*L
    for step in range(3000):
        for a in ants: smell[int(a)%L]+=0.2
        smell=[(smell[i]*0.7+0.15*smell[i-1]+0.15*smell[(i+1)%L])*0.90 for i in range(L)]
        moved=[]
        for a in ants:
            i=int(a)%L
            grad=(smell[(i+2)%L]-smell[i-2])+0.6*(smell[(i+3)%L]-smell[i-3])
            moved.append((a-max(-1,min(1,grad))+random.uniform(-jit,jit))%L)
        ants=sorted(moved)
    gaps=[ants[i+1]-ants[i] for i in range(N-1)]+[L-ants[-1]+ants[0]]
    avg=sum(gaps)/len(gaps)
    return [g/avg for g in gaps]
print("target: small 5.0 medium 51.8 big 33.2 huge 10.1")
rows=[]
for jit in [0.25,0.3,0.35,0.4,0.45,0.5]:
    vals=[]
    for s in range(10): vals+=run(jit,s)
    small=100*sum(1 for v in vals if v<0.5)/len(vals)
    med=100*sum(1 for v in vals if 0.5<=v<1.0)/len(vals)
    big=100*sum(1 for v in vals if 1.0<=v<1.5)/len(vals)
    huge=100*sum(1 for v in vals if v>=1.5)/len(vals)
    err=abs(small-5.0)+abs(med-51.8)+abs(big-33.2)+abs(huge-10.1)
    print("jit=%.2f small=%.1f%% medium=%.1f%% big=%.1f%% huge=%.1f%% err=%.1f"%(jit,small,med,big,huge,err))
    rows.append((jit,small,med,big,huge,err))
with open("ANT_JITTER.md","w") as f:
    f.write("# Jitter test, sense mix w3=0.6\n\nTarget: 5.0 / 51.8 / 33.2 / 10.1\n\n| Jitter | Small | Medium | Big | Huge | Error |\n|---|---|---|---|---|---|\n")
    for jit,small,med,big,huge,err in rows:
        f.write("| %.2f | %.1f | %.1f | %.1f | %.1f | %.1f |\n"%(jit,small,med,big,huge,err))
subprocess.run(["git","add","ant_jitter.py","ANT_JITTER.md"])
subprocess.run(["git","commit","-m","jitter test ant model"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-200:])
