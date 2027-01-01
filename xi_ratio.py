from mpmath import mp, zeta, gamma, pi
mp.dps=15
def xi(s):
    return 0.5*s*(s-1)*pi**(-s/2)*gamma(s/2)*zeta(s)
for t in [10,20,30,40,50]:
    base=xi(0.5+1j*t)
    print("t=%d" % t)
    for a in [0.1,0.3,0.5,0.7,0.9]:
        r=xi(a+1j*t)/base
        print(" a=%.1f ratio real %+.3f imag %+.3f size %.3f" %
              (a,float(r.real),float(r.imag),float(abs(r))))
