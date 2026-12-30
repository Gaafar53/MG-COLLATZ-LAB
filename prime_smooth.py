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
s_true = complex(0.5, t)
true = -complex(diff(lambda u: zeta(u), s_true)/zeta(s_true))
print("true at center = %+.4f %+.4fi" % (true.real,true.imag))

rows=[]
for eps in [0.5, 0.3, 0.2, 0.1, 0.05]:
    s = complex(0.5+eps, t)
    total=0j
    for p in primes:
        total += math.log(p)/(cmath.exp(s*math.log(p))-1)
    err=abs(total-true)
    print("eps=%.2f sigma=%.2f sum=%+.4f %+.4fi error=%.4f"%(eps,0.5+eps,total.real,total.imag,err))
    rows.append((eps,total.real,total.imag,err))

with open("PRIME_SMOOTH.md","w") as f:
    f.write("# Prime sum approaching center from right\n\n")
    f.write("True value at center: %+.4f %+.4fi\n\n"%(true.real,true.imag))
    f.write("| Eps | Real | Imag | Error |\n|---|---|---|---|\n")
    for e,r,i,err in rows:
        f.write("| %.2f | %+.4f | %+.4f | %.4f |\n"%(e,r,i,err))

subprocess.run(["git","add","prime_smooth.py","prime_between.py","PRIME_SMOOTH.md"])
subprocess.run(["git","commit","-m","prime sum smoothing toward center"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-300:])
