import mpmath as mp

mp.mp.dps = 70

def F(x, e):
    v = 1 + e*x
    e2 = e*e
    return (
        v**6
        + (e2-1)*v**4
        + (e2**2-10*e2-1)*v**2
        + (e2-1)*(e2+1)**2
    )

print("eps | x_lower | x_upper | width/a")

for e0 in ["0.1", "0.05", "0.02", "0.01", "0.005"]:
    e = mp.mpf(e0)

    # x is centered around -1 and +1
    xl = mp.findroot(lambda x: F(x,e), (-1.2,-0.8))
    xu = mp.findroot(lambda x: F(x,e), (0.8,1.2))

    print(
        e0,
        mp.nstr(xl,20),
        mp.nstr(xu,20),
        mp.nstr(xu-xl,20)
    )
