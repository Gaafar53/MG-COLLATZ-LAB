import math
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

def all_roots(t):
    mean_gap=2*math.pi/math.log(t/(2*math.pi))
    Wt=W(t)
    def f(gap):
        return gap/mean_gap-1-(W(t+gap)-Wt)/math.pi
    lo,hi=0.02*mean_gap,3*mean_gap
    xs=[lo+i*(hi-lo)/600 for i in range(601)]
    roots=[]; prev=xs[0]; fp=f(prev)
    for x in xs[1:]:
        fx=f(x)
        if fp*fx<0:
            a,b=prev,x
            for _ in range(50):
                m=(a+b)/2
                if f(a)*f(m)<=0: b=m
                else: a=m
            roots.append((a+b)/2)
        prev,fp=x,fx
    return mean_gap,roots

t=zeros[0]; prev_drift=0
for i in range(50):
    mean_gap,roots=all_roots(t)
    g=roots[0] if roots else mean_gap
    t=t+g
    drift=t-zeros[i+1]
    jump=drift-prev_drift
    flag="  <-- JUMP" if abs(jump)>0.3 else ""
    print("step %d t=%.3f true=%.3f drift %+.3f jump %+.3f roots=%s%s"%(
        i+1,t,zeros[i+1],drift,jump,[round(r,3) for r in roots],flag))
    prev_drift=drift
