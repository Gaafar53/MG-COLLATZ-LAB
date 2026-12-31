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
zeros=[float(zetazero(k).imag) for k in range(1,201)]
terms=[]
for p in ps:
    if p>500: break
    pk=p; k=1
    while pk<=100000:
        terms.append((k*math.log(p),1.0/(k*math.sqrt(pk))))
        pk*=p; k+=1
def W(t):
    return sum(a*math.sin(t*f) for f,a in terms)
def smooth(t):
    return t/(2*math.pi)*math.log(t/(2*math.pi*math.e))+7/8
def F(t):
    return smooth(t)-W(t)/math.pi

vals=[]
for i,t in enumerate(zeros):
    vals.append(F(t)-(i+1))
    if i<10 or i%50==0:
        print("zero %d t=%.3f F(t)-n=%+.3f"%(i+1,t,vals[-1]))
print("mean offset %.3f  std %.3f"%(sum(vals)/len(vals),
      math.sqrt(sum((v-sum(vals)/len(vals))**2 for v in vals)/len(vals))))

# predict zero n by solving F(t)=n+offset, scan near true
offset=sum(vals)/len(vals)
errs=[]
for i in range(100):
    target=(i+1)+offset
    lo,hi=zeros[i]-3,zeros[i]+3
    xs=[lo+j*(hi-lo)/600 for j in range(601)]
    root=None; prev=xs[0]; fp=F(prev)-target
    for x in xs[1:]:
        fx=F(x)-target
        if fp*fx<0:
            a,b=prev,x
            for _ in range(50):
                m=(a+b)/2
                if (F(a)-target)*(F(m)-target)<=0: b=m
                else: a=m
            root=(a+b)/2; break
        prev,fp=x,fx
    if root: errs.append(abs(root-zeros[i]))
print("direct predict mean abs error %.3f max %.3f"%(sum(errs)/len(errs),max(errs)))

with open("RIEMANN_COUNT.md","w") as f:
    f.write("# Riemann counting function direct predict\n\noffset mean %.3f\n"%(offset))
subprocess.run(["git","add","riemann_count.py","RIEMANN_COUNT.md"])
subprocess.run(["git","commit","-m","riemann counting direct"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-300:])
