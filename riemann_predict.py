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

def predict_gap(t):
    mean_gap=2*math.pi/math.log(t/(2*math.pi))
    # solve gap/mean -1 = (W(t+gap)-W(t))/pi  by scanning then bisect
    def f(gap):
        return gap/mean_gap-1-(W(t+gap)-W(t))/math.pi
    lo,hi=0.05*mean_gap,3*mean_gap
    # scan for sign change closest to mean
    xs=[lo+i*(hi-lo)/200 for i in range(201)]
    roots=[]
    for a,b in zip(xs,xs[1:]):
        if f(a)==0 or f(a)*f(b)<0:
            for _ in range(60):
                m=(a+b)/2
                if f(a)*f(m)<=0: b=m
                else: a=m
            roots.append((a+b)/2)
    if not roots: return mean_gap
    return min(roots,key=lambda g: abs(g-mean_gap))

# one-step prediction: start from true zero each time
errs=[]
for i in range(50):
    g=predict_gap(zeros[i])
    true=zeros[i+1]-zeros[i]
    errs.append(abs(g-true)/true)
    if i<10:
        print("zero %d true gap %.3f predicted %.3f"%(i+1,true,g))
print("one-step mean relative error %.3f"%(sum(errs)/len(errs)))

# free run: start at first zero, feed own predictions
t=zeros[0]; drift=[]
for i in range(50):
    t=t+predict_gap(t)
    drift.append(t-zeros[i+1])
    if (i+1)%10==0:
        print("after %d steps predicted %.3f true %.3f drift %+.3f"%(i+1,t,zeros[i+1],drift[-1]))

with open("RIEMANN_PREDICT.md","w") as f:
    f.write("# Riemann predict next zero from wave law\n\n")
    f.write("one-step mean rel error %.3f, drift after 50 steps %+.3f\n"%(sum(errs)/len(errs),drift[-1]))
subprocess.run(["git","add","riemann_predict.py","RIEMANN_PREDICT.md"])
subprocess.run(["git","commit","-m","riemann predict zeros"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-300:])
