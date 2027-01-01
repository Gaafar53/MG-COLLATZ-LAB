import math, cmath
from mpmath import mp, zeta, zetazero
mp.dps=10

def turns_after(center, period_hours, hours=6, R=0.2):
    steps=240
    prev=None; total=0.0
    for k in range(steps+1):
        th=2*math.pi*(hours*k/steps)/period_hours
        p=center+R*complex(math.cos(th),math.sin(th))
        ang=cmath.phase(complex(zeta(p)))
        if prev is not None:
            d=ang-prev
            while d>math.pi: d-=2*math.pi
            while d<-math.pi: d+=2*math.pi
            total+=d
        prev=ang
    return total/(2*math.pi)

periods=[6,12,24,3]
for i,period in enumerate(periods,1):
    rho=zetazero(i)
    print("zero %d t=%.2f period %2dh  turns after 6h: %.3f" %
          (i,float(rho.imag),period,turns_after(rho,period)))
