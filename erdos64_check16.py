from collections import defaultdict
edges=[(0,2),(0,13),(0,23),(1,5),(1,11),(1,20),(2,4),(2,15),(3,10),(3,17),(3,19),(4,11),(4,22),(5,6),(5,20),(6,9),(6,16),(7,8),(7,10),(7,18),(8,15),(8,21),(9,16),(9,17),(10,17),(11,22),(12,14),(12,18),(12,20),(13,22),(13,23),(14,18),(14,21),(15,21),(16,19),(19,23)]
n=24
g=defaultdict(set)
for a,b in edges:
    g[a].add(b); g[b].add(a)
print("degrees",sorted(len(g[i]) for i in range(n)))

def count_cycles(target):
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

for L in [3,4,5,6,7,8,9,10,12,14,16]:
    print("cycles",L,count_cycles(L),flush=True)
