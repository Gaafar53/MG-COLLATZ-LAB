import math, cmath, time
from mpmath import mp, zeta
mp.dps=10

def winding_rect(a1,a2,t1,t2):
    pts=[]
    for k in range(21):   pts.append(a1+(a2-a1)*k/20 + 1j*t1)
    for k in range(1001): pts.append(a2 + 1j*(t1+(t2-t1)*k/1000))
    for k in range(21):   pts.append(a2-(a2-a1)*k/20 + 1j*t2)
    for k in range(1001): pts.append(a1 + 1j*(t2-(t2-t1)*k/1000))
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

for t2 in [50, 75, 100]:
    s=time.time()
    w=winding_rect(0.49,0.51,1,t2)
    print("height %3d  narrow ring winding %.2f  time %.1fs" % (t2,w,time.time()-s))
for a1,a2 in [(0.51,0.80),(0.20,0.49)]:
    print("outside a %.2f-%.2f height 100 winding %.2f" % (a1,a2,winding_rect(a1,a2,1,100)))
