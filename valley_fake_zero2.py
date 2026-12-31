def factor(a,t,rho_a,rho_t):
    d1=((a-rho_a)**2+(t-rho_t)**2)**0.5
    d2=((a-(1-rho_a))**2+(t-rho_t)**2)**0.5
    return d1*d2

for dt in [0.5,1.0,2.0,5.0]:
    print("height offset",dt)
    for rho_a in [0.5,0.6,0.7,0.8]:
        vals=[]
        a=0.05
        while a<0.96:
            vals.append((factor(a,20.0+dt,rho_a,20.0),round(a,2)))
            a+=0.05
        vals.sort()
        print(" fake zero a=%.1f valley bottom a=%.2f"%(rho_a,vals[0][1]))
