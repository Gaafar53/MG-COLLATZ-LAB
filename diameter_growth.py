from mpmath import mp, zeta, zetazero
mp.dps=10
def radius_dir(rho,d,limit):
    r=0.0
    while r<3:
        r+=0.02
        if abs(zeta(rho+d*r))>limit:
            return r
    return None

for n in [1,10,50]:
    rho=zetazero(n)
    print("zero",n,"t=%.1f"%rho.imag)
    for limit in [0.25,0.5,0.75,1.0,1.25,1.5,2.0]:
        right=radius_dir(rho,1,limit)
        left=radius_dir(rho,-1,limit)
        if right is None:
            print(" limit %.2f diameter RL=open left=%.2f"%(limit,left))
        else:
            print(" limit %.2f diameter RL=%.2f"%(limit,right+left))
