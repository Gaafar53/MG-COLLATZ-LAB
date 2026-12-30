import subprocess
from mpmath import mp, zeta, gamma, pi, zetazero, diff, log

mp.dps = 30

def xi_from_w(w):
    s = (w + 1) / 2
    return mp.mpf('0.5') * s * (s - 1) * pi**(-s/2) * gamma(s/2) * zeta(s)

T = 2 * zetazero(10).imag
print("zero 10 height", mp.nstr(T, 10))
rows = []
print("x       Re(xi'/xi)   direction")
for x in ['-0.6','-0.3','-0.1','0.1','0.3','0.6']:
    w = mp.mpf(x) + 1j*T
    v = diff(lambda u: log(xi_from_w(u)), w)
    d = "push right" if v.real > 0 else "push left"
    print("%-7s %+10.4f   %s" % (x, v.real, d))
    rows.append((x, mp.nstr(v.real,6), d))

with open("CONFINING_FORCE.md", "w") as f:
    f.write("# Full force across center at zero 10 height\n\n")
    f.write("| x | Re(xi'/xi) | Direction |\n|---|---|---|\n")
    for x,v,d in rows:
        f.write("| %s | %s | %s |\n" % (x,v,d))

subprocess.run(["git", "add", "confining_force.py", "CONFINING_FORCE.md"])
subprocess.run(["git", "commit", "-m", "confining force full derivative"])
r = subprocess.run(["git", "push"], capture_output=True, text=True)
print("github:", "OK" if r.returncode == 0 else r.stderr[-300:])
