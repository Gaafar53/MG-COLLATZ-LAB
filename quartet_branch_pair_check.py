import sympy as sp

y = sp.symbols("y")

P = 11*y**5 - 54*y**4 + 243*y**3 - 832*y**2 - 304*y - 64

r = (y-1)*(5*y**2+4*y+4)/(2*(y**2-14*y-2))

roots = sp.Poly(P,y).all_roots(radicals=False)

for i in [1,2]:
    yi = roots[i]
    xi = sp.sqrt(yi)
    vi = sp.cancel(r.subs(y,yi))

    print(f"\n=== BRANCH {i} ===")
    print("y =", sp.N(yi,50))
    print("x =", sp.N(xi,50))
    print("v =", sp.N(vi,50))
