import math
from mpmath import mp, zetazero
mp.dps=15
zeros=[float(zetazero(n).imag) for n in range(1,51)]
def psi_approx(x, nz):
    total=x
    for gamma in zeros[:nz]:
        # pair rho and conjugate: 2 Re x^rho/rho, rho=0.5+i gamma
        rho=0.5+1j*gamma
        total-=2*(x**rho/rho).real
    return total
# true psi: sum log p over prime powers <= x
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
for x in [20,50,100]:
    print("x=%3d true psi %.2f  zeros10 %.2f  zeros50 %.2f" %
          (x,psi_true(x),psi_approx(x,10),psi_approx(x,50)))
