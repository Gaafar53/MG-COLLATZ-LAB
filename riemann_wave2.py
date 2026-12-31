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

def corr(xs,ys):
    mx=sum(xs)/len(xs); my=sum(ys)/len(ys)
    num=sum((x-mx)*(y-my) for x,y in zip(xs,ys))
    den=math.sqrt(sum((x-mx)**2 for x in xs)*sum((y-my)**2 for y in ys))
    return num/den

def evaluate(wave_fn,label):
    dev=[]; w=[]
    for i in range(len(zeros)-1):
        t=zeros[i]; gap=zeros[i+1]-zeros[i]
        mean_gap=2*math.pi/math.log(t/(2*math.pi))
        dev.append(gap/mean_gap-1.0)
        w.append(wave_fn(t,gap))
    c=corr(dev,w)
    # best coefficient a in dev = a*w
    a=sum(d*x for d,x in zip(dev,w))/sum(x*x for x in w)
    resid=[d-a*x for d,x in zip(dev,w)]
    var=sum(d*d for d in dev)/len(dev)
    rvar=sum(r*r for r in resid)/len(resid)
    print("%-28s corr %+.3f  a=%+.3f  resid var %.3f of %.3f"%(label,c,a,rvar,var))
    return c,a,rvar

for P in [5,10,20,50,100,200,500]:
    pp=[p for p in ps if p<=P]
    evaluate(lambda t,gap,pp=pp: sum(math.sin(t*math.log(p))/math.sqrt(p) for p in pp),
             "sin primes<=%d"%P)

# prime powers: sum over p^k of sin(t k log p)/(k p^(k/2))
def wave_powers(t,gap,P=100):
    total=0.0
    for p in ps:
        if p>P: break
        pk=p; k=1
        while pk<=10000:
            total+=math.sin(t*k*math.log(p))/(k*math.sqrt(pk))
            pk*=p; k+=1
    return total
evaluate(lambda t,gap: wave_powers(t,gap,100),"sin prime powers<=100")

# evaluate at midpoint of gap
pp=[p for p in ps if p<=100]
evaluate(lambda t,gap: sum(math.sin((t+gap/2)*math.log(p))/math.sqrt(p) for p in pp),
         "sin at midpoint")
evaluate(lambda t,gap: sum(math.sin((t+gap)*math.log(p))/math.sqrt(p) for p in pp),
         "sin at next zero")

with open("RIEMANN_WAVE2.md","w") as f:
    f.write("# Riemann wave2: sin wave coefficient\n\n")
    f.write("sin wave corr -0.709 with gap deviation. Tuning cutoff, prime powers, midpoint.\n")
subprocess.run(["git","add","riemann_wave2.py","RIEMANN_WAVE2.md"])
subprocess.run(["git","commit","-m","riemann wave2 tuning"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-300:])
