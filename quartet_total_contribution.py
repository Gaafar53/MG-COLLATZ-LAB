import mpmath as mp

mp.mp.dps = 40

def critical_pair(T, gamma):
    return (
        1/(T-gamma)**2
        + 1/(T+gamma)**2
    )

def off_line_quartet(T, a, gamma):
    u = T-gamma
    v = T+gamma

    return 2 * (
        (u*u-a*a)/(u*u+a*a)**2
        +
        (v*v-a*a)/(v*v+a*a)**2
    )

T = mp.mpf("30")

critical_zeros = [
    mp.mpf(x) for x in [
        "14.134725141734693790",
        "21.022039638771554993",
        "25.010857580145688763",
    ]
]

quartets = [
    (mp.mpf("0.5"), mp.mpf("14")),
    (mp.mpf("1.0"), mp.mpf("21")),
    (mp.mpf("2.0"), mp.mpf("25")),
]

on_line = sum(
    critical_pair(T, g)
    for g in critical_zeros
)

off_line = sum(
    off_line_quartet(T, a, g)
    for a, g in quartets
)

print("T =", T)
print("Critical-line contribution =", mp.nstr(on_line, 20))
print("Off-line quartet contribution =", mp.nstr(off_line, 20))
print("Combined contribution =", mp.nstr(on_line + off_line, 20))
