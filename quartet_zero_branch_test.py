import mpmath as mp
import itertools

mp.mp.dps = 60

def roots_at(x):
    coeff = [
        mp.mpf(1),
        x*x-1,
        x**4-10*x*x-1,
        (1-x*x)*(1+x*x)**2
    ]
    return list(mp.polyroots(coeff, maxsteps=1000, error=False))

def match(old, new):
    return list(min(
        itertools.permutations(new),
        key=lambda p: sum(abs(old[i]-p[i]) for i in range(3))
    ))

for name, target in [("x=1", mp.mpf(1)), ("x=i", mp.j)]:
    print("\n", name)

    initial = roots_at(mp.mpf("0.0001")*target)
    initial.sort(key=lambda z: abs(z-1))
    branches = initial

    for k in range(1, 1000):
        t = mp.mpf(k)/1000
        branches = match(branches, roots_at(t*target))

    print("At t=0.999:")
    for i, z in enumerate(branches):
        print(
            "branch", i,
            "v =", mp.nstr(z, 25),
            "|v| =", mp.nstr(abs(z), 15)
        )

    print("Selected pair distance:",
          mp.nstr(abs(branches[0]-branches[1]), 20))
