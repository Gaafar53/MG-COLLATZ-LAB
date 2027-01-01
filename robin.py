import math
N=10000
sigma=[0]*(N+1)
for d in range(1,N+1):
    for m in range(d,N+1,d):
        sigma[m]+=d
egamma=math.exp(0.5772156649)
worst=0; worst_n=0
for n in range(5041,N+1):
    bound=egamma*n*math.log(math.log(n))
    ratio=sigma[n]/bound
    if ratio>worst:
        worst=ratio; worst_n=n
print("worst ratio sigma/bound: %.4f at n=%d" % (worst,worst_n))
for n in [5040,7560,10000]:
    bound=egamma*n*math.log(math.log(n))
    print("n=%d sigma=%d bound=%.1f ratio %.4f" % (n,sigma[n],bound,sigma[n]/bound))
