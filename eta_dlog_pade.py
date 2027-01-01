import mpmath as mp

s0 = mp.mpf("0.5")
DOUBLET_TOL = mp.mpf("1e-2")
EPS_CLUSTER = mp.mpf("0.15")
DPS_LIST = [40, 80, 100]
BASE_ORDERS = [(3, 4), (4, 3), (4, 5), (5, 4), (5, 6), (6, 5), (6, 7), (7, 6)]
N_TERMS_SWEEP = [18, 28, 38, 48]

def eta_taylor_coeffs(s_center, n_coeffs, terms_cap=1200):
    coeffs = []
    log_ns = [mp.log(n) for n in range(1, terms_cap + 1)]
    base = [mp.power(n, -s_center) for n in range(1, terms_cap + 1)]
    signs = [1 if (n % 2 == 1) else -1 for n in range(1, terms_cap + 1)]
    tol = mp.power(10, -(mp.mp.dps - 5))

    fact = mp.mpf(1)
    for k in range(n_coeffs):
        if k > 0:
            fact *= k
        total = mp.mpc(0)
        for idx in range(terms_cap):
            sign_k = -1 if (k % 2 == 1) else 1
            term = signs[idx] * sign_k * (log_ns[idx] ** k) * base[idx]
            total += term
            if idx > 80 and abs(term) < tol * max(abs(total), tol):
                break
        coeffs.append(total / fact)
    return coeffs

def coeffs_to_dlog(a):
    da = [a[n] * n for n in range(1, len(a))]
    dlog_coeffs = []
    for k in range(len(da)):
        s = da[k]
        for j in range(k):
            if k - j < len(a):
                s -= dlog_coeffs[j] * a[k - j]
        dlog_coeffs.append(s / a[0])
    return dlog_coeffs

def poly_roots_asc(coeffs):
    desc = list(reversed(coeffs))
    while len(desc) > 1 and abs(desc[0]) == 0:
        desc.pop(0)
    if len(desc) <= 1:
        return []
    return mp.polyroots(desc)

def residue_at(p, q_poly, z):
    q_desc = list(reversed(q_poly))
    while len(q_desc) > 1 and abs(q_desc[0]) == 0:
        q_desc.pop(0)
    dq_desc = [q_desc[i] * (len(q_desc) - 1 - i) for i in range(len(q_desc) - 1)]
    dq_val = mp.polyval(dq_desc, z)
    if abs(dq_val) == 0:
        return mp.mpc("nan")
    return mp.polyval(list(reversed(p)), z) / dq_val

