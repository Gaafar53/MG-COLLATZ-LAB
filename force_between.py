import subprocess
from mpmath import mp, zeta, gamma, pi, zetazero, diff, log

mp.dps = 30

def xi_from_w(w):
    s = (w + 1) / 2
    return mp.mpf('0.5') * s * (s - 1) * pi**(-s/2) * gamma(s/2) * zeta(s)

T10 = 2 * zetazero(10).imag
T11 = 2 * zetazero(11).imag
Tmid = (T10 + T11) / 2
print("zero10 T =", mp.nstr(T10, 10))
print("between T =", mp.nstr(Tmid, 10))
print("zero11 T =", mp.nstr(T11, 10))

rows = []
for name, T in [("at zero", T10), ("between", Tmid)]:
    print("\n" + name)
    for x in ['-0.9','-0.6','-0.3','-0.1','0','0.1','0.3','0.6','0.9']:
        w = mp.mpf(x) + 1j*T
        v = diff(lambda u: log(xi_from_w(u)), w)
        print("x=%-5s Re(xi'/xi)=%+9.4f" % (x, v.real))
        rows.append((name, x, mp.nstr(v.real, 6)))

with open("FORCE_BETWEEN.md", "w") as f:
    f.write("# Force across center: at zero vs between zeros\n\n")
    f.write("Positive right of center means push outward.\n")
    f.write("Negative right of center means pull back to center.\n\n")
    f.write("| Height | x | Re(xi'/xi) |\n|---|---|---|\n")
    for a,b,c in rows:
        f.write("| %s | %s | %s |\n" % (a,b,c))

subprocess.run(["git", "add", "force_between.py", "FORCE_BETWEEN.md"])
subprocess.run(["git", "commit", "-m", "force between zeros"])
r = subprocess.run(["git", "push"], capture_output=True, text=True)
print("github:", "OK" if r.returncode == 0 else r.stderr[-300:])
