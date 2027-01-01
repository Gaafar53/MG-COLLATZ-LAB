import math
c=299792458
for R in [0.01,0.1,0.5,1.0,2.0]:
    circ=2*math.pi*R
    t=circ/c
    print("R=%.2f circumference %.3f m  one turn %.2f ns  turns/sec %.3g" %
          (R,circ,t*1e9,1/t))
print("light travel in 1 sec:",c,"m")
