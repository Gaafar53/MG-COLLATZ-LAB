import sympy as sp

v, x = sp.symbols("v x")

F = (
    v**3
    +(x**2-1)*v**2
    +(x**4-10*x**2-1)*v
    +(1-x**2)*(1+x**2)**2
)

disc = sp.factor(sp.discriminant(F, v))

print("DISCRIMINANT FACTORIZATION:")
print(disc)

print("\nFACTORS:")
for factor, power in sp.factor_list(disc)[1]:
    print("factor =", factor)
    print("power =", power)

print("\nNUMERICAL ROOTS IN x:")
for factor, power in sp.factor_list(disc)[1]:
    if sp.degree(factor, x) > 0:
        roots = sp.nroots(factor, maxsteps=300)
        for root in roots:
            print(
                "x =", root,
                "abs =", sp.N(abs(root), 20)
            )
