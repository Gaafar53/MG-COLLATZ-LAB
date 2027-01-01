from mpmath import mp, zeta, gamma, pi

mp.dps = 35

def xi(s):
    return (mp.mpf('0.5') * s * (s-1)
            * pi**(-s/2) * gamma(s/2) * zeta(s))

def F(u, t):
    return abs(xi(mp.mpf('0.5') + u + 1j*t))**2

print("MG COUNTEREXAMPLE HUNTER")
print("========================")

best = None
tested = 0
negative = 0

for ti in range(2, 101):
    t = mp.mpf(ti) / 2
    center = F(0, t)

    for ui in range(1, 41):
        u = mp.mpf(ui) / 20
        side = F(u, t)

        # Normalized difference, avoiding unstable ratios
        gap = (side - center) / (side + center)

        tested += 1

        if gap < 0:
            negative += 1

        if best is None or gap < best[0]:
            best = (gap, u, t, center, side)

print("\nTESTED:", tested)
print("NEGATIVE GAPS:", negative)

gap, u, t, center, side = best

print("\nSMALLEST GAP")
print("t =", mp.nstr(t, 12))
print("u =", mp.nstr(u, 12))
print("gap =", mp.nstr(gap, 15))
print("center =", mp.nstr(center, 15))
print("side =", mp.nstr(side, 15))

if negative:
    print("\nCOUNTEREXAMPLE FOUND")
else:
    print("\nNO COUNTEREXAMPLE IN TESTED GRID")

