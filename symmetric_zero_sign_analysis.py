import sympy as sp

T, a, g, h = sp.symbols(
    'T a g h',
    real=True,
    positive=True
)

def F(x):
    d = T - x
    c = a + h
    return (
        -2*sp.pi/h
        * (c**2-d**2)
        / (c**2+d**2)**2
    )

I = sp.factor(F(g) + F(-g))

print("I(T) =")
sp.pprint(I)

print("\nNumerator factorization:")
num, den = sp.fraction(I)
sp.pprint(sp.factor(num))

print("\nDenominator:")
sp.pprint(sp.factor(den))

print("\nSymmetry check I(-T)-I(T):")
sp.pprint(sp.simplify(I.subs(T, -T) - I))
