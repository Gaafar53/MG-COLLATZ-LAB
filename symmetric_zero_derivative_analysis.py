import sympy as sp

y, C, z = sp.symbols('y C z', positive=True, real=True)

P = (
    y**3 + (C-z)*y**2
    + (C**2-10*C*z-z**2)*y
    - C**3-C**2*z+C*z**2+z**3
)

D = sp.diff(P, y)

print("Derivative:")
sp.pprint(D)

print("\nDerivative at y=z:")
sp.pprint(sp.factor(D.subs(y, z)))

print("\nDerivative at y=0:")
sp.pprint(sp.factor(D.subs(y, 0)))

print("\nSecond derivative:")
sp.pprint(sp.factor(sp.diff(P, y, 2)))

print("\nExample critical points, C=36/25, z=4:")
Dn = D.subs({C: sp.Rational(36,25), z: 4})
for r in sp.nroots(Dn):
    print(r)
