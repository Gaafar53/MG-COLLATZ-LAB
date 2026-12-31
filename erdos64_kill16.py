import random, subprocess, math
from collections import defaultdict
random.seed(5)
n=24
start_edges=[(0,2),(0,13),(0,23),(1,5),(1,11),(1,20),(2,4),(2,15),(3,10),(3,17),(3,19),(4,11),(4,22),(5,6),(5,20),(6,9),(6,16),(7,8),(7,10),(7,18),(8,15),(8,21),(9,16),(9,17),(10,17),(11,22),(12,14),(12,18),(12,20),(13,22),(13,23),(14,18),(14,21),(15,21),(16,19),(19,23)]

def count_cycles(edges,target):
    g=defaultdict(set)
    for a,b in edges:
        g[a].add(b); g[b].add(a)
    adj=[sorted(g[i]) for i in range(n)]
    count=0
    def dfs(start,node,depth,visited):
        nonlocal count
        if depth==target:
            if start in g[node]: count+=1
            return
        for nb in adj[node]:
            if nb>start and not (visited>>nb)&1:
                dfs(start,nb,depth+1,visited|(1<<nb))
    for s in range(n):
        dfs(s,s,1,1<<s)
    return count//2

def score(edges):
    c4=count_cycles(edges,4); c8=count_cycles(edges,8); c16=count_cycles(edges,16)
    return c16+500*(c4+c8),c4,c8,c16

edges=set(start_edges)
cur,c4,c8,c16=score(edges)
best,best_edges=cur,set(edges)
print("start",c4,c8,c16,flush=True)
for step in range(3000):
    T=8.0*(1-step/3000)+0.05
    (a,b),(c,d)=random.sample(list(edges),2)
    if len({a,b,c,d})<4: continue
    if random.random()<0.5: c,d=d,c
    new=set(edges); new.remove((a,b)); new.remove((min(c,d),max(c,d)))
    n1=(min(a,c),max(a,c)); n2=(min(b,d),max(b,d))
    if n1 in new or n2 in new or n1==n2: continue
    new.add(n1); new.add(n2)
    s,c4,c8,c16=score(new)
    if s<=cur or random.random()<math.exp((cur-s)/T):
        edges,cur=new,s
    if cur<best:
        best,best_edges=cur,set(edges)
        print("step",step,"new best score",best,flush=True)
    if best==0: break

s,c4,c8,c16=score(best_edges)
print("FINAL cycles4",c4,"cycles8",c8,"cycles16",c16)
print(sorted(best_edges))
with open("ERDOS64_KILL16.md","w") as f:
    f.write("# Erdos64 n=24 kill 16\n\ncycles4=%d cycles8=%d cycles16=%d\n\nedges=%s\n"%(c4,c8,c16,sorted(best_edges)))
subprocess.run(["git","add","erdos64_kill16.py","ERDOS64_KILL16.md"])
subprocess.run(["git","commit","-m","erdos64 kill16 anneal"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-300:])
