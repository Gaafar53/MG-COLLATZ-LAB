import math, cmath
from mpmath import mp, zeta, zetazero, diff
mp.dps=15
rho=zetazero(1)
for R in [0.1,0.01,0.001]:
    diffs=[]
    for k in range(12):
        th=2*math.pi*k/12
        p=rho+R*complex(math.cos(th),math.sin(th))
        out=math.degrees(cmath.phase(complex(zeta(p))))
        diffs.append((out-math.degrees(th)+180)%360-180)
    print("R=%.3f difference min %.2f max %.2f" % (R,min(diffs),max(diffs)))
d=diff(lambda s: zeta(s), rho)
print("zeta'(rho) size %.4f angle %.2f degrees" %
      (float(abs(d)), math.degrees(cmath.phase(complex(d)))))
