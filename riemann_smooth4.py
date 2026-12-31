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
ps=primes_upto(50000)
zeros=[float(zetazero(k).imag) for k in range(1,401)]
base=[]
for p in ps:
    pk=p; k=1
    while pk<=1000000:
        base.append((math.log(pk),k*math.log(p),1.0/(k*math.sqrt(pk))))
        pk*=p; k+=1

def evaluate(Pfun):
    vals=[]
    for i,t in enumerate(zeros):
        lP=math.log(Pfun(t))
        W=0.0
        for lpk,f,amp in base:
            if lpk>lP+3: continue
            W+=amp*math.exp(-(lpk/lP)**2)*math.sin(t*f)
        smooth=t/(2*math.pi)*math.log(t/(2*math.pi*math.e))+7/8
        vals.append(smooth-W/math.pi-(i+1)+0.5)
    mean=sum(vals)/len(vals)
    std=math.sqrt(sum((v-mean)**2 for v in vals)/len(vals))
    return std,max(abs(v) for v in vals)

for c in [0.5,1,1.5,2,3,4]:
    std,mx=evaluate(lambda t,c=c:c*t)
    print("P=%.1f*t std %.4f max %.4f"%(c,std,mx),flush=True)
for alpha in [1.0,1.2,1.4,1.6]:
    std,mx=evaluate(lambda t,a=alpha:t**a)
    print("P=t^%.1f std %.4f max %.4f"%(alpha,std,mx),flush=True)
std,mx=evaluate(lambda t:350)
print("P=350 fixed std %.4f max %.4f"%(std,mx))

with open("RIEMANN_SMOOTH4.md","w") as f:
    f.write("# Riemann P as function of t\n\nOptimal P grows with height. Testing P=c*t and P=t^alpha.\n")
subprocess.run(["git","add","riemann_smooth4.py","RIEMANN_SMOOTH4.md"])
subprocess.run(["git","commit","-m","riemann P of t"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-300:])
