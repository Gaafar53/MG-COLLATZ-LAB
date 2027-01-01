import math, cmath
from mpmath import mp, zeta, zetazero
mp.dps=10

def turns(center, direction, power, R=0.2):
    prev=None; total=0.0; rows=[]
    for hour in range(25):
        th=direction*2*math.pi*hour/24
        p=center+R*complex(math.cos(th),math.sin(th))
        ang=cmath.phase(complex(zeta(p))**power)
        if prev is not None:
            d=ang-prev
            while d>math.pi: d-=2*math.pi
            while d<-math.pi: d+=2*math.pi
            total+=d
        prev=ang
        rows.append(total/(2*math.pi))
    return rows

rho=zetazero(1)
fwd=turns(rho,+1,1)
rev=turns(rho,-1,1)
cube=turns(rho,+1,3)
print("hour  forward  reverse  cubed")
for h in range(0,25,2):
    print("%4d   %+6.3f   %+6.3f   %+6.3f" % (h,fwd[h],rev[h],cube[h]))
