from mpmath import mp, zeta, zetazero, diff
mp.dps=15
zeros=[zetazero(n) for n in range(1,101)]
slopes=[float(abs(diff(zeta,rho))) for rho in zeros]
gaps=[float(zeros[i+1].imag-zeros[i].imag) for i in range(99)]
for limit in [0.5,1.0,1.5,2.0,3.0]:
    ratios=[(limit/slopes[i])/(gaps[i]/2) for i in range(99)]
    print("limit %.1f avg ratio %.2f overlapping %d of 99"%(
        limit,sum(ratios)/len(ratios),sum(1 for r in ratios if r>1)))
