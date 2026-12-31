import hashlib, time
from mpmath import mp, zetazero
mp.dps=15

TARGET=1<<(256-16)
def try_nonce(nonce):
    h=hashlib.sha256(str(nonce).encode()).digest()
    return int.from_bytes(h,"big")<TARGET

t0=time.time(); n=0
while not try_nonce(n):
    n+=1
print("sequential: found nonce",n,"trials",n+1,"time %.2fs"%(time.time()-t0))

zeros=[float(zetazero(k).imag) for k in range(1,201)]
t0=time.time(); trials=0; found=None
for t in zeros:
    for scale in [1000,1000000]:
        nonce=int(t*scale)
        trials+=1
        if try_nonce(nonce):
            found=nonce; break
    if found is not None: break
print("zeta zeros: found",found,"trials",trials,"time %.2fs"%(time.time()-t0))
print("expected trials: about",2**16)
