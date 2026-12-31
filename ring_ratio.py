import math
from mpmath import mp, zeta, zetazero
mp.dps=15
for n in [1,5,10,20,50]:
    t=float(zetazero(n).imag)
    for r in [0.2,0.4]:
        right=abs(zeta(0.5+r+1j*t)); left=abs(zeta(0.5-r+1j*t))
        print("zero %2d t=%6.1f r=%.1f measured=%.3f formula=%.3f"%(
            n,t,r,left/right,(t/(2*math.pi))**r))
