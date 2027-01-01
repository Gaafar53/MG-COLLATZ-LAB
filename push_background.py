import math, subprocess
from mpmath import mp, zeta, zetazero, diff
mp.dps=15
for n in [1,2,3,10,50]:
    t0=float(zetazero(n).imag)
    vals=[]
    for sigma in [0.4,0.6]:
        s=complex(sigma,t0)
        val=complex(diff(lambda x: zeta(x),s)/zeta(s)).real
        vals.append(val-1.0/(sigma-0.5))
    print("zero %d t=%.2f background left=%+.3f right=%+.3f avg=%+.3f"%(n,t0,vals[0],vals[1],sum(vals)/2))
