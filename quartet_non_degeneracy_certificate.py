import sympy as sp

y = sp.symbols("y")

P = (
    11*y**5 - 54*y**4 + 243*y**3
    - 832*y**2 - 304*y - 64
)

r = (
    (y-1)*(5*y**2 + 4*y + 4)
    / (2*(y**2-14*y-2))
)

# F(v,x) represented using y=x^2
v = sp.symbols("v")

F = (
    v**3 + (y-1)*v**2
    + (y**2-10*y-1)*v
    + (1-y)*(1+y)**2
)

Fvv = sp.diff(F, v, 2).subs(v, r)
Fy = sp.diff(F, y).subs(v, r)

# Since y=x^2, Fx = 2*x*Fy
# The selected x0 is nonzero because y0 != 0.

def numerator(expr):
    return sp.factor(sp.together(expr).as_numer_denom()[0])

Nvv = numerator(Fvv)
Ny = numerator(Fy)

print("=== NON-DEGENERACY ALGEBRAIC TEST ===")
print("gcd(P, numerator(Fvv)) =", sp.gcd(P, Nvv))
print("gcd(P, numerator(Fy))  =", sp.gcd(P, Ny))

print("Fvv numerator degree:", sp.degree(Nvv, y))
print("Fy numerator degree:", sp.degree(Ny, y))

print("=== DENOMINATOR ===")
print(sp.factor(sp.together(Fvv).as_numer_denom()[1]))
print(sp.factor(sp.together(Fy).as_numer_denom()[1]))

print("=== NUMERICAL VALUES AT SELECTED ROOT ===")
roots = sp.Poly(P, y).all_roots(radicals=False)
y0 = roots[2]

Fvv0 = sp.N(Fvv.subs(y, y0), 60)
Fy0 = sp.N(Fy.subs(y, y0), 60)
x0 = -sp.sqrt(y0)
Fx0 = sp.N(2*x0*Fy0, 60)

print("Fvv =", Fvv0)
print("Fx  =", Fx0)
print("Fvv nonzero numerically:", Fvv0 != 0)
print("Fx nonzero numerically:", Fx0 != 0)
