import mpmath as mp

mp.mp.dps = 50

def C(a, d):
    return (d*d-a*a)/(d*d+a*a)**2

def Q(a, T, gamma):
    return 2*(C(a, T-gamma) + C(a, T+gamma))

print("VALID QUARTET SIGN BOUNDARY")
print("0 < a < 0.5")
print()

for a_text in ["0.01", "0.1", "0.25", "0.49"]:
    a = mp.mpf(a_text)

    # Search the neighborhood T = gamma + x.
    # This is an exploratory sign scan, not a proof.
    for gamma_text in ["5", "14", "25", "100"]:
        gamma = mp.mpf(gamma_text)

        values = []
        for k in range(-100, 101):
            x = mp.mpf(k)/100
            T = gamma+x
            if T > 0:
                values.append((x, Q(a, T, gamma)))

        minimum = min(values, key=lambda z: z[1])

        print(
            "a =", a,
            "gamma =", gamma,
            "minimum x =", mp.nstr(minimum[0], 12),
            "minimum Q =", mp.nstr(minimum[1], 18)
        )
    print()

