import runpy
import mpmath as mp

mp.mp.dps = 100

r = runpy.run_path("quartet_puiseux_high_precision.py")

x0 = r["x0"]
C = r["C"]

odd = [r[k] for k in ["E", "H", "K", "M", "P", "Q"]]

s = [
    -x0*odd[0]/C,
    x0**2*odd[1]/C,
    -x0**3*odd[2]/C,
    x0**4*odd[3]/C,
    -x0**5*odd[4]/C,
    x0**6*odd[5]/C,
]

# Coefficients of log(S)
L = [mp.mpc(0)] * 7

for n in range(1, 7):
    L[n] = s[n-1]
    for k in range(1, n):
        L[n] -= (mp.mpf(k)/n)*L[k]*s[n-k-1]

# Coefficients of exp(log(S))
# |S(eps)| = exp(Re(log(S(eps)))) for real eps
LR = [mp.re(z) for z in L]

R = [mp.mpf(0)] * 7
R[0] = mp.mpf(1)

for n in range(1, 7):
    R[n] = sum(
        mp.mpf(k)*LR[k]*R[n-k]
        for k in range(1, n+1)
    ) / n

K0 = 2*abs(C)*mp.sqrt(abs(x0))

print("\nSIXTH ORDER DISTANCE COEFFICIENT")
print("f =", mp.nstr(s[5], 90))
print("log coefficient L6 =", mp.nstr(L[6], 90))
print("distance coefficient R6 =", mp.nstr(mp.re(R[6]), 90))
print("K0 * R6 =", mp.nstr(K0*mp.re(R[6]), 90))
