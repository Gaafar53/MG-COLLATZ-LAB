import mpmath as mp

mp.mp.dps = 40

def kernel(t, a, gamma):
    def p(u):
        return 2*(u*u-a*a)/(u*u+a*a)**2
    return p(t-gamma) + p(t+gamma)

def numerical(a, gamma, T, h):
    f = lambda t: kernel(t,a,gamma)/((t-T)**2+h*h)
    return mp.quad(f, [-mp.inf, 0, mp.inf])

cases = [
    (0.2, 2.0, 0.0, 1.0),
    (0.2, 2.0, 2.0, 1.0),
    (0.2, 2.0, 4.0, 1.0),
    (0.5, 5.0, 5.0, 2.0),
]

for a,g,T,h in cases:
    value = numerical(
        mp.mpf(str(a)),
        mp.mpf(str(g)),
        mp.mpf(str(T)),
        mp.mpf(str(h))
    )
    print(f"a={a}, gamma={g}, T={T}, h={h}")
    print("weighted contribution =", mp.nstr(value, 20))
    print()
