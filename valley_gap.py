import math
from mpmath import mp, zeta, zetazero, gamma, pi
mp.dps=15
def xi(s):
    return 0.5*s*(s-1)*pi**(-s/2)*gamma(s/2)*zeta(s)
zeros=[zetazero(n) for n in range(1,202)]
gaps=[]; ratios=[]
for i in range(200):
    t=float((zeros[i].imag+zeros[i+1].imag)/2)
    gaps.append(float(zeros[i+1].imag-zeros[i].imag))
    ratios.append(float(abs(xi(0.9+1j*t))/abs(xi(0.5+1j*t))))
mg=sum(gaps)/len(gaps); mr=sum(ratios)/len(ratios)
num=sum((g-mg)*(r-mr) for g,r in zip(gaps,ratios))
den=math.sqrt(sum((g-mg)**2 for g in gaps)*sum((r-mr)**2 for r in ratios))
print("correlation gap vs valley depth: %.3f"%(num/den))
pairs=sorted(zip(gaps,ratios))
print("smallest gaps avg depth %.3f"%(sum(r for g,r in pairs[:50])/50))
print("largest gaps avg depth %.3f"%(sum(r for g,r in pairs[-50:])/50))
