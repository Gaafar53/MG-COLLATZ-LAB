import subprocess, math
from mpmath import mp, zetazero
mp.dps=15

def primes_upto(N):
    sieve=[True]*(N+1); ps=[]
    for i in range(2,N+1):
        if sieve[i]:
            ps.append(i)
            for j in range(i*i,N+1,i): sieve[j]=False
    return ps

ps=primes_upto(500)
zeros=[float(zetazero(k).imag) for k in range(1,201)]

def W(t,P=200):
    total=0.0
    for p in ps:
        if p>P: break
        pk=p; k=1
        while pk<=10000:
            total+=math.sin(t*k*math.log(p))/(k*math.sqrt(pk))
            pk*=p; k+=1
    return total

def roots_of(t):
    mean_gap=2*math.pi/math.log(t/(2*math.pi))
    def f(gap):
        return gap/mean_gap-1-(W(t+gap)-W(t))/math.pi
    lo,hi=0.02*mean_gap,3*mean_gap
    xs=[lo+i*(hi-lo)/600 for i in range(601)]
    roots=[]
    for a,b in zip(xs,xs[1:]):
        if f(a)*f(b)<0:
            aa,bb=a,b
            for _ in range(60):
                m=(aa+bb)/2
                if f(aa)*f(m)<=0: bb=m
                else: aa=m
            roots.append((aa+bb)/2)
    return mean_gap,roots

for rule in ["first","closest"]:
    errs=[]
    for i in range(100):
        mean_gap,roots=roots_of(zeros[i])
        if not roots: continue
        g=roots[0] if rule=="first" else min(roots,key=lambda x:abs(x-mean_gap))
        true=zeros[i+1]-zeros[i]
        errs.append(abs(g-true)/true)
    print(rule,"one-step mean rel error %.3f  max %.3f"%(sum(errs)/len(errs),max(errs)))

# free run with first root
t=zeros[0]
for i in range(50):
    mean_gap,roots=roots_of(t)
    g=roots[0] if roots else mean_gap
    t=t+g
    if (i+1)%10==0:
        print("free first-root after %d predicted %.3f true %.3f drift %+.3f"%(i+1,t,zeros[i+1],t-zeros[i+1]))

with open("RIEMANN_PREDICT3.md","w") as f:
    f.write("# Riemann predict3: first root rule\n\n")
    f.write("Step4 jump was root choice. Testing smallest root vs closest to mean.\n")
subprocess.run(["git","add","riemann_predict3.py","RIEMANN_PREDICT3.md"])
subprocess.run(["git","commit","-m","riemann first root rule"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-300:])
