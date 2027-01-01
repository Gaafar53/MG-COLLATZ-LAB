import math, cmath
from mpmath import mp, zeta, zetazero
mp.dps=10
center=(zetazero(1)+zetazero(2)+zetazero(3))/3
print("center", center)
total=0; prev=None
for k in range(577):
    th=2*math.pi*k/576
    z=complex(zeta(center+6.0*complex(math.cos(th),math.sin(th))))
    a=cmath.phase(z)
    if prev is not None:
        d=a-prev
        while d>math.pi: d-=2*math.pi
        while d<-math.pi: d+=2*math.pi
        total+=d
    prev=a
print("total turn degrees %.1f  winding %.2f" % (math.degrees(total), total/(2*math.pi)))
