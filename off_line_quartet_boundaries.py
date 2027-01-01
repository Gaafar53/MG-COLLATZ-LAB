import mpmath as mp

mp.mp.dps = 40

def analyze(a, gamma):
    A = mp.mpf(a)**2
    z = mp.mpf(gamma)**2
    r = z/A

    def p(q):
        return (
            q**3
            + (1-r)*q**2
            + (1-10*r-r**2)*q
            + (r-1)*(r+1)**2
        )

    roots = mp.polyroots([
        1,
        1-r,
        1-10*r-r**2,
        (r-1)*(r+1)**2
    ], maxsteps=300)

    positive = sorted([
        mp.re(root) for root in roots
        if abs(mp.im(root)) < mp.mpf("1e-25")
        and mp.re(root) > 0
    ])

    print("\na =", a, "gamma =", gamma)
    print("r =", mp.nstr(r, 15))

    for q in positive:
        T = mp.sqrt(A*q)
        print("boundary T =", mp.nstr(T, 18))

    print("Q(0) sign =", "POSITIVE" if p(0) > 0 else
          "NEGATIVE" if p(0) < 0 else "ZERO")


analyze("0.2", "2")
analyze("0.5", "5")
analyze("0.1", "2")
