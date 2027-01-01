import math
from mpmath import mp, zeta, zetazero
mp.dps=10
LT=chr(60)
mid=(zetazero(1)+zetazero(2))/2
svg=[]
svg.append(LT+'svg xmlns="http://www.w3.org/2000/svg" width="600" height="600">')
svg.append(LT+'rect width="600" height="600" fill="white"/>')
svg.append(LT+'text x="150" y="30" font-size="18">midpoint R=4, two zeros inside'+LT+'/text>')
pts=[]
for k in range(289):
    th=2*math.pi*k/288
    p=mid+4.0*complex(math.cos(th),math.sin(th))
    z=complex(zeta(p))
    pts.append("%.1f,%.1f"%(300+25*z.real,300-25*z.imag))
svg.append(LT+'polyline fill="none" stroke="purple" stroke-width="2" points="%s"/>'%" ".join(pts))
svg.append(LT+'circle cx="300" cy="300" r="4" fill="red"/>')
svg.append(LT+'/svg>')
open('spin_two.svg','w').write("\n".join(svg))
print("wrote spin_two.svg")
