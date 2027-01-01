import sympy as sp
import mpmath as mp

mp.mp.dps = 100

y = sp.symbols("y")
P = 11*y**5 - 54*y**4 + 243*y**3 - 832*y**2 - 304*y - 64

target = mp.mpc(
    "-0.1751554637626583041367495598483149591558",
    "-0.1972077727031213798685715985484578225246"
)

roots = sp.Poly(P, y).all_roots(radicals=False)

print("=== EXACT ROOT OBJECTS ===")

for i, root in enumerate(roots):
    z = mp.mpc(str(sp.re(root).evalf(90)),
               str(sp.im(root).evalf(90)))
    distance = abs(z-target)

    print("\nRoot index:", i)
    print("Approximation:", mp.nstr(z, 60))
    print("Distance to target:", mp.nstr(distance, 8))

    if hasattr(root, "_get_interval"):
        print("Isolating interval:", root._get_interval())

print("\n=== SELECTED ROOT ===")
nearest = min(
    roots,
    key=lambda r: abs(
        mp.mpc(str(sp.re(r).evalf(90)),
               str(sp.im(r).evalf(90))) - target
    )
)

print("Exact representation:", nearest)
print("Numerical value:", sp.N(nearest, 100))

print("\n=== ALGEBRAIC DOUBLE ROOT ===")
r = (y-1)*(5*y**2+4*y+4)/(2*(y**2-14*y-2))
print("r(y) =", r)
print("r(y0) =", sp.N(r.subs(y, nearest), 100))
