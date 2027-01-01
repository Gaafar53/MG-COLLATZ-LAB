import mpmath as mp

mp.mp.dps = 100

x0 = mp.mpc(
    "-0.210483301504542396458202178555113851465813686518270733637920708014324754671",
    "-0.468464175764711386957684961144251839843044380779202146927964373416794298033"
)

v0 = mp.mpc(
    "-0.126895096288150978042852006476129448050962758383167793082318435875011310851",
    "-0.672051802179241396685283719169145114710993902691089774184693760361560980947"
)

def F(v, x):
    return (
        v**3
        + (x**2-1)*v**2
        + (x**4-10*x**2-1)*v
        + (1-x**2)*(1+x**2)**2
    )

def Fv(v, x):
    return (
        3*v**2
        + 2*(x**2-1)*v
        + x**4-10*x**2-1
    )

def Fvv(v, x):
    return 6*v + 2*(x**2-1)

def Fx(v, x):
    return (
        2*x*v**2
        + (4*x**3-20*x)*v
        + 2*x*(1-2*x**2-3*x**4)
    )

y0 = x0**2

D = (
    11*y0**5 - 54*y0**4 + 243*y0**3
    - 832*y0**2 - 304*y0 - 64
)

print("=== COLLISION POINT CHECK ===")
print("F(v0,x0) =", mp.nstr(abs(F(v0,x0)), 30))
print("Fv(v0,x0) =", mp.nstr(abs(Fv(v0,x0)), 30))
print("Discriminant D(x0^2) =", mp.nstr(abs(D), 30))

print("\n=== NON-DEGENERACY CHECK ===")
print("Fvv =", mp.nstr(Fvv(v0,x0), 40))
print("|Fvv| =", mp.nstr(abs(Fvv(v0,x0)), 30))
print("Fx =", mp.nstr(Fx(v0,x0), 40))
print("|Fx| =", mp.nstr(abs(Fx(v0,x0)), 30))

print("\n=== PUiseux LEADING COEFFICIENT ===")
C2 = -2*Fx(v0,x0)/Fvv(v0,x0)
print("C^2 =", mp.nstr(C2, 40))
print("C =", mp.nstr(mp.sqrt(C2), 40))

print("\n=== CLASSIFICATION ===")
if abs(F(v0,x0)) < mp.mpf("1e-60") and abs(Fv(v0,x0)) < mp.mpf("1e-60"):
    print("Candidate double-root collision: PASS")
else:
    print("Candidate double-root collision: NOT CERTIFIED")

if abs(Fvv(v0,x0)) > mp.mpf("1e-40") and abs(Fx(v0,x0)) > mp.mpf("1e-40"):
    print("Generic square-root branching conditions: PASS")
else:
    print("Generic square-root branching conditions: FAIL")
