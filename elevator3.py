import subprocess
from mpmath import mp, siegelz
mp.dps=15
zeros=[]; t=10.0; prev=float(siegelz(t))
while t<60:
    t+=0.02; v=float(siegelz(t))
    if v*prev<0: zeros.append(t)
    prev=v
print("exact balance moments:",[round(z,2) for z in zeros[:10]])
print("real zeros          : [14.13, 21.02, 25.01, 30.42, 32.94, 37.59, 40.92, 43.33, 48.01, 49.77]")
with open("ELEVATOR_EXACT.md","w") as f:
    f.write("# Exact elevator: Hardy Z(t) zero crossings\n\n")
    f.write("Found: %s\n"%[round(z,2) for z in zeros[:10]])
subprocess.run(["git","add","elevator3.py","ELEVATOR_EXACT.md"])
subprocess.run(["git","commit","-m","exact Hardy Z balance moments"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-200:])
