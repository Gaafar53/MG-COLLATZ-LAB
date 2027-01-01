import sympy as sp

y, C, z = sp.symbols('y C z', positive=True, real=True)

P = (
    y**3
    + (C-z)*y**2
    + (C**2-10*C*z-z**2)*y
    - C**3-C**2*z+C*z**2+z**3
)

print("P(0):")
print(sp.factor(P.subs(y, 0)))

print("\nP(z):")
print(sp.factor(P.subs(y, z)))

print("\nP(C):")
print(sp.factor(P.subs(y, C)))

print("\nP'(y):")
print(sp.factor(sp.diff(P, y)))

print("\nExample C=1.44, z=4:")
Q = P.subs({C: sp.Rational(36,25), z: 4})
print("P(0) =", Q.subs(y, 0))
print("P'(0) =", Q.diff(y).subs(y, 0))
print("Roots:")
for r in sp.nroots(Q):
    print(r)
