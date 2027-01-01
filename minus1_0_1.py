import subprocess
from mpmath import mp, zeta
mp.dps=15
for s in [-2,-1,-0.5,0,0.5,0.9,0.99,1.01,2]:
    print("s=%6.2f  zeta=%s"%(s, zeta(s)))
