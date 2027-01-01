from mpmath import mp, zeta, gamma, pi
mp.dps=10
def xi(s):
    return 0.5*s*(s-1)*pi**(-s/2)*gamma(s/2)*zeta(s)
for t in [10,14.13,20,25,30]:
    for a in [0.3,0.5,0.7]:
        v=xi(a+1j*t)
        print("a=%.1f t=%5.2f xi real %+.5f imag %+.5f" % (a,t,float(v.real),float(v.imag)))
    print()
