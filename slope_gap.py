import subprocess, math
from mpmath import mp, zeta, zetazero, diff, log, digamma, pi

mp.dps = 30
zeros = [float(zetazero(i).imag) for i in range(1,122)]

def total_force(x, t):
    s = mp.mpc((1+x)/2, t)
    pz = diff(lambda u: zeta(u), s)/zeta(s)
    pp = 1/s + 1/(s-1)
    pg = -log(pi)/2 + digamma(s/2)/2
    return float((pz+pp+pg).real)

rows=[]
for n in range(1,121):
    t = (zeros[n-1]+zeros[n])/2
    gap = zeros[n]-zeros[n-1]
    slope = (total_force(0.1,t)-total_force(-0.1,t))/0.2
    rows.append((n,t,gap,slope))

for lo,hi in [(1,20),(21,40),(41,60),(61,80),(81,100),(101,120)]:
    part=[r for r in rows if lo<=r[0]<=hi]
    print("zeros %d-%d avg height %.1f avg gap %.3f avg slope %.4f"%
          (lo,hi,sum(r[1] for r in part)/len(part),
           sum(r[2] for r in part)/len(part),
           sum(r[3] for r in part)/len(part)))

gaps=[r[2] for r in rows]; slopes=[r[3] for r in rows]
mg=sum(gaps)/len(gaps); ms=sum(slopes)/len(slopes)
corr=sum((g-mg)*(s-ms) for g,s in zip(gaps,slopes))/math.sqrt(
    sum((g-mg)**2 for g in gaps)*sum((s-ms)**2 for s in slopes))
print("correlation gap vs slope: %.3f"%corr)

with open("SLOPE_GAP.md","w") as f:
    f.write("# Slope vs gap, zeros 1-120\n\nCorrelation: %.3f\n\n"%corr)
    f.write("| n | Height | Gap | Slope |\n|---|---|---|---|\n")
    for n,t,g,s in rows:
        f.write("| %d | %.2f | %.3f | %.4f |\n"%(n,t,g,s))

subprocess.run(["git","add","slope_gap.py","SLOPE_GAP.md"])
subprocess.run(["git","commit","-m","slope vs gap many zeros"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-300:])
