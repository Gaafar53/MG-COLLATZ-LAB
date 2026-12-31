import random, statistics
from mpmath import mp, zeta, gamma, pi
mp.dps=15
def xi(s):
    return 0.5*s*(s-1)*pi**(-s/2)*gamma(s/2)*zeta(s)
random.seed(2)
ratios=[]
wins=0
for _ in range(50):
    t=random.uniform(10,250)
    vals=[]
    a=0.05
    while a<0.96:
        vals.append((float(abs(xi(a+1j*t))),round(a,2)))
        a+=0.05
    vals.sort()
    if vals[0][1]==0.5:
        wins+=1
    ratios.append(float(abs(xi(0.9+1j*t))/abs(xi(0.5+1j*t))))
print("center is minimum:",wins,"of 50")
print("median ratio at a=0.9: %.3f"%statistics.median(ratios))
