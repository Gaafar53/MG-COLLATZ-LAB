from mpmath import mp, zeta, zetazero, gamma, pi
mp.dps=15
zeros=[zetazero(n) for n in range(1,102)]
parts={"zeta":[],"gamma_part":[],"s_part":[],"xi":[]}
for i in range(100):
    t=float((zeros[i].imag+zeros[i+1].imag)/2)
    for name,f in [
        ("zeta",lambda s: zeta(s)),
        ("gamma_part",lambda s: pi**(-s/2)*gamma(s/2)),
        ("s_part",lambda s: 0.5*s*(s-1)),
        ("xi",lambda s: 0.5*s*(s-1)*pi**(-s/2)*gamma(s/2)*zeta(s)),
    ]:
        r=abs(f(0.9+1j*t))/abs(f(0.5+1j*t))
        parts[name].append(float(r))
for name,vals in parts.items():
    print("%-10s avg ratio 0.9/0.5 = %.3f"%(name,sum(vals)/len(vals)))
