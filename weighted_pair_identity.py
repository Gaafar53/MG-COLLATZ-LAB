import mpmath as mp

mp.mp.dps = 40

def P(u, a):
    return 2*(u*u-a*a)/(u*u+a*a)**2

def numerical(a, h):
    f = lambda u: P(u,a)/(u*u+h*h)
    return mp.quad(f, [-mp.inf, 0, mp.inf])

def exact(a, h):
    return -2*mp.pi/(h*(h+abs(a))**2)

for a, h in [
    (mp.mpf("0.2"), mp.mpf("1")),
    (mp.mpf("0.5"), mp.mpf("2")),
    (mp.mpf("1.0"), mp.mpf("0.5")),
    (mp.mpf("2.0"), mp.mpf("3")),
]:
    n = numerical(a,h)
    e = exact(a,h)
    print("a =", a, "h =", h)
    print("numerical =", mp.nstr(n,20))
    print("exact     =", mp.nstr(e,20))
    print("error     =", mp.nstr(abs(n-e),5))
    print()
