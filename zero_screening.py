import math, random

def simulate(screening, N=50):
    random.seed(1)
    x = sorted(random.uniform(-10, 10) for _ in range(N))
    for step in range(3000):
        force = [0.0]*N
        for i in range(N):
            force[i] += -0.5 * x[i]
            for j in range(N):
                if i != j:
                    d = x[i] - x[j]
                    if abs(d) < 0.01:
                        d = 0.01 if d >= 0 else -0.01
                    # الحجب: التأثير بيضعف أسياً بعد مسافة معينة
                    w = math.exp(-abs(d)/screening) if screening else 1.0
                    force[i] += w / d
        for i in range(N):
            x[i] += 0.0005 * force[i]
        x.sort()
    gaps = [x[i+1]-x[i] for i in range(N-1)]
    avg = sum(gaps)/len(gaps)
    return min(gaps)/avg, max(gaps)/avg

for s in [None, 5.0, 2.0, 1.0]:
    mn, mx = simulate(s)
    print("screening=%s  smallest/avg=%.3f  largest/avg=%.3f" % (s, mn, mx))
