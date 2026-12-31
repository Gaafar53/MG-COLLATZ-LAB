import subprocess, math, time
from mpmath import mp, zetazero
mp.dps=15

def primes_upto(N):
    sieve=[True]*(N+1); ps=[]
    for i in range(2,N+1):
        if sieve[i]:
            ps.append(i)
            for j in range(i*i,N+1,i): sieve[j]=False
    return ps

ps=primes_upto(3000)
zeros=[float(zetazero(k).imag) for k in range(1,101)]

def make_W(P):
    terms=[]
    for p in ps:
        if p>P: break
        pk=p; k=1
        while pk<=100000:
            terms.append((k*math.log(p),1.0/(k*math.sqrt(pk))))
            pk*=p; k+=1
    def W(t):
        return sum(a*math.sin(t*f) for f,a in terms)
    return W

def first_root(t,W):
    mean_gap=2*math.pi/math.log(t/(2*math.pi))
    Wt=W(t)
    def f(gap):
        return gap/mean_gap-1-(W(t+gap)-Wt)/math.pi
    lo,hi=0.02*mean_gap,3*mean_gap
    xs=[lo+i*(hi-lo)/300 for i in range(301)]
    prev=xs[0]; fp=f(prev)
    for x in xs[1:]:
        fx=f(x)
        if fp*fx<0:
            a,b=prev,x
            for _ in range(50):
                m=(a+b)/2
                if f(a)*f(m)<=0: b=m
                else: a=m
            return (a+b)/2
        prev,fp=x,fx
    return mean_gap

for P in [200,500,1000,2000]:
    W=make_W(P)
    t0=time.time()
    errs=[]
    for i in range(50):
        g=first_root(zeros[i],W)
        true=zeros[i+1]-zeros[i]
        errs.append(abs(g-true)/true)
    t=zeros[0]
    for i in range(50):
        t=t+first_root(t,W)
    print("P=%d one-step err %.3f free drift50 %+.3f time %.0fs"%(
        P,sum(errs)/len(errs),t-zeros[50],time.time()-t0),flush=True)

with open("RIEMANN_PREDICT4.md","w") as f:
    f.write("# Riemann predict4: prime cutoff effect\n\n")
    f.write("Flat f near root amplifies error. Testing larger prime cutoff.\n")
subprocess.run(["git","add","riemann_predict4.py","RIEMANN_PREDICT4.md"])
subprocess.run(["git","commit","-m","riemann prime cutoff"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-300:])
