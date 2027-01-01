import sympy as sp
import mpmath as mp

mp.mp.dps = 60

x0 = mp.mpc(
    "-0.2104833015045423964582021785551138514658",
    "-0.468464175764711386957684961144251839843"
)

def F(v, x):
    return (
        v**3
        +(x**2-1)*v**2
        +(x**4-10*x**2-1)*v
        +(1-x**2)*(1+x**2)**2
    )

def roots_at(x):
    coeff = [
        mp.mpf(1),
        x*x-1,
        x**4-10*x*x-1,
        (1-x*x)*(1+x*x)**2
    ]
    return list(mp.polyroots(coeff, maxsteps=500, error=False))

def match_roots(previous, current):
    # جميع التباديل الممكنة ونختار أقل انتقال كلي
    import itertools
    best = min(
        itertools.permutations(current),
        key=lambda p: sum(abs(previous[i]-p[i]) for i in range(3))
    )
    return list(best)

# بداية صغيرة: فرعان قرب 1 وفرع قرب -1
eps = mp.mpf("0.0001")
x_start = eps*x0

r = roots_at(x_start)

# تحديد الفرعين المنطلقين من الجذر المزدوج v=1
r.sort(key=lambda z: abs(z-1))
branches = [r[0], r[1], r[2]]

print("INITIAL ROOTS")
for i,z in enumerate(branches):
    print(i, mp.nstr(z, 25))

print("\nCONTINUATION")

for k in range(1, 1001):
    t = mp.mpf(k)/1000
    x = t*x0
    current = roots_at(x)
    branches = match_roots(branches, current)

    if k in (100, 500, 900, 990, 999, 1000):
        print("\nt =", mp.nstr(t, 6))
        for i,z in enumerate(branches):
            print("branch", i, mp.nstr(z, 25))
        print("d(0,1) =", mp.nstr(abs(branches[0]-branches[1]), 18))
        print("d(0,2) =", mp.nstr(abs(branches[0]-branches[2]), 18))
        print("d(1,2) =", mp.nstr(abs(branches[1]-branches[2]), 18))
