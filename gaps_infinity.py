import math, subprocess
print("height        avg_gap    zeros_per_100")
rows=[]
for t in [14,100,1000,10000,100000,1000000,10000000,100000000]:
    gap=2*math.pi/math.log(t/(2*math.pi))
    print("%-12d  %.4f     %.1f"%(t,gap,100/gap))
    rows.append((t,gap,100/gap))
with open("GAPS_INFINITY.md","w") as f:
    f.write("# Zero gaps going to infinity\n\nAverage gap = 2pi / log(t/2pi)\n\n| Height | Avg gap | Zeros per 100 |\n|---|---|---|\n")
    for t,g,n in rows: f.write("| %d | %.4f | %.1f |\n"%(t,g,n))
subprocess.run(["git","add","gaps_infinity.py","GAPS_INFINITY.md"])
subprocess.run(["git","commit","-m","zero gaps shrinking to infinity"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-200:])
