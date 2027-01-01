import math, cmath, time, sys
from mpmath import mp, zeta, zetazero
mp.dps=10
rho=zetazero(1); R=0.2
prev=None; total=0.0
for sec in range(7):
    th=2*math.pi*sec/6
    p=rho+R*complex(math.cos(th),math.sin(th))
    z=complex(zeta(p))
    ang=cmath.phase(z)
    if prev is not None:
        d=ang-prev
        while d>math.pi: d-=2*math.pi
        while d<-math.pi: d+=2*math.pi
        total+=d
    prev=ang
    bar="#"*sec + "-"*(6-sec)
    sys.stdout.write("\rhour %d/6 [%s] angle %5.1f size %.3f turns %.3f" %
                     (sec,bar,math.degrees(th),abs(z),total/(2*math.pi)))
    sys.stdout.flush()
    if sec<6:
        time.sleep(1)
print("\ndone: one full turn in 6 hours, 4 turns per day")
