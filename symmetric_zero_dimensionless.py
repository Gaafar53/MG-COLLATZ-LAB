import sympy as sp

q, r = sp.symbols('q r', positive=True, real=True)

p = (
    q**3
    + (1-r)*q**2
    + (1-10*r-r**2)*q
    - 1-r+r**2+r**3
)

print("Dimensionless polynomial:")
sp.pprint(p)

print("\np(0):")
sp.pprint(sp.factor(p.subs(q, 0)))

print("\np(r):")
sp.pprint(sp.factor(p.subs(q, r)))

print("\nRoot classification:")

for rv in [0.1, 0.5, 0.9, 1.0, 1.1, 2.0, 4.0, 20.0]:
    poly = p.subs(r, rv)
    roots = sp.nroots(poly, maxsteps=200)

    real_roots = [
        float(sp.re(x))
        for x in roots
        if abs(float(sp.im(x))) < 1e-9
    ]

    positive = [x for x in real_roots if x > 1e-9]

    print(
        f"r={rv:5.2f}",
        "positive roots =", positive
    )
