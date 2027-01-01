import math, cmath
from mpmath import mp, zeta
mp.dps=10

def winding_rect(a1, a2, t1=1, t2=50):
    pts=[]
    for k in range(21):  pts.append(a1+(a2-a1)*k/20 + 1j*t1)
    for k in range(501): pts.append(a2 + 1j*(t1+(t2-t1)*k/500))
    for k in range(21):  pts.append(a2-(a2-a1)*k/20 + 1j*t2)
    for k in range(501): pts.append(a1 + 1j*(t2-(t2-t1)*k/500))
    pts.append(pts[0])
    total=0.0; prev=None
    for p in pts:
        ang=cmath.phase(complex(zeta(p)))
        if prev is not None:
            d=ang-prev
            while d>math.pi: d-=2*math.pi
            while d<-math.pi: d+=2*math.pi
            total+=d
        prev=ang
    return total/(2*math.pi)

for a1,a2 in [(0.49,0.51),(0.51,0.70),(0.60,0.80),(0.80,0.99),(0.01,0.20),(0.20,0.40),(0.30,0.49)]:
    print("a from %.2f to %.2f  winding %.2f" % (a1,a2,winding_rect(a1,a2)))
