from mpmath import mp, zeta, pi, digamma, diff
mp.dps=25
def L1(s):
    return 1/s+1/(s-1)-mp.log(pi)/2+digamma(s/2)/2+diff(lambda z: mp.log(zeta(z)),s)
worst=(9e9,None); count=0; pos=0
for i in range(1000,1201):
    t=mp.mpf(i)/100
    s=mp.mpf('0.5')+1j*t
    curv=mp.re(diff(L1,s))
    count+=1
    if curv>0: pos+=1
    if curv<worst[0]: worst=(curv,t)
print("scanned",count,"positive",pos)
print("worst curvature",mp.nstr(worst[0],12),"at t=",worst[1])
