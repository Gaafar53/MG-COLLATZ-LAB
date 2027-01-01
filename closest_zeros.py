from mpmath import mp, zetazero
mp.dps=15
zeros=[float(zetazero(n).imag) for n in range(1,101)]
gaps=[(zeros[i+1]-zeros[i],i+1) for i in range(99)]
gaps_sorted=sorted(gaps)
print("smallest gaps:")
for gap,n in gaps_sorted[:5]:
    print(" zero %d to %d gap %.4f at t=%.2f" % (n,n+1,gap,zeros[n-1]))
print("largest gaps:")
for gap,n in gaps_sorted[-3:]:
    print(" zero %d to %d gap %.4f at t=%.2f" % (n,n+1,gap,zeros[n-1]))
print("average gap: %.3f" % (sum(g for g,_ in gaps)/len(gaps)))
