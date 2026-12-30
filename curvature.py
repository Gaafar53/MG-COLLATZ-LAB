import math, subprocess
try:
    from mpmath import mp, zetazero
    mp.dps=15
    zeros=[float(zetazero(n).imag) for n in range(1,201)]
except Exception as e:
    print("mpmath error",e); raise SystemExit
def unfold(t):
    return t/(2*math.pi)*math.log(t/(2*math.pi))-t/(2*math.pi)+7.0/8.0
print("block        raw_gap   unfolded_gap   small%")
rows=[]
for start in [0,50,100,150]:
    block=zeros[start:start+50]
    raw=[block[i+1]-block[i] for i in range(len(block)-1)]
    unf=[unfold(block[i+1])-unfold(block[i]) for i in range(len(block)-1)]
    small=100*sum(1 for g in unf if g<0.5)/len(unf)
    print("%3d-%3d      %.3f     %.3f          %.1f"%(start+1,start+50,sum(raw)/len(raw),sum(unf)/len(unf),small))
    rows.append((start+1,start+50,sum(raw)/len(raw),sum(unf)/len(unf),small))
# انحراف العدد الفعلي عن المتوقع، ده انحناء الاهتزاز
print("\nheight    expected   actual   deviation")
devs=[]
for n in [10,20,50,100,150,200]:
    t=zeros[n-1]; exp=unfold(t)
    print("%8.2f  %8.2f   %4d     %+.2f"%(t,exp,n,n-exp))
    devs.append((t,exp,n,n-exp))
with open("CURVATURE.md","w") as f:
    f.write("# Curvature of the critical line\n\nUnfolding: N(t) = t/2pi log(t/2pi) - t/2pi + 7/8\n\n| Block | Raw gap | Unfolded gap | Small % |\n|---|---|---|---|\n")
    for a,b,c,d,e in rows: f.write("| %d-%d | %.3f | %.3f | %.1f |\n"%(a,b,c,d,e))
    f.write("\n| Height | Expected | Actual | Deviation |\n|---|---|---|---|\n")
    for t,exp,n,d in devs: f.write("| %.2f | %.2f | %d | %+.2f |\n"%(t,exp,n,d))
subprocess.run(["git","add","curvature.py","CURVATURE.md"])
subprocess.run(["git","commit","-m","curvature and unfolding of critical line"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-200:])
