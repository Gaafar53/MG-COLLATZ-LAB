import random, subprocess, math
from collections import defaultdict
random.seed(7)
n=24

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

def counts(edges):
    g=defaultdict(set)
    for a,b in edges:
        g[a].add(b); g[b].add(a)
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
    return count_cycles(4),count_cycles(8),count_cycles(16)

edges=random_cubic(n)
def score(e,w8):
    c4,c8,c16=counts(e)
    return c16+w8*c8+200*c4,c4,c8,c16

cur,c4,c8,c16=score(edges,5)
print("start",c4,c8,c16,flush=True)
best_clean=9999; best_edges=None
steps=4000
for step in range(steps):
    frac=step/steps
    w8=5+95*frac          # عقاب 8 بيزيد من 5 لحد 100
    T=10.0*(1-frac)+0.05
    (a,b),(c,d)=random.sample(list(edges),2)
    if len({a,b,c,d})<4: continue
    if random.random()<0.5: c,d=d,c
    new=set(edges); new.remove((a,b)); new.remove((min(c,d),max(c,d)))
    n1=(min(a,c),max(a,c)); n2=(min(b,d),max(b,d))
    if n1 in new or n2 in new or n1==n2: continue
    new.add(n1); new.add(n2)
    s,c4,c8,c16=score(new,w8)
    cur_s,_,_,_=score(edges,w8) if step%200==0 else (cur,0,0,0)
    if s<=cur_s or random.random()<math.exp((cur_s-s)/T):
        edges,cur=new,s
        if c4==0 and c8==0 and c16<best_clean:
            best_clean,best_edges=c16,set(new)
            print("step",step,"CLEAN c16",c16,flush=True)
    if step%500==0:
        cc=counts(edges)
        print("step",step,"w8",round(w8),"now c4,c8,c16",cc,flush=True)

cc=counts(edges)
print("FINAL now",cc)
print("BEST CLEAN c16",best_clean)
if best_edges: print(sorted(best_edges))
with open("ERDOS64_BALANCE.md","w") as f:
    f.write("# Erdos64 balance anneal n=24\n\nfinal=%s best_clean_c16=%s\n\nedges=%s\n"%(cc,best_clean,sorted(best_edges) if best_edges else []))
subprocess.run(["git","add","erdos64_balance.py","ERDOS64_BALANCE.md"])
subprocess.run(["git","commit","-m","erdos64 balance anneal"])
r=subprocess.run(["git","push"],capture_output=True,text=True)
print("github:","OK" if r.returncode==0 else r.stderr[-300:])
