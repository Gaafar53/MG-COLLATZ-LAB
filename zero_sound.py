import math, wave, struct
from mpmath import mp, zeta, zetazero, diff
mp.dps=10
rate=44100
samples=[]
# each zero alone, half second
for n in range(1,6):
    rho=zetazero(n)
    d=diff(lambda s: zeta(s), rho)
    freq=float(rho.imag)*20
    amp=float(abs(d))/2
    phase=math.radians(9.05) # placeholder, replaced below
    import cmath
    phase=cmath.phase(complex(d))
    print("zero%d freq %.0f Hz amp %.2f phase %.2f" % (n,freq,amp,phase))
    for i in range(rate//2):
        v=amp*math.sin(2*math.pi*freq*i/rate+phase)
        samples.append(int(12000*v))
# silence
samples += [0]*(rate//2)
# all together, 2 seconds
tones=[]
for n in range(1,6):
    rho=zetazero(n)
    d=diff(lambda s: zeta(s), rho)
    import cmath
    tones.append((float(rho.imag)*20, float(abs(d))/5, cmath.phase(complex(d))))
for i in range(rate*2):
    v=sum(a*math.sin(2*math.pi*f*i/rate+p) for f,a,p in tones)
    samples.append(int(12000*v))
w=wave.open('zeros.wav','w')
w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate)
w.writeframes(b''.join(struct.pack('<h',s) for s in samples))
w.close()
print("wrote zeros.wav")
