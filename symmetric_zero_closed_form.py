import mpmath as mp

mp.mp.dps = 40

def p(u, a):
    return 2*(u*u-a*a)/(u*u+a*a)**2

def numerical(a, gamma, T, h):
    f = lambda t: (
        p(t-gamma, a) + p(t+gamma, a)
    ) / ((t-T)**2+h*h)
    return mp.quad(f, [-mp.inf, 0, mp.inf])

def F(a, x, T, h):
    d = T-x
    c = a+h
    return (
        -2*mp.pi/h
        * (c*c-d*d)
        / (c*c+d*d)**2
    )

def exact(a, gamma, T, h):
    return F(a,gamma,T,h) + F(a,-gamma,T,h)

cases = [
    ("0.2","2","0","1"),
    ("0.2","2","2","1"),
    ("0.2","2","4","1"),
    ("0.5","5","5","2"),
]

for values in cases:
    a,g,T,h = map(mp.mpf, values)
    n = numerical(a,g,T,h)
    e = exact(a,g,T,h)
    print("parameters:", values)
    print("numerical:", mp.nstr(n,20))
    print("closed:   ", mp.nstr(e,20))
    print("error:    ", mp.nstr(abs(n-e),8))
    print()
