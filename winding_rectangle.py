import math, cmath
from mpmath import mp, zeta
mp.dps=10
def winding_path(points):
    total=0.0; prev=None
    for p in points:
        z=complex(zeta(p))
        ang=cmath.phase(z)
        if prev is not None:
            d=ang-prev
            while d>math.pi: d-=2*math.pi
            while d<-math.pi: d+=2*math.pi
            total+=d
        prev=ang
    return total/(2*math.pi)

pts=[]
for k in range(51): pts.append(-0.5+2.0*k/50+1j*1)
for k in range(251): pts.append(1.5+1j*(1+49*k/250))
for k in range(51): pts.append(1.5-2.0*k/50+1j*50)
for k in range(251): pts.append(-0.5+1j*(50-49*k/250))
pts.append(pts[0])
print("winding around rectangle: %.2f"%winding_path(pts))
