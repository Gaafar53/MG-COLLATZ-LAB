import mpmath as mp

mp.mp.dps = 40

def far_tail_bound(gamma, H, shells):
    """
    shells: list of (distance_lower_bound, number_of_zeros)
    """
    total = mp.mpf("0")

    for distance, count in shells:
        d = mp.mpf(distance)
        total += mp.mpf(count) / d**2

    return total

gamma = mp.mpf("25")
H = mp.mpf("5")

# Illustrative shell counts only; not actual zeta zero data.
shells = [
    (5, 10),
    (10, 20),
    (20, 40),
    (40, 80),
    (80, 160),
]

bound = far_tail_bound(gamma, H, shells)

print("H =", H)
print("Illustrative far-tail bound =", mp.nstr(bound, 20))

for a0 in ["0.5", "0.1", "0.05", "0.01"]:
    a = mp.mpf(a0)
    threshold = (
        2/a**2
        - 2*(4*gamma**2-a**2)/(4*gamma**2+a**2)**2
    )
    print(
        "a =", a,
        "threshold =", mp.nstr(threshold, 15),
        "far bound < threshold:", bound < threshold
    )
