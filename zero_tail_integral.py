import mpmath as mp

mp.mp.dps = 40

T = mp.mpf("25")

def N_main(u):
    # Main term of the Riemann-von Mangoldt formula.
    return (
        u/(2*mp.pi)*mp.log(u/(2*mp.pi))
        - u/(2*mp.pi)
    )

def tail_estimate(T, H):
    lower = T + H

    boundary = -N_main(lower)/(H**2)

    integral = mp.quad(
        lambda u: 2*N_main(u)/(u-T)**3,
        [lower, mp.inf]
    )

    return boundary + integral

print("Approximate positive-height tail")
print("T =", T)

for H in [5, 10, 20, 40, 80, 160]:
    H = mp.mpf(H)
    result = tail_estimate(T, H)

    print(
        "H =", str(H).ljust(6),
        "tail =", mp.nstr(result, 18)
    )

print("\nWARNING:")
print("Main-term model only; not a rigorous upper bound.")
print("The Riemann-von Mangoldt error term is not included.")
