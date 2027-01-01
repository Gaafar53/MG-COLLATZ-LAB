import mpmath as mp

mp.mp.dps = 50

def scaled_poly(c, r):
    q = r + c*mp.sqrt(r)
    p = (
        q**3
        +(1-r)*q**2
        +(1-10*r-r**2)*q
        +(r-1)*(r+1)**2
    )
    return p/r**(mp.mpf("2.5"))

for r0 in ["100", "400", "1600", "6400"]:
    r = mp.mpf(r0)

    roots = mp.polyroots(
        [1, 1-r, 1-10*r-r**2, (r-1)*(r+1)**2],
        maxsteps=1000
    )

    positive = sorted(
        mp.re(x) for x in roots
        if abs(mp.im(x)) < mp.mpf("1e-30")
        and mp.re(x) > 0
    )

    print("\nr =", r0)

    for q in positive:
        c = (q-r)/mp.sqrt(r)
        print("c =", mp.nstr(c, 18))

    print("F(-2) =", mp.nstr(scaled_poly(-2,r), 12))
    print("F(+2) =", mp.nstr(scaled_poly(2,r), 12))
