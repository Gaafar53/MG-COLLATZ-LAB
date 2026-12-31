import math
from mpmath import mp, zeta, zetazero, gamma, pi, diff
mp.dps=15
def xi(s):
    return 0.5*s*(s-1)*pi**(-s/2)*gamma(s/2)*zeta(s)

for n in [1,5,10,20,50,100,150,200]:
    rho=zetazero(n); t=float(rho.imag)
    slope=float(abs(diff(xi,rho)))
    corrected=slope*math.exp(math.pi*t/4)
    print("zero %3d t=%7.1f corrected=%.3e corrected*t=%.3f"%(
        n,t,corrected,corrected*t))
