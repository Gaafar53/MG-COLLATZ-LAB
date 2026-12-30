import math, subprocess
from mpmath import mp, zetazero, siegelz
mp.dps=15
zeros=[float(zetazero(n).imag) for n in range(1,201)]
def slope(t):
    h=0.001
    return abs(float(siegelz(t+h))-float(siegelz(t-h)))/(2*h)
rows=[]
for i,t in enumerate(zeros):
    gap=min(abs(t-zeros[i-1]) if i>0 else 9, abs(zeros[i+1]-t) if i<199 else 9)
    rows.append((i+1,t,slope(t),gap))
print("weakest push zeros:")
for n,t,s,g in sorted(rows,key=lambda r:r[2])[:5]:
    print("zero %d t=%.2f slope=%.3f nearest_gap=%.3f"%(n,t,s,g))
print("\nstrongest push zeros:")
for n,t,s,g in sorted(rows,key=lambda r:-r[2])[:5]:
    print("zero %d t=%.2f slope=%.3f nearest_gap=%.3f"%(n,t,s,g))
# ارتباط الميل بالمسافة
a=[r[2] for r in rows]; b=[r[3] for r in rows]
ma=sum(a)/len(a); mb=sum(b)/len(b)
corr=sum((x-ma)*(y-mb) for x,y in zip(a,b))/math.sqrt(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))
print("\ncorr(slope, nearest_gap) = %.3f"%corr)
print("avg slope = %.3f"%(sum(a)/len(a)))
with open("WAVE_PUSH.md","w") as f:
    f.write("# Wave push force at zeros\n\nSlope of Z(t) at zero = push force.\n\nCorr(slope, nearest gap) = %.3f\n\n| Zero | Height | Slope | Nearest gap |\n|---|---|---|---|\n"%corr)
    for n,t,s,g in sorted(rows,key=lambda r:r[2])[:5]: f.write("| %d | %.2f | %.3f | %.3f |\n"%(n,t,s,g))
subprocess.run(["git","add","wave_push.py","WAVE_PUSH.md"])
subprocess.run(["git","commit","-m","wave slope push force at zeros"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-200:])
