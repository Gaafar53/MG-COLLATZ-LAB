from mpmath import mp, zeta, gamma, pi

mp.dps = 40

def xi(s):
    return (
        mp.mpf('0.5') * s * (s-1)
        * pi**(-s/2)
        * gamma(s/2)
        * zeta(s)
    )

def f(sigma, t):
    return abs(xi(sigma + 1j*t))**2

print("MG GRAVITY CURVATURE TEST")
print("=========================")

for t in [5, 10, 12, 14, 14.1347251417346937904572519836,
          17, 20, 25, 30, 40, 50]:

    t = mp.mpf(str(t))

    curvature = mp.diff(
        lambda x: f(x, t),
        mp.mpf('0.5'),
        2
    )

    status = (
        "LOCAL MINIMUM" if curvature > 0
        else "LOCAL MAXIMUM" if curvature < 0
        else "DEGENERATE"
    )

    print(
        "t=%s curvature=%s %s"
        % (mp.nstr(t, 8),
           mp.nstr(curvature, 12),
           status)
    )
