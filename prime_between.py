import subprocess, math, cmath
from mpmath import mp, zeta, zetazero, diff

mp.dps = 30

def primes_upto(N):
    sieve=[True]*(N+1); sieve[0]=sieve[1]=False
    for i in range(2,int(N**0.5)+1):
        if sieve[i]:
            for j in range(i*i,N+1,i): sieve[j]=False
    return [i for i,v in enumerate(sieve) if v]

primes = primes_upto(1000000)
t = float((zetazero(10).imag + zetazero(11).imag)/2)
print("between zeros height t =", round(t,4))

for sigma in [0.5, 0.8]:
    s = complex(sigma, t)
    true = -complex(diff(lambda u: zeta(u), s)/zeta(s))
    print("\nsigma =", sigma, " true -zeta'/zeta = %+.4f %+.4fi" % (true.real,true.imag))
    for X in [100,1000,10000,100000,1000000]:
        total=0j
        for p in primes:
            if p>X: break
            total += math.log(p)/(cmath.exp(s*math.log(p))-1)
        err = abs(total-true)
        print("up to %-8d sum=%+.4f %+.4fi  error=%.4f" % (X,total.real,total.imag,err))
