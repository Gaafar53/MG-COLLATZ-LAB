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

for n in [1,5,10,20,50]:
    rho=zetazero(n)
    slope=float(abs(diff(xi,rho)))
    limit=slope*0.5
    vals={}
    for name,d in [("right",1),("up",1j),("left",-1),("down",-1j)]:
        v=radius_dir(rho,d,limit)
        vals[name]="%.2f"%v if v else "open"
    print("zero %2d t=%6.1f right=%s up=%s left=%s down=%s"%(
        n,rho.imag,vals["right"],vals["up"],vals["left"],vals["down"]))
