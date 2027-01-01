import mpmath as mp

mp.mp.dps = 40

T = mp.mpf("25")
H = mp.mpf("10")
delta = mp.mpf("0.1")

# Illustrative ordinates, not certified zero data.
ordinates = [
    mp.mpf("14.1347251417"),
    mp.mpf("21.0220396388"),
    mp.mpf("25.0108575801"),
    mp.mpf("30.4248761259"),
    mp.mpf("32.9350615877"),
]

def contribution(lam):
    d = T-lam
    return -mp.re(1/(1j*d)**2)

rows = []

for lam in ordinates:
    distance = abs(lam-T)

    if delta < distance <= H:
        rows.append((lam, distance, contribution(lam)))

print("LOCAL CONTRIBUTION AUDIT")
print("T =", T, "H =", H, "delta =", delta)

total_abs_bound = mp.mpf("0")
signed_total = mp.mpf("0")

for lam, distance, value in rows:
    bound = 1/distance**2
    total_abs_bound += bound
    signed_total += value

    print("\nHeight:", mp.nstr(lam, 15))
    print("Distance:", mp.nstr(distance, 15))
    print("Signed contribution:", mp.nstr(value, 20))
    print("Absolute bound:", mp.nstr(bound, 20))

print("\nSIGNED TOTAL =", mp.nstr(signed_total, 20))
print("ABSOLUTE BOUND =", mp.nstr(total_abs_bound, 20))
print("BOUND GAP =", mp.nstr(total_abs_bound-abs(signed_total), 20))
print("\nWARNING: illustrative finite data only.")
