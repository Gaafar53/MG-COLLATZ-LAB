from mpmath import mp, zetazero
import math, subprocess
mp.dps = 25

def psi_true(x):
    total, sieve = 0.0, [True]*(int(x)+1)
    for p in range(2, int(x)+1):
        if sieve[p]:
            for m in range(p*p, int(x)+1, p): sieve[m] = False
            pk = p
            while pk <= x:
                total += math.log(p)
                if pk > x//p: break
                pk *= p
    return total

zeros_t = [float(zetazero(n).imag) for n in range(1, 51)]
print("got 50 zeros")

def psi_approx(x, N):
    total = x - math.log(2*math.pi) - 0.5*math.log(1-x**-2)
    for t in zeros_t[:N]:
        angle = t*math.log(x)
        real = math.sqrt(x)*(0.5*math.cos(angle)+t*math.sin(angle))/(0.25+t*t)
        total -= 2*real
    return total

XMAX, W, H, PAD = 100, 900, 500, 50
def sx(x): return PAD + (x/XMAX)*(W-2*PAD)
def sy(y): return H-PAD - (y/XMAX)*(H-2*PAD)

def polyline(points, color):
    pts = " ".join("%.1f,%.1f" % (sx(x), sy(y)) for x,y in points)
    return '<polyline points="' + pts + '" fill="none" stroke="' + color + '" stroke-width="2"/>'

xs = [2 + i*0.25 for i in range(int((XMAX-2)/0.25)+1)]
true_pts = [(x, psi_true(x)) for x in xs]
a1_pts = [(x, psi_approx(x,1)) for x in xs]
a50_pts = [(x, psi_approx(x,50)) for x in xs]

lines = []
lines.append(chr(60) + 'svg xmlns=' + chr(34) + 'http://www.w3.org/2000/svg' + chr(34) + ' width=' + chr(34) + '900' + chr(34) + ' height=' + chr(34) + '500' + chr(34) + chr(62))
lines.append('<text x="50" y="30" font-size="20" font-family="sans-serif">Riemann: zeros draw the primes psi(x)</text>')
lines.append('<line x1="50" y1="450" x2="850" y2="450" stroke="black"/>')
lines.append('<line x1="50" y1="50" x2="50" y2="450" stroke="black"/>')
lines.append(polyline(a1_pts, "orange"))
lines.append(polyline(a50_pts, "blue"))
lines.append(polyline(true_pts, "red"))
lines.append('<text x="640" y="70" fill="red" font-family="sans-serif">red = true psi(x) primes</text>')
lines.append('<text x="640" y="95" fill="blue" font-family="sans-serif">blue = 50 zeros</text>')
lines.append('<text x="640" y="120" fill="orange" font-family="sans-serif">orange = 1 zero</text>')
lines.append('<text x="820" y="485" font-family="sans-serif">x=100</text>')
lines.append('</svg>')

open("riemann_plot.svg","w").write("\n".join(lines))
print("saved riemann_plot.svg")

with open("README.md","w") as f:
    f.write("# MG-COLLATZ-LAB\n\n## Riemann: zeros draw the primes\n\n![Riemann plot](riemann_plot.svg)\n\nRed = true psi(x) from primes. Blue = 50 zeros. Orange = 1 zero.\n")

subprocess.run(["git","add","riemann_plot.svg","riemann_plot.py","README.md"])
subprocess.run(["git","commit","-m","riemann plot zeros draw primes"])
r = subprocess.run(["git","push"], capture_output=True, text=True)
print("github:", "OK" if r.returncode==0 else r.stderr[-200:])
