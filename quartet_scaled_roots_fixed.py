import mpmath as mp

mp.mp.dps = 70

def F(x, e):
    v = 1 + e*x
    e2 = e*e
    return (
        v**6
        + (e2-1)*v**4
        + (e2**2-10*e2-1)*v**2
        + (1-e2)*(1+e2)**2
    )

def bisect_root(e, left, right):
    left = mp.mpf(left)
    right = mp.mpf(right)
    fl = F(left, e)
    fr = F(right, e)

    if fl*fr >= 0:
        raise ValueError("Bracket does not contain a sign change")

    for _ in range(250):
        mid = (left+right)/2
        fm = F(mid, e)

        if fm == 0:
            return mid

        if fl*fm < 0:
            right = mid
            fr = fm
        else:
            left = mid
            fl = fm

    return (left+right)/2

print("eps | x_lower | x_upper | width/a")

for e0 in ["0.1", "0.05", "0.02", "0.01", "0.005"]:
    e = mp.mpf(e0)

    xl = bisect_root(e, "-1.2", "-0.8")
    xu = bisect_root(e, "0.8", "1.2")

    print(
        e0,
        mp.nstr(xl, 20),
        mp.nstr(xu, 20),
        mp.nstr(xu-xl, 20)
    )
