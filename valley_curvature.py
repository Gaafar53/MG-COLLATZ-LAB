import math
from mpmath import mp, zeta, zetazero, gamma, pi
mp.dps=15
def xi(s):
    return 0.5*s*(s-1)*pi**(-s/2)*gamma(s/2)*zeta(s)
zeros=[zetazero(n) for n in range(1,202)]
ks=[]
for i in range(200):
    t=float((zeros[i].imag+zeros[i+1].imag)/2)
    center=float(abs(xi(0.5+1j*t)))
    side=float(abs(xi(0.6+1j*t)))
    k=2*math.log(side/center)/(0.1**2)
    ks.append(k)
print("valley curvature avg %.2f min %.2f max %.2f"%(
    sum(ks)/len(ks),min(ks),max(ks)))
for lo,hi in [(0,50),(50,100),(100,150),(150,200)]:
    seg=ks[lo:hi]
    print("midpoints %d-%d avg curvature %.2f"%(lo+1,hi,sum(seg)/len(seg)))
