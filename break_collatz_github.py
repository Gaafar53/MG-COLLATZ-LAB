import time, sys, os, subprocess, csv
from datetime import datetime

LIMIT = int(sys.argv[1]) if len(sys.argv) > 1 else 10000000
MAX_VALUE = 10**18

def git_push(msg):
    subprocess.run(["git", "add", "results.csv", "RESULTS.md"], check=False)
    subprocess.run(["git", "commit", "-m", msg], check=False)
    r = subprocess.run(["git", "push"], capture_output=True, text=True)
    print("github:", "OK" if r.returncode == 0 else r.stderr.strip()[-200:])

def save_record(n, steps, max_n):
    now = datetime.now().isoformat(timespec="seconds")
    new_file = not os.path.exists("results.csv")
    with open("results.csv", "a", newline="") as f:
        w = csv.writer(f)
        if new_file:
            w.writerow(["time","number","steps","max_value","limit_searched"])
        w.writerow([now, n, steps, max_n, LIMIT])

    if not os.path.exists("RESULTS.md"):
        with open("RESULTS.md", "w") as f:
            f.write("# MG-COLLATZ-LAB\n\nSearching for a number that breaks Collatz.\n\n| Time | Number | Steps | Max Value |\n|---|---|---|---|\n")
    with open("RESULTS.md", "a") as f:
        f.write(f"| {now} | {n} | {steps} | {max_n} |\n")

    print(f"record saved: {n} steps:{steps} max:{max_n}")
    git_push(f"record {n} steps {steps}")

def full_collatz(n):
    steps, max_n, x = 0, n, n
    while x != 1:
        x = x//2 if x % 2 == 0 else 3*x+1
        steps += 1
        max_n = max(max_n, x)
        if x > MAX_VALUE:
            return -1, max_n
    return steps, max_n

best_n, best_steps = 1, 0
memo = {1: 0}
start = time.time()

for n in range(3, LIMIT+1, 2):
    # فحص سريع مختصر الأول
    x, s, path = n, 0, []
    while x not in memo and x >= n:
        path.append(x)
        x = (3*x+1)//2 if x & 1 else x//2
        s += 1
        if x > MAX_VALUE:
            print(f"!!! SUSPECT {n} exceeded {MAX_VALUE}")
            save_record(n, -1, x)
            sys.exit()
    for v in path:
        if v < LIMIT:
            memo[v] = 1
    # لو شكله قياسي، احسبه كامل وسجله
    if s > best_steps // 2:
        steps, max_n = full_collatz(n)
        if steps > best_steps:
            best_steps, best_n = steps, n
            save_record(n, steps, max_n)

    if n % 1000001 == 0:
        print(f"... {n:,}/{LIMIT:,} time:{time.time()-start:.0f}s best:{best_n} ({best_steps})")

print(f"DONE limit={LIMIT:,} best={best_n} steps={best_steps}")
git_push(f"done search to {LIMIT} best {best_n}")
