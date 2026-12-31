def factor(a,t,rho_a,rho_t):
    # distance from point (a,t) to fake zero and its mirror partner
    d1=((a-rho_a)**2+(t-rho_t)**2)**0.5
    d2=((a-(1-rho_a))**2+(t-rho_t)**2)**0.5
    return d1*d2

for rho_a in [0.5,0.6,0.7,0.8]:
    vals=[]
    a=0.05
    while a<0.96:
        vals.append((factor(a,20.0,rho_a,20.0),round(a,2)))
        a+=0.05
    vals.sort()
    print("fake zero at a=%.1f, valley bottom at a=%.2f"%(rho_a,vals[0][1]))
