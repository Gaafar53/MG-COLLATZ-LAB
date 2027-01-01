import sympy as sp
import mpmath as mp
import itertools

mp.mp.dps = 60

x = sp.symbols("x")
D = 11*x**10 - 54*x**8 + 243*x**6 - 832*x**4 - 304*x**2 - 64

xroots = sp.nroots(D, n=50, maxsteps=500)

targets = [
    mp.mpc(str(sp.re(z)), str(sp.im(z)))
    for z in xroots
    if abs(complex(z)) < 1
]

def roots_at(z):
    coeff = [
        mp.mpf(1),
        z*z-1,
        z**4-10*z*z-1,
        (1-z*z)*(1+z*z)**2
    ]
    return list(mp.polyroots(coeff, maxsteps=1000, error=False))

def match(previous, current):
    return list(min(
        itertools.permutations(current),
        key=lambda p: sum(
            abs(previous[i]-p[i]) for i in range(3)
        )
    ))

for number, target in enumerate(targets, 1):
    print("\n" + "="*55)
    print("TARGET", number)
    print("x =", mp.nstr(target, 22))

    # الفرعان الأولان ينطلقان من الجذر المزدوج v=1
    eps = mp.mpf("0.0001")
    initial = roots_at(eps*target)
    initial.sort(key=lambda z: abs(z-1))
    branches = initial

    for k in range(1, 1001):
        t = mp.mpf(k)/1000
        current = roots_at(t*target)
        branches = match(branches, current)

        if k in (900, 990, 999):
            print("\nt =", t)
            print("d(1-branch, 2-branch) =",
                  mp.nstr(abs(branches[0]-branches[1]), 18))
            print("d(1-branch, 3-branch) =",
                  mp.nstr(abs(branches[0]-branches[2]), 18))
            print("d(2-branch, 3-branch) =",
                  mp.nstr(abs(branches[1]-branches[2]), 18))

    print("\nFINAL BRANCHES")
    for i, z in enumerate(branches):
        print(i, mp.nstr(z, 25))
