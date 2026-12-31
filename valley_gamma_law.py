import math
from mpmath import mp, zetazero, gamma, pi
mp.dps=15
def g(s): return pi**(-s/2)*gamma(s/2)
zeros=[zetazero(n) for n in range(1,102)]
for i in [0,9,24,49,99]:
    t=float((zeros[i].imag+zeros[i+1].imag)/2)
    ratio=float(abs(g(0.9+1j*t))/abs(g(0.5+1j*t)))
    law=(t/(2*math.pi))**0.2
    print("t=%6.1f gamma ratio=%.3f law=%.3f"%(t,ratio,law))
