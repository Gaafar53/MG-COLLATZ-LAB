import math
from mpmath import mp, zetazero
mp.dps=15
zeros=[float(zetazero(n).imag) for n in range(1,201)]
norm=[]
for i in range(len(zeros)-1):
    t=zeros[i]
    avg=2*math.pi/math.log(t/(2*math.pi))
    norm.append((zeros[i+1]-zeros[i])/avg)
bins=[0,0.25,0.5,0.75,1.0,1.25,1.5,2.0,10]
for b in range(len(bins)-1):
    count=sum(1 for x in norm if bins[b]<=x<bins[b+1])
    bar="#"*count
    print("%.2f-%.2f : %3d %s" % (bins[b],bins[b+1],count,bar))
print("normalized gaps below 0.25:", sum(1 for x in norm if x<0.25), "of", len(norm))
