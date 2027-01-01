import math, cmath
from mpmath import mp, zeta, zetazero
mp.dps=10

def winding_polygon(center, sides, R=0.2):
    pts=[]
    if sides==0:  # circle
        for k in range(201):
            th=2*math.pi*k/200
            pts.append(center+R*complex(math.cos(th),math.sin(th)))
    else:
        corners=[]
        for k in range(sides):
            th=2*math.pi*k/sides + math.pi/2
            corners.append(center+R*complex(math.cos(th),math.sin(th)))
        for k in range(sides):
            p1=corners[k]; p2=corners[(k+1)%sides]
            for j in range(50):
                pts.append(p1+(p2-p1)*j/50)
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

rho=zetazero(1)
print("same zero:", rho)
for name,sides in [("triangle",3),("square",4),("pentagon",5),("hexagon",6),("octagon",8),("circle",0)]:
    print("%-9s winding %.2f" % (name, winding_polygon(rho,sides)))

mid=(zetazero(1)+zetazero(2))/2
print("midpoint, no zero:")
for name,sides in [("triangle",3),("square",4),("pentagon",5),("circle",0)]:
    print("%-9s winding %.2f" % (name, winding_polygon(mid,sides)))
