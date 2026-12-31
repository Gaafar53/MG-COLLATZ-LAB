import math
from mpmath import mp, zetazero
mp.dps=15
def is_prime(n):
    if n<2: return False
    i=2
    while i*i<=n:
        if n%i==0: return False
        i+=1 if i==2 else 2
    return True
zeros=[float(zetazero(k).imag) for k in range(1,501)]
def score(x,phase,sign):
    s=0.0; lx=math.log(x)
    for t in zeros:
        phi=math.atan2(t,0.5) if phase else 0.0
        s+=math.cos(t*lx-phi)/math.sqrt(0.25+t*t)
    return sign*s

for phase in [False,True]:
    for sign in [1,-1]:
        total=0; expect=0
        for N in [100000,1000000,10000000]:
            cands=[c for c in range(N+1,N+4000,2) if c%3!=0 and c%5!=0]
            scored=sorted(cands,key=lambda c:score(c,phase,sign),reverse=True)
            base=sum(1 for c in cands if is_prime(c))
            total+=sum(1 for c in scored[:100] if is_prime(c))
            expect+=base*100/len(cands)
        print("phase",phase,"sign",sign,"top100 total primes",total,"random about %.1f"%expect)
