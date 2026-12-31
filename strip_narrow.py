from mpmath import mp, zeta, zetazero
mp.dps=15

def side_width(rho,limit=0.5):
    # walk right from zero until |zeta| exceeds limit
    r=0.0
    while r<2:
        r+=0.005
        if abs(zeta(rho+r))>limit:
            break
    return r

for n in [1,5,10,20,50,100,150,200]:
    rho=zetazero(n)
    w=side_width(rho)
    print("zero %3d t=%7.3f side width=%.3f  width*log(t)=%.3f"%(
        n,rho.imag,w,w*mp.log(rho.imag)))
