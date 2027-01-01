from mpmath import mp, zeta, zetazero
mp.dps=10
zeros=[zetazero(n) for n in range(1,102)]
vals=[]
for i in range(100):
    t1=float(zeros[i].imag); t2=float(zeros[i+1].imag)
    m=0.0
    for k in range(21):
        t=t1+(t2-t1)*k/20
        v=float(abs(zeta(0.5+1j*t)))
        if v>m: m=v
    vals.append(m)
print("ceiling up avg %.3f min %.3f max %.3f"%(
    sum(vals)/len(vals),min(vals),max(vals)))
for lo,hi in [(0,25),(25,50),(50,75),(75,100)]:
    seg=vals[lo:hi]
    print("zeros %d-%d avg ceiling %.3f"%(lo+1,hi,sum(seg)/len(seg)))
