import math, cmath
from mpmath import mp, zeta
mp.dps=8
corners=[0.1+50j,0.9+50j,0.9+100j,0.1+100j]
total=0; prev=None
for i in range(4):
    a=corners[i]; b=corners[(i+1)%4]
    steps=3000
    for k in range(steps):
        s=a+(b-a)*k/steps
        ang=cmath.phase(complex(zeta(s)))
        if prev is not None:
            d=ang-prev
            while d>math.pi: d-=2*math.pi
            while d<-math.pi: d+=2*math.pi
            total+=d
        prev=ang
print("total turn %.1f winding %.2f" % (math.degrees(total),total/(2*math.pi)))
