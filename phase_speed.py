import math, cmath
from mpmath import mp, zeta, zetazero
mp.dps=10
rho=zetazero(1); R=0.2
prev=None; total=0.0; last=0.0
for k in range(25):
    th=2*math.pi*k/24
    p=rho+R*complex(math.cos(th),math.sin(th))
    ang=cmath.phase(complex(zeta(p)))
    if prev is not None:
        d=ang-prev
        while d>math.pi: d-=2*math.pi
        while d<-math.pi: d+=2*math.pi
        total+=d
    prev=ang
    if k%2==0:
        turns=total/(2*math.pi)
        print("hour %.1f angle %5.1f turns %.3f speed last half hour %.3f" %
              (k/4, math.degrees(th), turns, turns-last))
        last=turns
