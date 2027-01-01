import mpmath as mp

mp.mp.dps = 90

names = ["C", "D", "E", "G", "H", "J", "K", "L", "M"]
coeffs_q = [
    mp.mpc("1.2130467253980309630949343075438959", "-1.2946728097069851361090027127575166"), # C
    mp.mpc("1.599524575733002724335731091940095", "0.44193784824955701367821517592334107"),   # D
    mp.mpc("0.53354467502682369003024920387679044", "0.57495195956781812974752663389644683"), # E
    mp.mpc("-0.14984894267720239552599491220294868", "0.40801544235255717032711270469797085"),# G
    mp.mpc("-0.219010413375116821059952926590775", "-0.57787872349234084889669066320863328"), # H
    mp.mpc("0.17354952921983081333482552243653261", "0.51837230287202908316463672004097821"),  # J
    mp.mpc("-0.35970321236494144240126804925243374", "-0.72243345363614781798265844362591219"),# K
    mp.mpc("0.41893904290520765230236892172683703", "0.61342665794340183788549249431315319"),  # L
    mp.mpc("-0.65742505331464372857840010554709906", "-0.67991545790594042432532932643027947"),# M
]

def wrap_pi(angle):
    return (angle + mp.pi) % (2 * mp.pi) - mp.pi

def safe_polyroots(coeffs_asc):
    # إزالة الأصفار الطرفية إن وُجدت لتفادي الجذور غير المحددة في polyroots
    trimmed = list(coeffs_asc)
    while len(trimmed) > 1 and abs(trimmed[-1]) == 0:
        trimmed.pop()
    if len(trimmed) <= 1:
        return []
    return mp.polyroots(list(reversed(trimmed)))

print("=== Per-coefficient modulus & phase ===")
for name, c in zip(names, coeffs_q):
    r = abs(c)
    ang = mp.arg(c)
    deg = ang * 180 / mp.pi
    print(f"{name}: |c|={mp.nstr(r, 7):>10}  arg={mp.nstr(ang, 6):>10} rad  ({mp.nstr(deg, 6):>9} deg)")

print("\n=== Consecutive ratios c[i+1]/c[i], radius estimates & phase steps ===")
prev_step_ang = None
ratios = []
for i in range(len(coeffs_q) - 1):
    c_prev, c_curr = coeffs_q[i], coeffs_q[i + 1]
    ratio = c_curr / c_prev
    ratios.append(ratio)

    ratio_R = abs(c_prev / c_curr)
    root_R = abs(c_curr) ** (-mp.mpf(1) / (i + 2))
    step_ang = mp.arg(ratio)
    step_deg = step_ang * 180 / mp.pi

    d_ang_str = "   n/a   "
    if prev_step_ang is not None:
        d_ang = wrap_pi(step_ang - prev_step_ang)
        d_ang_str = f"{mp.nstr(d_ang * 180 / mp.pi, 6):>7} deg"
    prev_step_ang = step_ang

    print(
        f"{names[i]}->{names[i+1]}: "
        f"|ratio|={mp.nstr(abs(ratio), 6):>8}  "
        f"ratio_R={mp.nstr(ratio_R, 6):>8}  "
        f"root_R={mp.nstr(root_R, 6):>8}  "
        f"arg(ratio)={mp.nstr(step_deg, 6):>8} deg  "
        f"d_arg={d_ang_str}"
    )

print("\n=== Ratio-of-ratios (Dingle / stability check) ===")
for i in range(len(ratios) - 1):
    rr = ratios[i + 1] / ratios[i]
    print(
        f"({names[i+2]}/{names[i+1]}) / ({names[i+1]}/{names[i]}): "
        f"|rr|={mp.nstr(abs(rr), 6):>8}  arg={mp.nstr(mp.arg(rr) * 180 / mp.pi, 6):>8} deg"
    )

print("\n=== Padé approximants: poles vs. numerator zeros (Froissart check) ===")
series = [mp.mpc(0)] + coeffs_q
orders = [(4, 4), (3, 4), (4, 3), (3, 3)]
doublet_tol = mp.mpf("1e-2")

for m, n in orders:
    p_poly, q_poly = mp.pade(series, m, n)
    poles = sorted(safe_polyroots(q_poly), key=lambda z: abs(z))
    zeros = sorted(safe_polyroots(p_poly), key=lambda z: abs(z))

    print(f"\nPadé [{m}/{n}] numerator zeros (sorted by |q|):")
    if not zeros:
        print("  (none)")
    for idx, z in enumerate(zeros, 1):
        deg = mp.arg(z) * 180 / mp.pi
        print(
            f"  zero {idx}: q = {mp.nstr(z.real, 6):>10} {mp.nstr(z.imag, 6):>10}j  "
            f"|q|={mp.nstr(abs(z), 6):>8}  arg={mp.nstr(deg, 6):>8} deg"
        )

    print(f"Padé [{m}/{n}] poles vs. nearest zero:")
    for idx, p in enumerate(poles, 1):
        deg = mp.arg(p) * 180 / mp.pi
        if zeros:
            nearest_z = min(zeros, key=lambda z: abs(p - z))
            dist = abs(p - nearest_z)
            flag = "DOUBLET?" if dist < doublet_tol else "CANDIDATE"
            dist_str = f"d_zero={mp.nstr(dist, 4):>8}  [{flag}]"
        else:
            dist_str = "d_zero=     n/a  [CANDIDATE]"
        print(
            f"  pole {idx}: q = {mp.nstr(p.real, 6):>10} {mp.nstr(p.imag, 6):>10}j  "
            f"|q|={mp.nstr(abs(p), 6):>8}  arg={mp.nstr(deg, 6):>8} deg  {dist_str}"
        )
