from mpmath import mp, zeta, zetazero
mp.dps=10
rho=zetazero(1)
for x in [-2,-4,-6,-8,-10,-12]:
    print("s=%3d zeta=%.2e distance from zero1 %.2f" %
          (x, abs(zeta(x)), abs(x-rho)))
print("s=  1 pole, zeta huge near it:", abs(zeta(1.001)))
