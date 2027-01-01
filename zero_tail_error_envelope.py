import mpmath as mp

mp.mp.dps = 40

T = mp.mpf("25")
U = 2 * mp.pi

def positive_error_coefficient(T, H):
    b = T + H

    return (
        mp.log(b) / H**2
        + 2 * mp.quad(
            lambda u: mp.log(u)/(u-T)**3,
            [b, mp.inf]
        )
    )

def negative_error_coefficient(T, U):
    return (
        mp.log(U)/(T+U)**2
        + 2 * mp.quad(
            lambda u: mp.log(u)/(T+u)**3,
            [U, mp.inf]
        )
    )

print("ERROR ENVELOPE SENSITIVITY")
print("T =", T)

negative_B = negative_error_coefficient(T, U)

print("\nNegative-height coefficient:")
print(mp.nstr(negative_B, 18))

for H in [5, 10, 15, 20, 40, 80]:
    H = mp.mpf(H)
    positive_B = positive_error_coefficient(T, H)

    print("\nH =", H)
    print("Positive coefficient =", mp.nstr(positive_B, 18))

    for C in [1, 2, 5]:
        total_error = C * (positive_B + negative_B)
        print(
            "C =", C,
            "combined error envelope =",
            mp.nstr(total_error, 16)
        )

print("\nWARNING:")
print("C is hypothetical, not a certified constant.")
print("Low positive zeros must be treated separately.")
