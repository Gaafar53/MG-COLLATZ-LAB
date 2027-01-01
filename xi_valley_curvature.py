import math
from mpmath import mp, zeta, gamma, pi
mp.dps=15
def xi(s):
    return 0.5*s*(s-1)*pi**(-s/2)*gamma(s/2)*zeta(s)
def logsize(a,t):
    return math.log(float(abs(xi(a+1j*t))))
for t in [10,20,30,40,50,75,100]:
    h=0.01
    curv=(logsize(0.5+h,t)-2*logsize(0.5,t)+logsize(0.5-h,t))/h**2
    print("t=%3d valley curvature at center %+.3f" % (t,curv))
