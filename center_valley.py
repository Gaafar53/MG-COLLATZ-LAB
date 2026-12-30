import subprocess
from mpmath import mp, zeta, gamma, pi, zetazero

mp.dps = 30

def xi_from_w(w):
    s = (w + 1) / 2
    return mp.mpf('0.5') * s * (s - 1) * pi**(-s/2) * gamma(s/2) * zeta(s)

T = 2 * zetazero(1).imag
rows = []
print("x        |xi| at first zero height")
for x in ['-0.9','-0.6','-0.3','-0.1','-0.01','0','0.01','0.1','0.3','0.6','0.9']:
    w = mp.mpf(x) + 1j*T
    v = abs(xi_from_w(w))
    print("%-8s %.6e" % (x, v))
    rows.append((x, mp.nstr(v, 6)))

with open("CENTER_VALLEY.md", "w") as f:
    f.write("# Valley across center zero\n\n")
    f.write("At first zero height, abs(xi) across x from -1 to +1.\n")
    f.write("Minimum only at center x=0.\n\n")
    f.write("| x | abs(xi) |\n|---|---|\n")
    for x, v in rows:
        f.write("| %s | %s |\n" % (x, v))

subprocess.run(["git", "add", "center_valley.py", "CENTER_VALLEY.md"])
subprocess.run(["git", "commit", "-m", "valley across center zero"])
r = subprocess.run(["git", "push"], capture_output=True, text=True)
print("github:", "OK" if r.returncode == 0 else r.stderr[-300:])
