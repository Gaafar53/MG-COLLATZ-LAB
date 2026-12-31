from mpmath import mp, siegelz, zetazero
mp.dps=15

def find_down(T=200,step=0.05):
    found=[]
    t=T; prev=siegelz(t)
    while t>0:
        t2=t-step
        cur=siegelz(t2)
        if prev*cur<0:
            a,b=t2,t
            for _ in range(50):
                m=(a+b)/2
                if siegelz(a)*siegelz(m)<=0: b=m
                else: a=m
            found.append((a+b)/2)
        t,prev=t2,cur
    return found

down=find_down()
print("found from above:",len(down))
for i,t in enumerate(down[:10]):
    print(" %d from top: t=%.3f"%(i+1,t))
print("...")
for i,t in enumerate(down[-5:]):
    print(" %d from bottom side: t=%.3f"%(len(down)-4+i,t))

up=[float(zetazero(k).imag) for k in range(1,len(down)+1)]
diffs=[abs(a-b) for a,b in zip(sorted(down),up)]
print("max diff vs upward list: %.2e"%max(diffs))
