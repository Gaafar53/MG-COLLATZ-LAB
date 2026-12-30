import math, subprocess
from mpmath import mp, siegeltheta
mp.dps=15
def Z(t):
    theta=float(siegeltheta(t))
    N=int(math.sqrt(t/(2*math.pi)))
    return 2*sum(math.cos(theta-t*math.log(n))/math.sqrt(n) for n in range(1,N+1))
zeros=[]; t=10.0; prev=Z(t)
while t<120:
    t+=0.02; v=Z(t)
    if v*prev<0: zeros.append(t)
    prev=v
print("balance moments:",len(zeros))
print("first:",[round(z,2) for z in zeros[:10]])
print("real zeros first: 14.13 21.02 25.01 30.42 32.94 37.59 40.92 43.33 48.01 49.77")
gaps=[zeros[i+1]-zeros[i] for i in range(len(zeros)-1)]
norm=[]
for i in range(len(gaps)):
    avg=2*math.pi/math.log(zeros[i]/(2*math.pi))
    norm.append(gaps[i]/avg)
for name,lo,hi in [("small",0,0.5),("medium",0.5,1.0),("big",1.0,1.5),("huge",1.5,99)]:
    print(name,"%.1f%%"%(100*sum(1 for v in norm if lo<=v<hi)/len(norm)))
print("real zeros: small 5.0 medium 51.8 big 33.2 huge 10.1")
with open("ELEVATOR.md","w") as f:
    f.write("# Elevator model: zero as balance moment, center is zero\n\n")
    f.write("Prime waves only: small 19.7, medium 42.3, big 19.0, huge 19.0 (no repulsion)\n")
    f.write("Riemann-Siegel Z(t): zeros found %d, first %s\n"%(len(zeros),[round(z,2) for z in zeros[:5]]))
subprocess.run(["git","add","elevator.py","elevator2.py","ELEVATOR.md"])
subprocess.run(["git","commit","-m","elevator balance model vs Riemann-Siegel"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-200:])
