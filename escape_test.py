import subprocess, math
from mpmath import zetazero

zeros = [2*float(zetazero(i).imag) for i in range(1, 121)]
n = 10
T = zeros[n-1]
print("zero", n, "height T =", round(T,3))

rows = []
print("x       push from others   push from mirror   total")
for x in [0.01, 0.05, 0.1, 0.3, 0.6, 0.9]:
    others = 0.0
    for j, Tj in enumerate(zeros):
        if j == n-1:
            continue
        dT = T - Tj
        others += x / (x*x + dT*dT)
    mirror = 1.0 / (2*x)
    total = others + mirror
    direction = "OUT" if total > 0 else "BACK"
    print("%.2f    %+14.4f   %+14.4f   %+8.4f %s" % (x, others, mirror, total, direction))
    rows.append((x, others, mirror, total, direction))

with open("ESCAPE_TEST.md", "w") as f:
    f.write("# Escape test: push on displaced zero\n\n")
    f.write("Positive total means push outward, away from center zero.\n\n")
    f.write("| x | Others | Mirror | Total | Direction |\n|---|---|---|---|---|\n")
    for x,o,m,t,d in rows:
        f.write("| %.2f | %+.4f | %+.4f | %+.4f | %s |\n" % (x,o,m,t,d))

subprocess.run(["git", "add", "escape_test.py", "ESCAPE_TEST.md"])
subprocess.run(["git", "commit", "-m", "escape test displaced zero"])
r = subprocess.run(["git", "push"], capture_output=True, text=True)
print("github:", "OK" if r.returncode == 0 else r.stderr[-300:])
