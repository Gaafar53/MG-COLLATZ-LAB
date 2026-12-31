from mpmath import mp, zeta, zetazero
mp.dps=15

def radius_dir(rho,d,limit):
    r=0.0
    while r<5:
        r+=0.01
        if abs(zeta(rho+d*r))>limit:
            return r
    return None

for limit in [0.5,1.0,1.5,2.0]:
    print("limit",limit)
    for n in [1,10,50]:
        rho=zetazero(n)
        right=radius_dir(rho,1,limit)
        left=radius_dir(rho,-1,limit)
        print(" zero %2d right=%s left=%s"%(n,
            "%.2f"%right if right else "open",
            "%.2f"%left if left else "open"))
