from mpmath import mp, zetazero
import csv, os, subprocess
from datetime import datetime

mp.dps = 30  # دقة 30 رقم عشري

def git_push(msg):
    subprocess.run(["git","add","riemann_zeros.csv","RIEMANN.md","riemann.py"], check=False)
    subprocess.run(["git","commit","-m",msg], check=False)
    r = subprocess.run(["git","push"], capture_output=True, text=True)
    print("github:", "OK" if r.returncode == 0 else r.stderr.strip()[-200:])

new = not os.path.exists("riemann_zeros.csv")
with open("riemann_zeros.csv","a",newline="") as f:
    w = csv.writer(f)
    if new: w.writerow(["n","real","imag_t"])
    for n in range(1, 21):
        z = zetazero(n)
        print(f"zero {n}: real={z.real}  t={z.imag}")
        w.writerow([n, str(z.real), str(z.imag)])

if not os.path.exists("RIEMANN.md"):
    open("RIEMANN.md","w").write("# Riemann Zeros\n\nAll zeros found on critical line Re(s)=1/2\n\nSee riemann_zeros.csv\n")

git_push("riemann first 20 zeros")
