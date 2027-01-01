import math
for beta in [0.5,0.6,0.7,0.9]:
    print("beta=%.1f wave size x^beta/gamma, gamma=100" % beta)
    for x in [100,10000,1000000,10**8]:
        print(" x=%9d size %.2f" % (x, x**beta/100))
