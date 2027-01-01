import math
for t in [14.1,49.8,143.1,500.0]:
    print("t=%6.1f"%t)
    for d in [0.1,0.2,0.3]:
        factor=(t/(2*math.pi))**(2*d)
        print(" displacement %.1f left partner stronger x%.2f"%(d,factor))
