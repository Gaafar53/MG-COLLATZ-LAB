import subprocess
from collections import defaultdict

gadget=[(0,3),(0,4),(1,3),(1,5),(2,3),(2,6),(4,5),(4,6),(5,6)]
G=7

def heawood():
    e=[(i,(i+1)%14) for i in range(14)]
    e+=[(i,(i+5)%14) for i in range(0,14,2)]
    return 14,e

def dodeca():
    # generalized Petersen GP(10,2)
    e=[]
    for i in range(10):
        e.append((i,(i+1)%10))
        e.append((i,i+10))
        e.append((10+i,10+(i+2)%10))
    return 20,e

def markstrom24():
    e=[(0,2),(0,13),(0,23),(1,5),(1,11),(1,20),(2,4),(2,15),(3,10),(3,17),(3,19),(4,11),(4,22),(5,6),(5,20),(6,9),(6,16),(7,8),(7,10),(7,18),(8,15),(8,21),(9,16),(9,17),(10,17),(11,22),(12,14),(12,18),(12,20),(13,22),(13,23),(14,18),(14,21),(15,21),(16,19),(19,23)]
    return 24,e

def substitute(nb,base):
    nbrs=defaultdict(list)
    for a,b in base:
        nbrs[a].append(b); nbrs[b].append(a)
    term={}
    for v in range(nb):
        for i,u in enumerate(sorted(nbrs[v])):
            term[(v,u)]=i
    edges=set()
    for v in range(nb):
        for a,b in gadget:
            edges.add((min(v*G+a,v*G+b),max(v*G+a,v*G+b)))
    for a,b in base:
        x=a*G+term[(a,b)]; y=b*G+term[(b,a)]
        edges.add((min(x,y),max(x,y)))
    return nb*G,edges

def count_cycles(n,edges,target):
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

rows=[]
for name,fn in [("heawood14",heawood),("dodeca20",dodeca),("ours24",markstrom24)]:
    nb,base=fn()
    n,edges=substitute(nb,base)
    res={}
    for L in [4,8,16]:
        res[L]=count_cycles(n,edges,L)
    print(name,"vertices",n,"cycles",res,flush=True)
    rows.append((name,n,res))

with open("GADGET_BASES.md","w") as f:
    f.write("# Gadget into different bases\n\n")
    for name,n,res in rows:
        f.write("%s vertices=%d cycles=%s\n"%(name,n,res))
subprocess.run(["git","add","gadget_bases.py","GADGET_BASES.md"])
subprocess.run(["git","commit","-m","gadget bases test"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-300:])
