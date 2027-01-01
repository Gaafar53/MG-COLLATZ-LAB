import math, wave, struct, random
from mpmath import mp, zetazero
mp.dps=10
random.seed(1)
rate=44100
samples=[]
for n in range(1,21):
    f=float(zetazero(n).imag)*20
    print("zero%2d flute %.0f Hz" % (n,f))
    dur=rate//2
    for i in range(dur):
        t=i/rate
        env=min(1,i/(rate*0.05))*(1-0.3*i/dur)
        vib=1+0.004*math.sin(2*math.pi*5*t)
        tone=math.sin(2*math.pi*f*vib*t)+0.25*math.sin(4*math.pi*f*vib*t)+0.08*math.sin(6*math.pi*f*vib*t)
        breath=0.06*random.uniform(-1,1)
        samples.append(int(7000*env*(tone+breath)))
    samples += [0]*(rate//10)
w=wave.open('zero_flute.wav','w')
w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate)
w.writeframes(b''.join(struct.pack('<h',max(-32767,min(32767,s))) for s in samples))
w.close()
print("wrote zero_flute.wav")
