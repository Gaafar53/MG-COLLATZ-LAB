import subprocess, math, cmath
from mpmath import mp, zeta, zetazero, diff

mp.dps = 30
t0 = float((zetazero(10).imag + zetazero(11).imag)/2)

def true_force(t):
    s = complex(0.5, t)
    return -complex(diff(lambda u: zeta(u), s)/zeta(s))

print("point value:", true_force(t0))
for sig in [1,1.5,2,3]:
    # Gaussian average over t with width 1/sigma
    width = 1.0/sig
    total=0j; wsum=0
    for k in range(-40,41):
        dt = k*width/10
        w = math.exp(-(dt*dt)/(2*width*width))
        total += w*true_force(t0+dt); wsum += w
    avg = total/wsum
    print("sigma=%.1f width=%.3f average=%+.4f %+.4fi"%(sig,width,avg.real,avg.imag))
