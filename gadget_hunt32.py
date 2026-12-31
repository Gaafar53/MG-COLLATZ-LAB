import random, time, subprocess, sys
from collections import defaultdict
sys.setrecursionlimit(10000)
random.seed(1)
gadget=[(0,3),(0,4),(1,3),(1,5),(2,3),(2,6),(4,5),(4,6),(5,6)]
G=7
base=[(i,(i+1)%14) for i in range(14)]+[(i,(i+5)%14) for i in range(0,14,2)]
nbrs=defaultdict(list)
for a,b in base:
    nbrs[a].append(b); nbrs[b].append(a)
term={}
for v in range(14):
    for i,u in enumerate(sorted(nbrs[v])):
        term[(v,u)]=i
edges=set()
for v in range(14):
    for a,b in gadget:
        edges.add((min(v*G+a,v*G+b),max(v*G+a,v*G+b)))
for a,b in base:
    x=a*G+term[(a,b)]; y=b*G+term[(b,a)]
    edges.add((min(x,y),max(x,y)))
n=98
g=defaultdict(set)
for a,b in edges:
    g[a].add(b); g[b].add(a)
adj=[sorted(g[i]) for i in range(n)]

# terminal path lengths inside gadget
def paths(s,t):
    lens=set()
    gg=defaultdict(set)
    for a,b in gadget:
        gg[a].add(b); gg[b].add(a)
    def dfs(node,d,vis):
        if node==t:
            lens.add(d); return
        for nb in gg[node]:
            if not (vis>>nb)&1:
                dfs(nb,d+1,vis|(1<<nb))
    dfs(s,0,1<<s)
    return sorted(lens)
for s,t in [(0,1),(0,2),(1,2)]:
    print("gadget paths",s,t,paths(s,t))

target=32
found=None
start_time=time.time()
attempts=0
while time.time()-start_time<60 and not found:
    attempts+=1
    s=random.randrange(n)
    path=[s]; visited={s}
    # randomized DFS with backtracking limit
    stack=[(s,iter(random.sample(adj[s],len(adj[s]))))]
    steps=0
    while stack and steps<200000:
        steps+=1
        node,it=stack[-1]
        if len(path)==target:
            if s in g[node]:
                found=list(path); break
            stack.pop(); visited.remove(path.pop()); continue
        advanced=False
        for nb in it:
            if nb not in visited:
                visited.add(nb); path.append(nb)
                stack.append((nb,iter(random.sample(adj[nb],len(adj[nb])))))
                advanced=True; break
        if not advanced:
            stack.pop(); visited.remove(path.pop())
    if attempts%20==0:
        print("attempts",attempts,"time",round(time.time()-start_time),flush=True)

print("attempts",attempts)
if found:
    print("FOUND 32-cycle",found)
else:
    print("no 32-cycle found in search time")
with open("GADGET_HUNT32.md","w") as f:
    f.write("# Hunt 32-cycle in heawood gadget 98 vertices\n\nattempts=%d found=%s\n"%(attempts,found))
subprocess.run(["git","add","gadget_hunt32.py","GADGET_HUNT32.md"])
subprocess.run(["git","commit","-m","hunt 32 cycle heawood gadget"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-300:])
