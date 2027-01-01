import mpmath as mp
mp.mp.dps=40
def critical_pair(T,gamma):
    return 1/(T-gamma)**2+1/(T+gamma)**2
def quartet(T,a,gamma):
    u=T-gamma; v=T+gamma
    return 2*((u*u-a*a)/(u*u+a*a)**2+(v*v-a*a)/(v*v+a*a)**2)
T=mp.mpf("25")
critical=sum(critical_pair(T,g) for g in [mp.mpf("14"),mp.mpf("21")])
print("critical:",mp.nstr(critical,10))
for a in ["0.05","0.1","0.25","0.4","0.49"]:
    q=quartet(T,mp.mpf(a),mp.mpf("25"))
    print("a=%s quartet %s combined %s bound %s"%(a,mp.nstr(q,10),mp.nstr(critical+q,10),mp.nstr(-4/mp.mpf(a)**2,10)))
