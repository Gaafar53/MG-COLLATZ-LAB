import mpmath as mp

mp.mp.dps = 40

T = mp.mpf("25")
H = mp.mpf("10")
delta = mp.mpf("0.1")

ordinates = [
    mp.mpf("14.1347251417"),
    mp.mpf("21.0220396388"),
    mp.mpf("25.0108575801"),
    mp.mpf("30.4248761259"),
    mp.mpf("32.9350615877"),
]

def audit(side):
    if side == "plus":
        distances = sorted(
            x-T for x in ordinates
            if delta < x-T <= H
        )
    else:
        distances = sorted(
            T-x for x in ordinates
            if delta < T-x <= H
        )

    def M(v):
        return sum(1 for d in distances if d <= v)

    direct = sum(1/d**2 for d in distances)

    breaks = [delta] + distances + [H]
    integral = mp.mpf("0")

    for left, right in zip(breaks[:-1], breaks[1:]):
        midpoint = (left+right)/2
        integral += M(midpoint) * (
            1/left**2 - 1/right**2
        )

    result = M(H)/H**2 + integral

    print("\nSIDE:", side)
    print("Distances:", distances)
    print("Count:", M(H))
    print("Direct:", mp.nstr(direct, 25))
    print("Stieltjes:", mp.nstr(result, 25))
    print("Difference:", mp.nstr(direct-result, 8))

audit("minus")
audit("plus")

print("\nWARNING: illustrative finite data only.")
