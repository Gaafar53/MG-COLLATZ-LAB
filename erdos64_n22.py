import random, subprocess, math
from collections import defaultdict
random.seed(4)
n=22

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

def count_cycles(g,target):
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

def score(edges):
    g=build(edges)
    return count_cycles(g,4)*20+count_cycles(g,8)

found=[]
for restart in range(12):
    edges=random_cubic(n); cur=score(edges); best=cur; best_edges=set(edges)
    for step in range(4000):
        T=2.0*(1-step/4000)+0.01
        (a,b),(c,d)=random.sample(list(edges),2)
        if len({a,b,c,d})<4: continue
        if random.random()<0.5: c,d=d,c
        new=set(edges); new.remove((a,b)); new.remove((min(c,d),max(c,d)))
        n1=(min(a,c),max(a,c)); n2=(min(b,d),max(b,d))
        if n1 in new or n2 in new or n1==n2: continue
        new.add(n1); new.add(n2)
        s=score(new)
        if s<=cur or random.random()<math.exp((cur-s)/T):
            edges,cur=new,s
        if cur<best:
            best,best_edges=cur,set(edges)
        if best==0: break
    g=build(best_edges)
    c16=count_cycles(g,16) if best==0 else -1
    print("restart",restart,"best",best,"cycles16",c16,flush=True)
    if best==0:
        found.append((c16,sorted(best_edges)))

if found:
    found.sort()
    print("BEST cycles16",found[0][0])
    print(found[0][1])
    with open("ERDOS64_N22.md","w") as f:
        f.write("# Erdos64 n=22, no 4/8 cycles\n\n")
        for c16,e in found:
            f.write("cycles16=%d edges=%s\n\n"%(c16,e))
    subprocess.run(["git","add","erdos64_n22.py","ERDOS64_N22.md"])
    subprocess.run(["git","commit","-m","erdos64 n22 search"])
    r=subprocess.run(["git","push"],capture_output=True,text=True)
    print("github:","OK" if r.returncode==0 else r.stderr[-300:])
