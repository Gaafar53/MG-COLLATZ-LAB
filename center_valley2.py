from mpmath import mp, zeta, zetazero, gamma, pi
mp.dps=15
def xi(s):
    return 0.5*s*(s-1)*pi**(-s/2)*gamma(s/2)*zeta(s)
zeros=[zetazero(n) for n in range(1,202)]
ratios=[]
for i in range(200):
    t=float((zeros[i].imag+zeros[i+1].imag)/2)
    center=abs(xi(0.5+1j*t))
    ratios.append(float(abs(xi(0.9+1j*t))/center))
for lo,hi in [(0,50),(50,100),(100,150),(150,200)]:
    seg=ratios[lo:hi]
    print("midpoints %d-%d avg ratio %.3f"%(lo+1,hi,sum(seg)/len(seg)))
