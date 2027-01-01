import mpmath as mp

mp.mp.dps = 150

xg = mp.mpc(
    "-0.210483301504542396458202178555113851465813686518270733637920708014324754671",
    "-0.468464175764711386957684961144251839843044380779202146927964373416794298033"
)

vg = mp.mpc(
    "-0.126895096288150978042852006476129448050962758383167793082318435875011310851",
    "-0.672051802179241396685283719169145114710993902691089774184693760361560980947"
)

def F(v, x):
    return (
        v**3 + (x**2-1)*v**2
        + (x**4-10*x**2-1)*v
        + (1-x**2)*(1+x**2)**2
    )

def Fv(v, x):
    return 3*v**2 + 2*(x**2-1)*v + x**4-10*x**2-1

def Fvv(v, x):
    return 6*v + 2*(x**2-1)

def Fx(v, x):
    return (
        2*x*v**2 + (4*x**3-20*x)*v
        + 2*x*(1-2*x**2-3*x**4)
    )

v, x = mp.findroot(
    (lambda v, x: F(v, x),
     lambda v, x: Fv(v, x)),
    (vg, xg),
    tol=mp.mpf("1e-140"),
    maxsteps=100
)

# مجموع الجذور = 1-x^2
v3 = 1 - x**2 - 2*v

print("=== REFINED COLLISION ===")
print("x =", mp.nstr(x, 120))
print("v =", mp.nstr(v, 120))

print("\n=== RESIDUALS ===")
print("|F| =", mp.nstr(abs(F(v,x)), 12))
print("|Fv| =", mp.nstr(abs(Fv(v,x)), 12))
print("|F(v3,x)| =", mp.nstr(abs(F(v3,x)), 12))
print("|Fv(v3,x)| =", mp.nstr(abs(Fv(v3,x)), 12))

print("\n=== MULTIPLICITY ===")
print("Fvv =", mp.nstr(Fvv(v,x), 40))
print("Fx =", mp.nstr(Fx(v,x), 40))
print("third root =", mp.nstr(v3, 40))

print("\n=== LEADING PUiseux COEFFICIENT ===")
C2 = -2*Fx(v,x)/Fvv(v,x)
print("C^2 =", mp.nstr(C2, 50))
print("C =", mp.nstr(mp.sqrt(C2), 50))
