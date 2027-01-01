import math, cmath
from mpmath import mp, zeta, zetazero
mp.dps=10
roots=[zetazero(n) for n in [1,2,3]]
print("input  zero1  zero2  zero3   diff12  diff13")
for k in range(13):
    th=2*math.pi*k/12
    d=0.01*complex(math.cos(th),math.sin(th))
    a=[math.degrees(cmath.phase(complex(zeta(r+d)))) for r in roots]
    d12=(a[0]-a[1]+180)%360-180
    d13=(a[0]-a[2]+180)%360-180
    print("%5.0f %+6.1f %+6.1f %+6.1f  %+6.1f  %+6.1f" %
          (math.degrees(th),a[0],a[1],a[2],d12,d13))
