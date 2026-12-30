import math, subprocess
from mpmath import mp, zetazero
mp.dps=15
zeros=[float(zetazero(n).imag) for n in range(1,61)]
W,H=400,800
def y(t): return H-40-(t-10)/(170-10)*(H-80)
def halfwidth(t):
    # القطر بيقل مع الارتفاع زي سرعة التيار
    return 150/math.sqrt(math.log(t/(2*math.pi))+1)
svg=[chr(60)+'svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d">'%(W,H)]
svg.append('<rect width="100%%" height="100%%" fill="#0b1020"/>')
# جدران الماسورة
left=[]; right=[]
for i in range(101):
    t=10+i*1.6
    left.append("%.1f,%.1f"%(W/2-halfwidth(t),y(t)))
    right.append("%.1f,%.1f"%(W/2+halfwidth(t),y(t)))
svg.append('<polyline points="%s" fill="none" stroke="#4da3ff" stroke-width="3"/>'%" ".join(left))
svg.append('<polyline points="%s" fill="none" stroke="#4da3ff" stroke-width="3"/>'%" ".join(right))
# التيار، اسهم لفوق
for t in [20,50,90,140]:
    svg.append('<text x="%d" y="%.0f" fill="#7fd4ff" font-size="28" text-anchor="middle">^</text>'%(W/2,y(t)))
# الدوامات، الاصفار
for n,t in enumerate(zeros,1):
    svg.append('<circle cx="%d" cy="%.1f" r="5" fill="#ffd24d"/>'%(W/2,y(t)))
    if n%10==0:
        svg.append('<text x="%d" y="%.1f" fill="#ffffff" font-size="13">%d  t=%.1f</text>'%(W/2+halfwidth(t)+10,y(t),n,t))
svg.append('<text x="%d" y="30" fill="#ffffff" font-size="18" text-anchor="middle">MG Pipe: zeros as vortices</text>'%(W/2))
svg.append('</svg>')
open("pipe.svg","w").write("\n".join(svg))
print("pipe.svg done, zeros:",len(zeros))
subprocess.run(["git","add","pipe_draw.py","pipe.svg"])
subprocess.run(["git","commit","-m","draw pipe model zeros as vortices"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-200:])
