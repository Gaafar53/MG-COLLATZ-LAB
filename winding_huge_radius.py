import math, cmath
from mpmath import mp, zeta, zetazero
mp.dps=10
rho=zetazero(1)
print("distance to pole s=1: %.2f" % abs(1-rho))
for n in range(2,8):
    print("distance to zero%d: %.2f" % (n,abs(zetazero(n)-rho)))
for R in [10,11,12,13,14,15,16,18,20]:
    steps=int(R*80)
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
    print("R=%2d winding %.2f" % (R,total/(2*math.pi)))
