import mpmath as mp

mp.mp.dps = 50

def p(q, r):
    return (
        q**3
        +(1-r)*q**2
        +(1-10*r-r**2)*q
        +(r-1)*(r+1)**2
    )

for r0 in ["2", "4", "10", "100", "400"]:
    r = mp.mpf(r0)

    roots = mp.polyroots(
        [1, 1-r, 1-10*r-r**2, (r-1)*(r+1)**2],
        maxsteps=1000
    )

    print("\nr =", r0)

    for root in roots:
        print(
            "root =", mp.nstr(root, 18),
            "residual =", mp.nstr(abs(p(root, r)), 5)
        )

    print("p(0) =", mp.nstr(p(0,r), 12))
    print("p(r) =", mp.nstr(p(r,r), 12))
