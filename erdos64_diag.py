import random
from collections import defaultdict, Counter
random.seed(6)
n=24
start=[(0,2),(0,13),(0,23),(1,5),(1,11),(1,20),(2,4),(2,15),(3,10),(3,17),(3,19),(4,11),(4,22),(5,6),(5,20),(6,9),(6,16),(7,8),(7,10),(7,18),(8,15),(8,21),(9,16),(9,17),(10,17),(11,22),(12,14),(12,18),(12,20),(13,22),(13,23),(14,18),(14,21),(15,21),(16,19),(19,23)]

def count_cycles(edges,target):
    g=defaultdict(set)
    for a,b in edges:
        g[a].add(b); g[b].add(a)
    adj=[sorted(g[i]) for i in range(n)]
    count=0
    def dfs(s,node,depth,visited):
        nonlocal count
        if depth==target:
            if s in g[node]: count+=1
            return
        for nb in adj[node]:
            if nb>s and not (visited>>nb)&1:
                dfs(s,nb,depth+1,visited|(1<<nb))
    for s in range(n): dfs(s,s,1,1<<s)
    return count//2

edges=set(start)
c8dist=Counter(); best16=9999; clean=0; clean_best=9999
for trial in range(200):
    while True:
        (a,b),(c,d)=random.sample(list(edges),2)
        if len({a,b,c,d})<4: continue
        if random.random()<0.5: c,d=d,c
        new=set(edges); new.remove((a,b)); new.remove((min(c,d),max(c,d)))
        n1=(min(a,c),max(a,c)); n2=(min(b,d),max(b,d))
        if n1 in new or n2 in new or n1==n2: continue
        new.add(n1); new.add(n2); break
    c4=count_cycles(new,4); c8=count_cycles(new,8); c16=count_cycles(new,16)
    c8dist[c8]+=1
    best16=min(best16,c16)
    if c4==0 and c8==0:
        clean+=1; clean_best=min(clean_best,c16)
print("c8 distribution",sorted(c8dist.items()))
print("best c16 any swap",best16)
print("clean swaps (no 4,8)",clean,"of 200, best c16 among clean",clean_best)
