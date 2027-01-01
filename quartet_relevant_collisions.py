import sympy as sp

x = sp.symbols("x")

D = (
    11*x**10 - 54*x**8 + 243*x**6
    - 832*x**4 - 304*x**2 - 64
)

roots = sp.nroots(D, n=50, maxsteps=500)

print("DISCRIMINANT ROOTS")
for z in roots:
    if abs(complex(z)) > 1e-20:
        print(sp.N(z, 25), " modulus =", sp.N(abs(z), 20))

print("\nREAL POSITIVE ROOTS OF D(x^2) ARE NOT THE TARGET HERE.")
print("We must classify each complex collision by continuation.")
