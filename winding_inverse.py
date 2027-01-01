import math, cmath
from mpmath import mp, zeta, zetazero
mp.dps=10

def winding_func(center, func, R=0.2):
    total=0.0; prev=None
    for k in range(401):
        th=2*math.pi*k/400
        p=center+R*complex(math.cos(th),math.sin(th))
        ang=cmath.phase(func(complex(zeta(p))))
        if prev is not None:
            d=ang-prev
            while d>math.pi: d-=2*math.pi
            while d<-math.pi: d+=2*math.pi
            total+=d
        prev=ang
    return total/(2*math.pi)

rho=zetazero(1)
print("zeta        %.2f" % winding_func(rho, lambda z: z))
print("1/zeta      %.2f" % winding_func(rho, lambda z: 1/z))
print("1/zeta^3    %.2f" % winding_func(rho, lambda z: 1/z**3))
print("zeta^3      %.2f" % winding_func(rho, lambda z: z**3))
