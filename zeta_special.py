from mpmath import mp, zeta
mp.dps=10
for s in [-2,-1,0,0.5,2]:
    print("zeta(%s) = %s" % (s, zeta(s)))
print("near 1:", zeta(1.001))
