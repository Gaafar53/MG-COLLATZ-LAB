import subprocess
from mpmath import mp, zeta, gamma, pi, zetazero

mp.dps = 30

def xi_from_w(w):
    s = (w + 1) / 2
    return mp.mpf('0.5') * s * (s - 1) * pi**(-s/2) * gamma(s/2) * zeta(s)

rows = []
print("between zeros   center |xi|    edge x=0.9    depth %")
for n in [1, 2, 5, 10, 20, 50, 100]:
    T = (2*zetazero(n).imag + 2*zetazero(n+1).imag) / 2
    c = abs(xi_from_w(1j*T))
    e = abs(xi_from_w(mp.mpf('0.9') + 1j*T))
    depth = float((e-c)/c*100)
    print("%d-%-8d %.6e  %.6e  %.3f%%" % (n, n+1, c, e, depth))
    rows.append((n, mp.nstr(c,6), mp.nstr(e,6), "%.3f"%depth))

with open("VALLEY_DEPTH.md", "w") as f:
    f.write("# Valley depth between zeros going up\n\n")
    f.write("| Between | Center | Edge x=0.9 | Depth % |\n|---|---|---|---|\n")
    for n,c,e,d in rows:
        f.write("| %d-%d | %s | %s | %s |\n" % (n,n+1,c,e,d))

subprocess.run(["git", "add", "valley_depth.py", "VALLEY_DEPTH.md"])
subprocess.run(["git", "commit", "-m", "valley depth going up"])
r = subprocess.run(["git", "push"], capture_output=True, text=True)
print("github:", "OK" if r.returncode == 0 else r.stderr[-300:])
