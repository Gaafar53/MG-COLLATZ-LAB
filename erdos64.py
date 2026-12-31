import random, subprocess
from collections import defaultdict

random.seed(1)

def random_cubic(n):
    # random 3-regular graph by pairing stubs, retry if loops/multi-edges
    for attempt in range(1000):
        stubs=[i for i in range(n) for _ in range(3)]
        random.shuffle(stubs)
        edges=set(); ok=True
        for a,b in zip(stubs[::2],stubs[1::2]):
            if a==b or (min(a,b),max(a,b)) in edges:
                ok=False; break
            edges.add((min(a,b),max(a,b)))
        if ok:
            g=defaultdict(set)
            for a,b in edges:
                g[a].add(b); g[b].add(a)
            return g
    return None

def cycle_lengths(g,n):
    lengths=set()
    # DFS simple paths from each start, record cycle when back to start
    def dfs(start,node,path,visited):
        for nb in g[node]:
            if nb==start and len(path)>=3:
                lengths.add(len(path))
            elif nb not in visited and nb>start and len(path)<n:
                visited.add(nb); path.append(nb)
                dfs(start,nb,path,visited)
                path.pop(); visited.remove(nb)
    for s in range(n):
        dfs(s,s,[s],{s})
    return lengths

powers={4,8,16,32}
rows=[]
for n in [10,12,14,16]:
    for trial in range(20):
        g=random_cubic(n)
        if not g: continue
        lengths=cycle_lengths(g,n)
        has=sorted(lengths & powers)
        print("n=%d trial=%d cycle lengths=%s power2=%s"%(n,trial,sorted(lengths),has))
        rows.append((n,sorted(lengths),has))
        if not has:
            print("COUNTEREXAMPLE FOUND",n)
            raise SystemExit

with open("ERDOS64.md","w") as f:
    f.write("# Erdos problem 64: cycle length power of two\n\n")
    f.write("Prize $1000. Random cubic graphs, cycle lengths found.\n\n")
    f.write("| n | Cycle lengths | Power of two |\n|---|---|---|\n")
    for n,lengths,has in rows:
        f.write("| %d | %s | %s |\n"%(n,lengths,has))

subprocess.run(["git","add","erdos64.py","ERDOS64.md"])
subprocess.run(["git","commit","-m","erdos 64 random cubic cycle search"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-300:])
