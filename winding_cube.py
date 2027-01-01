import math, cmath
from mpmath import mp, zeta, zetazero
mp.dps=10

def winding_power(center, power, R=0.2):
    total=0.0; prev=None
    for k in range(401):
        th=2*math.pi*k/400
        p=center+R*complex(math.cos(th),math.sin(th))
        z=complex(zeta(p))**power
        ang=cmath.phase(z)
        if prev is not None:
            d=ang-prev
            while d>math.pi: d-=2*math.pi
            while d<-math.pi: d+=2*math.pi
            total+=d
        prev=ang
    return total/(2*math.pi)

rho=zetazero(1)
print("around same zero:")
for power in [1,2,3,4]:
    print("zeta^%d winding %.2f" % (power, winding_power(rho,power)))

mid=(zetazero(1)+zetazero(2))/2
print("around empty midpoint:")
for power in [1,2,3]:
    print("zeta^%d winding %.2f" % (power, winding_power(mid,power)))
