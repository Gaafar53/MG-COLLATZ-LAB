import subprocess
from collections import defaultdict

# Petersen graph
petersen=[(0,1),(1,2),(2,3),(3,4),(4,0),(0,5),(1,6),(2,7),(3,8),(4,9),
          (5,7),(7,9),(9,6),(6,8),(8,5)]
# gadget, terminals 0,1,2
gadget=[(0,3),(0,4),(1,3),(1,5),(2,3),(2,6),(4,5),(4,6),(5,6)]
G=7

# assign each petersen vertex its 3 neighbors to terminals 0,1,2
nbrs=defaultdict(list)
for a,b in petersen:
    nbrs[a].append(b); nbrs[b].append(a)
term={}
for v in range(10):
    for i,u in enumerate(sorted(nbrs[v])):
        term[(v,u)]=i

edges=set()
for v in range(10):
    for a,b in gadget:
        edges.add((min(v*G+a,v*G+b),max(v*G+a,v*G+b)))
for a,b in petersen:
    x=a*G+term[(a,b)]; y=b*G+term[(b,a)]
    edges.add((min(x,y),max(x,y)))

n=10*G
g=defaultdict(set)
for a,b in edges:
    g[a].add(b); g[b].add(a)
print("vertices",n,"edges",len(edges),"degrees",sorted(set(len(g[i]) for i in range(n))))
adj=[sorted(g[i]) for i in range(n)]

def count_cycles(target):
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

rows=[]
for L in [3,4,5,6,7,8,9,10,12,14,16]:
    c=count_cycles(L)
    print("cycles",L,c,flush=True)
    rows.append((L,c))

with open("GADGET_PETERSEN.md","w") as f:
    f.write("# Gadget substitution into Petersen, 70 vertices\n\n")
    for L,c in rows:
        f.write("cycles %d = %d\n"%(L,c))
subprocess.run(["git","add","gadget_petersen.py","GADGET_PETERSEN.md"])
subprocess.run(["git","commit","-m","gadget petersen test"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-300:])
