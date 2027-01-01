def force(x):
    # charge between grounded plates at 0 and 1, image charges
    f=0.0
    for n in range(-20,21):
        for xi,q in [(2*n+x,1),(2*n-x,-1)]:
            if abs(x-xi)<1e-9:
                continue
            d=x-xi
            f+=q*d/abs(d)**3
    return f

for x in [0.5,0.55,0.6,0.7,0.8,0.9]:
    print("charge at %.2f force %+.3f"%(x,force(x)))
