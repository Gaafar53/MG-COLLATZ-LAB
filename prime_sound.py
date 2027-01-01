import math, wave, struct
rate=44100
primes=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71]
samples=[]
for p in primes:
    f=p*20
    print("prime %2d freq %d Hz" % (p,f))
    for i in range(rate//4):
        fade=1-i/(rate//4)
        samples.append(int(8000*fade*math.sin(2*math.pi*f*i/rate)))
samples += [0]*(rate//2)
for i in range(rate*3):
    v=sum(0.1*math.sin(2*math.pi*p*20*i/rate) for p in primes)
    samples.append(int(8000*v))
w=wave.open('primes.wav','w')
w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate)
w.writeframes(b''.join(struct.pack('<h',max(-32767,min(32767,s))) for s in samples))
w.close()
print("wrote primes.wav")
