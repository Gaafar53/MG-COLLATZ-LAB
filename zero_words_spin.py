import math, cmath
from mpmath import mp, zeta, zetazero, diff
mp.dps=10
letters="ابتثجحخدذرزسشصضطظعغفقكلمنهوي"
word=""
for n in range(1,29):
    rho=zetazero(n)
    d=diff(lambda s: zeta(s), rho)
    ang=math.degrees(cmath.phase(complex(d)))
    idx=int((ang+180)/360*28)%28
    word+=letters[idx]
    print("zero%2d spin %+7.2f idx=%2d letter %s" % (n,ang,idx,letters[idx]))
print("word:",word)
