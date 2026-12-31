from mpmath import mp, zeta, zetazero
mp.dps=15
def radius_dir(rho,d,limit=0.5):
    r=0.0
    while r<5:
        r+=0.01
        if abs(zeta(rho+d*r))>limit:
            return r
    return 5.0
ratios=[]
for n in range(1,101):
    rho=zetazero(n)
    rl=radius_dir(rho,1)+radius_dir(rho,-1)
    ud=radius_dir(rho,1j)+radius_dir(rho,-1j)
    ratios.append(rl/ud)
print("avg diameter ratio RL/UD %.3f"%(sum(ratios)/len(ratios)))
print("min %.3f max %.3f"%(min(ratios),max(ratios)))
print("stretched sideways (ratio>1):",sum(1 for r in ratios if r>1),"of 100")
