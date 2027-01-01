import mpmath as mp

mp.mp.dps = 110

x0 = mp.mpc(
    "-0.210483301504542396458202178555113851465813686518270733637920708014324754671",
    "-0.468464175764711386957684961144251839843044380779202146927964373416794298033"
)

v0 = mp.mpc(
    "-0.126895096288150978042852006476129448050962758383167793082318435875011310851",
    "-0.672051802179241396685283719169145114710993902691089774184693760361560980947"
)

def add(a,b,N):
    return [
        (a[i] if i<len(a) else 0) +
        (b[i] if i<len(b) else 0)
        for i in range(N)
    ]

def mul(a,b,N):
    c = [mp.mpc(0) for _ in range(N)]
    for i in range(len(a)):
        for j in range(len(b)):
            if i+j < N:
                c[i+j] += a[i]*b[j]
    return c

def power(a,n,N):
    r = [mp.mpc(1)] + [mp.mpc(0)]*(N-1)
    for _ in range(n):
        r = mul(r,a,N)
    return r

def scale(a,k):
    return [z*k for z in a]

def Fseries(v,x,N):
    v2 = power(v,2,N)
    v3 = power(v,3,N)
    x2 = power(x,2,N)
    x4 = power(x,4,N)

    one = [mp.mpc(1)] + [mp.mpc(0)]*(N-1)

    term1 = v3
    term2 = mul(add(x2,scale(one,-1),N),v2,N)

    coeff3 = add(
        add(x4,scale(x2,-10),N),
        scale(one,-1),N
    )
    term3 = mul(coeff3,v,N)

    g = mul(
        add(one,scale(x2,-1),N),
        power(add(one,x2,N),2,N),
        N
    )

    return add(add(add(term1,term2,N),term3,N),g,N)

Fvv = 6*v0+2*(x0*x0-1)
Fx = (
    2*x0*v0**2
    +(4*x0**3-20*x0)*v0
    +2*x0*(1-2*x0**2-3*x0**4)
)
Fvx = 4*x0*v0+4*x0**3-20*x0
Fxx = (
    2*v0**2
    +(12*x0**2-20)*v0
    +2-12*x0**2-30*x0**4
)

Fvvv = mp.mpf(6)
Fvvx = 4*x0

C = mp.sqrt(-2*Fx/Fvv)
D = -(Fvx+Fvvv*C**2/6)/Fvv

E = -(
    Fvv*D**2/2
    +Fvvv*C**2*D/2
    +Fvx*D
    +Fvvx*C**2/2
    +Fxx/2
)/(Fvv*C)

def coefficient(vcoeff, degree):
    N = degree+1
    v = vcoeff + [mp.mpc(0)]*(N-len(vcoeff))
    x = [x0, mp.mpc(0), mp.mpc(1)] + [mp.mpc(0)]*(N-3)
    return Fseries(v,x,N)[degree]

# G: coefficient q^5
base_G = [v0,C,D,E,mp.mpc(0)]
G = -coefficient(base_G,5)/(Fvv*C)

# H: coefficient q^6
base_H = [v0,C,D,E,G,mp.mpc(0)]
H = -coefficient(base_H,6)/(Fvv*C)

# J: coefficient q^6 (even term)
base_J = [v0,C,D,E,G,H,mp.mpc(0)]
J = -coefficient(base_J,7)/(Fvv*C)

# K: coefficient q^7 (odd term)
base_K = [v0,C,D,E,G,H,J,mp.mpc(0)]
K = -coefficient(base_K,8)/(Fvv*C)

# L: coefficient q^8 (even term)
base_L = [v0,C,D,E,G,H,J,K,mp.mpc(0)]
L = -coefficient(base_L,9)/(Fvv*C)

# M: coefficient q^9 (odd term)
base_M = [v0,C,D,E,G,H,J,K,L,mp.mpc(0)]
M = -coefficient(base_M,10)/(Fvv*C)

# N: coefficient q^10 (even term)
base_N = [v0,C,D,E,G,H,J,K,L,M,mp.mpc(0)]
N = -coefficient(base_N,11)/(Fvv*C)

# P: coefficient q^11 (odd term)
base_P = [v0,C,D,E,G,H,J,K,L,M,N,mp.mpc(0)]
P = -coefficient(base_P,12)/(Fvv*C)

# O: coefficient q^12 (even term)
base_O = [v0,C,D,E,G,H,J,K,L,M,N,P,mp.mpc(0)]
O = -coefficient(base_O,13)/(Fvv*C)

# Q: coefficient q^13 (odd term)
base_Q = [v0,C,D,E,G,H,J,K,L,M,N,P,O,mp.mpc(0)]
Q = -coefficient(base_Q,14)/(Fvv*C)

# Expansion of normalized collision distance
a = -x0*E/C
b = x0**2*H/C
c = -x0**3*K/C
d = x0**4*M/C
e = -x0**5*P/C

