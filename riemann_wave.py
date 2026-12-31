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

ps=primes_upto(200)
zeros=[float(zetazero(k).imag) for k in range(1,201)]
print("first zero",zeros[0],"200th",zeros[-1])

rows=[]
for i in range(len(zeros)-1):
    t=zeros[i]
    gap=zeros[i+1]-zeros[i]
    mean_gap=2*math.pi/math.log(t/(2*math.pi))
    dev=gap/mean_gap-1.0
    wave=sum(math.cos(t*math.log(p))/math.sqrt(p) for p in ps)
    wave2=sum(math.sin(t*math.log(p))/math.sqrt(p) for p in ps)
    rows.append((t,gap,mean_gap,dev,wave,wave2))

def corr(xs,ys):
    mx=sum(xs)/len(xs); my=sum(ys)/len(ys)
    num=sum((x-mx)*(y-my) for x,y in zip(xs,ys))
    den=math.sqrt(sum((x-mx)**2 for x in xs)*sum((y-my)**2 for y in ys))
    return num/den

dev=[r[3] for r in rows]
for name,idx in [("cos wave",4),("sin wave",5)]:
    print(name,"corr with gap deviation %.3f"%corr(dev,[r[idx] for r in rows]))

# wave with fewer primes
for P in [10,30,100,200]:
    pp=[p for p in ps if p<=P]
    w=[sum(math.cos(r[0]*math.log(p))/math.sqrt(p) for p in pp) for r in rows]
    print("primes up to",P,"corr %.3f"%corr(dev,w))

print("mean dev %.3f  var %.3f"%(sum(dev)/len(dev),
      sum((d-sum(dev)/len(dev))**2 for d in dev)/len(dev)))
for r in rows[:10]:
    print("t=%.2f gap=%.3f mean=%.3f dev=%+.3f wave=%+.3f"%r[:5])

with open("RIEMANN_WAVE.md","w") as f:
    f.write("# Riemann wave push test\n\n")
    f.write("gap deviation vs prime wave sum cos(t log p)/sqrt(p)\n\n")
    f.write("| t | gap | mean gap | deviation | wave |\n|---|---|---|---|---|\n")
    for r in rows:
        f.write("| %.2f | %.3f | %.3f | %+.3f | %+.3f |\n"%r[:5])

subprocess.run(["git","add","riemann_wave.py","RIEMANN_WAVE.md"])
subprocess.run(["git","commit","-m","riemann wave push test"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-300:])
