from mpmath import mp, zeta, zetazero, gamma, pi
mp.dps=15
def xi(s):
    return 0.5*s*(s-1)*pi**(-s/2)*gamma(s/2)*zeta(s)
zeros=[zetazero(n) for n in range(1,21)]
for i in range(5):
    t=float((zeros[i].imag+zeros[i+1].imag)/2)
    center=abs(xi(0.5+1j*t))
    print("between zero",i+1,"and",i+2,"t=%.2f"%t)
    a=0.1
    while a<0.95:
        print(" a=%.1f |xi|/center=%.3f"%(a,abs(xi(a+1j*t))/center))
        a+=0.1
