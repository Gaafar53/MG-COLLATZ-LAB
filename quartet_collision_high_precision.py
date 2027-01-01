import mpmath as mp

mp.mp.dps = 90

def F(v, x):
    return (
        v**3
        +(x**2-1)*v**2
        +(x**4-10*x**2-1)*v
        +(1-x**2)*(1+x**2)**2
    )

def Fv(v, x):
    return (
        3*v**2
        +2*(x**2-1)*v
        +(x**4-10*x**2-1)
    )

def Fvv(v, x):
    return 6*v + 2*(x**2-1)

def Fx(v, x):
    return (
        2*x*v**2
        +(4*x**3-20*x)*v
        +2*x*(1+x**2)*(1-3*x**2)
    )

x_guess = mp.mpc(
    "-0.2104833015045423964582021785551138514658",
    "-0.468464175764711386957684961144251839843"
)

v_guess = mp.mpc(
    "-0.126895096288150940949542407721",
    "-0.672051802179241426875946874827"
)

# حل شرطي التصادم معاً
v0, x0 = mp.findroot(
    (lambda v, x: F(v, x),
     lambda v, x: Fv(v, x)),
    (v_guess, x_guess),
    solver="mdnewton",
    tol=mp.mpf("1e-75"),
    maxsteps=100
)

fvv = Fvv(v0, x0)
fx = Fx(v0, x0)

C2 = -2*fx/fvv
C = mp.sqrt(C2)

print("HIGH PRECISION COLLISION")
print("x0 =", mp.nstr(x0, 75))
print("v0 =", mp.nstr(v0, 75))
print("|x0| =", mp.nstr(abs(x0), 75))
print("|v0| =", mp.nstr(abs(v0), 75))

print("\nCOLLISION RESIDUALS")
print("F   =", mp.nstr(F(v0, x0), 12))
print("Fv  =", mp.nstr(Fv(v0, x0), 12))

print("\nNONDEGENERACY")
print("Fvv =", mp.nstr(fvv, 40))
print("Fx  =", mp.nstr(fx, 40))
print("|Fvv| =", mp.nstr(abs(fvv), 30))
print("|Fx|  =", mp.nstr(abs(fx), 30))

print("\nPUiseux COEFFICIENT")
print("C^2 =", mp.nstr(C2, 40))
print("C   =", mp.nstr(C, 40))
print("|C| =", mp.nstr(abs(C), 30))
