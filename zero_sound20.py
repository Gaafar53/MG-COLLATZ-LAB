import math, wave, struct, cmath
from mpmath import mp, zeta, zetazero, diff
mp.dps=10
rate=44100
tones=[]
for n in range(1,21):
    rho=zetazero(n)
    d=diff(lambda s: zeta(s), rho)
    tones.append((float(rho.imag)*20, float(abs(d)), cmath.phase(complex(d))))
    print("zero%2d freq %.0f Hz" % (n,tones[-1][0]))
samples=[]
for f,a,p in tones:
    for i in range(rate//4):
        fade=1-i/(rate//4)
        samples.append(int(8000*a*fade*math.sin(2*math.pi*f*i/rate+p)))
samples += [0]*(rate//2)
for i in range(rate*3):
    v=sum(a/10*math.sin(2*math.pi*f*i/rate+p) for f,a,p in tones)
    samples.append(int(8000*v))
w=wave.open('zeros20.wav','w')
w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate)
w.writeframes(b''.join(struct.pack('<h',max(-32767,min(32767,s))) for s in samples))
w.close()
print("wrote zeros20.wav")
