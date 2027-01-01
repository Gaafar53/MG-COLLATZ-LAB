import math
from mpmath import mp, zeta, zetazero
mp.dps=10
LT=chr(60)
rho=zetazero(1)
svg=[]
svg.append(LT+'svg xmlns="http://www.w3.org/2000/svg" width="800" height="400">')
svg.append(LT+'rect width="800" height="400" fill="white"/>')
svg.append(LT+'text x="150" y="30" font-size="18">input'+LT+'/text>')
svg.append(LT+'text x="550" y="30" font-size="18">output egg'+LT+'/text>')
svg.append(LT+'circle cx="200" cy="200" r="120" fill="none" stroke="blue" stroke-width="2"/>')
svg.append(LT+'circle cx="200" cy="200" r="4" fill="red"/>')
pts=[]
for k in range(145):
    th=2*math.pi*k/144
    z=complex(zeta(rho+1.0*complex(math.cos(th),math.sin(th))))
    pts.append((600+120*z.real,200-120*z.imag))
path="M "+" L ".join("%.1f %.1f"%p for p in pts)+" Z"
svg.append(LT+'path d="%s" fill="none" stroke="green" stroke-width="2"/>'%path)
svg.append(LT+'circle cx="600" cy="200" r="4" fill="red"/>')
svg.append(LT+'g>'+LT+'circle cx="320" cy="200" r="7" fill="blue"/>')
svg.append(LT+'animateTransform attributeName="transform" type="rotate" from="0 200 200" to="-360 200 200" dur="12s" repeatCount="indefinite"/>'+LT+'/g>')
lens=[0]
for i in range(1,len(pts)):
    lens.append(lens[-1]+math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]))
kp=";".join("%.4f"%(x/lens[-1]) for x in lens)
kt=";".join("%.4f"%(i/(len(pts)-1)) for i in range(len(pts)))
svg.append(LT+'circle r="7" fill="green">'+LT+'animateMotion dur="12s" repeatCount="indefinite" keyPoints="%s" keyTimes="%s" calcMode="linear" path="%s"/>'%(kp,kt,path)+LT+'/circle>')
svg.append(LT+'/svg>')
open('spin_anim.svg','w').write("\n".join(svg))
print("wrote spin_anim.svg")
