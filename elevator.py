import math, subprocess
primes=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97]
def imbalance(t):
    # الفرق بين الكابينة والثقل، صفر يعني توازن تام
    return sum(math.cos(t*math.log(p))/math.sqrt(p) for p in primes)
zeros=[]; t=0.0; prev=imbalance(0.0)
while t<200:
    t+=0.01; v=imbalance(t)
    if v*prev<0: zeros.append(t)
    prev=v
print("balance moments found:",len(zeros))
print("first:",[round(z,2) for z in zeros[:10]])
gaps=[zeros[i+1]-zeros[i] for i in range(len(zeros)-1)]
avg=sum(gaps)/len(gaps); norm=[g/avg for g in gaps]
for name,lo,hi in [("small",0,0.5),("medium",0.5,1.0),("big",1.0,1.5),("huge",1.5,99)]:
    print(name,"%.1f%%"%(100*sum(1 for v in norm if lo<=v<hi)/len(norm)))
print("real zeros: small 5.0 medium 51.8 big 33.2 huge 10.1")
