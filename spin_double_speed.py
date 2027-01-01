import math, cmath
from mpmath import mp, zeta, zetazero
mp.dps=10
r1, r2 = zetazero(1), zetazero(2)
print("input  zero1 x1  zero2 x2   zero2-2*zero1")
for k in range(13):
    th=2*math.pi*k/12
    d1=0.01*complex(math.cos(th),math.sin(th))
    d2=0.01*complex(math.cos(2*th),math.sin(2*th))
    a1=math.degrees(cmath.phase(complex(zeta(r1+d1))))
    a2=math.degrees(cmath.phase(complex(zeta(r2+d2))))
    c=(a2-2*a1+180)%360-180
    print("%5.0f  %+8.1f  %+8.1f   %+8.1f" % (math.degrees(th),a1,a2,c))
