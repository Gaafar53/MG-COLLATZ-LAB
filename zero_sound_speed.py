import math
from mpmath import mp, zetazero
mp.dps=10
def count_zeros(T):
    return T/(2*math.pi)*math.log(T/(2*math.pi*math.e))
for label,v in [("walking 1.4",1.4),("car 30",30),("sound 343",343),("plane 250",250)]:
    T=14.13+v
    print("%s m/s: in 1 sec reaches t=%.1f zeros about %.0f" % (label,T,count_zeros(T)))
print("zero at t=357 is about number", round(count_zeros(357)))
