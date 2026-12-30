import subprocess
from mpmath import mp, zeta, gamma, pi, zetazero

mp.dps = 30

def xi_from_w(w):
    s = (w + 1) / 2
    return mp.mpf('0.5') * s * (s - 1) * pi**(-s/2) * gamma(s/2) * zeta(s)

T = 2 * zetazero(1).imag
print("first zero height in w: T =", mp.nstr(T, 15))

rows = []
for name, x in [("on center", mp.mpf('0')), ("pushed right", mp.mpf('0.3'))]:
    print("\n" + name + " x =", x)
    partners = [
        ("up right  ",  x + 1j*T),
        ("up left   ", -x + 1j*T),
        ("down right",  x - 1j*T),
        ("down left ", -x - 1j*T),
    ]
    for label, w in partners:
        v = xi_from_w(w)
        print("%s w=%-28s |xi|=%.6e" % (label, mp.nstr(w, 12), abs(v)))
        rows.append((name, label.strip(), mp.nstr(w, 12), mp.nstr(abs(v), 6)))

with open("ZERO_QUADRUPLET.md", "w") as f:
    f.write("# Zero quadruplet around center zero\n\n")
    f.write("If a zero leaves the center x=0, symmetry forces four partners.\n")
    f.write("On the center, left and right partners fall on each other.\n\n")
    f.write("| Case | Partner | w | abs(xi) |\n|---|---|---|---|\n")
    for a, b, c, d in rows:
        f.write("| %s | %s | %s | %s |\n" % (a, b, c, d))

subprocess.run(["git", "add", "zero_quadruplet.py", "ZERO_QUADRUPLET.md"])
subprocess.run(["git", "commit", "-m", "zero quadruplet symmetry test"])
r = subprocess.run(["git", "push"], capture_output=True, text=True)
print("\ngithub:", "OK" if r.returncode == 0 else r.stderr[-300:])
