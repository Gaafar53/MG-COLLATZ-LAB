import mpmath as mp

mp.mp.dps = 40

T = mp.mpf("25")
H = mp.mpf("10")
delta = mp.mpf("0.1")

ordinates = [
    mp.mpf("21.0220396388"),
    mp.mpf("30.4248761259"),
    mp.mpf("32.9350615877"),
]

def contribution(a, lam):
    d = T-lam
    return (d*d-a*a)/(d*d+a*a)**2

for a_text in ["0", "0.5", "1", "2", "4", "6"]:
    a = mp.mpf(a_text)
    signed = mp.mpf("0")
    absolute = mp.mpf("0")

    print("\na =", a)

    for lam in ordinates:
        d = abs(T-lam)
        if delta < d <= H:
            c = contribution(a, lam)
            signed += c
            absolute += abs(c)

            print(
                "lambda =", mp.nstr(lam, 12),
                "C =", mp.nstr(c, 16)
            )

    print("SIGNED =", mp.nstr(signed, 18))
    print("ABSOLUTE =", mp.nstr(absolute, 18))
    print("GAP =", mp.nstr(absolute-abs(signed), 18))

print("\nWARNING: hypothetical horizontal shifts, not actual zeta zeros.")
