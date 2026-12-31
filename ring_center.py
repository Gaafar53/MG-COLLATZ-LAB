from mpmath import mp, zeta, zetazero
mp.dps=15

for n in [1,2,5,10,20]:
    rho=zetazero(n); t=float(rho.imag)
    print("zero",n,"t=%.3f"%t)
    for r in [0.1,0.2,0.3,0.4]:
        right=abs(zeta(0.5+r+1j*t))
        left=abs(zeta(0.5-r+1j*t))
        print(" r=%.1f right=%.3f left=%.3f ratio=%.2f"%(r,right,left,left/right))
