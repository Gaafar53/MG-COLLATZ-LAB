from mpmath import mp, zeta
mp.dps=10
for a in [0.99,0.95,0.9,0.8]:
    vals=[]
    t=10.0
    while t<200:
        vals.append(float(abs(zeta(a+1j*t))))
        t+=0.5
    print("a=%.2f min |zeta|=%.3f avg=%.3f"%(a,min(vals),sum(vals)/len(vals)))
