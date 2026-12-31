from mpmath import mp, zeta, zetazero, gamma, pi, diff
mp.dps=15
def xi(s):
    return 0.5*s*(s-1)*pi**(-s/2)*gamma(s/2)*zeta(s)
def radius_dir(rho,d,limit):
    r=0.0
    while r<5:
        r+=0.01
        if abs(xi(rho+d*r))>limit:
            return r
    return None
ratios=[]
for n in range(1,51):
    rho=zetazero(n)
    limit=float(abs(diff(xi,rho)))*0.5
    rl=radius_dir(rho,1,limit)+radius_dir(rho,-1,limit)
    up=radius_dir(rho,1j,limit); down=radius_dir(rho,-1j,limit)
    if up is None:
        print("zero %d up open, diameter RL=%.2f down=%.2f"%(n,rl,down))
    else:
        ratios.append(rl/(up+down))
if ratios:
    print("closed rings avg ratio %.3f count %d"%(sum(ratios)/len(ratios),len(ratios)))
