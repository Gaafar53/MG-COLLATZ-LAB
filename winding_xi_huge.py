import math, cmath
from mpmath import mp, zeta, gamma, pi, zetazero
mp.dps=10
def xi(s):
    return 0.5*s*(s-1)*pi**(-s/2)*gamma(s/2)*zeta(s)
rho=zetazero(1)
for R in [10,11,15,16,18,20]:
    steps=int(R*80)
    total=0.0; prev=None
    for k in range(steps+1):
        th=2*math.pi*k/steps
        p=rho+R*complex(math.cos(th),math.sin(th))
        ang=cmath.phase(complex(xi(p)))
        if prev is not None:
            d=ang-prev
            while d>math.pi: d-=2*math.pi
            while d<-math.pi: d+=2*math.pi
            total+=d
        prev=ang
    print("R=%2d xi winding %.2f" % (R,total/(2*math.pi)))