L1 = mp.re(a)
L2 = mp.re(b-a**2/2)
L3 = mp.re(c-a*b+a**3/3)
L4 = mp.re(d-a*c-b**2/2+a**2*b-a**4/4)
L5 = mp.re(e-a*d-b*c+a**2*c+a*b**2-a**3*b+a**5/5)

gamma = L3 + L1*L2 + L1**3/6
delta = L4 + L1*L3 + L2**2/2 + L1**2*L2/2 + L1**4/24
eta = L5 + L1*L4 + L2*L3 + L1**2*L3/2 + L1*L2**2/2 + L1**3*L2/6 + L1**5/120

L1 = mp.re(a)
L2 = mp.re(b-a**2/2)
L3 = mp.re(c-a*b+a**3/3)

gamma = L3 + L1*L2 + L1**3/6

K0 = 2*abs(C)*mp.sqrt(abs(x0))
alpha = mp.re(a)
beta = mp.re(b) + mp.im(a)**2/2

print("C =",mp.nstr(C,100))
print("D =",mp.nstr(D,100))
print("E =",mp.nstr(E,100))
print("G =",mp.nstr(G,100))
print("H =",mp.nstr(H,100))
print("J =",mp.nstr(J,100))
print("K =",mp.nstr(K,100))
print("L =",mp.nstr(L,100))
print("M =",mp.nstr(M,100))
print("N =",mp.nstr(N,100))
print("P =",mp.nstr(P,100))
print("O =",mp.nstr(O,100))
print("Q =",mp.nstr(Q,100))
print()
print("K0 =",mp.nstr(K0,100))
print("alpha =",mp.nstr(alpha,100))
print("beta =",mp.nstr(beta,100))
print("gamma =",mp.nstr(gamma,100))
print("delta =",mp.nstr(delta,100))
print("eta =",mp.nstr(eta,100))
print()
print("q^5 residual =",mp.nstr(abs(coefficient([v0,C,D,E,G],5)),8))
print("q^6 residual =",mp.nstr(abs(coefficient([v0,C,D,E,G,H],6)),8))
print("q^7 residual =",mp.nstr(abs(coefficient([v0,C,D,E,G,H,J],7)),8))
print("q^8 residual =",mp.nstr(abs(coefficient([v0,C,D,E,G,H,J,K],8)),8))
print("q^9 residual =",mp.nstr(abs(coefficient([v0,C,D,E,G,H,J,K,L],9)),8))
print("q^10 residual =",mp.nstr(abs(coefficient([v0,C,D,E,G,H,J,K,L,M],10)),8))
print("q^11 residual =",mp.nstr(abs(coefficient([v0,C,D,E,G,H,J,K,L,M,N],11)),8))
print("q^12 residual =",mp.nstr(abs(coefficient([v0,C,D,E,G,H,J,K,L,M,N,P],12)),8))

for ts, measured in [
    ("0.999", "2.54234439039572941200352547356"),
    ("0.9999", "2.54283200287818786690878876761"),
    ("0.99999", "2.54288077270705781525555339509")
]:
    eps = 1-mp.mpf(ts)
    predicted = K0*(1+alpha*eps+beta*eps**2+gamma*eps**3+delta*eps**4+eta*eps**5)
    error = mp.mpf(measured)-predicted

    print("\nt =",ts)
    print("measured =",measured)
    print("predicted =",mp.nstr(predicted,30))
    print("error =",mp.nstr(error,18))
    print("error/eps^5 =",mp.nstr(error/eps**5,18))

print("\n=== Extended eps predictions (no measured reference beyond 1e-5) ===")
for eps_str in ["0.01", "0.05", "0.1", "0.2", "0.5", "0.75"]:
    eps_ext = mp.mpf(eps_str)
    pred_ext = K0*(1 + alpha*eps_ext + beta*eps_ext**2 + gamma*eps_ext**3 + delta*eps_ext**4 + eta*eps_ext**5)
    t5 = abs(eta * eps_ext**5)
    t4 = abs(delta * eps_ext**4)
    ratio = t5 / t4 if t4 != 0 else mp.inf
    print(
        f"eps={eps_str:>4}  t={mp.nstr(1 - eps_ext, 6):>8}  "
        f"predicted={mp.nstr(pred_ext, 18):>22}  "
        f"|eta*eps^5|/|delta*eps^4|={mp.nstr(ratio, 6)}"
    )

# --- |x0| & |q_c|^2 / |x0|^2 ---
q_c_est = mp.mpc("-0.75", "0")
abs_x0 = abs(x0)
print("\n=== Scaling & Singularity Bound ===")
print("|x0| =", mp.nstr(abs_x0, 12))
print("|q_c|^2 / |x0|^2 =", mp.nstr((abs(q_c_est)**2) / (abs_x0**2), 12))
