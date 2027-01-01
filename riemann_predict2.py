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
zeros=[float(zetazero(k).imag) for k in range(1,101)]

def W(t,P=200):
    total=0.0
    for p in ps:
        if p>P: break
        pk=p; k=1
        while pk<=10000:
            total+=math.sin(t*k*math.log(p))/(k*math.sqrt(pk))
            pk*=p; k+=1
    return total

def predict_gap(t):
    mean_gap=2*math.pi/math.log(t/(2*math.pi))
    def f(gap):
        return gap/mean_gap-1-(W(t+gap)-W(t))/math.pi
    lo,hi=0.05*mean_gap,3*mean_gap
    xs=[lo+i*(hi-lo)/400 for i in range(401)]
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

t=zeros[0]
for i in range(20):
    mean_gap,roots=predict_gap(t)
    chosen=min(roots,key=lambda g: abs(g-mean_gap)) if roots else mean_gap
    print("step %d t=%.3f true_next=%.3f mean_gap=%.3f roots=%s chosen=%.3f"%(
        i+1,t,zeros[i+1],mean_gap,[round(r,3) for r in roots],chosen))
    t=t+chosen
