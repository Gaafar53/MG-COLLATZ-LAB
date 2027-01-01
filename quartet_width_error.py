import mpmath as mp

mp.mp.dps = 60

def P(y, a, g):
    A = a*a
    z = g*g
    return (
        y**3 +(A-z)*y**2
        +(A**2-10*A*z-z**2)*y
        -A**3-A**2*z+Az2(A,z)
    )

def Az2(A, z):
    return -A**3-A**2*z+A*z**2+z**3

def roots(a, g):
    y1 = mp.findroot(
        lambda y: P(y,a,g),
        ((g-a)**2, g*g)
    )
    y2 = mp.findroot(
        lambda y: P(y,a,g),
        (g*g, (g+a)**2+1)
    )
    return mp.sqrt(y1), mp.sqrt(y2)

print("WIDTH ERROR SCALING")

for a_text in ["0.1", "0.25", "0.49"]:
    a = mp.mpf(a_text)
    print("\na =", a)

    for g_text in ["5", "10", "25", "50", "100", "200"]:
        g = mp.mpf(g_text)
        lo, hi = roots(a,g)

        width = hi-lo
        error = width-2*a

        print(
            "gamma =", g,
            "width =", mp.nstr(width,18),
            "error =", mp.nstr(error,12),
            "gamma*error/a^2 =", mp.nstr(g*error/a**2,12)
        )
