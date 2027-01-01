import math, cmath, time
from mpmath import mp, zeta, zetazero
mp.dps=10

now=time.localtime()
seconds=now.tm_hour*3600+now.tm_min*60+now.tm_sec
frac=seconds/86400
th=2*math.pi*frac
rho=zetazero(1); R=0.2
p=rho+R*complex(math.cos(th),math.sin(th))
z=complex(zeta(p))
print("time now: %02d:%02d:%02d" % (now.tm_hour,now.tm_min,now.tm_sec))
print("day fraction: %.4f" % frac)
print("angle on ring: %.1f degrees" % math.degrees(th))
print("point: a=%.3f t=%.3f" % (p.real,p.imag))
print("zeta value: %.3f %+.3fj  size %.3f phase %.1f" %
      (z.real,z.imag,abs(z),math.degrees(cmath.phase(z))))
