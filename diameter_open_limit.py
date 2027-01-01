from mpmath import mp, zeta, zetazero
mp.dps=10
vals=[]
for n in range(1,51):
    rho=zetazero(n)
    m=0.0
    a=0.5
    while a<3.0:
        v=float(abs(zeta(a+1j*rho.imag)))
        if v>m: m=v
        a+=0.02
    vals.append(m)
    if n<=10 or n%10==0:
        print("zero %d opening limit %.3f"%(n,m))
print("avg opening limit %.3f min %.3f max %.3f"%(
    sum(vals)/len(vals),min(vals),max(vals)))
