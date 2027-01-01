import mpmath as mp

mp.mp.dps = 40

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

def signed_pair(T, gamma):
    return -(
        1/(T-gamma)**2
        + 1/(T+gamma)**2
    )

for T0 in [15, 22, 30, 40, 50]:
    T = mp.mpf(T0)
    near = mp.mpf("0")
    far = mp.mpf("0")

    for gamma in zeros:
        term = signed_pair(T, gamma)

        if abs(gamma-T) <= 10:
            near += term
        else:
            far += term

    print(f"\nT={T0}")
    print("near signed =", mp.nstr(near, 14))
    print("far signed  =", mp.nstr(far, 14))
    print("total       =", mp.nstr(near+far, 14))
