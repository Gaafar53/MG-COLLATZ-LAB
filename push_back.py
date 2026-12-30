import math, subprocess
from mpmath import mp, zeta, zetazero, diff
mp.dps=15
t0=float(zetazero(1).imag)
print("first zero at sigma=0.5 t=%.4f"%t0)
print("\nsigma    Re(zeta'/zeta)   direction")
rows=[]
for sigma in [0.1,0.3,0.4,0.45,0.49,0.51,0.55,0.6,0.7,0.9]:
    s=complex(sigma,t0)
    val=complex(diff(lambda x: zeta(x),s)/zeta(s))
    direction="push right" if val.real>0 else "push left"
    print("%.2f     %+10.3f      %s"%(sigma,val.real,direction))
    rows.append((sigma,val.real,direction))
with open("PUSH_BACK.md","w") as f:
    f.write("# Push direction across first zero\n\nRe(zeta'/zeta) sign flips at sigma=0.5\n\n| Sigma | Re(zeta'/zeta) | Direction |\n|---|---|---|\n")
    for s,v,d in rows: f.write("| %.2f | %+.3f | %s |\n"%(s,v,d))
subprocess.run(["git","add","push_back.py","PUSH_BACK.md"])
subprocess.run(["git","commit","-m","push direction across zero"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-200:])
