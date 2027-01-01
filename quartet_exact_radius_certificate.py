import sympy as sp

y, q = sp.symbols("y q")

D = (
    11*y**5 - 54*y**4 + 243*y**3
    - 832*y**2 - 304*y - 64
)

# محصلة D(y) و y^5 D(q/y)
other = sp.expand(y**5 * D.subs(y, q/y))
resultant = sp.factor(sp.resultant(D, other, y))

print("EXACT RESULTANT FACTORIZATION")
print(resultant)

factors = sp.factor_list(resultant)[1]

for factor, multiplicity in factors:
    poly = sp.Poly(factor, q)
    print("\nFACTOR DEGREE:", poly.degree())
    print("MULTIPLICITY:", multiplicity)
    print("FACTOR:", factor)

    # عدد الجذور الحقيقية في (0, 7/100)
    count = poly.count_roots(0, sp.Rational(7, 100))
    print("ROOT COUNT IN (0, 0.07):", count)

    # عزل الجذر القريب من الحد الأدنى
    if count:
        print(
            "ROOT COUNT IN (0.069, 0.07):",
            poly.count_roots(
                sp.Rational(69, 1000),
                sp.Rational(7, 100)
            )
        )

print("\nNUMERICAL ROOT IN ISOLATING INTERVAL")
for factor, multiplicity in factors:
    poly = sp.Poly(factor, q)
    if poly.count_roots(
        sp.Rational(69, 1000),
        sp.Rational(7, 100)
    ):
        roots = sp.nroots(poly, n=50, maxsteps=1000)
        for r in roots:
            if abs(sp.im(r)) < sp.Float("1e-40") and (
                sp.Rational(69, 1000) < sp.re(r) < sp.Rational(7, 100)
            ):
                q0 = sp.re(r)
                print("q0 =", sp.N(q0, 45))
                print("|y| =", sp.N(sp.sqrt(q0), 45))
                print("|x| =", sp.N(q0**sp.Rational(1, 4), 45))
