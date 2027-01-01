import math
from mpmath import mp, zetazero
mp.dps=15
zeros=[float(zetazero(n).imag) for n in range(1,101)]
def psi_approx(x, nz):
    total=x - math.log(2*math.pi) - 0.5*math.log(1-x**-2)
    for gamma in zeros[:nz]:
        rho=0.5+1j*gamma
        total-=2*(x**rho/rho).real
    return total
def psi_true(x):
    total=0.0
    sieve=[True]*(x+1)
    for p in range(2,x+1):
        if sieve[p]:
            for m in range(p*p,x+1,p): sieve[m]=False
            q=p
            while q<=x:
                total+=math.log(p); q*=p
    return total
for x in [20,50,100,200]:
    print("x=%3d true %.2f zeros10 %.2f zeros50 %.2f zeros100 %.2f" %
          (x,psi_true(x),psi_approx(x,10),psi_approx(x,50),psi_approx(x,100)))
