from mpmath import mp, zeta, zetazero
mp.dps=10
for n in [1,10,50]:
    rho=zetazero(n)
    print("zero",n,"t=%.1f"%rho.imag)
    for a in [0.5,0.0,-0.5,-1.0,-2.0]:
        print(" a=%+.1f |zeta|=%.3f"%(a,abs(zeta(a+1j*rho.imag))))
