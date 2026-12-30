import subprocess, math
from mpmath import mp, zeta, gamma, pi, zetazero

mp.dps = 30

def xi_from_w(w):
    s = (w + 1) / 2
    return mp.mpf('0.5') * s * (s - 1) * pi**(-s/2) * gamma(s/2) * zeta(s)

rows = []
print("n    gap      depth%")
for n in range(1, 61):
    t1 = float(zetazero(n).imag)
    t2 = float(zetazero(n+1).imag)
    gap = t2 - t1
    T = t1 + t2
    c = abs(xi_from_w(1j*T))
    e = abs(xi_from_w(mp.mpf('0.9') + 1j*T))
    depth = float((e-c)/c*100)
    rows.append((n, gap, depth))
    if n <= 10 or n % 10 == 0:
        print("%-4d %.3f   %.2f%%" % (n, gap, depth))

gaps = [r[1] for r in rows]
deps = [r[2] for r in rows]
mg = sum(gaps)/len(gaps); md = sum(deps)/len(deps)
cov = sum((g-mg)*(d-md) for g,d in zip(gaps,deps))
corr = cov / math.sqrt(sum((g-mg)**2 for g in gaps) * sum((d-md)**2 for d in deps))
print("\ncorrelation gap vs depth: %.3f" % corr)
print("avg gap %.3f  avg depth %.2f%%" % (mg, md))

with open("VALLEY_GAP.md", "w") as f:
    f.write("# Valley depth vs gap between zeros\n\n")
    f.write("Correlation: %.3f\n\n" % corr)
    f.write("| n | Gap | Depth % |\n|---|---|---|\n")
    for n,g,d in rows:
        f.write("| %d | %.3f | %.2f |\n" % (n,g,d))

subprocess.run(["git", "add", "valley_gap.py", "VALLEY_GAP.md"])
subprocess.run(["git", "commit", "-m", "valley depth vs zero gap"])
r = subprocess.run(["git", "push"], capture_output=True, text=True)
print("github:", "OK" if r.returncode == 0 else r.stderr[-300:])
