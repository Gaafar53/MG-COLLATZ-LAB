import math
from mpmath import mp, zeta, zetazero
mp.dps=10
for n,R in [(1,1.0),(2,0.5)]:
    sizes=[]
    for k in range(72):
        th=2*math.pi*k/72
        z=complex(zeta(zetazero(n)+R*complex(math.cos(th),math.sin(th))))
        sizes.append(abs(z))
    print("zero%d R=%.1f size min %.3f max %.3f avg %.3f" %
          (n,R,min(sizes),max(sizes),sum(sizes)/len(sizes)))
