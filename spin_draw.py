import math
from mpmath import mp, zeta, zetazero
mp.dps=10
rho=zetazero(1)
LT=chr(60)
svg=[]
svg.append(LT+'svg xmlns="http://www.w3.org/2000/svg" width="800" height="400">')
svg.append(LT+'rect width="800" height="400" fill="white"/>')
svg.append(LT+'text x="140" y="30" font-size="18">input circle R=1'+LT+'/text>')
svg.append(LT+'text x="540" y="30" font-size="18">output zeta loop'+LT+'/text>')
pts=[]
for k in range(145):
    th=2*math.pi*k/144
    pts.append("%.1f,%.1f"%(200+120*math.cos(th),200-120*math.sin(th)))
svg.append(LT+'polyline fill="none" stroke="blue" stroke-width="2" points="%s"/>'%" ".join(pts))
svg.append(LT+'circle cx="200" cy="200" r="4" fill="red"/>')
pts=[]
for k in range(145):
    th=2*math.pi*k/144
    p=rho+1.0*complex(math.cos(th),math.sin(th))
    z=complex(zeta(p))
    pts.append("%.1f,%.1f"%(600+120*z.real,200-120*z.imag))
svg.append(LT+'polyline fill="none" stroke="green" stroke-width="2" points="%s"/>'%" ".join(pts))
svg.append(LT+'circle cx="600" cy="200" r="4" fill="red"/>')
svg.append(LT+'/svg>')
open('spin.svg','w').write("\n".join(svg))
print("wrote spin.svg")
