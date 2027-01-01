from mpmath import mp, zeta, zetazero
mp.dps=10
zeros=[zetazero(n) for n in range(1,11)]
def radius_right(point,limit):
    r=0.0
    while r<3:
        r+=0.02
        if abs(zeta(point+r))>limit:
            return r
    return None

for i in range(3):
    mid=(zeros[i]+zeros[i+1])/2
    print("midpoint between",i+1,i+2,"value %.2f"%abs(zeta(mid)))
    for limit in [2.5,3.0]:
        r=radius_right(mid,limit)
        print(" limit %.1f right=%s"%(limit,"open" if r is None else "%.2f"%r))
