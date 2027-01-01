from mpmath import mp, zeta, gamma, pi

mp.dps = 40

def xi(s):
    return (
        mp.mpf('0.5') * s * (s-1)
        * pi**(-s/2) * gamma(s/2) * zeta(s)
    )

print("MG LOG DERIVATIVE IDENTITY")

for t0 in [1, 5, 10, 10.8, 14.1347251417347,
           20, 30, 50, 75, 100]:

    s = mp.mpf('0.5') + 1j*mp.mpf(str(t0))

    a = mp.taylor(xi, s, 2)
    x, xp = a[0], a[1]
    xpp = 2*a[2]

    if abs(x) < mp.mpf('1e-30'):
        print("SKIP NEAR ZERO:", t0)
        continue

    K1 = 2*(abs(xp)**2 + mp.re(xpp*x.conjugate()))

    L = abs(xp/x)**2 + mp.re(xpp/x)
    K2 = 2*abs(x)**2*L

    err = abs(K1-K2)/(abs(K1)+mp.mpf('1e-100'))

    print(
        "t =", t0,
        "K =", mp.nstr(K1, 12),
        "LOG_TERM =", mp.nstr(L, 12),
        "ERROR =", mp.nstr(err, 5)
    )
