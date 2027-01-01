from mpmath import mp, zeta, gamma, pi, digamma, diff
mp.dps=25
def L1(s):
    # xi'/xi
    return 1/s+1/(s-1)-mp.log(pi)/2+digamma(s/2)/2+mp.diff(lambda z: mp.log(zeta(z)),s)
count=0; pos=0; worst=(9e9,None)
for i in range(1001,2001):
    t=mp.mpf(i)/10
    s=mp.mpf('0.5')+1j*t
    l1=L1(s)
    l2=diff(L1,s)
    # margin sign = Re(l2) since log' horizontal = Re(l1)=0 at center
    curv=mp.re(l2)
    count+=1
    if curv>0: pos+=1
    if curv<worst[0]: worst=(curv,t)
    if i%200==0: print("progress",i,flush=True)
print("scanned",count,"positive curvature",pos)
print("worst curvature",mp.nstr(worst[0],12),"at t=",worst[1])
