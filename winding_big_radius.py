import math, cmath
from mpmath import mp, zeta, zetazero
mp.dps=10
rho=zetazero(1)
print("distance to zero2: %.2f" % abs(zetazero(2)-rho))
for R in [2,3,4,5,6,6.5,7,8,10]:
    steps=int(R*100)
    total=0.0; prev=None
    for k in range(steps+1):
        th=2*math.pi*k/steps
        p=rho+R*complex(math.cos(th),math.sin(th))
        ang=cmath.phase(complex(zeta(p)))
        if prev is not None:
            d=ang-prev
            while d>math.pi: d-=2*math.pi
            while d<-math.pi: d+=2*math.pi
            total+=d
        prev=ang
    print("R=%.1f winding %.2f" % (R,total/(2*math.pi)))
