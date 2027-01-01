import mpmath as mp

mp.mp.dps = 40

T = mp.mpf("25")

gammas = [
    mp.mpf("21.0220396388"),
    mp.mpf("30.4248761259"),
    mp.mpf("32.9350615877"),
]

def C(a, d):
    return (d*d-a*a)/(d*d+a*a)**2

def quartet(a, gamma):
    return 2 * (
        C(a, T-gamma)
        + C(a, T+gamma)
    )

print("VALID OFF-LINE QUARTET AUDIT")
print("Critical strip: 0 < a < 0.5")

for a_text in ["0.01", "0.1", "0.25", "0.49"]:
    a = mp.mpf(a_text)
    total = mp.mpf("0")

    print("\na =", a)

    for gamma in gammas:
        q = quartet(a, gamma)
        total += q

        print(
            "gamma =", mp.nstr(gamma, 12),
            "quartet =", mp.nstr(q, 20)
        )

    print("TOTAL =", mp.nstr(total, 20))

print("\nWARNING: hypothetical quartets, not actual zeta zeros.")
