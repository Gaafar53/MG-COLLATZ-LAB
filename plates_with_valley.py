def plate_force(x):
    f=0.0
    for n in range(-20,21):
        for xi,q in [(2*n+x,1),(2*n-x,-1)]:
            if abs(x-xi)<1e-9:
                continue
            d=x-xi
            f+=q*d/abs(d)**3
    return f

for k in [0,5,10,20,50]:
    print("valley strength k =",k)
    for x in [0.55,0.6,0.7]:
        total=plate_force(x)-k*(x-0.5)
        print(" x=%.2f total force %+.3f"%(x,total))
