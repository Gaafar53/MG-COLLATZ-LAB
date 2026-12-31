from mpmath import mp, zeta, zetazero, diff
mp.dps=15
zeros=[zetazero(n) for n in range(1,101)]
ratios=[]
for i in range(99):
    rho=zeros[i]
    slope=float(abs(diff(zeta,rho)))
    radius=0.5/slope
    half_gap=float(zeros[i+1].imag-rho.imag)/2
    ratios.append(radius/half_gap)
print("avg ring radius / half gap: %.2f"%(sum(ratios)/len(ratios)))
print("min %.2f max %.2f"%(min(ratios),max(ratios)))
print("rings overlapping (ratio>1):",sum(1 for r in ratios if r>1),"of",len(ratios))
