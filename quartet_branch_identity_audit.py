import mpmath as mp
from itertools import permutations

mp.mp.dps = 60

x0 = mp.mpc(
    "-0.210483301504542396458202178555113851465813686518270733637920708014324754671",
    "-0.468464175764711386957684961144251839843044380779202146927964373416794298033"
)

def roots_at(x):
    coeff = [
        mp.mpf(1),
        x*x - 1,
        x**4 - 10*x*x - 1,
        (1-x*x)*(1+x*x)**2
    ]
    return mp.polyroots(
        coeff, maxsteps=2000, error=False
    )

def F(v, x):
    return (
        v**3 +(x*x-1)*v**2
        +(x**4-10*x*x-1)*v
        +(1-x*x)*(1+x*x)**2
    )

# ابدأ عند x صغير، حيث يمكن تمييز الفرعين القريبين من 1
t_start = mp.mpf("0.0001")
x_start = t_start*x0
initial = roots_at(x_start)

near_one = sorted(initial, key=lambda z: abs(z-1))[:2]
third = min(initial, key=lambda z: abs(z+1))

# التمييز بين فرعي العرض بواسطة (v-1)/x ≈ ±2
near_one.sort(key=lambda z: mp.re((z-1)/x_start))

branches = [near_one[0], near_one[1], third]

print("INITIAL BRANCHES")
for i, v in enumerate(branches):
    print(i, mp.nstr(v, 18))

# تتبع مستمر، مع تصغير الخطوة قرب نقطة التصادم
steps = 3000
for k in range(1, steps+1):
    t = t_start + (1-t_start)*mp.mpf(k)/steps
    x = t*x0
    candidates = roots_at(x)

    best = min(
        permutations(candidates),
        key=lambda perm: sum(
            abs(perm[i]-branches[i]) for i in range(3)
        )
    )
    branches = list(best)

print("\nNEAR-ENDPOINT BRANCHES")
for i, v in enumerate(branches):
    print(f"branch {i} =", mp.nstr(v, 35))
    print("|F| =", mp.nstr(abs(F(v, x0)), 12))

print("\nPAIR DISTANCES")
for i in range(3):
    for j in range(i+1, 3):
        print(
            f"distance({i},{j}) =",
            mp.nstr(abs(branches[i]-branches[j]), 30)
        )

print("\nINTERPRETATION")
print("Branches 0 and 1 started near v=1.")
print("Branch 2 started near v=-1.")
