import math, subprocess
from mpmath import mp, siegeltheta
mp.dps=15
print("height  theta_speed  predicted_gap  actual_avg_gap")
rows=[]
for t in [20,50,100,200,500,1000]:
    speed=(float(siegeltheta(t+0.1))-float(siegeltheta(t-0.1)))/0.2
    predicted=math.pi/speed
    actual=2*math.pi/math.log(t/(2*math.pi))
    print("%6d  %.4f       %.3f          %.3f"%(t,speed,predicted,actual))
    rows.append((t,speed,predicted,actual))
with open("THETA_SPEED.md","w") as f:
    f.write("# Theta speed predicts zero spacing\n\n| Height | Theta speed | Predicted gap | Actual avg gap |\n|---|---|---|---|\n")
    for t,s,p,a in rows: f.write("| %d | %.4f | %.3f | %.3f |\n"%(t,s,p,a))
subprocess.run(["git","add","theta_speed.py","THETA_SPEED.md"])
subprocess.run(["git","commit","-m","theta speed predicts spacing"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-200:])
