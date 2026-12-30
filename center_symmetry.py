import subprocess
from mpmath import mp, zeta, gamma, pi

mp.dps = 30

def xi_from_w(w):
    s = (w + 1) / 2
    return mp.mpf('0.5') * s * (s - 1) * pi**(-s/2) * gamma(s/2) * zeta(s)

tests = [
    0,
    mp.mpf('0.2'),
    mp.mpf('0.5'),
    mp.mpf('0.9'),
    mp.mpf('0.999'),
    mp.mpc('0.3', '5'),
    mp.mpc('-0.4', '14.134725'),
    mp.mpc('0.7', '28.26945'),
]

rows = []
print("w                 xi(w)                 xi(-w)                diff")
for w in tests:
    a = xi_from_w(w)
    b = xi_from_w(-w)
    d = abs(a - b)
    print("%-18s %-22s %-22s %.3e" % (w, mp.nstr(a, 12), mp.nstr(b, 12), d))
    rows.append((str(w), mp.nstr(a, 15), mp.nstr(b, 15), mp.nstr(d, 5)))

with open("CENTER_SYMMETRY.md", "w") as f:
    f.write("# Center zero symmetry\n\n")
    f.write("Coordinates: w = 2s - 1\n\n")
    f.write("- Left wall: w = -1\n")
    f.write("- Center: w = 0\n")
    f.write("- Pole side: w = +1\n\n")
    f.write("Test: xi(-w) = xi(w)\n\n")
    f.write("| w | xi(w) | xi(-w) | diff |\n")
    f.write("|---|---|---|---|\n")
    for w, a, b, d in rows:
        f.write("| %s | %s | %s | %s |\n" % (w, a, b, d))

subprocess.run(["git", "add", "center_symmetry.py", "CENTER_SYMMETRY.md"])
subprocess.run(["git", "commit", "-m", "test symmetry around center zero"])
r = subprocess.run(["git", "push"], capture_output=True, text=True)
print("github:", "OK" if r.returncode == 0 else r.stderr[-300:])
