import math
for t in [100,1000,10000,1000000,10**12]:
    width=1/(57*math.log(t))
    print("t=%12.0f forbidden from a=%.6f to 1, width %.6f"%(t,1-width,width))
