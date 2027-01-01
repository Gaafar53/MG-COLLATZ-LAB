from mpmath import mp, zeta, gamma, pi
mp.dps=15
def xi(s):
    return 0.5*s*(s-1)*pi**(-s/2)*gamma(s/2)*zeta(s)
center_count=0; total=0
t=10.0
while t<60:
    best_a=None; best=None
    a=0.05
    while a<=0.95:
        v=float(abs(xi(a+1j*t)))
        if best is None or v<best:
            best=v; best_a=a
        a+=0.05
    total+=1
    if abs(best_a-0.5)<0.03:
        center_count+=1
    else:
        print("t=%.1f min at a=%.2f" % (t,best_a))
    t+=1.3
print("min at center: %d of %d heights" % (center_count,total))
