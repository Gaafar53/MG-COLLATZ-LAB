from mpmath import mp, zeta, gamma, pi
mp.dps=10
def xi(s):
    return 0.5*s*(s-1)*pi**(-s/2)*gamma(s/2)*zeta(s)
s=0.2+14j
print("xi(s)        ", xi(s))
print("mirror 0.5   ", xi(1-s))
print("mirror 1     ", xi(2-s))
best=(9e9,None)
for k in range(1,1001):
    t=k*0.05
    v=abs(zeta(1+1j*t))
    if v<best[0]: best=(v,t)
print("smallest |zeta| on sigma=1, t up to 50: %.4f at t=%.2f" % best)
