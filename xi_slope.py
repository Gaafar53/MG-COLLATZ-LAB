import math
from mpmath import mp, zeta, zetazero, gamma, pi, diff
mp.dps=15
def xi(s):
    return 0.5*s*(s-1)*pi**(-s/2)*gamma(s/2)*zeta(s)

for n in [1,5,10,20,50,100,150,200]:
    rho=zetazero(n)
    slope=abs(diff(xi,rho))
    print("zero %3d t=%7.1f xi slope=%.3e log10=%.2f"%(
        n,rho.imag,slope,math.log10(float(slope))))
