import math, cmath
from mpmath import mp, zeta, zetazero
mp.dps=10
rho=zetazero(1); R=0.1
print("input angle  output angle  difference  output size")
for k in range(13):
    th=2*math.pi*k/12
    p=rho+R*complex(math.cos(th),math.sin(th))
    z=complex(zeta(p))
    out=math.degrees(cmath.phase(z))
    print("%6.0f      %+8.1f      %+8.1f     %.4f" %
          (math.degrees(th), out, (out-math.degrees(th)+180)%360-180, abs(z)))
