import math, wave, struct
from mpmath import mp, zetazero
mp.dps=10
rate=44100
primes=[2,3,5,7,11,13,17,19,23,29]
samples=[]
for n in range(1,11):
    zf=float(zetazero(n).imag)*20
    pf=primes[n-1]*20
    print("zero%d %.0f Hz  prime %d Hz" % (n,zf,pf))
    for f in [zf,pf]:
        for i in range(rate//4):
            fade=1-i/(rate//4)
            samples.append(int(8000*fade*math.sin(2*math.pi*f*i/rate)))
w=wave.open('duet.wav','w')
w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate)
w.writeframes(b''.join(struct.pack('<h',s) for s in samples))
w.close()
print("wrote duet.wav")
