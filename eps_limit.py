import mpmath as mp

mp.mp.dps = 50

# معاملات توسعة المسافة الطبيعية في eps (من مخرجاتك)
coeffs_eps = [
    ("alpha", mp.mpf("-0.21310335916237120623801887517381159")),
    ("beta",  mp.mpf("0.037905493461660355012943076937624433")),
    ("gamma", mp.mpf("-0.03045943264912453793362468217622282")),
    ("delta", mp.mpf("-0.028122155564575759541110328238242456")),
    ("eta",   mp.mpf("-0.0058332703150679503016674133563376743")),
]

print("=== Estimated radius of convergence in eps (|c_n / c_{n+1}|) ===")
for i in range(len(coeffs_eps) - 1):
    n1, c1 = coeffs_eps[i]
    n2, c2 = coeffs_eps[i + 1]
    eps_r = abs(c1 / c2)
    print(f"{n1} -> {n2}: eps_R ≈ {mp.nstr(eps_r, 6)}")

print("\n=== Term magnitude ratio |eta * eps^5| / |delta * eps^4| ===")
for e_str in ["1e-3", "1e-2", "5e-2", "0.1", "0.2", "0.5", "0.75", "1.0"]:
    eps = mp.mpf(e_str)
    last_term = abs(coeffs_eps[-1][1] * eps**5)
    prev_term = abs(coeffs_eps[-2][1] * eps**4)
    ratio = last_term / prev_term
    print(f"eps={e_str:>5}  |eta*eps^5|={mp.nstr(last_term, 5):>10}  ratio={mp.nstr(ratio, 5):>8}")
