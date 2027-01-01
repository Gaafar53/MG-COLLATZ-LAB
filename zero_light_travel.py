import math
c=299792458
def count_zeros(T):
    return T/(2*math.pi)*math.log(T/(2*math.pi*math.e))
for label,dt in [("1 ns",1e-9),("1 us",1e-6),("1 ms",1e-3),("1 sec",1)]:
    T=14.13+c*dt
    print("%s: reaches t=%.3g  zeros passed about %.3g" % (label,T,count_zeros(T)))
