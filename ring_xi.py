from mpmath import mp, zeta, zetazero, gamma, pi
mp.dps=15
def xi(s):
    return 0.5*s*(s-1)*pi**(-s/2)*gamma(s/2)*zeta(s)

for n in [1,10,50]:
    t=float(zetazero(n).imag)
    print("zero",n,"t=%.1f"%t)
    for r in [0.2,0.4]:
        right=abs(xi(0.5+r+1j*t)); left=abs(xi(0.5-r+1j*t))
        print(" r=%.1f right=%.4f left=%.4f ratio=%.4f"%(r,right,left,left/right))
