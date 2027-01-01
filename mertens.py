import math
N=10000
mu=[1]*(N+1); primes=[]; is_comp=[False]*(N+1)
mu[0]=0
for i in range(2,N+1):
    if not is_comp[i]:
        primes.append(i); mu[i]=-1
    for p in primes:
        if i*p>N: break
        is_comp[i*p]=True
        if i%p==0:
            mu[i*p]=0; break
        else:
            mu[i*p]=-mu[i]
M=0; worst=0; worst_x=0
for x in range(1,N+1):
    M+=mu[x]
    ratio=abs(M)/math.sqrt(x)
    if x>100 and ratio>worst:
        worst=ratio; worst_x=x
    if x in [10,100,1000,10000]:
        print("x=%5d M(x)=%4d sqrt(x)=%6.1f ratio %.3f" % (x,M,math.sqrt(x),ratio))
print("worst ratio %.3f at x=%d" % (worst,worst_x))
