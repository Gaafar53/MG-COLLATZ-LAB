import math, subprocess
from mpmath import mp, siegeltheta, zetazero
mp.dps=15
ts=[float(zetazero(n).imag) for n in range(1,101)]
print("height  actual_count  theta_predicts  wobble S")
rows=[]
for T in [20,30,50,80,100,120]:
    actual=sum(1 for t in ts if t<T)
    predicted=float(siegeltheta(T))/math.pi+1
    print("%6d  %12d  %14.2f  %+.2f"%(T,actual,predicted,actual-predicted))
    rows.append((T,actual,predicted,actual-predicted))
with open("ELEVATOR_WOBBLE.md","w") as f:
    f.write("# Elevator wobble S(t)\n\n| Height | Actual | Theta predicts | Wobble |\n|---|---|---|---|\n")
    for T,a,p,w in rows: f.write("| %d | %d | %.2f | %+.2f |\n"%(T,a,p,w))
subprocess.run(["git","add","elevator_wobble.py","ELEVATOR_WOBBLE.md"])
subprocess.run(["git","commit","-m","elevator wobble S(t)"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-200:])
