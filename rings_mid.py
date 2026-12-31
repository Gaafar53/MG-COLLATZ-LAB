from mpmath import mp, zeta, zetazero
mp.dps=15
zeros=[zetazero(n) for n in range(1,101)]
vals=[]
for i in range(99):
    mid=(zeros[i]+zeros[i+1])/2
    vals.append(abs(zeta(mid)))
vals_f=[float(v) for v in vals]
print("midpoint |zeta| avg %.2f min %.2f max %.2f"%(
    sum(vals_f)/len(vals_f),min(vals_f),max(vals_f)))
for lo,hi in [(0,25),(25,50),(50,75),(75,99)]:
    seg=vals_f[lo:hi]
    print("zeros %d-%d avg midpoint %.2f"%(lo+1,hi,sum(seg)/len(seg)))
