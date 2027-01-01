import math, cmath
from mpmath import mp, zeta, zetazero
mp.dps=10
mid=(zetazero(1)+zetazero(2))/2
total=0.0; prev=None
for k in range(201):
    th=2*math.pi*k/200
    p=mid+0.2*complex(math.cos(th),math.sin(th))
    ang=cmath.phase(complex(zeta(p)))
    if prev is not None:
        d=ang-prev
        while d>math.pi: d-=2*math.pi
        while d<-math.pi: d+=2*math.pi
        total+=d
    prev=ang
w=total/(2*math.pi)
print("raw winding:", w)
print("rounded 2 decimals: %.2f" % w)
print("is it zero?", abs(w) < 0.01)
