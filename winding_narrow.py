import math, cmath
from mpmath import mp, zeta
mp.dps=10

def winding_rect(half_width, t1=1, t2=50):
    a1, a2 = 0.5-half_width, 0.5+half_width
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

for hw in [1.0, 0.5, 0.4, 0.25, 0.1, 0.05, 0.01]:
    print("half width %.2f  a from %.2f to %.2f  winding %.2f" %
          (hw, 0.5-hw, 0.5+hw, winding_rect(hw)))
