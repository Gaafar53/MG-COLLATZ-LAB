import mpmath as mp

mp.mp.dps = 80

def F(v, x):
    return (
        v**3
        +(x*x-1)*v**2
        +(x**4-10*x*x-1)*v
        +(1-x*x)*(1+x*x)**2
    )

def roots_u(x):
    v1 = mp.findroot(
        lambda v: F(v,x),
        ((1-x)**2, 1)
    )
    v2 = mp.findroot(
        lambda v: F(v,x),
        (1, (1+x)**2+1)
    )
    return mp.sqrt(v1), mp.sqrt(v2)

print("DIMENSIONLESS QUARTET AUDIT")

for x_text in ["0.001", "0.002", "0.005", "0.01", "0.02"]:
    x = mp.mpf(x_text)
    lo, hi = roots_u(x)

    normalized_width = (hi-lo)/x

    expansion = (
        2
        -mp.mpf(5)/4*x**2
        +mp.mpf(71)/64*x**4
        +mp.mpf(1099)/512*x**6
        -mp.mpf(211157)/16384*x**8
    )

    print(
        "x =", x,
        "W/a =", mp.nstr(normalized_width, 25),
        "residual =", mp.nstr(
            normalized_width-expansion, 12
        )
    )
