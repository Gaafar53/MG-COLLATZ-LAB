import math
from mpmath import mp, zeta, zetazero
mp.dps=10
def avg_size(n,R):
    s=0
    for k in range(72):
        th=2*math.pi*k/72
        s+=abs(complex(zeta(zetazero(n)+R*complex(math.cos(th),math.sin(th)))))
    return s/72
target=avg_size(1,1.0)/2
print("target avg %.3f" % target)
lo,hi=0.01,1.0
for _ in range(20):
    mid=(lo+hi)/2
    if avg_size(2,mid)<target: lo=mid
    else: hi=mid
print("zero2 R needed %.3f  avg %.3f" % ((lo+hi)/2, avg_size(2,(lo+hi)/2)))
