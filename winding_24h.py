import math, cmath
from mpmath import mp, zeta, zetazero
mp.dps=10

rho=zetazero(1); R=0.2
prev=None; total=0.0
print("hour  angle   zeta phase   total turns")
for hour in range(25):
    th=2*math.pi*hour/24
    p=rho+R*complex(math.cos(th),math.sin(th))
    ang=cmath.phase(complex(zeta(p)))
    if prev is not None:
        d=ang-prev
        while d>math.pi: d-=2*math.pi
        while d<-math.pi: d+=2*math.pi
        total+=d
    prev=ang
    print("%4d  %5.0f   %+8.2f      %.3f" % (hour, math.degrees(th), math.degrees(ang), total/(2*math.pi)))
