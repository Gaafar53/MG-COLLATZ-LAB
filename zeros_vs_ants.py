from mpmath import mp, zetazero
import math, subprocess
mp.dps=20
ts=[float(zetazero(n).imag) for n in range(1,201)]
norm=[]
for i in range(len(ts)-1):
    gap=ts[i+1]-ts[i]
    avg=2*math.pi/math.log(ts[i]/(2*math.pi))
    norm.append(gap/avg)
print("real zeros 1-200")
print("smallest/avg=%.3f"%min(norm))
print("largest/avg =%.3f"%max(norm))
print("average     =%.3f"%(sum(norm)/len(norm)))
print()
print("ants diffusion 0.01: 0.205 / 2.563")
print("ants diffusion 0.10: 0.211 / 2.131")
print("ants diffusion 0.20: 0.435 / 1.850")
print("ants diffusion 0.30: 0.693 / 1.497")
print("ants diffusion 0.45: 0.704 / 1.408")
with open("ZEROS_VS_ANTS.md","w") as f:
    f.write("# Real zeros vs ant mediator\n\n")
    f.write("Real zeros 1-200 normalized gaps:\n")
    f.write("- smallest/avg %.3f\n- largest/avg %.3f\n- average %.3f\n\n"%(min(norm),max(norm),sum(norm)/len(norm)))
    f.write("| Model | Smallest/Avg | Largest/Avg |\n|---|---|---|\n")
    f.write("| Ants diffusion 0.01 | 0.205 | 2.563 |\n")
    f.write("| Ants diffusion 0.10 | 0.211 | 2.131 |\n")
    f.write("| Ants diffusion 0.20 | 0.435 | 1.850 |\n")
    f.write("| Ants diffusion 0.30 | 0.693 | 1.497 |\n")
    f.write("| Ants diffusion 0.45 | 0.704 | 1.408 |\n")
    f.write("| Real zeros | %.3f | %.3f |\n"%(min(norm),max(norm)))
subprocess.run(["git","add","zeros_vs_ants.py","ZEROS_VS_ANTS.md"])
subprocess.run(["git","commit","-m","compare real zeros gaps vs ant mediator"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-200:])
