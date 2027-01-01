import math, cmath
from mpmath import mp, zeta, zetazero
mp.dps=10
center=0.5+30j; R=20.0
total=0.0; prev=None
for k in range(1001):
    th=2*math.pi*k/1000
    p=center+R*complex(math.cos(th),math.sin(th))
    z=complex(zeta(p))
    ang=cmath.phase(z)
    if prev is not None:
        d=ang-prev
        while d>math.pi: d-=2*math.pi
        while d<-math.pi: d+=2*math.pi
        total+=d
    prev=ang
print("winding around circle: %.2f"%(total/(2*math.pi)))
inside=[n for n in range(1,21) if abs(zetazero(n)-center)<R]
print("known zeros inside:",len(inside),inside)
