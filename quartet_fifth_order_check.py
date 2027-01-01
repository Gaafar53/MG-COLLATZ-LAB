import mpmath as mp

mp.mp.dps = 100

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

target = -mp.mpf(211157)/16384

print("FIFTH ASYMPTOTIC ORDER CHECK")
print("Expected C4 =", mp.nstr(target, 25))

for a_text in ["0.1", "0.25", "0.49"]:
    a = mp.mpf(a_text)
    print("\na =", a)

    for g_text in ["100", "200", "400"]:
        g = mp.mpf(g_text)
        lo, hi = roots(a,g)
        w = hi-lo

        residual = (
            w - 2*a
            + 5*a**3/(4*g**2)
            - 71*a**5/(64*g**4)
            - 1099*a**7/(512*g**6)
        )

        coefficient = g**8 * residual / a**9

        print(
            "gamma =", g,
            "C4 =", mp.nstr(coefficient, 25),
            "error =", mp.nstr(coefficient-target, 10)
        )
