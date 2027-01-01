import mpmath as mp
from itertools import combinations

mp.mp.dps = 80

x0 = mp.mpc(
    "-0.210483301504542396458202178555113851465813686518270733637920708014324754671",
    "-0.468464175764711386957684961144251839843044380779202146927964373416794298033"
)

v0 = mp.mpc(
    "-0.126895096288150978042852006476129448050962758383167793082318435875011310851",
    "-0.672051802179241396685283719169145114710993902691089774184693760361560980947"
)

vs = mp.mpc(
    "1.4289456563389602602224535728005739",
    "1.1468958316553614135019958397898324"
)

def F(v, x):
    return (
        v**3 +(x*x-1)*v**2
        +(x**4-10*x*x-1)*v
        +(1-x*x)*(1+x*x)**2
    )

def roots(x):
    c = [
        mp.mpf(1),
        x*x-1,
        x**4-10*x*x-1,
        (1-x*x)*(1+x*x)**2
    ]
    return mp.polyroots(c, maxsteps=5000, error=False)

for t in map(mp.mpf, [
    "0.9", "0.99", "0.999",
    "0.9999", "0.99999"
]):
    x = t*x0
    rr = roots(x)

    print("\nt =", mp.nstr(t, 8))

    for i, v in enumerate(rr):
        print(
            "root", i,
            "=", mp.nstr(v, 30),
            "|v-v0| =", mp.nstr(abs(v-v0), 12),
            "|v-vs| =", mp.nstr(abs(v-vs), 12),
            "residual =", mp.nstr(abs(F(v,x)), 5)
        )

    pairs = [
        (abs(rr[i]-rr[j]), i, j)
        for i,j in combinations(range(3),2)
    ]

    d,i,j = min(pairs)
    print("MINIMUM PAIR:", i, j)
    print("MINIMUM DISTANCE:", mp.nstr(d, 30))
    print(
        "SCALED DISTANCE:",
        mp.nstr(d/mp.sqrt(1-t), 30)
    )
