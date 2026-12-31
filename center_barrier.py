from mpmath import mp, zeta, zetazero
mp.dps=15
zeros=[zetazero(n) for n in range(1,21)]
for i in range(5):
    t=float((zeros[i].imag+zeros[i+1].imag)/2)
    print("between zero",i+1,"and",i+2,"t=%.2f"%t)
    a=0.1
    while a<0.95:
        print(" a=%.1f |zeta|=%.3f"%(a,abs(zeta(a+1j*t))))
        a+=0.1
