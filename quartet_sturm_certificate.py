import sympy as sp

q = sp.symbols("q")

P = (
    121*q**5 + 2430*q**4 - 37495*q**3
    - 846880*q**2 - 14080*q - 4096
)

Q = (
    14641*q**10 - 323433*q**9 + 5840912*q**8
    - 91466848*q**7 - 172614528*q**6
    - 141740288*q**5 - 31152128*q**4
    - 206901248*q**3 - 316735488*q**2
    - 218103808*q + 16777216
)

P = sp.Poly(P, q)
Q = sp.Poly(Q, q)

lo = sp.Rational("0.06957034210")
hi = sp.Rational("0.06957034211")
upper = sp.Rational(7, 100)

def variations(poly, point):
    sequence = sp.sturm(poly.as_expr(), q)
    signs = []

    for item in sequence:
        value = sp.sign(item.subs(q, point))
        if value != 0:
            signs.append(value)

    return sum(
        signs[i] != signs[i-1]
        for i in range(1, len(signs))
    )

def report(poly, name):
    print("\n", name)

    for label, point in [
        ("0", sp.Integer(0)),
        ("lo", lo),
        ("hi", hi),
        ("0.07", upper)
    ]:
        print(f"V({label}) =", variations(poly, point))

    print(
        "ROOTS (0,0.07) =",
        variations(poly, 0) - variations(poly, upper)
    )

    print(
        "ROOTS (lo,hi) =",
        variations(poly, lo) - variations(poly, hi)
    )

report(P, "P FACTOR")
report(Q, "Q FACTOR")

print("\nISOLATING INTERVAL")
print("lo =", lo)
print("hi =", hi)
print("Q(lo) =", Q.eval(lo))
print("Q(hi) =", Q.eval(hi))

print("\nRADIUS INTERVAL")
print("lower =", sp.N(lo**sp.Rational(1,4), 45))
print("upper =", sp.N(hi**sp.Rational(1,4), 45))
