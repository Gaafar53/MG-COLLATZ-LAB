import mpmath as mp

mp.mp.dps = 40

def quartet_at_center(a, gamma):
    return (
        -2/a**2
        + 2*(4*gamma**2-a**2)/(4*gamma**2+a**2)**2
    )

gamma = mp.mpf("25")

print("gamma =", gamma)
print("a       quartet       required R threshold")

for a0 in ["0.5", "0.1", "0.05", "0.01", "0.005", "0.001"]:
    a = mp.mpf(a0)
    q = quartet_at_center(a, gamma)

    # L(gamma) < 0 exactly when R(gamma) < -q
    threshold = -q

    print(
        mp.nstr(a, 8),
        mp.nstr(q, 18),
        mp.nstr(threshold, 18)
    )
