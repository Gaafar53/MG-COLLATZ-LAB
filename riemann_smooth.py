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
ps=primes_upto(5000)
zeros=[float(zetazero(k).imag) for k in range(1,201)]

def build(P,mode):
    terms=[]
    for p in ps:
        if p>P*4: break
        pk=p; k=1
        while pk<=200000:
            if mode=="sharp" and pk>P: break
            if mode=="sharp": w=1.0
            elif mode=="exp": w=math.exp(-pk/P)
            elif mode=="gausslog": w=math.exp(-(math.log(pk)/math.log(P))**2)
            elif mode=="lorentz": w=1.0/(1+(pk/P)**2)
            terms.append((k*math.log(p),w/(k*math.sqrt(pk))))
            pk*=p; k+=1
    return terms

def evaluate(terms):
    vals=[]
    for i,t in enumerate(zeros):
        W=sum(a*math.sin(t*f) for f,a in terms)
        smooth=t/(2*math.pi)*math.log(t/(2*math.pi*math.e))+7/8
        vals.append(smooth-W/math.pi-(i+1)+0.5)
    mean=sum(vals)/len(vals)
    std=math.sqrt(sum((v-mean)**2 for v in vals)/len(vals))
    return mean,std,max(abs(v) for v in vals)

for mode in ["sharp","exp","gausslog","lorentz"]:
    for P in [200,500,1000,2000]:
        mean,std,mx=evaluate(build(P,mode))
        print("%-9s P=%4d mean %+.4f std %.4f max %.4f"%(mode,P,mean,std,mx),flush=True)

with open("RIEMANN_SMOOTH.md","w") as f:
    f.write("# Riemann smoothing cutoff\n\nOffset is exactly -1/2. Testing smoothing weights.\n")
subprocess.run(["git","add","riemann_smooth.py","RIEMANN_SMOOTH.md"])
subprocess.run(["git","commit","-m","riemann smoothing"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-300:])
