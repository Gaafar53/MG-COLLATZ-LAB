from mpmath import mp, zeta
mp.dps=10
for sigma in [0,0.25,0.5,0.75,1]:
    best=(9e9,None)
    for k in range(200,401):
        t=k*0.05
        v=abs(zeta(sigma+1j*t))
        if v<best[0]: best=(v,t)
    print("sigma=%.2f smallest %.4f at t=%.2f" % (sigma,best[0],best[1]))
