from mpmath import mp, zeta, gamma, pi
import statistics
mp.dps=15
def xi(s):
    return 0.5*s*(s-1)*pi**(-s/2)*gamma(s/2)*zeta(s)
for t_center in [20,50,100,200]:
    ratios=[]
    t=t_center-10
    while t<t_center+10:
        base=abs(xi(0.5+1j*t))
        if base>0:
            ratios.append(float(abs(xi(0.9+1j*t))/base))
        t+=0.7
    print("height ~%3d median size ratio a=0.9 vs center: %.3f" %
          (t_center, statistics.median(ratios)))
