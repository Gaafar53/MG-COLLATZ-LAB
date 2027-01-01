import mpmath as mp

mp.mp.dps = 90

# معاملات g(q) = C + D q + ... + P q^10
g = [
    mp.mpc("1.2130467253980309630949343075438959", "-1.2946728097069851361090027127575166"),    # C
    mp.mpc("1.599524575733002724335731091940095", "0.44193784824955701367821517592334107"),      # D
    mp.mpc("0.53354467502682369003024920387679044", "0.57495195956781812974752663389644683"),    # E
    mp.mpc("-0.14984894267720239552599491220294868", "0.40801544235255717032711270469797085"),   # G
    mp.mpc("-0.219010413375116821059952926590775", "-0.57787872349234084889669066320863328"),    # H
    mp.mpc("0.17354952921983081333482552243653261", "0.51837230287202908316463672004097821"),     # J
    mp.mpc("-0.35970321236494144240126804925243374", "-0.72243345363614781798265844362591219"),   # K
    mp.mpc("0.41893904290520765230236892172683703", "0.61342665794340183788549249431315319"),     # L
    mp.mpc("-0.65742505331464372857840010554709906", "-0.67991545790594042432532932643027947"),   # M
    mp.mpc("0.7759591638596125512166241097556426", "0.96107737470403103518789928812342359"),      # N
    mp.mpc("-0.95699826563144176855680984193276879", "-1.2030564422575064789481243023113686"),   # P
]

gp = [g[k] * k for k in range(1, len(g))]  # q^0 .. q^9
N = len(gp)  # 10 معاملات
h = []
for k in range(N):
    s = gp[k]
    for j in range(1, k + 1):
        s -= g[j] * h[k - j]
    h.append(s / g[0])

def poly_eval(coeffs_asc, z):
    acc = mp.mpc(0)
    for c in reversed(coeffs_asc):
        acc = acc * z + c
    return acc

def poly_deriv(coeffs_asc):
    return [coeffs_asc[k] * k for k in range(1, len(coeffs_asc))]

orders = [(4, 5), (5, 4), (4, 4), (3, 5), (5, 3)]

for m, n in orders:
    p_poly, q_poly = mp.pade(h, m, n)
    qp_poly = poly_deriv(q_poly)

    q_desc = list(reversed(q_poly))
    while len(q_desc) > 1 and abs(q_desc[0]) == 0:
        q_desc.pop(0)
    poles = sorted(mp.polyroots(q_desc), key=lambda z: abs(z))

    print(f"\n=== Dlog-Padé [{m}/{n}] ===")
    for idx, z in enumerate(poles, 1):
        denom = poly_eval(qp_poly, z)
        if abs(denom) == 0:
            continue
        alpha = -poly_eval(p_poly, z) / denom
        deg = mp.arg(z) * 180 / mp.pi
        print(
            f"  pole {idx}: q_c = {mp.nstr(z.real, 6):>10} {mp.nstr(z.imag, 6):>10}j  "
            f"|q_c|={mp.nstr(abs(z), 6):>8}  arg={mp.nstr(deg, 6):>8} deg  "
            f"alpha={mp.nstr(alpha.real, 5):>8} {mp.nstr(alpha.imag, 5):>8}j"
        )
