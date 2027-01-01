import mpmath as mp

mp.mp.dps = 30

def p(u, a):
    return 2*(u*u-a*a)/(u*u+a*a)**2

def contribution(T, a, gamma, h):
    f = lambda t: (
        p(t-gamma, a) + p(t+gamma, a)
    ) / ((t-T)**2+h*h)

    return mp.quad(f, [-mp.inf, 0, mp.inf])

a = mp.mpf("0.2")
gamma = mp.mpf("2")
h = mp.mpf("1")

print("T, contribution, sign")

for i in range(-40, 81):
    T = mp.mpf(i)/10
    value = contribution(T, a, gamma, h)

    sign = "POSITIVE" if value > 0 else (
        "NEGATIVE" if value < 0 else "ZERO"
    )

    print(
        mp.nstr(T, 5),
        mp.nstr(value, 12),
        sign
    )
