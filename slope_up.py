import subprocess
from mpmath import mp, zeta, zetazero, diff, log, digamma, pi

mp.dps = 30

def total_force(x, t):
    s = mp.mpc((1+x)/2, t)
    pz = diff(lambda u: zeta(u), s)/zeta(s)
    pp = 1/s + 1/(s-1)
    pg = -log(pi)/2 + digamma(s/2)/2
    return (pz+pp+pg).real

rows=[]
print("between   height    slope at center   gamma background")
for n in [1,2,5,10,20,50,100]:
    t = (zetazero(n).imag + zetazero(n+1).imag)/2
    slope = float((total_force(mp.mpf('0.1'),t) - total_force(mp.mpf('-0.1'),t)) / mp.mpf('0.2'))
    s = mp.mpc('0.5', t)
    gam = float((-log(pi)/2 + digamma(s/2)/2).real)
    print("%d-%-7d %8.2f   %10.4f        %10.4f"%(n,n+1,float(t),slope,gam))
    rows.append((n,float(t),slope,gam))

with open("SLOPE_UP.md","w") as f:
    f.write("# Restoring slope and background going up\n\n")
    f.write("| Between | Height | Slope | Gamma |\n|---|---|---|---|\n")
    for n,t,sl,g in rows:
        f.write("| %d-%d | %.2f | %.4f | %.4f |\n"%(n,n+1,t,sl,g))

subprocess.run(["git","add","slope_up.py","SLOPE_UP.md"])
subprocess.run(["git","commit","-m","restoring slope going up"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-300:])
