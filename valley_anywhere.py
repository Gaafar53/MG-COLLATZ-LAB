import random
from mpmath import mp, zeta, gamma, pi
mp.dps=15
def xi(s):
    return 0.5*s*(s-1)*pi**(-s/2)*gamma(s/2)*zeta(s)
random.seed(1)
ratios=[]
for _ in range(100):
    t=random.uniform(10,250)
    center=abs(xi(0.5+1j*t))
    if center==0:
        continue
    ratios.append(float(abs(xi(0.9+1j*t))/center))
print("random heights:",len(ratios))
print("valley (ratio>1):",sum(1 for r in ratios if r>1))
print("avg ratio %.3f min %.3f max %.3f"%(
    sum(ratios)/len(ratios),min(ratios),max(ratios)))
