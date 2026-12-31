import math
from mpmath import mp, zeta, zetazero
mp.dps=15

def radius_to(rho,deg,limit=2.0):
    th=math.radians(deg)
    d=complex(math.cos(th),math.sin(th))
    r=0.0
    while r<5:
        r+=0.01
        if abs(zeta(rho+d*r))>limit:
            break
    return r

for n in [1,5,10,20,50]:
    rho=zetazero(n)
    right=radius_to(rho,0); up=radius_to(rho,90)
    left=radius_to(rho,180); down=radius_to(rho,270)
    print("zero %2d t=%6.1f right=%.2f up=%.2f left=%.2f down=%.2f"%(
        n,rho.imag,right,up,left,down))
