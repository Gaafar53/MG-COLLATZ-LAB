from mpmath import mp, zeta, zetazero, gamma, pi
mp.dps=15
def xi(s):
    return 0.5*s*(s-1)*pi**(-s/2)*gamma(s/2)*zeta(s)
zeros=[zetazero(n) for n in range(1,201)]

def product_ratio(t):
    s=0.9+1j*t
    s0=0.5+1j*t
    r=1.0
    for rho in zeros:
        for rr in [rho,rho.conjugate()]:
            r*=abs(1-s/rr)/abs(1-s0/rr)
    return r

for i in [0,4,9,24,49]:
    t=float((zeros[i].imag+zeros[i+1].imag)/2)
    actual=float(abs(xi(0.9+1j*t))/abs(xi(0.5+1j*t)))
    pred=product_ratio(t)
    print("midpoint %2d t=%6.1f actual=%.3f product=%.3f"%(i+1,t,actual,pred))
