from mpmath import mp, zeta, gamma, pi

mp.dps = 50

def xi(s):
    return (
        mp.mpf('0.5') * s * (s-1)
        * pi**(-s/2) * gamma(s/2) * zeta(s)
    )

worst = None

print("MG CURVATURE ZOOM AROUND t=10.8")

for i in range(-1000, 1001):
    t = mp.mpf('10.8') + mp.mpf(i)/10000
    s = mp.mpf('0.5') + 1j*t

    a = mp.taylor(xi, s, 2)

    x, xp = a[0], a[1]
    xpp = 2*a[2]

    A = abs(xp)**2
    B = mp.re(xpp * mp.conj(x))

    if A == 0:
        continue

    margin = 1 + B/A

    if worst is None or margin < worst[0]:
        worst = (margin, t, A, B)

print("MINIMUM MARGIN:", mp.nstr(worst[0], 20))
print("AT T:", mp.nstr(worst[1], 20))
print("A:", mp.nstr(worst[2], 20))
print("B:", mp.nstr(worst[3], 20))
