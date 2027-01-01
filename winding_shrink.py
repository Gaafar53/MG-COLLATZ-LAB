import math, cmath
from mpmath import mp, zeta
mp.dps=10
def winding(center,R):
    total=0.0; prev=None
    for k in range(801):
        th=2*math.pi*k/800
        p=center+R*complex(math.cos(th),math.sin(th))
        ang=cmath.phase(complex(zeta(p)))
        if prev is not None:
            d=ang-prev
            while d>math.pi: d-=2*math.pi
            while d<-math.pi: d+=2*math.pi
            total+=d
        prev=ang
    return total/(2*math.pi)

center=0.5+30j
for R in [20,18,16,14,12,10,8,6,4,2]:
    print("radius %2d winding %.2f"%(R,winding(center,R)))
