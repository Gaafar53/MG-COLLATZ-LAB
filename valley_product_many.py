import subprocess, math
from mpmath import mp, zeta, gamma, pi, zetazero

mp.dps = 30
zeros = [float(zetazero(i).imag) for i in range(1, 121)]

def xi_from_w(w):
    s = (w + 1) / 2
    return mp.mpf('0.5') * s * (s - 1) * pi**(-s/2) * gamma(s/2) * zeta(s)

def product_depth(n, k):
    # midpoint between zero n and n+1, use k zeros each side
    T = zeros[n-1] + zeros[n]
    logc = 0.0; loge = 0.0
    for j in range(max(0,n-k), min(len(zeros), n+k)):
        d = T - 2*zeros[j]
        logc += math.log(abs(d))
        loge += math.log(math.sqrt(0.9**2 + d*d))
    return (math.exp(loge-logc)-1)*100

rows = []
print("n    real%    k=1      k=2      k=5      k=20")
for n in [9, 20, 40, 60]:
    T = zeros[n-1] + zeros[n]
    c = abs(xi_from_w(1j*T)); e = abs(xi_from_w(mp.mpf('0.9') + 1j*T))
    real = float((e-c)/c*100)
    vals = [product_depth(n,k) for k in [1,2,5,20]]
    print("%-4d %7.2f %8.2f %8.2f %8.2f %8.2f" % (n, real, *vals))
    rows.append((n, real, vals))

with open("VALLEY_PRODUCT_MANY.md", "w") as f:
    f.write("# Valley depth vs number of zeros in product\n\n")
    f.write("| n | Real % | k=1 | k=2 | k=5 | k=20 |\n|---|---|---|---|---|---|\n")
    for n,r,v in rows:
        f.write("| %d | %.2f | %.2f | %.2f | %.2f | %.2f |\n" % (n,r,*v))

subprocess.run(["git", "add", "valley_product_many.py", "VALLEY_PRODUCT_MANY.md"])
subprocess.run(["git", "commit", "-m", "valley product many zeros"])
r = subprocess.run(["git", "push"], capture_output=True, text=True)
print("github:", "OK" if r.returncode == 0 else r.stderr[-300:])
