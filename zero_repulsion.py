import random, statistics, math
from mpmath import mp, zetazero
mp.dps=15
zeros=[float(zetazero(n).imag) for n in range(1,202)]
gaps=[zeros[i+1]-zeros[i] for i in range(200)]
# normalize by local average gap approx 2pi/log(t/2pi)
norm=[]
for i,g in enumerate(gaps):
    t=zeros[i]
    avg=2*math.pi/math.log(t/(2*math.pi))
    norm.append(g/avg)
print("zeros: mean %.3f std %.3f min %.3f"%(statistics.mean(norm),statistics.pstdev(norm),min(norm)))
random.seed(1)
rg=[random.expovariate(1.0) for _ in range(200)]
print("random: mean %.3f std %.3f min %.3f"%(statistics.mean(rg),statistics.pstdev(rg),min(rg)))
print("zeros gaps below 0.2:",sum(1 for g in norm if g<0.2))
print("random gaps below 0.2:",sum(1 for g in rg if g<0.2))
