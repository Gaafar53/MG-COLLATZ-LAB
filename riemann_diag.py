import math
from mpmath import mp, zetazero
mp.dps=15
def primes_upto(N):
    sieve=[True]*(N+1); ps=[]
    for i in range(2,N+1):
        if sieve[i]:
            ps.append(i)
            for j in range(i*i,N+1,i): sieve[j]=False
    return ps
ps=primes_upto(500)
def W(t,P=200):
    total=0.0
    for p in ps:
        if p>P: break
        pk=p; k=1
        while pk<=10000:
            total+=math.sin(t*k*math.log(p))/(k*math.sqrt(pk))
            pk*=p; k+=1
    return total

for t,label in [(30.425,"true zero4"),(30.653,"drifted t")]:
    mean_gap=2*math.pi/math.log(t/(2*math.pi))
    def f(gap):
        return gap/mean_gap-1-(W(t+gap)-W(t))/math.pi
    print(label,"t",t,"mean_gap %.3f"%mean_gap)
    gap=0.2
    while gap<8.01:
        print(" gap %.1f f %+.3f"%(gap,f(gap)))
        gap+=0.2
