import math
from mpmath import mp, zeta, zetazero
mp.dps=10
def avg_size(n,R):
    s=0
    for k in range(72):
        th=2*math.pi*k/72
        s+=abs(complex(zeta(zetazero(n)+R*complex(math.cos(th),math.sin(th)))))
    return s/72
target=avg_size(1,1.0)
print("target avg %.3f" % target)
for n in [1,2,3,4,5]:
    lo,hi=0.01,2.0
    for _ in range(18):
        mid=(lo+hi)/2
        if avg_size(n,mid)<target: lo=mid
        else: hi=mid
    print("zero%d R needed %.3f" % (n,(lo+hi)/2))
