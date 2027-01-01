import math
from mpmath import mp, zeta, zetazero
mp.dps=10
rho=zetazero(1)
for R in [0.01,0.1,0.5,1.0,2.0]:
    sizes=[]
    for k in range(72):
        th=2*math.pi*k/72
        p=rho+R*complex(math.cos(th),math.sin(th))
        sizes.append(abs(complex(zeta(p))))
    print("R=%.2f output size min %.4f max %.4f ratio %.2f" %
          (R,min(sizes),max(sizes),max(sizes)/min(sizes)))
