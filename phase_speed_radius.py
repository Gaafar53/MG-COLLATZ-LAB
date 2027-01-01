import math, cmath
from mpmath import mp, zeta, zetazero
mp.dps=10
rho=zetazero(1)
for R in [0.05,0.1,0.2,0.5,1.0,2.0]:
    speeds=[]; prev=None
    for k in range(49):
        th=2*math.pi*k/48
        p=rho+R*complex(math.cos(th),math.sin(th))
        ang=cmath.phase(complex(zeta(p)))
        if prev is not None:
            d=ang-prev
            while d>math.pi: d-=2*math.pi
            while d<-math.pi: d+=2*math.pi
            speeds.append(d/(2*math.pi))
        prev=ang
    print("R=%.2f slowest %.4f fastest %.4f ratio %.2f total %.2f" %
          (R,min(speeds),max(speeds),max(speeds)/min(speeds) if min(speeds)>0 else 0,sum(speeds)))
