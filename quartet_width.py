import mpmath as mp
mp.mp.dps=30
def quartet(T,a,gamma):
    u=T-gamma; v=T+gamma
    return 2*((u*u-a*a)/(u*u+a*a)**2+(v*v-a*a)/(v*v+a*a)**2)
a=mp.mpf("0.25"); gamma=mp.mpf("25")
for d in ["0","0.1","0.2","0.25","0.3","0.5","1","2"]:
    T=gamma+mp.mpf(d)
    print("distance %s quartet %s"%(d,mp.nstr(quartet(T,a,gamma),10)))
