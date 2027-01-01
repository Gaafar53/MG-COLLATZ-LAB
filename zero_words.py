from mpmath import mp, zetazero
mp.dps=10
letters="ابتثجحخدذرزسشصضطظعغفقكلمنهوي"
word=""
for n in range(1,29):
    t=float(zetazero(n).imag)
    idx=int(t)%28
    word+=letters[idx]
    print("zero%2d t=%6.2f idx=%2d letter %s" % (n,t,idx,letters[idx]))
print("word:",word)
