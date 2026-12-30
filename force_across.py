import subprocess
from mpmath import mp, zeta, zetazero, diff, log, digamma, pi

mp.dps = 30
t = (zetazero(10).imag + zetazero(11).imag)/2

def parts(x):
    # x in w coordinates, s = (w+1)/2, w = x + i*2t
    s = mp.mpc((1+x)/2, t)
    pz = diff(lambda u: zeta(u), s)/zeta(s)
    pp = 1/s + 1/(s-1)
    pg = -log(pi)/2 + digamma(s/2)/2
    return pz.real, pp.real, pg.real, (pz+pp+pg).real

rows=[]
print("x      zeta(primes)  pole    gamma    total")
for x in ['-0.9','-0.6','-0.3','-0.1','0','0.1','0.3','0.6','0.9']:
    z,p,g,tot = parts(mp.mpf(x))
    print("%-6s %+11.4f %+7.4f %+8.4f %+8.4f"%(x,z,p,g,tot))
    rows.append((x,z,p,g,tot))

with open("FORCE_ACROSS.md","w") as f:
    f.write("# Force balance across center, between zeros 10-11\n\n")
    f.write("| x | Zeta | Pole | Gamma | Total |\n|---|---|---|---|---|\n")
    for x,z,p,g,tot in rows:
        f.write("| %s | %+.4f | %+.4f | %+.4f | %+.4f |\n"%(x,z,p,g,tot))

subprocess.run(["git","add","force_across.py","FORCE_ACROSS.md"])
subprocess.run(["git","commit","-m","force across center between zeros"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-300:])
