import sympy as sp
import mpmath as mp
import itertools

mp.mp.dps = 70

x = sp.symbols("x")
D = 11*x**10 - 54*x**8 + 243*x**6 - 832*x**4 - 304*x**2 - 64

all_roots = sp.nroots(D, n=60, maxsteps=500)

targets = [
    mp.mpc(str(sp.re(z)), str(sp.im(z)))
    for z in all_roots
    if abs(complex(z)) > 2
]

def roots_at(z):
    coeff = [
        mp.mpf(1),
        z*z-1,
        z**4-10*z*z-1,
        (1-z*z)*(1+z*z)**2
    ]
    return list(mp.polyroots(coeff, maxsteps=2000, error=False))

def match(previous, current):
    return list(min(
        itertools.permutations(current),
        key=lambda p: sum(abs(previous[i]-p[i]) for i in range(3))
    ))

for n, target in enumerate(targets, 1):
    print("\nTARGET", n, "x =", mp.nstr(target, 20))

    initial = roots_at(mp.mpf("0.00001")*target)
    initial.sort(key=lambda z: abs(z-1))
    branches = initial

    for k in range(1, 2001):
        t = mp.mpf(k)/2000
        try:
            current = roots_at(t*target)
        except Exception as exc:
            print("ROOT SOLVER LIMIT at t =", mp.nstr(t, 8))
            print(type(exc).__name__)
            break

        branches = match(branches, current)

        if k in (1800, 1980, 1998, 1999):
            ds = [
                abs(branches[0]-branches[1]),
                abs(branches[0]-branches[2]),
                abs(branches[1]-branches[2])
            ]
            print("t =", t)
            print("distances =", [mp.nstr(d, 18) for d in ds])

    print("final roots:")
    for z in branches:
        print(mp.nstr(z, 25))
