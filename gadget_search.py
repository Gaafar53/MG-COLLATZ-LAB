import random, subprocess, itertools
from collections import defaultdict
random.seed(1)

def random_gadget(n):
    # terminals 0,1,2 degree 2 internal, others degree 3
    deg=[2,2,2]+[3]*(n-3)
    for attempt in range(1000):
        stubs=[i for i in range(n) for _ in range(deg[i])]
        random.shuffle(stubs)
        edges=set(); ok=True
        for a,b in zip(stubs[::2],stubs[1::2]):
            if a==b or (min(a,b),max(a,b)) in edges:
                ok=False; break
            edges.add((min(a,b),max(a,b)))
        if ok: return edges

def build(edges,n):
    g=defaultdict(set)
    for a,b in edges:
        g[a].add(b); g[b].add(a)
    return g

def path_lengths(g,s,t,n):
    lens=set()
    def dfs(node,depth,visited):
        if node==t:
            lens.add(depth); return
        for nb in g[node]:
            if not (visited>>nb)&1:
                dfs(nb,depth+1,visited|(1<<nb))
    dfs(s,0,1<<s)
    return lens

def cycle_lengths(g,n):
    lens=set()
    def dfs(s,node,depth,visited):
        if depth>=3 and s in g[node]:
            lens.add(depth)
        for nb in g[node]:
            if nb>s and not (visited>>nb)&1:
                dfs(s,nb,depth+1,visited|(1<<nb))
    for s in range(n): dfs(s,s,1,1<<s)
    return lens

best=[]
for n in [7,8,9,10]:
    seen=set()
    for trial in range(3000):
        edges=random_gadget(n)
        if not edges: continue
        key=tuple(sorted(edges))
        if key in seen: continue
        seen.add(key)
        g=build(edges,n)
        if any(len(g[i])==0 for i in range(n)): continue
        # connected?
        stack=[0]; vis={0}
        while stack:
            x=stack.pop()
            for nb in g[x]:
                if nb not in vis:
                    vis.add(nb); stack.append(nb)
        if len(vis)<n: continue
        paths=set()
        for s,t in [(0,1),(0,2),(1,2)]:
            paths|=path_lengths(g,s,t,n)
        cycles=cycle_lengths(g,n)
        if cycles & {4,8,16}: continue
        spread=max(paths)-min(paths)
        # score: small spread, large min path
        score=spread*10-min(paths)
        best.append((score,n,sorted(paths),sorted(cycles),sorted(edges)))
    print("n",n,"candidates so far",len(best),flush=True)

best.sort()
for score,n,paths,cycles,edges in best[:10]:
    print("n",n,"paths",paths,"cycles",cycles)
    print(" edges",edges)

with open("GADGET_SEARCH.md","w") as f:
    f.write("# Gadget search for Erdos64\n\n")
    for score,n,paths,cycles,edges in best[:10]:
        f.write("n=%d paths=%s cycles=%s edges=%s\n\n"%(n,paths,cycles,edges))
subprocess.run(["git","add","gadget_search.py","GADGET_SEARCH.md"])
subprocess.run(["git","commit","-m","gadget search erdos64"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-300:])
