import math
from mpmath import mp, zeta, zetazero, gamma, pi, diff
mp.dps=15
def xi(s):
    return 0.5*s*(s-1)*pi**(-s/2)*gamma(s/2)*zeta(s)

for lo,hi in [(1,50),(51,100),(101,150),(151,200)]:
    vals=[]; ts=[]
    for n in range(lo,hi+1):
        rho=zetazero(n); t=float(rho.imag)
        slope=float(abs(diff(xi,rho)))*math.exp(math.pi*t/4)
        vals.append(slope); ts.append(t)
    mv=sum(vals)/len(vals); mt=sum(ts)/len(ts)
    print("zeros %3d-%3d avg t=%6.1f corrected=%.3e /t=%.1f /t^1.5=%.3f /t^2=%.3f"%(
        lo,hi,mt,mv,mv/mt,mv/mt**1.5,mv/mt**2))
