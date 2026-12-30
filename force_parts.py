import subprocess
from mpmath import mp, zeta, gamma, pi, zetazero, diff, log, digamma

mp.dps = 30
t = (zetazero(10).imag + zetazero(11).imag)/2
s = mp.mpc('0.5', t)
print("s =", s)

# xi'/xi parts, derivative wrt s
part_zeta = diff(lambda u: zeta(u), s)/zeta(s)
part_pole = 1/s + 1/(s-1)
part_gamma = -log(pi)/2 + digamma(s/2)/2
total = part_zeta + part_pole + part_gamma

print("zeta part   :", mp.nstr(part_zeta,10))
print("pole part   :", mp.nstr(part_pole,10))
print("gamma part  :", mp.nstr(part_gamma,10))
print("total xi'/xi:", mp.nstr(total,10))
print()
print("real parts: zeta %.4f pole %.4f gamma %.4f total %.4f" %
      (part_zeta.real, part_pole.real, part_gamma.real, total.real))
