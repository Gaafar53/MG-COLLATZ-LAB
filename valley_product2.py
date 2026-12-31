from mpmath import mp, zeta, zetazero, gamma, pi
mp.dps=15
def xi(s):
    return 0.5*s*(s-1)*pi**(-s/2)*gamma(s/2)*zeta(s)
zeros=[zetazero(n) for n in range(1,201)]

def product_ratio(t,near):
    s=0.9+1j*t; s0=0.5+1j*t; r=1.0
    cand=sorted(zeros,key=lambda rho: abs(rho.imag-t))[:near]
    for rho in cand:
        for rr in [rho,rho.conjugate()]:
            r*=abs(1-s/rr)/abs(1-s0/rr)
    return r

for i in [9,49]:
    t=float((zeros[i].imag+zeros[i+1].imag)/2)
    actual=float(abs(xi(0.9+1j*t))/abs(xi(0.5+1j*t)))
    print("midpoint",i+1,"actual %.3f"%actual)
    for near in [2,4,10,50,200]:
        print(" nearest %3d zeros product=%.3f"%(near,product_ratio(t,near)))
