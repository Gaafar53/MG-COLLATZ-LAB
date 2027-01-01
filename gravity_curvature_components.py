from mpmath import mp, zeta, gamma, pi

mp.dps = 40

def xi(s):
    return (
        mp.mpf('0.5') * s * (s-1)
        * pi**(-s/2) * gamma(s/2) * zeta(s)
    )

count_b_positive = 0
count_b_negative = 0
count_margin_positive = 0

worst_ratio = None
worst_t = None
worst_A = None
worst_B = None

print("MG CURVATURE COMPONENT ANALYSIS", flush=True)

for i in range(1001, 2001):
    t = mp.mpf(i) / 10
    s = mp.mpf('0.5') + 1j*t

    a = mp.taylor(xi, s, 2)

    x = a[0]
    xp = a[1]
    xpp = 2*a[2]

    A = abs(xp)**2
    B = mp.re(xpp * mp.conj(x))

    if A == 0:
        continue

    ratio = B / A
    margin = 1 + ratio

    if B > 0:
        count_b_positive += 1
    elif B < 0:
        count_b_negative += 1

    if margin > 0:
        count_margin_positive += 1

    if worst_ratio is None or ratio < worst_ratio:
        worst_ratio = ratio
        worst_t = t
        worst_A = A
        worst_B = B

    if i % 100 == 0:
        print("PROGRESS:", i, flush=True)

print("\nRESULTS")
print("B POSITIVE:", count_b_positive)
print("B NEGATIVE:", count_b_negative)
print("POSITIVE MARGIN:", count_margin_positive)
print("WORST T:", worst_t)
print("A:", mp.nstr(worst_A, 18))
print("B:", mp.nstr(worst_B, 18))
print("B/A:", mp.nstr(worst_ratio, 18))
print("1+B/A:", mp.nstr(1+worst_ratio, 18))
