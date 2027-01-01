from mpmath import mp, zeta, gamma, pi

mp.dps = 50

def xi(s):
    return (mp.mpf('0.5') * s * (s-1)
            * pi**(-s/2) * gamma(s/2) * zeta(s))

def F(u, t):
    return abs(xi(mp.mpf('0.5') + u + 1j*t))**2

print("MG EXTENDED GRAVITY TEST")

for t0 in [5, 10, 14.1347251417, 17, 25, 40]:
    t = mp.mpf(str(t0))

    center = F(0, t)
    print("\nt =", t0)
    print("center =", mp.nstr(center, 12))

    for u0 in ['0.25', '0.5', '1', '2', '5', '10']:
        u = mp.mpf(u0)
        ratio = F(u, t) / center if center != 0 else mp.inf

        print(
            "u =", u0,
            "ratio =", mp.nstr(ratio, 12)
        )
