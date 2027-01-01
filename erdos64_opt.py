import random, subprocess, math
from collections import defaultdict
random.seed(2)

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

def build(edges,n):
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
    g=build(edges,n)
    return count_cycles(g,n,4)*10+count_cycles(g,n,8)

for n in [14,16,18,20]:
    edges=random_cubic(n)
    best=score(edges,n)
    print("n",n,"start score",best)
    for step in range(3000):
        e=list(edges)
        (a,b),(c,d)=random.sample(e,2)
        if len({a,b,c,d})<4: continue
        # swap to a-c, b-d
        new=set(edges); new.remove((a,b)); new.remove((c,d))
        n1=(min(a,c),max(a,c)); n2=(min(b,d),max(b,d))
        if n1 in new or n2 in new: continue
        new.add(n1); new.add(n2)
        s=score(new,n)
        if s<=best:
            edges=new; best=s
            if best==0: break
    g=build(edges,n)
    print("n",n,"final score",best,
          "cycles4",count_cycles(g,n,4),
          "cycles8",count_cycles(g,n,8),
          "cycles16",count_cycles(g,n,16) if n>=16 else "-")
    if best==0:
        print("NO 4 OR 8 CYCLES, edges:",sorted(edges))
