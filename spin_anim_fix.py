import math
s=open('spin_anim.py').read()
s=s.replace("svg.append(LT+'circle r=\"7\" fill=\"green\">'+LT+'animateMotion dur=\"12s\" repeatCount=\"indefinite\" path=\"%s\"/>'%path+LT+'/circle>')",
"""lens=[0]
for i in range(1,len(pts)):
    lens.append(lens[-1]+math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]))
kp=";".join("%.4f"%(x/lens[-1]) for x in lens)
kt=";".join("%.4f"%(i/(len(pts)-1)) for i in range(len(pts)))
svg.append(LT+'circle r="7" fill="green">'+LT+'animateMotion dur="12s" repeatCount="indefinite" keyPoints="%s" keyTimes="%s" calcMode="linear" path="%s"/>'%(kp,kt,path)+LT+'/circle>')""")
open('spin_anim.py','w').write(s)
print("patched")
