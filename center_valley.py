from mpmath import mp, zeta, zetazero, gamma, pi
mp.dps=15
def xi(s):
    return 0.5*s*(s-1)*pi**(-s/2)*gamma(s/2)*zeta(s)
zeros=[zetazero(n) for n in range(1,102)]
ratios=[]
for i in range(100):
    t=float((zeros[i].imag+zeros[i+1].imag)/2)
    center=abs(xi(0.5+1j*t))
    ratios.append(float(abs(xi(0.9+1j*t))/center))
print("midpoints tested:",len(ratios))
print("valley (ratio>1):",sum(1 for r in ratios if r>1))
print("avg ratio at a=0.9: %.3f"%(sum(ratios)/len(ratios)))
print("min %.3f max %.3f"%(min(ratios),max(ratios)))
