import subprocess, math
from mpmath import mp, zeta, zetazero, diff, log, digamma, pi

mp.dps = 30
zeros = [float(zetazero(i).imag) for i in range(1,202)]

def total_force(x, t):
    s = mp.mpc((1+x)/2, t)
    pz = diff(lambda u: zeta(u), s)/zeta(s)
    pp = 1/s + 1/(s-1)
    pg = -log(pi)/2 + digamma(s/2)/2
    return float((pz+pp+pg).real)

rows=[]
print("n    real slope   product k=1   k=5    k=20   k=100")
for n in [1,5,10,20,50,100]:
    t = (zeros[n-1]+zeros[n])/2
    real = (total_force(0.1,t)-total_force(-0.1,t))/0.2
    vals=[]
    for k in [1,5,20,100]:
        total=0.0
        for j in range(max(0,n-k), min(len(zeros),n+k)):
            d = t-zeros[j]
            total += 0.5/(d*d)
        vals.append(total)
    print("%-4d %10.4f %11.4f %7.4f %7.4f %7.4f"%(n,real,*vals))
    rows.append((n,real,vals))

with open("SLOPE_PRODUCT.md","w") as f:
    f.write("# Slope: real vs zero product sum\n\n")
    f.write("| n | Real | k=1 | k=5 | k=20 | k=100 |\n|---|---|---|---|---|---|\n")
    for n,r,v in rows:
        f.write("| %d | %.4f | %.4f | %.4f | %.4f | %.4f |\n"%(n,r,*v))

subprocess.run(["git","add","slope_product.py","SLOPE_PRODUCT.md"])
subprocess.run(["git","commit","-m","slope zero product sum"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-300:])
