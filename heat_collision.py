import cmath, math
# roots of x^2 + c, x = distance along line from center
for c in [1.0,0.5,0.25,0.1,0.0,-0.1,-0.25,-0.5,-1.0]:
    r=cmath.sqrt(-c)
    print("heat c=%+.2f roots %+.3f%+.3fj and %+.3f%+.3fj" %
          (c,r.real,r.imag,-r.real,-r.imag))
