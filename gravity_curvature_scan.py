from mpmath import mp, zeta, gamma, pi

mp.dps = 30

def xi(s):
    return mp.mpf('0.5')*s*(s-1)*pi**(-s/2)*gamma(s/2)*zeta(s)

def F(x,t):
    return abs(xi(x+1j*t))**2

minimum = None
negative = []
positive = 0

print("MG CURVATURE SCAN")
print("=================")

for i in range(1, 201):
    t = mp.mpf(i)/2

    k = mp.diff(
        lambda x: F(x,t),
        mp.mpf('0.5'),
        2
    )

    if k < 0:
        negative.append((t,k))
    else:
        positive += 1

    if minimum is None or k < minimum[1]:
        minimum = (t,k)

print("TESTED:", 200)
print("POSITIVE:", positive)
print("NEGATIVE:", len(negative))

print("SMALLEST CURVATURE:")
print("t =", mp.nstr(minimum[0],12))
print("K =", mp.nstr(minimum[1],15))

if negative:
    print("FIRST NEGATIVE EXAMPLES:")
    for t,k in negative[:10]:
        print(mp.nstr(t,10),mp.nstr(k,12))
else:
    print("NO NEGATIVE CURVATURE FOUND")
