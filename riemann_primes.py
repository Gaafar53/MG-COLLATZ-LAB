from mpmath import mp, zetazero, log, pi, sqrt, cos, sin
import math, subprocess

mp.dps = 25

# الحقيقة: psi(x) من الأعداد الأولية نفسها
def psi_true(x):
    total = 0.0
    # غربال بسيط
    sieve = [True]*(x+1)
    for p in range(2, x+1):
        if sieve[p]:
            for m in range(p*p, x+1, p):
                sieve[m] = False
            pk = p
            while pk <= x:
                total += math.log(p)
                if pk > x // p: break
                pk *= p
    return total

# التقريب: x ناقص موجات الأصفار
zeros_t = [float(zetazero(n).imag) for n in range(1, 51)]
print("got 50 zeros")

def psi_approx(x, N):
    total = x - math.log(2*math.pi) - 0.5*math.log(1 - x**-2)
    for t in zeros_t[:N]:
        # x^(0.5+it) / (0.5+it)  ومرافقه، مجموعهم = 2*الجزء الحقيقي
        amp = math.sqrt(x)
        angle = t * math.log(x)
        # (cos+ i sin) / (0.5+it)
        denom = 0.25 + t*t
        real = amp * (0.5*math.cos(angle) + t*math.sin(angle)) / denom
        total -= 2 * real
    return total

rows = []
for x in [10, 20, 30, 50, 100, 200]:
    true = psi_true(x)
    a1  = psi_approx(x, 1)
    a10 = psi_approx(x, 10)
    a50 = psi_approx(x, 50)
    print(f"x={x:4d} true={true:8.3f} | 1 zero={a1:8.3f} | 10 zeros={a10:8.3f} | 50 zeros={a50:8.3f} | error50={abs(true-a50):.3f}")
    rows.append((x,true,a1,a10,a50))

with open("RIEMANN_PRIMES.md","w") as f:
    f.write("# Zeros draw the primes\n\n| x | psi true | 1 zero | 10 zeros | 50 zeros |\n|---|---|---|---|---|\n")
    for x,t,a1,a10,a50 in rows:
        f.write(f"| {x} | {t:.3f} | {a1:.3f} | {a10:.3f} | {a50:.3f} |\n")

subprocess.run(["git","add","RIEMANN_PRIMES.md","riemann_primes.py"])
subprocess.run(["git","commit","-m","zeros draw primes psi approximation"])
r = subprocess.run(["git","push"], capture_output=True, text=True)
print("github:", "OK" if r.returncode==0 else r.stderr[-200:])
