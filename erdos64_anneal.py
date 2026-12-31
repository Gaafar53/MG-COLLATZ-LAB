import random, subprocess, math
from collections import defaultdict
random.seed(3)

def random_cubic(n):
    for attempt in range(1000):
        stubs=[i for i in range(n) for _ in range(3)]
        random.shuffle(stubs)
        edges=set(); ok=True
        for a,b in zip(stubs[::2],stubs[1::2]):
            if a==b or (min(a,b),max(a,b)) in edges:
                ok=False; break
            edges.add((min(a,b),max(a,b)))
        if ok: return edges

def build(edges):
    g=defaultdict(set)
    for a,b in edges:
        g[a].add(b); g[b].add(a)
    return g

def count_cycles(g,n,target):
    count=0
    def dfs(start,node,path,visited):
        nonlocal count
        if len(path)==target:
            if start in g[node]: count+=1
            return
        for nb in g[node]:
            if nb not in visited and nb>start:
                visited.add(nb); path.append(nb)
                dfs(start,nb,path,visited)
                path.pop(); visited.remove(nb)
    for s in range(n):
        dfs(s,s,[s],{s})
    return count//2

def score(edges,n):
    g=build(edges)
    return count_cycles(g,n,4)*20+count_cycles(g,n,8)

rows=[]
for n in [18,20,24,28]:
    global_best=999; global_edges=None
    for restart in range(5):
        edges=random_cubic(n); cur=score(edges,n)
        for step in range(4000):
            T=2.0*(1-step/4000)+0.01
            e=list(edges)
            (a,b),(c,d)=random.sample(e,2)
            if len({a,b,c,d})<4: continue
            if random.random()<0.5: c,d=d,c
            new=set(edges); new.remove((a,b)); new.remove((min(c,d),max(c,d)))
            n1=(min(a,c),max(a,c)); n2=(min(b,d),max(b,d))
            if n1 in new or n2 in new or n1==n2: continue
            new.add(n1); new.add(n2)
            s=score(new,n)
            if s<=cur or random.random()<math.exp((cur-s)/T):
                edges,cur=new,s
            if cur<global_best:
                global_best,global_edges=cur,set(edges)
            if global_best==0: break
        print("n",n,"restart",restart,"best so far",global_best,flush=True)
        if global_best==0: break
    g=build(global_edges)
    c4=count_cycles(g,n,4); c8=count_cycles(g,n,8)
    print("n",n,"FINAL cycles4",c4,"cycles8",c8)
    rows.append((n,c4,c8,sorted(global_edges)))
    if c4==0 and c8==0:
        print("NO 4 OR 8:",sorted(global_edges))

with open("ERDOS64_ANNEAL.md","w") as f:
    f.write("# Erdos 64 annealing: kill 4 and 8 cycles\n\n")
    f.write("| n | cycles4 | cycles8 |\n|---|---|---|\n")
    for n,c4,c8,e in rows:
        f.write("| %d | %d | %d |\n"%(n,c4,c8))
    f.write("\nBest edges per n:\n")
    for n,c4,c8,e in rows:
        f.write("\nn=%d %s\n"%(n,e))

subprocess.run(["git","add","erdos64_anneal.py","ERDOS64_ANNEAL.md"])
subprocess.run(["git","commit","-m","erdos64 anneal kill 8 cycles"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-300:])
