import sympy as sp

y, v = sp.symbols("y v")

a = y - 1
b = y**2 - 10*y - 1
c = (1-y)*(1+y)**2

P = 11*y**5 - 54*y**4 + 243*y**3 - 832*y**2 - 304*y - 64

F = v**3 + a*v**2 + b*v + c
Fv = sp.diff(F, v)

den = 2*(a**2 - 3*b)
num = 9*c - a*b
r = sp.factor(num/den)

print("=== DOUBLE ROOT FORMULA ===")
print("numerator =", sp.factor(num))
print("denominator =", sp.factor(den))
print("r(y) =", r)

print("\n=== EXACT REDUCTION MODULO P ===")
print("F(r,y) numerator remainder:")
print(sp.factor(sp.rem(
    sp.together(F.subs(v,r)).as_numer_denom()[0],
    P, y
)))

print("\nFv(r,y) numerator remainder:")
print(sp.factor(sp.rem(
    sp.together(Fv.subs(v,r)).as_numer_denom()[0],
    P, y
)))

print("\n=== QUINTIC IRREDUCIBILITY ===")
print(sp.factor(P))
print("irreducible over Q:", sp.Poly(P,y).is_irreducible)

print("\n=== DENOMINATOR CHECK ===")
print("gcd(P, denominator) =", sp.gcd(P, den))
