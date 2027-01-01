from mpmath import mp, zeta, gamma, pi

mp.dps = 60

def xi(s):
    return mp.mpf('0.5')*s*(s-1)*pi**(-s/2)*gamma(s/2)*zeta(s)

print("MG CURVATURE IDENTITY TEST")

for t0 in [1, 5, 10, 14.1347251417347,
           20, 30, 50, 75, 100]:

    s = mp.mpf('0.5') + 1j*mp.mpf(str(t0))

    x = xi(s)
    xp = mp.diff(xi, s)
    xpp = mp.diff(xi, s, 2)

    direct = mp.diff(
        lambda a: abs(xi(a+1j*t0))**2,
        mp.mpf('0.5'), 2
    )

    formula = 2*(abs(xp)**2+(xpp*x.conjugate()).real)

    error = abs(direct-formula)/(abs(direct)+mp.mpf('1e-100'))

    print(
        "t=%s K=%s identity_error=%s" %
        (t0, mp.nstr(direct,12), mp.nstr(error,8))
    )
