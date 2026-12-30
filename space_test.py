import random, math, subprocess
def numvar(p,L):
    counts=[]; x=min(p)
    while x+L<=max(p):
        counts.append(sum(1 for v in p if x<=v<x+L)); x+=0.5
    m=sum(counts)/len(counts)
    return sum((c-m)**2 for c in counts)/len(counts)
def stats(p):
    gaps=[p[i+1]-p[i] for i in range(len(p)-1)]
    avg=sum(gaps)/len(gaps); g=[x/avg for x in gaps]
    small=100*sum(1 for v in g if v<0.5)/len(g)
    med=100*sum(1 for v in g if 0.5<=v<1.0)/len(g)
    # ارتباط المسافة باللي بعدها
    a=g[:-1]; b=g[1:]; ma=sum(a)/len(a); mb=sum(b)/len(b)
    corr=sum((x-ma)*(y-mb) for x,y in zip(a,b))/math.sqrt(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))
    return small,med,numvar(p,5),numvar(p,10),corr
def fixed(seed):
    random.seed(seed); L,N=60,60
    ants=sorted(random.uniform(0,L) for _ in range(N))
    for step in range(2000):
        moved=[]
        for i,a in enumerate(ants):
            force=0.0
            for j,b in enumerate(ants):
                if i==j: continue
                d=a-b
                if d>L/2: d-=L
                if d<-L/2: d+=L
                if abs(d)<0.05: d=0.05 if d>=0 else -0.05
                force+=(1 if d>0 else -1)/abs(d)
            moved.append((a+max(-0.1,min(0.1,force*0.02))+random.uniform(-0.08,0.08))%L)
        ants=sorted(moved)
    return ants
def growing(seed):
    random.seed(seed); p=[0.0]
    for n in range(59):
        # الصفر الجديد بيظهر بعد اخر صفر، والمسافة بتتحدد بزق اللي قبله
        best=None; bestE=None
        for trial in range(200):
            gap=random.uniform(0.1,2.5); x=p[-1]+gap
            E=sum(-math.log(abs(x-b)) for b in p[-10:])
            E+=0.5*gap  # تكلفة خلق مسافة جديدة
            if bestE is None or E+random.uniform(0,0.5)<bestE:
                bestE=E; best=x
        p.append(best)
    return p
print("target zeros: small 5.0 medium 51.8 var5 0.254 var10 0.244 corr -0.462")
rows=[]
for name,fn in [("fixed",fixed),("growing",growing)]:
    vals=[stats(fn(s)) for s in range(5)]
    avg=[sum(v[i] for v in vals)/5 for i in range(5)]
    print("%s small=%.1f%% medium=%.1f%% var5=%.3f var10=%.3f corr=%.3f"%(name,avg[0],avg[1],avg[2],avg[3],avg[4]))
    rows.append((name,avg))
with open("SPACE_TEST.md","w") as f:
    f.write("# Fixed space vs growing space\n\nTarget: small 5.0, medium 51.8, var5 0.254, var10 0.244, corr -0.462\n\n| Model | Small | Medium | Var5 | Var10 | Corr |\n|---|---|---|---|---|---|\n")
    for name,a in rows: f.write("| %s | %.1f | %.1f | %.3f | %.3f | %.3f |\n"%(name,a[0],a[1],a[2],a[3],a[4]))
subprocess.run(["git","add","space_test.py","SPACE_TEST.md"])
subprocess.run(["git","commit","-m","fixed space vs growing space zeros"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-200:])
