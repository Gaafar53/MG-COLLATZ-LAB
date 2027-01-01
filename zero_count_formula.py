import math
def N_formula(T):
    return T/(2*math.pi)*math.log(T/(2*math.pi)) - T/(2*math.pi) + 7/8
actual={50:10,75:18,100:29,200:79,236:100}
for T,count in actual.items():
    print("T=%3d actual %3d formula %6.2f diff %+.2f" %
          (T,count,N_formula(T),count-N_formula(T)))
