import math
from mpmath import mp, zeta, zetazero
mp.dps=10
for n in [1,10,50]:
    rho=zetazero(n); t=float(rho.imag)
    print("zero",n,"t=%.1f"%t)
    for a in [0.0,-0.5,-1.0,-2.0]:
        left=float(abs(zeta(a+1j*t)))
        right=float(abs(zeta((1-a)+1j*t)))
        ratio=left/right
        law=(t/(2*math.pi))**(0.5-a)
        print(" a=%+.1f ratio=%.2f law=%.2f"%(a,ratio,law))
