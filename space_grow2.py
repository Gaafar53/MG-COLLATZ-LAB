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
    a=g[:-1]; b=g[1:]; ma=sum(a)/len(a); mb=sum(b)/len(b)
    corr=sum((x-ma)*(y-mb) for x,y in zip(a,b))/math.sqrt(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))
    return small,med,numvar(p,5),numvar(p,10),corr
def growing(temp,cost,seed):
    random.seed(seed); p=[0.0]
    for n in range(59):
        # نعرض اماكن ونختار باحتمال الحرارة
        cands=[]
        for trial in range(100):
            gap=random.uniform(0.05,3.0); x=p[-1]+gap
            E=sum(-math.log(abs(x-b)) for b in p[-10:])+cost*gap
            cands.append((E,x))
        Emin=min(e for e,x in cands)
        weights=[math.exp(-(e-Emin)/temp) for e,x in cands]
        pick=random.choices(cands,weights=weights)[0]
        p.append(pick[1])
    return p
print("target: small 5.0 medium 51.8 var5 0.254 var10 0.244 corr -0.462")
rows=[]
for temp in [0.2,0.5,1.0]:
    for cost in [0.5,1.0]:
        vals=[stats(growing(temp,cost,s)) for s in range(5)]
        avg=[sum(v[i] for v in vals)/5 for i in range(5)]
        print("T=%.1f cost=%.1f small=%.1f%% medium=%.1f%% var5=%.3f var10=%.3f corr=%.3f"%(temp,cost,avg[0],avg[1],avg[2],avg[3],avg[4]))
        rows.append((temp,cost,avg))
with open("SPACE_GROW2.md","w") as f:
    f.write("# Growing space with temperature\n\nTarget: small 5.0, medium 51.8, var5 0.254, var10 0.244, corr -0.462\n\n| Temp | Cost | Small | Medium | Var5 | Var10 | Corr |\n|---|---|---|---|---|---|---|\n")
    for temp,cost,a in rows: f.write("| %.1f | %.1f | %.1f | %.1f | %.3f | %.3f | %.3f |\n"%(temp,cost,a[0],a[1],a[2],a[3],a[4]))
subprocess.run(["git","add","space_grow2.py","SPACE_GROW2.md"])
subprocess.run(["git","commit","-m","growing space with temperature"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-200:])
