from mpmath import mp, zeta, zetazero, diff
mp.dps=15
slopes=[]
for n in range(1,201):
    rho=zetazero(n)
    slopes.append((float(abs(diff(zeta,rho))),n,float(rho.imag)))
slopes.sort()
print("weakest 5 zeros:")
for s,n,t in slopes[:5]:
    print(" zero %d t=%.1f slope=%.3f"%(n,t,s))
print("strongest slope %.3f"%slopes[-1][0])
