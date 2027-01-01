import mpmath as mp

mp.mp.dps = 60

def P(y, a, g):
    A = a*a
    z = g*g
    return (
        y**3
        +(A-z)*y**2
        +(A**2-10*A*z-z**2)*y
        -A**3-A**2*z+A*z**2+z**3
    )

def Q(a, g, T):
    def C(d):
        return (d*d-a*a)/(d*d+a*a)**2
    return 2*(C(T-g)+C(T+g))

print("NEGATIVE INTERVAL AUDIT")

for a_text in ["0.01", "0.1", "0.25", "0.49"]:
    a = mp.mpf(a_text)

    for g_text in ["5", "14", "25", "100"]:
        g = mp.mpf(g_text)

        # Locate the two positive roots in y.
        y1 = mp.findroot(
            lambda y: P(y, a, g),
            (max(mp.mpf("0.000001"), (g-a)**2),
             g*g)
        )
        y2 = mp.findroot(
            lambda y: P(y, a, g),
            (g*g, (g+a)**2 + 1)
        )

        t1 = mp.sqrt(y1)
        t2 = mp.sqrt(y2)

        print(
            "\na =", a, "gamma =", g,
            "\nT_lower =", mp.nstr(t1, 25),
            "\nT_upper =", mp.nstr(t2, 25),
            "\nwidth =", mp.nstr(t2-t1, 20),
            "\nQ(midpoint) =", mp.nstr(Q(a,g,(t1+t2)/2), 15)
        )

print("\nHypothetical quartets only.")
