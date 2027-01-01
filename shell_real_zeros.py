import mpmath as mp
mp.mp.dps=30
T=mp.mpf("27")
shells=[(0,5),(5,10),(10,20),(20,40),(40,mp.inf)]
values=[mp.mpf(0) for _ in shells]; counts=[0]*len(shells)
for n in range(1,31):
    gamma=mp.im(mp.zetazero(n))
    contrib=1/(T-gamma)**2+1/(T+gamma)**2
    d=abs(T-gamma)
    for i,(lo,hi) in enumerate(shells):
        if lo<=d<hi:
            values[i]+=contrib; counts[i]+=1; break
for (lo,hi),c,v in zip(shells,counts,values):
    print("[%s,%s) count %d contribution %s"%(lo,hi,c,mp.nstr(v,12)))
print("total first 30 zeros:",mp.nstr(sum(values),12))
