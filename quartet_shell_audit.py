import mpmath as mp

mp.mp.dps = 40

T = mp.mpf("25")

# Heights and real offsets are illustrative.
# Replace these with verified zero data before drawing conclusions.
zeros = [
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

def shell_index(distance):
    for i, (lo, hi) in enumerate(shells):
        if lo <= distance < hi:
            return i
    return None

values = [mp.mpf("0") for _ in shells]
counts = [0 for _ in shells]

for a, gamma in zeros:
    for lam in (gamma, -gamma):
        distance = abs(T-lam)
        i = shell_index(distance)

        if i is None:
            continue

        u = T-lam
        contribution = 2 * (
            (u*u-a*a)/(u*u+a*a)**2
        )

        values[i] += contribution
        counts[i] += 1

print("T =", T)
print("Illustrative finite-data audit")
print("Shell             Count       Contribution")

for (lo, hi), count, value in zip(shells, counts, values):
    print(
        f"[{lo}, {hi})".ljust(18),
        str(count).ljust(12),
        mp.nstr(value, 18)
    )

print("\nFinite-data total =", mp.nstr(sum(values), 20))
print("WARNING: this is not the infinite zero sum.")
