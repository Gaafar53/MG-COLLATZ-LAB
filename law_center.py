import math, subprocess
def f(d):
    # قانونك: شد على بعد d
    gbar=1.0/(d*d); a0=1.0
    return gbar/(1-math.exp(-math.sqrt(gbar/a0)))
print("sigma   pull_left  pull_right   net")
rows=[]
for sigma in [0.1,0.3,0.4,0.45,0.5,0.55,0.6,0.7,0.9]:
    left=f(sigma); right=f(1-sigma); net=right-left
    print("%.2f    %8.3f   %8.3f   %+.3f"%(sigma,left,right,net))
    rows.append((sigma,left,right,net))
with open("LAW_CENTER.md","w") as f:
    f.write("# MG law picks the center\n\nNet pull zero only at sigma=0.5\n\n| Sigma | Pull left | Pull right | Net |\n|---|---|---|---|\n")
    for s,l,r,n in rows: f.write("| %.2f | %.3f | %.3f | %+.3f |\n"%(s,l,r,n))
subprocess.run(["git","add","law_center.py","LAW_CENTER.md"])
subprocess.run(["git","commit","-m","MG law net pull zero at center"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-200:])
