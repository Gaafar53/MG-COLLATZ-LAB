import sympy as sp

r, c = sp.symbols("r c", positive=True)
eps = sp.symbols("eps", positive=True)

q = r + c*sp.sqrt(r)

p = (
    q**3
    +(1-r)*q**2
    +(1-10*r-r**2)*q
    +(r-1)*(r+1)**2
)

G = (
    2*c**2 - 8
    + eps*(c**3 - 8*c)
    + eps**2*c**2
    + eps**3*c
    - eps**4
)

identity = sp.simplify(
    p.subs(r, 1/eps**2) * eps**4 - G
)

print("Exact identity residual:")
print(sp.factor(identity))

print("\nLeading equation:")
print(sp.factor(G.subs(eps, 0)))

print("\nDerivative at limiting roots:")
for root in [-2, 2]:
    print(root, sp.diff(G, c).subs({eps: 0, c: root}))
