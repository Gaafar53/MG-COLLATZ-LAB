import mpmath as mp

mp.mp.dps = 40

# First known positive zero ordinates, for numerical exploration.
zeros = [
    mp.mpf(x) for x in [
        "14.134725141734693790",
        "21.022039638771554993",
        "25.010857580145688763",
        "30.424876125859513210",
        "32.935061587739189691",
        "37.586178158825671257",
        "40.918719012147495187",
        "43.327073280914999519",
        "48.005150881167159727",
        "49.773832477672302181",
    ]
]

def contribution(T, gamma):
    # Critical-line pair: beta=1/2
    u = T-gamma
    return 2*(u*u)/(u*u)**2 if u != 0 else mp.inf

def paired_contribution(T, gamma):
    # The two ordinates +gamma and -gamma.
    return (
        1/(T-gamma)**2
        + 1/(T+gamma)**2
    )

for T in [15, 22, 30, 40, 50]:
    near = mp.mpf("0")
    far = mp.mpf("0")

    for gamma in zeros:
        term = paired_contribution(mp.mpf(T), gamma)
        if abs(gamma-T) <= 10:
            near += term
        else:
            far += term

    print(f"\nT={T}")
    print("near absolute sum =", mp.nstr(near, 12))
    print("far absolute sum  =", mp.nstr(far, 12))
