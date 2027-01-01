import sympy as sp

y, a, g, h = sp.symbols(
    'y a g h', positive=True, real=True
)

C = (a + h)**2
z = g**2

P = (
    y**3
    + (C-z)*y**2
    + (C**2-10*C*z-z**2)*y
    - C**3-C**2*z+C*z**2+z**3
)

print("P(y) =")
sp.pprint(sp.collect(sp.expand(P), y))

print("\nP(0) =")
sp.pprint(sp.factor(P.subs(y, 0)))

print("\nDerivative:")
sp.pprint(sp.factor(sp.diff(P, y)))

print("\nDiscriminant:")
sp.pprint(sp.factor(sp.discriminant(P, y)))

print("\nNumerical roots for a=0.2, gamma=2, h=1:")
Pn = P.subs({a: sp.Rational(1,5), g: 2, h: 1})
for root in sp.nroots(Pn, maxsteps=200):
    print(root)
