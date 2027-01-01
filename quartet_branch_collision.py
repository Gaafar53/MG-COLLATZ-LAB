import sympy as sp

v, x = sp.symbols("v x")

F = (
    v**3
    +(x**2-1)*v**2
    +(x**4-10*x**2-1)*v
    +(1-x**2)*(1+x**2)**2
)

D = (
    11*x**10 - 54*x**8 + 243*x**6
    - 832*x**4 - 304*x**2 - 64
)

# أقرب جذر مركب غير صفري
xroots = sp.nroots(D, n=40, maxsteps=300)
x0 = min(
    xroots,
    key=lambda z: abs(complex(z))
)

print("NEAREST DISCRIMINANT ROOT")
print("x0 =", x0)
print("|x0| =", sp.N(abs(x0), 30))

# نفحص الاقتراب من النقطة على نصف القطر
for t in ["0.90", "0.99", "0.999"]:
    xt = sp.N(sp.Float(t)*x0, 35)
    poly = sp.Poly(F.subs(x, xt), v)

    roots = sp.nroots(poly, n=30, maxsteps=300)
    roots = sorted(roots, key=lambda z: abs(complex(z)))

    distances = []
    for i in range(3):
        for j in range(i+1, 3):
            distances.append((abs(roots[i]-roots[j]), i, j))

    distances.sort(key=lambda z: z[0])

    print("\nt =", t)
    for i, r in enumerate(roots):
        print("root", i, "=", sp.N(r, 18))

    print("closest pair =", distances[0][1:])
    print("distance =", sp.N(distances[0][0], 18))
