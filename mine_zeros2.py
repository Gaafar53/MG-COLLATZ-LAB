import hashlib, time
from mpmath import mp, zetazero
mp.dps=15

TARGET=1<<(256-12)   # expected 1 hit per 4096 trials
def hit(nonce):
    h=hashlib.sha256(str(nonce).encode()).digest()
    return int.from_bytes(h,"big")<TARGET

N=20000
t0=time.time()
hits_seq=sum(1 for n in range(N) if hit(n))
print("sequential: hits",hits_seq,"in",N,"time %.2fs"%(time.time()-t0))

zeros=[float(zetazero(k).imag) for k in range(1,201)]
nonces=[]
for t in zeros:
    base=int(t*1000000)
    for j in range(100):
        nonces.append(base+j)
t0=time.time()
hits_z=sum(1 for n in nonces[:N] if hit(n))
print("zeta zeros: hits",hits_z,"in",N,"time %.2fs"%(time.time()-t0))
print("expected hits: about",N//4096)
