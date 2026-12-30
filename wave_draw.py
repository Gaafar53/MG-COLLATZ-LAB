import math, subprocess
from mpmath import mp, zetazero, siegelz
mp.dps=15
zeros=[float(zetazero(n).imag) for n in range(1,26)]
W,H=900,400
pts=[]
for i in range(701):
    t=10+i*0.1
    z=float(siegelz(t))
    x=40+(t-10)/70*(W-80)
    y=H/2-z*28
    pts.append("%.1f,%.1f"%(x,y))
svg=[chr(60)+'svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d">'%(W,H)]
svg.append('<rect width="100%%" height="100%%" fill="#06283d"/>')
svg.append('<line x1="40" y1="%d" x2="%d" y2="%d" stroke="#ffffff" stroke-width="1" stroke-dasharray="6,4"/>'%(H/2,W-40,H/2))
svg.append('<polyline points="%s" fill="none" stroke="#4dd0ff" stroke-width="2.5"/>'%" ".join(pts))
for t in zeros:
    if t>80: break
    x=40+(t-10)/70*(W-80)
    svg.append('<circle cx="%.1f" cy="%d" r="5" fill="#ffd24d"/>'%(x,H/2))
svg.append('<text x="%d" y="30" fill="#ffffff" font-size="18" text-anchor="middle">MG Sea Wave: Z(t), zeros are surface crossings</text>'%(W/2))
svg.append('</svg>')
open("wave.svg","w").write("\n".join(svg))
print("wave.svg done")
subprocess.run(["git","add","wave_draw.py","wave.svg"])
subprocess.run(["git","commit","-m","draw sea wave Z(t)"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-200:])
