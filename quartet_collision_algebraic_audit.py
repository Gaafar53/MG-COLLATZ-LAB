import sympy as sp

y, v = sp.symbols("y v")

F = (
    v**3
    + (y-1)*v**2
    + (y**2-10*y-1)*v
    + (1-y)*(1+y)**2
)

Fv = sp.diff(F, v)

D = sp.factor(sp.discriminant(F, v))

print("=== EXACT DISCRIMINANT ===")
print(D)

print("\n=== RESULTANT CHECK ===")
R = sp.factor(sp.resultant(F, Fv, v))
print("Resultant =", R)
print("Discriminant relation =", sp.factor(R + D))

print("\n=== FACTOR DATA ===")
print("degree =", sp.degree(D, y))
print("factor_list =", sp.factor_list(D))

print("\n=== EXACT COMMON-ROOT STRUCTURE ===")
print("gcd(F,Fv) over Q(y) =", sp.gcd(F, Fv))

print("\n=== NUMERICAL ROOTS OF DISCRIMINANT ===")
for root in sp.nroots(D, n=40, maxsteps=300):
    print(root)
