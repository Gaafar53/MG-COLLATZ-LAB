import math
from mpmath import mp, zeta, zetazero
mp.dps=10
rho=zetazero(1)
LT=chr(60)
svg=[]
svg.append(LT+'svg xmlns="http://www.w3.org/2000/svg" width="600" height="600">')
svg.append(LT+'rect width="600" height="600" fill="white"/>')
svg.append(LT+'text x="180" y="30" font-size="18">output loops, R grows'+LT+'/text>')
colors=[(0.1,"blue"),(0.5,"green"),(1.0,"orange"),(2.0,"red")]
for R,color in colors:
    pts=[]
    for k in range(145):
        th=2*math.pi*k/144
        p=rho+R*complex(math.cos(th),math.sin(th))
        z=complex(zeta(p))
        pts.append("%.1f,%.1f"%(300+60*z.real,300-60*z.imag))
    svg.append(LT+'polyline fill="none" stroke="%s" stroke-width="2" points="%s"/>'%(color," ".join(pts)))
svg.append(LT+'circle cx="300" cy="300" r="4" fill="black"/>')
svg.append(LT+'/svg>')
open('spin_many.svg','w').write("\n".join(svg))
print("wrote spin_many.svg")
