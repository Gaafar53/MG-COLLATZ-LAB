import math
from mpmath import mp, zeta, zetazero
mp.dps=15
def radius_dir(rho,d,limit=0.5):
    r=0.0
    while r<5:
        r+=0.01
        if abs(zeta(rho+d*r))>limit:
            return r
    return None

for n in [1,5,10,20,50,100]:
    rho=zetazero(n)
    right=radius_dir(rho,1); left=radius_dir(rho,-1)
    up=radius_dir(rho,1j); down=radius_dir(rho,-1j)
    print("zero %3d t=%6.1f diameter RL=%.2f diameter UD=%.2f ratio=%.2f"%(
        n,rho.imag,right+left,up+down,(right+left)/(up+down)))
