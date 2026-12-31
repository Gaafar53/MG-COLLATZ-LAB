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

def W(t,P=100,powers=True):
    total=0.0
    for p in ps:
        if p>P: break
        if powers:
            pk=p; k=1
            while pk<=10000:
                total+=math.sin(t*k*math.log(p))/(k*math.sqrt(pk))
                pk*=p; k+=1
        else:
            total+=math.sin(t*math.log(p))/math.sqrt(p)
    return total

def corr(xs,ys):
    mx=sum(xs)/len(xs); my=sum(ys)/len(ys)
    num=sum((x-mx)*(y-my) for x,y in zip(xs,ys))
    den=math.sqrt(sum((x-mx)**2 for x in xs)*sum((y-my)**2 for y in ys))
    return num/den

def evaluate(fn,label):
    dev=[]; w=[]
    for i in range(len(zeros)-1):
        t=zeros[i]; gap=zeros[i+1]-zeros[i]
        mean_gap=2*math.pi/math.log(t/(2*math.pi))
        dev.append(gap/mean_gap-1.0); w.append(fn(t,zeros[i+1]))
    c=corr(dev,w)
    a=sum(d*x for d,x in zip(dev,w))/sum(x*x for x in w)
    resid=[d-a*x for d,x in zip(dev,w)]
    print("%-30s corr %+.3f a=%+.3f resid var %.3f"%(label,c,a,sum(r*r for r in resid)/len(resid)))
    return dev,w,a

for P in [10,20,50,100,200]:
    evaluate(lambda t,u,P=P: W(u,P)-W(t,P),"W(end)-W(start) P=%d"%P)
evaluate(lambda t,u: W(u,100,False)-W(t,100,False),"diff no powers P=100")
evaluate(lambda t,u: (W(u,100)+W(t,100))/2,"average endpoints")
dev,w,a=evaluate(lambda t,u: W(u,100)-W(t,100),"diff best")
print("1/pi =",1/math.pi," 1/(2pi)=",1/(2*math.pi))
for i in range(10):
    print("dev %+.3f  predicted %+.3f"%(dev[i],a*w[i]))

with open("RIEMANN_WAVE3.md","w") as f:
    f.write("# Riemann wave3: gap from wave change\n\n")
    f.write("Wave at start corr -0.71, midpoint 0, end +0.73. Testing W(end)-W(start), coefficient vs 1/pi.\n")
subprocess.run(["git","add","riemann_wave3.py","RIEMANN_WAVE3.md"])
subprocess.run(["git","commit","-m","riemann wave3 difference"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-300:])
