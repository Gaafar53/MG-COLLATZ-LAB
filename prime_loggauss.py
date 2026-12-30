import subprocess, math, cmath
from mpmath import mp, zeta, zetazero, diff

mp.dps = 30

def primes_upto(N):
    sieve=[True]*(N+1); sieve[0]=sieve[1]=False
    for i in range(2,int(N**0.5)+1):
        if sieve[i]:
            for j in range(i*i,N+1,i): sieve[j]=False
    return [i for i,v in enumerate(sieve) if v]

primes = primes_upto(5000000)
t = float((zetazero(10).imag + zetazero(11).imag)/2)
s = complex(0.5, t)
true = -complex(diff(lambda u: zeta(u), s)/zeta(s))
print("true at center = %+.4f %+.4fi" % (true.real,true.imag))

rows=[]
for sig in [0.5,1,1.5,2,2.5,3]:
    total=0j
    for p in primes:
        lp = math.log(p)
        w = math.exp(-(lp*lp)/(2*sig*sig))
        if w < 1e-12: break
        total += w * lp/(cmath.exp(s*lp)-1)
    err=abs(total-true)
    print("sigma=%.1f sum=%+.4f %+.4fi error=%.4f"%(sig,total.real,total.imag,err))
    rows.append((sig,total.real,total.imag,err))

with open("PRIME_LOGGAUSS.md","w") as f:
    f.write("# Prime sum Gaussian damping in log p\n\n")
    f.write("True: %+.4f %+.4fi\n\n"%(true.real,true.imag))
    f.write("| Sigma | Real | Imag | Error |\n|---|---|---|---|\n")
    for sig,r,i,e in rows:
        f.write("| %.1f | %+.4f | %+.4f | %.4f |\n"%(sig,r,i,e))

subprocess.run(["git","add","prime_loggauss.py","PRIME_LOGGAUSS.md"])
subprocess.run(["git","commit","-m","prime sum log gaussian damping"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-300:])
