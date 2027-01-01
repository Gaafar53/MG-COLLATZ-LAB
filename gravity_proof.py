from mpmath import mp, zeta, gamma, pi, zetazero
mp.dps=30
def xi(s):
    return mp.mpf('0.5')*s*(s-1)*pi**(-s/2)*gamma(s/2)*zeta(s)
rho=zetazero(1)
print("zero =", rho)
t=mp.im(rho)
for u in ['-0.2','-0.1','0','0.1','0.2']:
    s=mp.mpf('0.5')+mp.mpf(u)+1j*t
    print("u=%s |xi|^2=%s" % (u, abs(xi(s))**2))
print()
for t in [5,10,14.1347,17,20,25,30]:
    c=abs(xi(mp.mpf('0.5')+1j*t))**2
    n=abs(xi(mp.mpf('0.6')+1j*t))**2
    print("t=%s center %.3g neighbor %.3g %s" % (t,c,n,"MIN" if c<n else "MAX-like"))
