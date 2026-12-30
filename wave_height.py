import math, subprocess
from mpmath import mp, zetazero, siegelz
mp.dps=15
zeros=[float(zetazero(n).imag) for n in range(1,201)]
print("block      max_wave   avg_peak")
rows=[]
for start in [0,50,100,150]:
    peaks=[]
    for i in range(start,start+49):
        a,b=zeros[i],zeros[i+1]
        vals=[abs(float(siegelz(a+(b-a)*k/20))) for k in range(21)]
        peaks.append(max(vals))
    print("%3d-%3d    %7.2f    %6.2f"%(start+1,start+50,max(peaks),sum(peaks)/len(peaks)))
    rows.append((start+1,start+50,max(peaks),sum(peaks)/len(peaks)))
with open("WAVE_HEIGHT.md","w") as f:
    f.write("# Sea wave model: wave height between zeros\n\nZ(t) is the wave, zeros are surface crossings.\n\n| Block | Max wave | Avg peak |\n|---|---|---|\n")
    for a,b,c,d in rows: f.write("| %d-%d | %.2f | %.2f |\n"%(a,b,c,d))
subprocess.run(["git","add","wave_height.py","WAVE_HEIGHT.md"])
subprocess.run(["git","commit","-m","sea wave height between zeros"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-200:])
