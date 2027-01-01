from mpmath import mp, zetazero
mp.dps=10
letters="ابتثجحخدذرزسشصضطظعغفقكلمنهوي"
ts=[float(zetazero(n).imag) for n in range(1,30)]
word=""
for i in range(len(ts)-1):
    gap=ts[i+1]-ts[i]
    idx=int(gap*10)%28
    word+=letters[idx]
    print("gap %d->%d %.2f idx=%2d letter %s" % (i+1,i+2,gap,idx,letters[idx]))
print("word:",word)
