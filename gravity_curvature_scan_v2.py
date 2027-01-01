from mpmath import mp, zeta, gamma, pi

mp.dps = 60

def xi(s):
    return (
        mp.mpf('0.5') * s * (s-1)
        * pi**(-s/2) * gamma(s/2) * zeta(s)
    )

def curvature(t):
    s = mp.mpf('0.5') + 1j*t

    x = xi(s)
    xp = mp.diff(xi, s)
    xpp = mp.diff(xi, s, 2)

    return 2 * (
        abs(xp)**2
        + mp.re(xpp * mp.conj(x))
    )

positive = 0
negative = 0
zero = 0
minimum = None
maximum = None
min_t = None
max_t = None

print("MG CURVATURE SCAN V2")

for i in range(1, 1001):
    t = mp.mpf(i) / 10
    k = curvature(t)

    if k > 0:
        positive += 1
    elif k < 0:
        negative += 1
    else:
        zero += 1

    if minimum is None or k < minimum:
        minimum, min_t = k, t

    if maximum is None or k > maximum:
        maximum, max_t = k, t

print("POSITIVE:", positive)
print("NEGATIVE:", negative)
print("ZERO:", zero)
print("MINIMUM:", mp.nstr(minimum, 18))
print("MINIMUM_T:", min_t)
print("MAXIMUM:", mp.nstr(maximum, 18))
print("MAXIMUM_T:", max_t)
