import math
ly_km=9.4607e12
for label,circ in [("circumference 1000 ly",1000),("radius 1000 ly",2*math.pi*1000)]:
    R=circ/(2*math.pi)
    print("%s: R=%.1f ly  circumference %.0f ly" % (label,R,circ))
    print("  in km %.3g  one turn at light speed %.0f years" % (circ*ly_km,circ))
    print("  degrees per year %.4f" % (360/circ))
