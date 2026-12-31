def factor(a,t,rho_a,rho_t):
    d1=((a-rho_a)**2+(t-rho_t)**2)**0.5
    d2=((a-(1-rho_a))**2+(t-rho_t)**2)**0.5
    return d1*d2

for dt in [0.5,1.0,2.0]:
    print("height offset",dt)
    for rho_a in [0.5,0.6,0.7,0.8,0.9]:
        ratio=factor(0.9,20.0+dt,rho_a,20.0)/factor(0.5,20.0+dt,rho_a,20.0)
        print(" fake zero a=%.1f depth ratio=%.3f"%(rho_a,ratio))
