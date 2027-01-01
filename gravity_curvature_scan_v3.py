from mpmath import mp, zeta, gamma, pi

mp.dps = 40

def xi(s):
    return (
        mp.mpf('0.5') * s * (s-1)
        * pi**(-s/2) * gamma(s/2) * zeta(s)
    )

def curvature(t):
    s = mp.mpf('0.5') + 1j*t

    # Taylor coefficients around s
    a = mp.taylor(xi, s, 2)

    x = a[0]
    xp = a[1]
    xpp = 2*a[2]

    return 2 * (
        abs(xp)**2
        + mp.re(xpp * mp.conj(x))
    )

positive = negative = zero = 0
minimum = maximum = None
min_t = max_t = None

print("MG CURVATURE SCAN V3", flush=True)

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

    if i % 10 == 0:
        print(
            f"PROGRESS {i}/1000",
            flush=True
        )

print("POSITIVE:", positive)
print("NEGATIVE:", negative)
print("ZERO:", zero)
print("MINIMUM:", mp.nstr(minimum, 15))
print("MINIMUM_T:", min_t)
print("MAXIMUM:", mp.nstr(maximum, 15))
print("MAXIMUM_T:", max_t)
