import math, subprocess
primes=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97]
def S_primes(t):
    return -(1/math.pi)*sum(math.sin(t*math.log(p))/math.sqrt(p) for p in primes)
actual={20:-0.38,30:-0.56,50:0.58,80:0.46,100:0.00,120:-0.11}
print("height  actual_wobble  primes_predict")
rows=[]
for t in [20,30,50,80,100,120]:
    print("%6d  %+13.2f  %+14.2f"%(t,actual[t],S_primes(t)))
    rows.append((t,actual[t],S_primes(t)))
with open("WOBBLE_PRIMES.md","w") as f:
    f.write("# Wobble from primes\n\n| Height | Actual | Primes predict |\n|---|---|---|\n")
    for t,a,p in rows: f.write("| %d | %+.2f | %+.2f |\n"%(t,a,p))
subprocess.run(["git","add","wobble_primes.py","WOBBLE_PRIMES.md"])
subprocess.run(["git","commit","-m","wobble predicted from primes"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-200:])
