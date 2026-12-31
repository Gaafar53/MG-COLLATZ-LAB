import math, time
from mpmath import mp, zetazero
mp.dps=15

def is_prime(n):
    if n<2: return False
    i=2
    while i*i<=n:
        if n%i==0: return False
        i+=1 if i==2 else 2
    return True

zeros=[float(zetazero(k).imag) for k in range(1,201)]

def score(x):
    # wave sum from zeros: high score = likely prime
    s=0.0
    lx=math.log(x)
    for t in zeros:
        s+=math.cos(t*lx)/math.sqrt(0.25+t*t)
    return -s

for N in [100000,1000000]:
    cands=list(range(N+1,N+2000,2))
    scored=sorted(cands,key=score,reverse=True)
    base=sum(1 for c in cands if is_prime(c))
    for top in [50,100,200]:
        hits=sum(1 for c in scored[:top] if is_prime(c))
        print("N=%d top%d: primes %d  (random would give about %.1f)"%(
            N,top,hits,base*top/len(cands)))
    print(" total primes in range:",base,"of",len(cands))
