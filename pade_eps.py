import mpmath as mp

mp.mp.dps = 50

K0 = mp.mpf("2.5428861916733130890433993018102295")
coeffs = [
    mp.mpf("1.0"),                                       # 1
    mp.mpf("-0.21310335916237120623801887517381159"),    # alpha
    mp.mpf("0.037905493461660355012943076937624433"),    # beta
    mp.mpf("-0.03045943264912453793362468217622282"),    # gamma
    mp.mpf("-0.028122155564575759541110328238242456"),   # delta
    mp.mpf("-0.0058332703150679503016674133563376743"),  # eta
]

# القياسات الفعلية من mg_collision_fast_output.txt
measured_map = {
    "0.01": mp.mpf("2.5374767765433577435869893719226232"),
    "0.1":  mp.mpf("2.4895756313142829053142163550718778"),
}

def eval_poly(c, x):
    acc = mp.mpf(0)
    for a in reversed(c):
        acc = acc * x + a
    return acc

def eval_pade(p, q, x):
    return K0 * eval_poly(p, x) / eval_poly(q, x)

p23, q23 = mp.pade(coeffs, 2, 3)
p32, q32 = mp.pade(coeffs, 3, 2)

print("=== Padé [2/3] & [3/2] vs Taylor5 & Measured ===")
for eps_s in ["0.01", "0.1", "0.2", "0.5", "0.75", "1.0"]:
    e = mp.mpf(eps_s)
    t5 = K0 * eval_poly(coeffs, e)
    v23 = eval_pade(p23, q23, e)
    v32 = eval_pade(p32, q32, e)
    print(f"\neps = {eps_s} (t = {mp.nstr(1 - e, 4)})")
    print(f"  Taylor5   = {mp.nstr(t5, 18)}")
    print(f"  Padé[2/3] = {mp.nstr(v23, 18)}  (P23 - T5 = {mp.nstr(v23 - t5, 6)})")
    print(f"  Padé[3/2] = {mp.nstr(v32, 18)}  (P32 - T5 = {mp.nstr(v32 - t5, 6)})")
    if eps_s in measured_map:
        m = measured_map[eps_s]
        print(f"  Measured  = {mp.nstr(m, 18)}")
        print(f"  Err(T5)   = {mp.nstr(m - t5, 6)}")
        print(f"  Err(P23)  = {mp.nstr(m - v23, 6)}")
        print(f"  Err(P32)  = {mp.nstr(m - v32, 6)}")

print("\n=== Closest poles in eps-plane ===")
for name, q in [("[2/3]", q23), ("[3/2]", q32)]:
    q_desc = list(reversed(q))
    while len(q_desc) > 1 and abs(q_desc[0]) == 0:
        q_desc.pop(0)
    poles = sorted(mp.polyroots(q_desc), key=lambda z: abs(z))
    print(f"Padé {name}:")
    for z in poles:
        print(f"  eps_p = {mp.nstr(z.real, 6):>10} {mp.nstr(z.imag, 6):>10}j   |eps_p| = {mp.nstr(abs(z), 6)}")
