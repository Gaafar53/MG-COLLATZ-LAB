from mpmath import mp, zetazero, zeta, gamma, pi

mp.dps = 60

def xi(s):
    return mp.mpf('0.5')*s*(s-1)*pi**(-s/2)*gamma(s/2)*zeta(s)

def F(u,t):
    return abs(xi(mp.mpf('0.5')+u+1j*t))**2

print("MG ZERO NEIGHBORHOOD PROBE")

for n in range(1,6):
    gamma_n = mp.im(zetazero(n))
    print("\nZERO", n, "t =", mp.nstr(gamma_n,15))

    for dt in [
        mp.mpf('-0.01'),
        mp.mpf('-0.001'),
        mp.mpf('0'),
        mp.mpf('0.001'),
        mp.mpf('0.01')
    ]:
        t = gamma_n + dt
        center = F(0,t)

        for u in [mp.mpf('0.01'), mp.mpf('0.1'),
                  mp.mpf('0.5'), mp.mpf('1')]:
            side = F(u,t)
            gap = side-center

            print(
                "dt=%s u=%s gap=%s %s" % (
                    mp.nstr(dt,5),
                    mp.nstr(u,4),
                    mp.nstr(gap,12),
                    "NEGATIVE" if gap < 0 else "POSITIVE"
                )
            )
