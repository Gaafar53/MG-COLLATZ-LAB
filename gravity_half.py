import math
from mpmath import mp, zeta, gamma, pi
mp.dps=10
def xi(s):
    return 0.5*s*(s-1)*pi**(-s/2)*gamma(s/2)*zeta(s)
t=14.1347
def V(sigma):
    return math.log(abs(xi(sigma+1j*t))+1e-12)
for sigma in [0.1,0.3,0.5,0.7,0.9]:
    force=-(V(sigma+0.01)-V(sigma-0.01))/0.02
    print("sigma=%.1f force=%+.2f %s" % (sigma,force,"toward center" if (sigma-0.5)*force<0 else ""))
# ball falling in the well
x,v=0.9,0.0
for step in range(41):
    if step%5==0: print("time %2d sigma %.3f speed %+.3f" % (step,x,v))
    force=-(V(x+0.01)-V(x-0.01))/0.02
    v+=force*0.02; v*=0.98; x+=v*0.02
