import mpmath as mp

mp.mp.dps = 40

def critical_pair(T, gamma):
    return 1/(T-gamma)**2 + 1/(T+gamma)**2

def off_line_quartet(T, a, gamma):
    u = T-gamma
    v = T+gamma

    return 2 * (
        (u*u-a*a)/(u*u+a*a)**2
        +
        (v*v-a*a)/(v*v+a*a)**2
    )

T = mp.mpf("25")

critical = sum(
    critical_pair(T, g)
    for g in [mp.mpf("14"), mp.mpf("21")]
)

quartet = off_line_quartet(
    T, mp.mpf("2"), mp.mpf("25")
)

print("Critical contribution:", mp.nstr(critical, 20))
print("Negative quartet:", mp.nstr(quartet, 20))
print("Combined:", mp.nstr(critical + quartet, 20))
print("Universal lower bound:", mp.nstr(-4/mp.mpf("2")**2, 20))
