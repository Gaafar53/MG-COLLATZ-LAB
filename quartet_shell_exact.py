import mpmath as mp

mp.mp.dps = 40

T = mp.mpf("25")

# Illustrative data only.
quartets = [
    (mp.mpf("0.5"), mp.mpf("14")),
    (mp.mpf("1.0"), mp.mpf("21")),
    (mp.mpf("2.0"), mp.mpf("25")),
]

shells = [
    (0, 5),
    (5, 10),
    (10, 20),
    (20, 40),
    (40, mp.inf),
]

values = [mp.mpf("0") for _ in shells]
counts = [0 for _ in shells]

def f(u, a):
    return (u*u-a*a)/(u*u+a*a)**2

def quartet(T, a, gamma):
    # All four zeros: ±a ± i*gamma.
    return 2 * (f(T-gamma, a) + f(T+gamma, a))

for a, gamma in quartets:
    distances = [
        abs(T-gamma),
        abs(T+gamma),
    ]

    # The complete quartet contribution is assigned
    # to the shell of its nearest vertical distance.
    distance = min(distances)

    for i, (lo, hi) in enumerate(shells):
        if lo <= distance < hi:
            values[i] += quartet(T, a, gamma)
            counts[i] += 1
            break

print("T =", T)
print("Exact quartet-shell audit")
print("Shell             Count       Contribution")

for (lo, hi), count, value in zip(shells, counts, values):
    print(
        f"[{lo}, {hi})".ljust(18),
        str(count).ljust(12),
        mp.nstr(value, 18)
    )

print("\nTotal =", mp.nstr(sum(values), 20))

direct = mp.mpf("0")
for a, gamma in quartets:
    direct += quartet(T, a, gamma)

print("Direct total =", mp.nstr(direct, 20))
print("Consistency error =", mp.nstr(sum(values)-direct, 8))
print("WARNING: illustrative quartets, not actual zeta zeros.")
