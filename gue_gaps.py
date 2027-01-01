import random, math
import numpy as np
random.seed(1); np.random.seed(1)
allgaps=[]
for trial in range(200):
    n=30
    A=(np.random.randn(n,n)+1j*np.random.randn(n,n))/math.sqrt(2)
    H=(A+A.conj().T)/2
    vals=sorted(np.linalg.eigvalsh(H))
    # middle eigenvalues only, normalize by local average
    mid=vals[10:20]
    avg=(mid[-1]-mid[0])/(len(mid)-1)
    for i in range(len(mid)-1):
        allgaps.append((mid[i+1]-mid[i])/avg)
bins=[0,0.25,0.5,0.75,1.0,1.25,1.5,2.0,10]
for b in range(len(bins)-1):
    count=sum(1 for x in allgaps if bins[b]<=x<bins[b+1])
    print("%.2f-%.2f : %4d %s" % (bins[b],bins[b+1],count,"#"*(count//10)))
print("below 0.25:", sum(1 for x in allgaps if x<0.25), "of", len(allgaps))
