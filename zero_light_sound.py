import math, wave, struct
c=299792458
rate=44100
samples=[]
for R in [2.0,1.0,0.5,0.1]:
    freq=(c/(2*math.pi*R))/100000
    print("R=%.1f real %.3g turns/sec slowed %.0f Hz" % (R,c/(2*math.pi*R),freq))
    for i in range(rate//2):
        fade=1-i/(rate//2)
        samples.append(int(8000*fade*math.sin(2*math.pi*freq*i/rate)))
w=wave.open('zero_light.wav','w')
w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate)
w.writeframes(b''.join(struct.pack('<h',s) for s in samples))
w.close()
print("wrote zero_light.wav")
