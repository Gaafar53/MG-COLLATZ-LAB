from mpmath import mp, zeta, gamma, pi

mp.dps = 40

def xi(s):
    return (mp.mpf('0.5') * s * (s-1)
            * pi**(-s/2) * gamma(s/2) * zeta(s))

def V(u, t):
    return abs(xi(mp.mpf('0.5') + u + 1j*t))**2

print("MG GLOBAL MINIMUM TEST")
print("======================")

for t0 in [5, 10, 12, 14, 17, 20, 25, 30, 40, 50]:
    t = mp.mpf(str(t0))
    center = V(0, t)

    values = []
    for i in range(-1000, 1001):
        u = mp.mpf(i) / 1000
        values.append((V(u, t), u))

    minimum, location = min(values)

    print(
        "t=%s center=%s minimum=%s at u=%s %s"
        % (
            t0,
            mp.nstr(center, 8),
            mp.nstr(minimum, 8),
            mp.nstr(location, 5),
            "CENTER MINIMUM" if location == 0 else "OFF-CENTER"
        )
    )
