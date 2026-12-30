import subprocess, math, cmath
from mpmath import mp, zeta, zetazero, diff

mp.dps = 30

def primes_upto(N):
    sieve=[True]*(N+1); sieve[0]=sieve[1]=False
    for i in range(2,int(N**0.5)+1):
        if sieve[i]:
            for j in range(i*i,N+1,i): sieve[j]=False
    return [i for i,v in enumerate(sieve) if v]

primes = primes_upto(2000000)
t = float((zetazero(10).imag + zetazero(11).imag)/2)
s = complex(0.5, t)
true = -complex(diff(lambda u: zeta(u), s)/zeta(s))
print("true at center = %+.4f %+.4fi" % (true.real,true.imag))

rows=[]
for X in [10,30,100,300,1000,3000,10000]:
    total=0j
    for p in primes:
        if p > 20*X: break
        w = math.exp(-p/X)
        total += w * math.log(p)/(cmath.exp(s*math.log(p))-1)
    err=abs(total-true)
    print("X=%-6d sum=%+.4f %+.4fi error=%.4f"%(X,total.real,total.imag,err))
    rows.append((X,total.real,total.imag,err))

with open("PRIME_GAUSS.md","w") as f:
    f.write("# Prime sum with smooth damping at center\n\n")
    f.write("True: %+.4f %+.4fi\n\n"%(true.real,true.imag))
    f.write("| X | Real | Imag | Error |\n|---|---|---|---|\n")
    for X,r,i,e in rows:
        f.write("| %d | %+.4f | %+.4f | %.4f |\n"%(X,r,i,e))

subprocess.run(["git","add","prime_gauss.py","PRIME_GAUSS.md"])
subprocess.run(["git","commit","-m","prime sum smooth damping"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-300:])
