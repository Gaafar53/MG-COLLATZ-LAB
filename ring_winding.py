import math, cmath
from mpmath import mp, zeta, zetazero
mp.dps=10
def winding(center,r=0.2):
    total=0.0; prev=None
    for k in range(101):
        th=2*math.pi*k/100
        z=complex(zeta(center+r*complex(math.cos(th),math.sin(th))))
        ang=cmath.phase(z)
        if prev is not None:
            d=ang-prev
            while d>math.pi: d-=2*math.pi
            while d<-math.pi: d+=2*math.pi
            total+=d
        prev=ang
    return total/(2*math.pi)

zeros=[zetazero(n) for n in range(1,6)]
for i,rho in enumerate(zeros):
    print("around zero",i+1,"winding %.2f"%winding(rho))
for i in range(3):
    mid=(zeros[i]+zeros[i+1])/2
    print("around midpoint",i+1,"winding %.2f"%winding(mid))
