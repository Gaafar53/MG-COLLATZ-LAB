import mpmath as mp

mp.mp.dps = 110

x0 = mp.mpc(
    "-0.210483301504542396458202178555113851465813686518270733637920708014324754671",
    "-0.468464175764711386957684961144251839843044380779202146927964373416794298033"
)

def F(v, x):
    return (
        v**3
        +(x*x-1)*v**2
        +(x**4-10*x*x-1)*v
        +(1-x*x)*(1+x*x)**2
    )

def Fv(v, x):
    return (
        3*v*v
        +2*(x*x-1)*v
        +(x**4-10*x*x-1)
    )

def newton(v, x):
    for _ in range(100):
        fv = Fv(v, x)
        if abs(fv) < mp.mpf("1e-75"):
            break
        step = F(v, x)/fv
        v -= step
        if abs(step) < mp.mpf("1e-75"):
            break
    return v

def roots_initial(x):
    # بدايات مستمدة من التوسع المحلي حول x=0
    guesses = [
        1+2*x+x*x,
        1-2*x+x*x,
        -1-x*x
    ]
    return [newton(v, x) for v in guesses]

def match(old, new):
    import itertools
    return min(
        itertools.permutations(new),
        key=lambda p: sum(abs(p[i]-old[i]) for i in range(3))
    )

t0 = mp.mpf("0.0001")
branches = roots_initial(t0*x0)

print("INITIAL ROOT RESIDUALS")
for v in branches:
    print(mp.nstr(abs(F(v, t0*x0)), 8))

targets = [
    mp.mpf("0.90"),
    mp.mpf("0.99"),
    mp.mpf("0.999"),
    mp.mpf("0.9999"),
    mp.mpf("0.99999"),
    mp.mpf("0.999999"),
    mp.mpf("0.9999999"),
    mp.mpf("0.99999999")
]

t = t0

for target in targets:
    n = 10000
    for k in range(1, n+1):
        tn = t+(target-t)*mp.mpf(k)/n
        x = tn*x0

        candidates = [
            newton(v, x) for v in branches
        ]

        branches = list(match(branches, candidates))

    t = target

    pairs = {
        "0-1": abs(branches[0]-branches[1]),
        "0-2": abs(branches[0]-branches[2]),
        "1-2": abs(branches[1]-branches[2]),
    }

    print("\nALL PAIR DISTANCES:")
    for name, value in pairs.items():
        print(name, mp.nstr(value, 35))

    print("TRACKED ROOTS:")
    for i, value in enumerate(branches):
        print(i, mp.nstr(value, 35))

    d = pairs["0-2"]
    scale = d/mp.sqrt(1-t)

    print("\nt =", mp.nstr(t, 12))
    print("distance =", mp.nstr(d, 35))
    print("distance/sqrt(1-t) =", mp.nstr(scale, 35))
    print("branch 0 separation =", mp.nstr(
        abs(branches[0]-branches[1]), 20
    ))

    print("residuals =", [
        mp.nstr(abs(F(v, t*x0)), 8)
        for v in branches
    ])
