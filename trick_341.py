from mpmath import mp, zeta
mp.dps=10
for s in [1.5,1.2,1.1,1.05,1.01]:
    for t in [14.1,21.0,49.8]:
        val=abs(zeta(s))**3*abs(zeta(s+1j*t))**4*abs(zeta(s+2j*t))
        print("s=%.2f t=%5.1f product=%.3f"%(s,t,val))
    print()
