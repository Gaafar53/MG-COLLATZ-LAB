import subprocess
from mpmath import mp, zeta, gamma, pi, zetazero

mp.dps = 30

def xi_from_w(w):
    s = (w + 1) / 2
    return mp.mpf('0.5') * s * (s - 1) * pi**(-s/2) * gamma(s/2) * zeta(s)

T1 = 2 * zetazero(1).imag
T2 = 2 * zetazero(2).imag
Tmid = (T1 + T2) / 2
print("zero1 T =", mp.nstr(T1, 10))
print("zero2 T =", mp.nstr(T2, 10))
print("between T =", mp.nstr(Tmid, 10))

rows = []
for name, T in [("at zero", T1), ("between zeros", Tmid)]:
    print("\n" + name)
    for x in ['-0.9','-0.6','-0.3','0','0.3','0.6','0.9']:
        v = abs(xi_from_w(mp.mpf(x) + 1j*T))
        print("x=%-5s |xi|=%.6e" % (x, v))
        rows.append((name, x, mp.nstr(v, 6)))

with open("CENTER_BETWEEN.md", "w") as f:
    f.write("# Center valley at zero vs between zeros\n\n")
    f.write("| Height | x | abs(xi) |\n|---|---|---|\n")
    for a, b, c in rows:
        f.write("| %s | %s | %s |\n" % (a, b, c))

subprocess.run(["git", "add", "center_between.py", "CENTER_BETWEEN.md"])
subprocess.run(["git", "commit", "-m", "center valley between zeros"])
r = subprocess.run(["git", "push"], capture_output=True, text=True)
print("github:", "OK" if r.returncode == 0 else r.stderr[-300:])
