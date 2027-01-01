from mpmath import mp, zeta, gamma, pi

mp.dps = 35

def xi(s):
    return (
        mp.mpf('0.5') * s * (s-1)
        * pi**(-s/2) * gamma(s/2) * zeta(s)
    )

worst = None

print("MG CURVATURE ZOOM FAST", flush=True)

for i in range(-10, 11):
    t = mp.mpf('10.8') + mp.mpf(i)/1000
    s = mp.mpf('0.5') + 1j*t

    a = mp.taylor(xi, s, 2)

    x, xp = a[0], a[1]
    xpp = 2*a[2]

    A = abs(xp)**2
    B = mp.re(xpp * mp.conj(x))
    margin = 1 + B/A

    print(
        "t =", mp.nstr(t, 8),
        "margin =", mp.nstr(margin, 14),
        flush=True
    )

    if worst is None or margin < worst[0]:
        worst = (margin, t)

print("\nMINIMUM MARGIN:", mp.nstr(worst[0], 18))
print("AT T:", mp.nstr(worst[1], 18))
