import mpmath as mp

mp.mp.dps = 40

T = mp.mpf("25")

def N_main(u):
    if u <= 2*mp.pi:
        return mp.mpf("0")
    return (
        u/(2*mp.pi)*mp.log(u/(2*mp.pi))
        - u/(2*mp.pi)
    )

def low_tail(T, H):
    b = T-H
    if b <= 0:
        return mp.mpf("0")

    return (
        N_main(b)/H**2
        - 2*mp.quad(
            lambda u: N_main(u)/(T-u)**3,
            [2*mp.pi, b]
        )
    )

def high_tail(T, H):
    b = T+H

    return (
        -N_main(b)/H**2
        + 2*mp.quad(
            lambda u: N_main(u)/(u-T)**3,
            [b, mp.inf]
        )
    )

def negative_height_tail(T):
    return mp.quad(
        lambda u: 2*N_main(u)/(T+u)**3,
        [2*mp.pi, mp.inf]
    )

print("Three-region tail model")
print("T =", T)

for H in [5, 10, 15, 20]:
    H = mp.mpf(H)

    low = low_tail(T, H)
    high = high_tail(T, H)
    negative = negative_height_tail(T)

    print("\nH =", H)
    print("Low positive heights  =", mp.nstr(low, 16))
    print("High positive heights =", mp.nstr(high, 16))
    print("Negative heights      =", mp.nstr(negative, 16))
    print("Model total           =", mp.nstr(low+high+negative, 16))

print("\nWARNING: Main-term density model only.")
print("Not a rigorous bound for the zeta zero sum.")
