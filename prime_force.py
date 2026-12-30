import subprocess, math, cmath
from mpmath import zetazero

def primes_upto(N):
    sieve = [True]*(N+1)
    sieve[0]=sieve[1]=False
    for i in range(2,int(N**0.5)+1):
        if sieve[i]:
            for j in range(i*i,N+1,i):
                sieve[j]=False
    return [i for i,v in enumerate(sieve) if v]

primes = primes_upto(100000)
t = float(zetazero(10).imag)
print("height t =", round(t,4), "primes:", len(primes))

rows=[]
for sigma in [0.5, 0.8, 1.2]:
    print("\nsigma =", sigma, "(center is 0.5)")
    for X in [10,100,1000,10000,100000]:
        total = 0j
        for p in primes:
            if p > X: break
            total += math.log(p) / (cmath.exp(complex(sigma,t)*math.log(p)) - 1)
        print("primes up to %-7d  -zeta'/zeta = %+.4f %+.4fi" % (X,total.real,total.imag))
        rows.append((sigma,X,total.real,total.imag))

with open("PRIME_FORCE.md","w") as f:
    f.write("# Prime side force at zero 10 height\n\n")
    f.write("Sum over primes log p/(p^s-1), partial sums.\n\n")
    f.write("| Sigma | Primes up to | Real | Imag |\n|---|---|---|---|\n")
    for s,x,r,i in rows:
        f.write("| %.1f | %d | %+.4f | %+.4f |\n"%(s,x,r,i))

subprocess.run(["git","add","prime_force.py","PRIME_FORCE.md"])
subprocess.run(["git","commit","-m","prime side force partial sums"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-300:])
