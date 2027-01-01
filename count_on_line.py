from mpmath import mp, siegelz
mp.dps=10
count=0; prev=None
t=1.0
while t<50:
    v=float(siegelz(t))
    if prev is not None and v*prev<0:
        count+=1
        print("sign change near t=%.2f"%t)
    prev=v
    t+=0.1
print("zeros on line up to 50:",count)
