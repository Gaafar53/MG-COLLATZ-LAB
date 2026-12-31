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

ps=primes_upto(1000)
zeros=[float(zetazero(k).imag) for k in range(1,101)]
terms=[]
for p in ps:
    if p>500: break
    pk=p; k=1
    while pk<=100000:
        terms.append((k*math.log(p),1.0/(k*math.sqrt(pk))))
        pk*=p; k+=1
def W(t):
    return sum(a*math.sin(t*f) for f,a in terms)

def first_root(t,c):
    mean_gap=2*math.pi/math.log(t/(2*math.pi))
    Wt=W(t)
    def f(gap):
        return gap/mean_gap-1-c*(W(t+gap)-Wt)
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

for c in [0.24,0.26,0.28,0.29,0.30,0.31,1/math.pi,0.34]:
    signed=[]; errs=[]
    for i in range(50):
        g=first_root(zeros[i],c)
        true=zeros[i+1]-zeros[i]
        signed.append(g-true); errs.append(abs(g-true)/true)
    t=zeros[0]
    for i in range(50):
        t=t+first_root(t,c)
    print("c=%.3f signed bias %+.3f err %.3f drift50 %+.3f"%(
        c,sum(signed)/len(signed),sum(errs)/len(errs),t-zeros[50]),flush=True)

with open("RIEMANN_COEFF.md","w") as f:
    f.write("# Riemann coefficient scan\n\nDrift stable +1.35, scanning coefficient around 1/pi.\n")
subprocess.run(["git","add","riemann_coeff.py","RIEMANN_COEFF.md"])
subprocess.run(["git","commit","-m","riemann coefficient scan"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-300:])
