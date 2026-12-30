import random
random.seed(1)

L, N = 200, 30
ants = sorted(random.uniform(0, L) for _ in range(N))
smell = [0.0]*L

DIFFUSION = 0.3
EVAP = 0.90
DEPOSIT = 0.2

for step in range(5000):
    for a in ants:
        smell[int(a) % L] += DEPOSIT
    new = smell[:]
    for i in range(L):
        new[i] = smell[i]*(1-2*DIFFUSION) + DIFFUSION*smell[i-1] + DIFFUSION*smell[(i+1) % L]
        new[i] *= EVAP
    smell = new
    moved = []
    for a in ants:
        i = int(a) % L
        grad = smell[(i+1) % L] - smell[i-1]
        a -= max(-1.0, min(1.0, grad))  # اتحرك على قد الفرق
        a += random.uniform(-0.2, 0.2)  # هزة عشوائية
        moved.append(a % L)
    ants = sorted(moved)

gaps = [ants[i+1]-ants[i] for i in range(N-1)]
for i, a in enumerate(ants):
    print("ant %2d at %6.1f" % (i+1, a))
print()
print("smallest gap:", round(min(gaps),2))
print("largest gap :", round(max(gaps),2))
print("average gap :", round(sum(gaps)/len(gaps),2))
