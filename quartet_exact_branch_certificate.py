import sympy as sp

y = sp.symbols("y")

P = (
    11*y**5 - 54*y**4 + 243*y**3
    - 832*y**2 - 304*y - 64
)

r = (
    (y-1)*(5*y**2+4*y+4)
    / (2*(y**2-14*y-2))
)

roots = sp.Poly(P, y).all_roots(radicals=False)

# Root 2 is the conjugate with positive imaginary part.
y0 = roots[2]

# Select the negative square root to match the original x0.
x0 = -sp.sqrt(y0)
v0 = sp.cancel(r.subs(y, y0))

print("=== ALGEBRAIC BRANCH ===")
print("P irreducible:", sp.Poly(P,y).is_irreducible)
print("y0 =", sp.N(y0, 80))
print("x0 =", sp.N(x0, 80))
print("v0 =", sp.N(v0, 80))

print("\n=== ORIGINAL BRANCH MATCH ===")
print("x0 real part negative:", sp.re(x0).evalf() < 0)
print("x0 imaginary part negative:", sp.im(x0).evalf() < 0)
print("v0 imaginary part negative:", sp.im(v0).evalf() < 0)

print("\n=== EXACT DENOMINATOR CONDITION ===")
den = 2*(y**2-14*y-2)
print("gcd(P,den) =", sp.gcd(P,den))

print("\n=== ALGEBRAIC DESCRIPTION ===")
print("y0 is root index 2 of P")
print("x0 = -sqrt(y0)")
print("v0 = r(y0)")
