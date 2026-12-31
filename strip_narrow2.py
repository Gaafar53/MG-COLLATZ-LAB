from mpmath import mp, zeta, zetazero
mp.dps=15

def side_width(rho,limit=0.5):
    r=0.0
    while r<2:
        r+=0.01
        if abs(zeta(rho+r))>limit:
            break
    return r

for lo,hi in [(1,25),(26,50),(51,100),(101,150),(151,200)]:
    widths=[]; ts=[]
    for n in range(lo,hi+1):
        rho=zetazero(n)
        widths.append(side_width(rho)); ts.append(float(rho.imag))
    mw=sum(widths)/len(widths); mt=sum(ts)/len(ts)
    print("zeros %3d-%3d avg t=%7.1f avg width=%.3f width*log(t)=%.3f"%(
        lo,hi,mt,mw,mw*mp.log(mt)))
