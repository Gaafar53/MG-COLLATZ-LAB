import mpmath as mp

mp.mp.dps = 70

def P(y, a, g):
    A, z = a*a, g*g
    return (
        y**3 + (A-z)*y**2
        + (A**2-10*A*z-z**2)*y
        - A**3-A**2*z+A*z**2+z**3
    )

def roots(a, g):
    y1 = mp.findroot(
        lambda y: P(y,a,g),
        ((g-a)**2, g*g)
    )
    y2 = mp.findroot(
        lambda y: P(y,a,g),
        (g*g, (g+a)**2+1)
    )
    return mp.sqrt(y1), mp.sqrt(y2)

print("NEXT ASYMPTOTIC COEFFICIENT")

for a_text in ["0.1", "0.25", "0.49"]:
    a = mp.mpf(a_text)
    print("\na =", a)

    for g_text in ["25", "50", "100", "200"]:
        g = mp.mpf(g_text)
        lo, hi = roots(a,g)
        width = hi-lo

        residual = (
            width - 2*a
            + 5*a**3/(4*g**2)
        )

        coefficient = g**4 * residual / a**5

        print(
            "gamma =", g,
            "C2 =", mp.nstr(coefficient, 25),
            "error =", mp.nstr(
                coefficient-mp.mpf(71)/64, 8
            )
        )
