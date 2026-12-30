import math, subprocess
from mpmath import mp, zetazero
mp.dps=15
zeros=[float(zetazero(n).imag) for n in range(1,201)]
def speed(t):
    return math.log(t/(2*math.pi))/(2*math.pi)
print("zero    height    speed    gap     speed*gap")
rows=[]
for n in [1,2,5,10,20,50,100,150,199]:
    t=zeros[n-1]; gap=zeros[n]-zeros[n-1]
    print("%4d  %8.2f  %.4f  %.3f   %.3f"%(n,t,speed(t),gap,speed(t)*gap))
    rows.append((n,t,speed(t),gap,speed(t)*gap))
vals=[speed(zeros[i])*(zeros[i+1]-zeros[i]) for i in range(199)]
print("\nmean speed*gap = %.3f"%(sum(vals)/len(vals)))
print("min = %.3f  max = %.3f"%(min(vals),max(vals)))
with open("PIPE_FLOW.md","w") as f:
    f.write("# Pipe flow model\n\nCurrent speed v(t) = log(t/2pi)/2pi. Vortex each wavelength: v*gap ~ 1\n\n| Zero | Height | Speed | Gap | Speed*Gap |\n|---|---|---|---|---|\n")
    for n,t,v,g,vg in rows: f.write("| %d | %.2f | %.4f | %.3f | %.3f |\n"%(n,t,v,g,vg))
    f.write("\nMean speed*gap over 199 gaps: %.3f\n"%(sum(vals)/len(vals)))
subprocess.run(["git","add","pipe_flow.py","PIPE_FLOW.md"])
subprocess.run(["git","commit","-m","pipe flow speed times gap"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-200:])
