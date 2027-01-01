from mpmath import mp, zeta, zetazero
mp.dps=10
zeros=[zetazero(n) for n in range(1,21)]
for a0 in [0.3,0.5,0.7,0.9]:
    vals=[]
    for rho in zeros:
        t=float(rho.imag); m=0.0; a=a0
        while a<3.0:
            v=float(abs(zeta(a+1j*t)))
            if v>m: m=v
            a+=0.02
        vals.append(m)
    print("start a=%.1f avg opening limit %.3f"%(a0,sum(vals)/len(vals)))