def orders_for_n_terms(n_terms):
    max_deg = n_terms - 2  # لأن dlog_coeffs بطول n_terms - 1
    orders = [(m, n) for (m, n) in BASE_ORDERS if m + n <= max_deg]
    # إضافة أزواج أعلى تدريجياً لمراقبة أثر زيادة الحدود
    for k in range(7, max_deg // 2 + 1):
        for pair in ((k, k + 1), (k + 1, k), (k + 1, k + 1)):
            if sum(pair) <= max_deg and pair not in orders:
                orders.append(pair)
    return sorted(orders, key=lambda t: (t[0] + t[1], t[0], t[1]))

zero1_s = mp.mpc("0.5") + mp.mpc(0, mp.mpf("14.134725141734693790457251983562"))
zero1_q = zero1_s - s0

def run_analysis(dlog_coeffs, orders, label=""):
    all_kept_poles = []
    all_pos_s = []
    total_pos_poles = 0
    total_dropped_poles = 0

    for m, n in orders:
        if m + n >= len(dlog_coeffs):
            continue
        p, q_poly = mp.pade(dlog_coeffs[: m + n + 1], m, n)
        pole_roots = [r for r in poly_roots_asc(q_poly) if r.imag > 0]
        zero_roots = poly_roots_asc(p)

        for r in pole_roots:
            all_pos_s.append(s0 + r)
            d_doublet = min((abs(r - z) for z in zero_roots), default=mp.inf)
            res = residue_at(p, q_poly, r)
            total_pos_poles += 1
            if d_doublet < DOUBLET_TOL:
                total_dropped_poles += 1
            else:
                all_kept_poles.append((m, n, r, res, d_doublet))

    clusters = []
    for m, n, r, res, d_doublet in all_kept_poles:
        placed = False
        for cl in clusters:
            anchor = cl[0][2]
            if abs(r - anchor) < EPS_CLUSTER:
                cl.append((m, n, r, res, d_doublet))
                placed = True
                break
        if not placed:
            clusters.append([(m, n, r, res, d_doublet)])

    clusters.sort(key=lambda cl: len(cl), reverse=True)

    closest_s = min(all_pos_s, key=lambda z: abs(z - zero1_s)) if all_pos_s else None
    dist_z1 = abs(closest_s - zero1_s) if closest_s is not None else mp.inf

    print(
        f"--- {label} | kept={len(all_kept_poles)}/{total_pos_poles}, "
        f"dropped={total_dropped_poles}, closest_dist_to_z1={mp.nstr(dist_z1, 5)} ---"
    )
    cluster_rows = []
    for idx, cl in enumerate(clusters, 1):
        mean_q = sum(item[2] for item in cl) / len(cl)
        spread_q = max(abs(item[2] - mean_q) for item in cl)
        residues = [item[3] for item in cl if mp.isfinite(item[3])]
        if residues:
            mean_res = sum(residues) / len(residues)
            res_spread = max(abs(rv - mean_res) for rv in residues)
        else:
            mean_res = mp.mpc("nan")
            res_spread = mp.mpf("nan")
        min_d = min(item[4] for item in cl)
        orders_str = ", ".join(sorted({f"[{m}/{n}]" for m, n, *_ in cl}))
        mean_s = s0 + mean_q
        print(
            f"  C{idx}: n={len(cl)} | mean_s={mp.nstr(mean_s, 6)} | "
            f"q_spread={mp.nstr(spread_q, 3)} | mean_res={mp.nstr(mean_res, 4)} | "
            f"res_spread={mp.nstr(res_spread, 4)} | min_d={mp.nstr(min_d, 3)} | {orders_str}"
        )
        cluster_rows.append((len(cl), mean_s, spread_q, mean_res, res_spread))
    return closest_s, dist_z1, cluster_rows

# 1) فحص الثبات عبر dps عند N_terms = 18
N_fixed = 18
orders_fixed = orders_for_n_terms(N_fixed)
summary_by_dps = {}
for dps in DPS_LIST:
    mp.mp.dps = dps
    a = eta_taylor_coeffs(s0, N_fixed)
    dlog_coeffs = coeffs_to_dlog(a)
    _, dist_z1, rows = run_analysis(dlog_coeffs, orders_fixed, label=f"dps={dps}, N={N_fixed}")
    summary_by_dps[dps] = (dist_z1, rows)

print("\n==================== مقارنة البواقي عبر dps (N=18) ====================")
for dps in DPS_LIST:
    dist_z1, rows = summary_by_dps[dps]
    top = rows[:3]
    parts = [
        f"C{i}(n={n}, res_spr={mp.nstr(rs, 3)})"
        for i, (n, _, _, _, rs) in enumerate(top, 1)
    ]
    print(f"dps={dps:<3}: dist_z1={mp.nstr(dist_z1, 5)} | " + " ; ".join(parts))

# 2) مسح زيادة N_terms عند dps = 80
mp.mp.dps = 80
print("\n==================== اختبار زيادة N_terms (dps=80) ====================")
max_needed = max(N_TERMS_SWEEP)
a_full = eta_taylor_coeffs(s0, max_needed)
sweep_summary = []
for n_terms in N_TERMS_SWEEP:
    dlog_sub = coeffs_to_dlog(a_full[:n_terms])
    orders_sub = orders_for_n_terms(n_terms)
    closest_s, dist_z1, rows = run_analysis(
        dlog_sub, orders_sub, label=f"N_terms={n_terms} (max_order={orders_sub[-1]})"
    )
    sweep_summary.append((n_terms, orders_sub[-1], closest_s, dist_z1))

print("\n=== ملخص الاقتراب من 0.5 + 14.134725j ===")
for n_terms, max_ord, closest_s, dist_z1 in sweep_summary:
    print(
        f"N={n_terms:<2} | max_order={max_ord} | closest_s={mp.nstr(closest_s, 7)} | "
        f"|s - z1|={mp.nstr(dist_z1, 6)}"
    )
