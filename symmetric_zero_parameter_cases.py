import sympy as sp

y, C, z = sp.symbols('y C z', positive=True, real=True)

P = (
    y**3 + (C-z)*y**2
    + (C**2-10*C*z-z**2)*y
    - C**3-C**2*z+C*z**2+z**3
)

cases = [
    ("z < C", 4, 1),
    ("z = C", 4, 4),
    ("z > C", 1, 4),
    ("z much larger than C", 1, 20),
]

for name, cv, zv in cases:
    Q = P.subs({C: cv, z: zv})
    roots = sp.nroots(Q)

    print("\nCASE:", name, "C =", cv, "z =", zv)
    print("P(0) =", Q.subs(y, 0))
    print("P(z) =", Q.subs(y, zv))
    print("real roots:")
    for r in roots:
        if abs(float(sp.im(r))) < 1e-10:
            print(" ", float(sp.re(r)))
