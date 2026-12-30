import subprocess, math
from mpmath import mp, zeta, gamma, pi, zetazero

mp.dps = 30

def xi_from_w(w):
    s = (w + 1) / 2
    return mp.mpf('0.5') * s * (s - 1) * pi**(-s/2) * gamma(s/2) * zeta(s)

rows = []
print("n    real depth%   product depth%")
for n in [1,2,5,9,10,20,40,50,60]:
    t1 = float(zetazero(n).imag); t2 = float(zetazero(n+1).imag)
    T = t1 + t2
    c = abs(xi_from_w(1j*T)); e = abs(xi_from_w(mp.mpf('0.9') + 1j*T))
    real = float((e-c)/c*100)
    # product of distances to nearest two zeros, in w coordinates
    half = (2*t2 - 2*t1)/2
    pc = half*half
    pe = math.sqrt(0.9**2 + half**2)**2
    prod = (pe-pc)/pc*100
    print("%-4d %10.2f%% %13.2f%%" % (n, real, prod))
    rows.append((n, real, prod))

with open("VALLEY_PRODUCT.md", "w") as f:
    f.write("# Valley depth: real vs two-zero product\n\n")
    f.write("| n | Real depth % | Product depth % |\n|---|---|---|\n")
    for n,r,p in rows:
        f.write("| %d | %.2f | %.2f |\n" % (n,r,p))

subprocess.run(["git", "add", "valley_product.py", "VALLEY_PRODUCT.md"])
subprocess.run(["git", "commit", "-m", "valley depth two zero product"])
r = subprocess.run(["git", "push"], capture_output=True, text=True)
print("github:", "OK" if r.returncode == 0 else r.stderr[-300:])
