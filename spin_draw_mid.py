import math
from mpmath import mp, zeta, zetazero
mp.dps=10
LT=chr(60)
svg=[]
svg.append(LT+'svg xmlns="http://www.w3.org/2000/svg" width="800" height="400">')
svg.append(LT+'rect width="800" height="400" fill="white"/>')
svg.append(LT+'text x="120" y="30" font-size="18">around zero'+LT+'/text>')
svg.append(LT+'text x="520" y="30" font-size="18">around midpoint, empty'+LT+'/text>')
centers=[(zetazero(1),200,"green"),((zetazero(1)+zetazero(2))/2,600,"purple")]
for center,cx,color in centers:
    pts=[]
    for k in range(145):
        th=2*math.pi*k/144
        p=center+1.0*complex(math.cos(th),math.sin(th))
        z=complex(zeta(p))
        pts.append("%.1f,%.1f"%(cx+60*z.real,200-60*z.imag))
    svg.append(LT+'polyline fill="none" stroke="%s" stroke-width="2" points="%s"/>'%(color," ".join(pts)))
    svg.append(LT+'circle cx="%d" cy="200" r="4" fill="red"/>'%cx)
svg.append(LT+'/svg>')
open('spin_mid.svg','w').write("\n".join(svg))
print("wrote spin_mid.svg")
