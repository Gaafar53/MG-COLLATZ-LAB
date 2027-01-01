import sympy as sp

x = sp.symbols("x")
N = 12

def F(v):
    return (
        v**3
        +(x**2-1)*v**2
        +(x**4-10*x**2-1)*v
        +(1-x**2)*(1+x**2)**2
    )

def get_branch(sign):
    c = sp.symbols(f"c1:{N+1}")
    v = 1 + sum(c[k-1]*x**k for k in range(1,N+1))
    poly = sp.Poly(sp.expand(F(v)), x)

    # الجذر المزدوج ينشطر إلى فرعين
    sol = {c[0]: sp.Integer(2*sign)}

    for n in range(2, N+1):
        equation = poly.coeff_monomial(x**(n+1)).subs(sol)
        answers = sp.solve(equation, c[n-1])

        if not answers:
            raise RuntimeError(
                f"No solution: branch={sign}, order={n}"
            )

        sol[c[n-1]] = sp.factor(answers[0])

    return sp.expand(v.subs(sol)), sol

v_plus, sol_plus = get_branch(+1)
v_minus, sol_minus = get_branch(-1)

u_plus = sp.series(sp.sqrt(v_plus), x, 0, 12).removeO()
u_minus = sp.series(sp.sqrt(v_minus), x, 0, 12).removeO()

width_ratio = sp.series(
    (u_plus-u_minus)/x,
    x, 0, 11
)

print("POSITIVE BRANCH")
for k, value in sol_plus.items():
    print(k, "=", value)

print("\nNEGATIVE BRANCH")
for k, value in sol_minus.items():
    print(k, "=", value)

print("\nNORMALIZED WIDTH SERIES")
print(width_ratio)
