from mpmath import mp, zeta, gamma, pi
mp.dps=10
def xi(s):
    return 0.5*s*(s-1)*pi**(-s/2)*gamma(s/2)*zeta(s)
for sigma in [0,0.25,0.5,0.75,1]:
    print("sigma=%.2f |xi|=%.6g" % (sigma, abs(xi(sigma+14.1347j))))
