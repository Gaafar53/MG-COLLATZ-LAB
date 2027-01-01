import mpmath as mp
mp.mp.dps=40
def quartet(T,a,gamma):
    u=T-gamma; v=T+gamma
    return 2*((u*u-a*a)/(u*u+a*a)**2+(v*v-a*a)/(v*v+a*a)**2)
gamma=mp.mpf("25")
for a_str in ["0.05","0.1","0.25","0.4","0.49"]:
    a=mp.mpf(a_str)
    root=mp.findroot(lambda d: quartet(gamma+d,a,gamma), a)
    print("a=%s flip distance %s ratio %s"%(a_str,mp.nstr(root,15),mp.nstr(root/a,15)))
