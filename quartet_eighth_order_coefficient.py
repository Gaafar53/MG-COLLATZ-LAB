import runpy
import mpmath as mp

mp.mp.dps = 110
r = runpy.run_path("quartet_puiseux_high_precision.py")

x0 = r["x0"]
C = r["C"]
coef = r["coefficient"]
den = r["Fvv"] * C

# q^0 ... q^13
base13 = [
    r["v0"], r["C"], r["D"], r["E"],
    r["G"], r["H"], r["J"], r["K"],
    r["L"], r["M"], r["N"], r["P"],
    r["O"], r["Q"]
]

# q^14 from F coefficient q^15
b14 = base13 + [mp.mpc(0)]
S14 = -coef(b14, 15) / den

# q^15 from F coefficient q^16
b15 = base13 + [S14, mp.mpc(0)]
R15 = -coef(b15, 16) / den

# q^16 from F coefficient q^17
b16 = base13 + [S14, R15, mp.mpc(0)]
S16 = -coef(b16, 17) / den

# q^17 from F coefficient q^18
b17 = base13 + [S14, R15, S16, mp.mpc(0)]
R17 = -coef(b17, 18) / den

completed = base13 + [S14, R15, S16, R17]

print("EVEN q^16 COEFFICIENT")
print(mp.nstr(S16, 85))

print("\nODD q^17 COEFFICIENT")
print(mp.nstr(R17, 85))

print("\nRESIDUALS")
print("q^15 =", mp.nstr(abs(coef(completed, 15)), 10))
print("q^16 =", mp.nstr(abs(coef(completed, 16)), 10))
print("q^17 =", mp.nstr(abs(coef(completed, 17)), 10))
print("q^18 =", mp.nstr(abs(coef(completed, 18)), 10))

# Odd Puiseux coefficients through q^17
odd = [
    r["E"], r["H"], r["K"], r["M"],
    r["P"], r["Q"], R15, R17
]

s = [
    (-1)**k * x0**k * odd[k-1] / C
    for k in range(1, 9)
]

# log(S), through epsilon^8
L = [mp.mpc(0)] * 9

for n in range(1, 9):
    L[n] = s[n-1]
    for k in range(1, n):
        L[n] -= mp.mpf(k)/n * L[k] * s[n-k-1]

LR = [mp.re(z) for z in L]

T = [mp.mpf(0)] * 9
T[0] = mp.mpf(1)

for n in range(1, 9):
    T[n] = sum(
        mp.mpf(k) * LR[k] * T[n-k]
        for k in range(1, n+1)
    ) / n

K0 = 2 * abs(C) * mp.sqrt(abs(x0))

print("\nEIGHTH ORDER DISTANCE COEFFICIENT")
print("s8 =", mp.nstr(s[7], 80))
print("L8 =", mp.nstr(L[8], 80))
print("T8 =", mp.nstr(T[8], 80))
print("K0*T8 =", mp.nstr(K0*T[8], 80))
