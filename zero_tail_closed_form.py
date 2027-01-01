import mpmath as mp

mp.mp.dps = 40

T = mp.mpf("25")
U = 2 * mp.pi

def positive_closed(T, H):
    return (
        2*mp.log(T+H)/H**2
        + 1/(T*H)
        - mp.log(1+T/H)/T**2
    )

def positive_integral(T, H):
    b = T+H
    return (
        mp.log(b)/H**2
        + 2*mp.quad(
            lambda u: mp.log(u)/(u-T)**3,
            [b, mp.inf]
        )
    )

def negative_closed(T, U):
    return (
        2*mp.log(U)/(T+U)**2
        + mp.log(1+T/U)/T**2
        - 1/(T*(T+U))
    )

def negative_integral(T, U):
    return (
        mp.log(U)/(T+U)**2
        + 2*mp.quad(
            lambda u: mp.log(u)/(T+u)**3,
            [U, mp.inf]
        )
    )

print("CLOSED FORM VERIFICATION")

for H in [5, 10, 20, 40, 80, 160]:
    H = mp.mpf(H)

    a = positive_closed(T, H)
    b = positive_integral(T, H)

    print("\nH =", H)
    print("Positive closed  =", mp.nstr(a, 20))
    print("Positive integral=", mp.nstr(b, 20))
    print("Difference       =", mp.nstr(a-b, 8))

a = negative_closed(T, U)
b = negative_integral(T, U)

print("\nNegative-height check")
print("Closed   =", mp.nstr(a, 20))
print("Integral =", mp.nstr(b, 20))
print("Difference =", mp.nstr(a-b, 8))
