import math
from mpmath import mp, zeta, zetazero
mp.dps=10
LT=chr(60)
svg=[]
svg.append(LT+'svg xmlns="http://www.w3.org/2000/svg" width="600" height="600">')
svg.append(LT+'rect width="600" height="600" fill="white"/>')
svg.append(LT+'text x="140" y="30" font-size="18">zero1 R=1, zero2 R=0.696 equal size'+LT+'/text>')
for n,R,color in [(1,1.0,"green"),(2,0.696,"purple")]:
    rho=zetazero(n); pts=[]
    for k in range(145):
        th=2*math.pi*k/144
        z=complex(zeta(rho+R*complex(math.cos(th),math.sin(th))))
        pts.append("%.1f,%.1f"%(300+150*z.real,300-150*z.imag))
    svg.append(LT+'polyline fill="none" stroke="%s" stroke-width="2" points="%s"/>'%(color," ".join(pts)))
svg.append(LT+'circle cx="300" cy="300" r="4" fill="red"/>')
svg.append(LT+'/svg>')
open('spin_overlay_half.svg','w').write("\n".join(svg))
print("wrote spin_overlay_half.svg")
