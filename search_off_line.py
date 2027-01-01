from mpmath import mp, zeta
mp.dps=8
best=[]
for ti in range(500,1001,5):
    t=ti/10
    for si in range(1,10):
        sigma=si/10
        if sigma==0.5: continue
        v=abs(zeta(sigma+1j*t))
        best.append((float(v),sigma,t))
best.sort()
for v,sigma,t in best[:10]:
    print("|zeta|=%.4f at sigma=%.1f t=%.1f" % (v,sigma,t))
