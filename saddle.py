import math, subprocess
from mpmath import mp, zeta, zetazero
mp.dps=15
t0=float(zetazero(1).imag)
print("first zero t = %.4f"%t0)
print("\nacross (sigma moves, t fixed):")
rows=[]
for d in [-0.4,-0.2,-0.1,-0.05,0,0.05,0.1,0.2,0.4]:
    v=abs(complex(zeta(complex(0.5+d,t0))))
    print("sigma=%.2f  |zeta|=%.4f"%(0.5+d,v))
    rows.append(("across",0.5+d,v))
print("\nalong (t moves, sigma=0.5):")
for d in [-2,-1,-0.5,-0.1,0,0.1,0.5,1,2]:
    v=abs(complex(zeta(complex(0.5,t0+d))))
    print("t=%.2f  |zeta|=%.4f"%(t0+d,v))
    rows.append(("along",t0+d,v))
with open("SADDLE.md","w") as f:
    f.write("# Saddle shape around first zero\n\n| Direction | Position | abs(zeta) |\n|---|---|---|\n")
    for a,b,c in rows: f.write("| %s | %.2f | %.4f |\n"%(a,b,c))
subprocess.run(["git","add","saddle.py","SADDLE.md"])
subprocess.run(["git","commit","-m","saddle shape around zero"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-200:])
