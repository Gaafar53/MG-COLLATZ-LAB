import random, math
random.seed(1)

L = 200          # طول الطريق
N = 30           # عدد النمل
ants = sorted(random.uniform(0, L) for _ in range(N))
smell = [0.0]*L  # الريحة على كل خانة

DIFFUSION = 0.2  # سرعة انتشار الريحة
EVAP = 0.98      # الريحة بتضعف كل خطوة
DEPOSIT = 1.0    # كل نملة بتسيب قد ايه

for step in range(2000):
    # النمل يسيب ريحة
    for a in ants:
        smell[int(a) % L] += DEPOSIT
    # الريحة تنتشر لليمين والشمال وتضعف
    new = smell[:]
    for i in range(L):
        new[i] = smell[i]*(1-2*DIFFUSION) + DIFFUSION*smell[i-1] + DIFFUSION*smell[(i+1) % L]
        new[i] *= EVAP
    smell = new
    # كل نملة تبعد عن الريحة العالية، ناحية الريحة الأقل
    moved = []
    for a in ants:
        i = int(a) % L
        left = smell[i-1]
        right = smell[(i+1) % L]
        if left < right:
            a -= 0.3
        elif right < left:
            a += 0.3
        moved.append(a % L)
    ants = sorted(moved)

gaps = [ants[i+1]-ants[i] for i in range(N-1)]
print("ants settled:")
for i, a in enumerate(ants):
    print("ant %2d at %6.1f" % (i+1, a))
print()
print("smallest gap:", round(min(gaps),2))
print("largest gap :", round(max(gaps),2))
print("average gap :", round(sum(gaps)/len(gaps),2))
