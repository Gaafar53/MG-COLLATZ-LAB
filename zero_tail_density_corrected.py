import mpmath as mp

mp.mp.dps = 40

T = mp.mpf("25")
u0 = 2 * mp.pi

def density(u):
    return mp.log(u / (2*mp.pi)) / (2*mp.pi)

def low_tail(T, H):
    b = T-H
    if b <= u0:
        return mp.mpf("0")

    return mp.quad(
        lambda u: density(u)/(T-u)**2,
        [u0, b]
    )

def high_tail(T, H):
    b = T+H

    return mp.quad(
        lambda u: density(u)/(u-T)**2,
        [b, mp.inf]
    )

def negative_height_tail(T):
    return mp.quad(
        lambda u: density(u)/(T+u)**2,
        [u0, mp.inf]
    )

print("Corrected continuous-density model")
print("T =", T)

for H in [5, 10, 15, 20]:
    H = mp.mpf(H)

    low = low_tail(T, H)
    high = high_tail(T, H)
    negative = negative_height_tail(T)

    print("\nH =", H)
    print("Low positive  =", mp.nstr(low, 18))
    print("High positive =", mp.nstr(high, 18))
    print("Negative      =", mp.nstr(negative, 18))
    print("Total         =", mp.nstr(low+high+negative, 18))

print("\nWARNING: continuous density approximation only.")
print("Not an actual zero sum or rigorous upper bound.")
