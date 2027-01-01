import runpy
import mpmath as mp

mp.mp.dps = 100

r = runpy.run_path("quartet_puiseux_high_precision.py")

x0 = r["x0"]
v0 = r["v0"]
C = r["C"]

# Coefficients through q^14.
base14 = [
    v0, r["C"], r["D"], r["E"],
    r["G"], r["H"], r["J"], r["K"],
    r["L"], r["M"], r["N"], r["P"],
    r["O"], r["Q"], mp.mpc(0)
]

# Extract q^14 coefficient from F coefficient at degree 15.
S14 = -r["coefficient"](base14, 15)/(r["Fvv"]*C)

# Insert S14 at index 14 and reserve index 15 for R.
base15 = base14[:14] + [S14, mp.mpc(0)]

# Extract q^15 coefficient from F coefficient at degree 16.
R = -r["coefficient"](base15, 16)/(r["Fvv"]*C)

print("EVEN ORDER PUISEUX COEFFICIENT")
print("S14 =", mp.nstr(S14, 85))

print("\nSEVENTH ORDER PUISEUX COEFFICIENT")
print("R =", mp.nstr(R, 85))

print("\nRESIDUAL CHECKS")
print("RESIDUAL q^15 =",
      mp.nstr(abs(r["coefficient"](base15, 15)), 8))

completed = base15[:15] + [R, mp.mpc(0)]

print("RESIDUAL q^16 =",
      mp.nstr(abs(r["coefficient"](completed, 16)), 8))

# Odd Puiseux coefficients determine the branch distance.
odd = [
    r["E"], r["H"], r["K"], r["M"],
    r["P"], r["Q"], R
]

s = [
    -x0*odd[0]/C,
    x0**2*odd[1]/C,
    -x0**3*odd[2]/C,
    x0**4*odd[3]/C,
    -x0**5*odd[4]/C,
    x0**6*odd[5]/C,
    -x0**7*odd[6]/C,
]

# log(S), through epsilon^7.
L = [mp.mpc(0)]*8

for n in range(1, 8):
    L[n] = s[n-1]
    for k in range(1, n):
        L[n] -= mp.mpf(k)/n * L[k]*s[n-k-1]

# |S| = exp(Re(log(S))).
LR = [mp.re(z) for z in L]

T = [mp.mpf(0)]*8
T[0] = mp.mpf(1)

for n in range(1, 8):
    T[n] = sum(
        mp.mpf(k)*LR[k]*T[n-k]
        for k in range(1, n+1)
    )/n

K0 = 2*abs(C)*mp.sqrt(abs(x0))

print("\nSEVENTH ORDER DISTANCE COEFFICIENT")
print("s7 =", mp.nstr(s[6], 80))
print("log coefficient L7 =", mp.nstr(L[7], 80))
print("normalized coefficient T7 =", mp.nstr(T[7], 80))
print("K0*T7 =", mp.nstr(K0*T[7], 80))
