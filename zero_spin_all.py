import math, cmath
from mpmath import mp, zeta, zetazero, diff
mp.dps=15
for n in range(1,11):
    rho=zetazero(n)
    d=diff(lambda s: zeta(s), rho)
    print("zero %2d t=%6.2f spin angle %+7.2f size %.4f" %
          (n,float(rho.imag),math.degrees(cmath.phase(complex(d))),float(abs(d))))
