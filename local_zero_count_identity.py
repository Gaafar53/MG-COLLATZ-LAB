import mpmath as mp

mp.mp.dps = 40

T = mp.mpf("25")
H = mp.mpf("10")
delta = mp.mpf("0.1")

# Illustrative positive zero ordinates only.
ordinates = [
    mp.mpf("14.1347251417"),
    mp.mpf("21.0220396388"),
    mp.mpf("25.0108575801"),
    mp.mpf("30.4248761259"),
    mp.mpf("32.9350615877"),
]

distances = sorted(
    x-T for x in ordinates
    if delta < x-T <= H
)

def M(v):
    return sum(1 for d in distances if d <= v)

direct = sum(1/d**2 for d in distances)

integral = mp.mpf("0")

# Exact integration of the step function M(v).
breaks = [delta] + distances + [H]

for left, right in zip(breaks[:-1], breaks[1:]):
    midpoint = (left+right)/2
    integral += M(midpoint)*(
        1/left**2 - 1/right**2
    )

stieltjes = M(H)/H**2 + integral

print("LOCAL ZERO COUNT IDENTITY")
print("T =", T, "H =", H, "delta =", delta)
print("Included distances =", distances)
print("Direct sum =", mp.nstr(direct, 25))
print("Stieltjes sum =", mp.nstr(stieltjes, 25))
print("Difference =", mp.nstr(direct-stieltjes, 8))
print("Count =", M(H))
print("WARNING: illustrative ordinates, not a zeta-zero certificate.")
