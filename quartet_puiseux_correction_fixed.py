import mpmath as mp

mp.mp.dps = 80

x0 = mp.mpc(
    "-0.210483301504542396458202178555113851465813686518270733637920708014324754671",
    "-0.468464175764711386957684961144251839843044380779202146927964373416794298033"
)

v0 = mp.mpc(
    "-0.126895096288150978042852006476129448050962758383167793082318435875011310851",
    "-0.672051802179241396685283719169145114710993902691089774184693760361560980947"
)

def F(v,x):
    return (
        v**3 +(x*x-1)*v**2
        +(x**4-10*x*x-1)*v
        +(1-x*x)*(1+x*x)**2
    )

Fvv = 6*v0+2*(x0*x0-1)
Fvvv = mp.mpf(6)

Fx = (
    2*x0*v0**2
    +(4*x0**3-20*x0)*v0
    +2*x0*(1-2*x0**2-3*x0**4)
)

Fvx = 4*x0*v0+4*x0**3-20*x0
Fvvx = 4*x0

Fxx = (
    2*v0**2
    +(12*x0**2-20)*v0
    +2-12*x0**2-30*x0**4
)

C = mp.sqrt(-2*Fx/Fvv)

D = -(Fvx+Fvvv*C**2/6)/Fvv

E = -(
    Fvv*D**2/2
    +Fvvv*C**2*D/2
    +Fvx*D
    +Fvvx*C**2/2
    +Fxx/2
)/(Fvv*C)

K0 = 2*abs(C)*mp.sqrt(abs(x0))
alpha = mp.re((E/C)*(-x0))

print("C =", mp.nstr(C,40))
print("D =", mp.nstr(D,40))
print("E corrected =", mp.nstr(E,40))
print("|E| =", mp.nstr(abs(E),30))
print("K0 =", mp.nstr(K0,30))
print("alpha corrected =", mp.nstr(alpha,30))

for ts, measured in [
    ("0.999", "2.54234439039572941200352547356"),
    ("0.9999", "2.54283200287818786690878876761"),
    ("0.99999", "2.54288077270705781525555339509")
]:
    eps = 1-mp.mpf(ts)
    predicted = K0*(1+alpha*eps)

    print("\nt =",ts)
    print("measured =",measured)
    print("predicted =",mp.nstr(predicted,25))
    print("difference =",mp.nstr(mp.mpf(measured)-predicted,15))

print("\nF residual =",mp.nstr(abs(F(v0,x0)),8))
