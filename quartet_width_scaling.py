import mpmath as mp

mp.mp.dps = 50

def boundaries(eps):
    eps = mp.mpf(eps)
    r = 1 / eps**2

    coeffs = [
        1,
        1-r,
        1-10*r-r**2,
        (r-1)*(r+1)**2
    ]

    roots = mp.polyroots(coeffs, maxsteps=1000)

    qroots = sorted(
        mp.re(x) for x in roots
        if abs(mp.im(x)) < mp.mpf("1e-30")
        and mp.re(x) > 0
    )

    if len(qroots) != 2:
        raise ValueError(f"Expected two positive roots, got {qroots}")

    return [eps*mp.sqrt(q) for q in qroots]

print("a/gamma | lower/gamma | upper/gamma | width/a")

for eps in ["0.20", "0.10", "0.05", "0.02", "0.01"]:
    lo, hi = boundaries(eps)
    width_over_a = (hi-lo)/mp.mpf(eps)

    print(
        eps,
        mp.nstr(lo, 16),
        mp.nstr(hi, 16),
        mp.nstr(width_over_a, 16)
    )
