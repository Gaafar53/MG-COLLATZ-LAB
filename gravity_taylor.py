from mpmath import mp, zetazero, zeta, gamma, pi

mp.dps = 70

def xi(s):
    return mp.mpf('0.5')*s*(s-1)*pi**(-s/2)*gamma(s/2)*zeta(s)

print("MG TAYLOR LAW TEST")
print("==================")

for n in range(1, 6):
    rho = zetazero(n)
    derivative = mp.diff(xi, rho)
    expected = abs(derivative)**2

    print("\nZERO:", n)
    print("EXPECTED:", mp.nstr(expected, 18))

    for u0 in ['0.01', '0.001', '0.0001', '0.00001']:
        u = mp.mpf(u0)
        measured = abs(xi(rho+u))**2 / u**2

        error = abs(measured-expected)/expected

        print(
            "u=%s measured=%s relative_error=%s" %
            (u0, mp.nstr(measured, 18),
             mp.nstr(error, 8))
        )
