import sympy as sp
import mpmath as mp

mp.mp.dps = 70

v, x = sp.symbols("v x")

F = (
    v**3
    +(x**2-1)*v**2
    +(x**4-10*x**2-1)*v
    +(1-x**2)*(1+x**2)**2
)

Fv = sp.diff(F, v)
Fvv = sp.diff(Fv, v)
Fx = sp.diff(F, x)

x0 = mp.mpc(
    "-0.2104833015045423964582021785551138514658",
    "-0.468464175764711386957684961144251839843"
)

# الجذر المزدوج: حل Fv=0 عند x0
v_symbolic = sp.symbols("v")
fv_poly = sp.Poly(Fv.subs(x, complex(x0)), v_symbolic)
v_candidates = sp.nroots(fv_poly, n=50, maxsteps=500)

# اختيار المرشح الذي يجعل F قريبا من الصفر
v0 = min(
    v_candidates,
    key=lambda z: abs(complex(F.subs({
        v: z, x: complex(x0)
    })))
)

subs = {v: v0, x: complex(x0)}

print("x0 =", mp.nstr(x0, 30))
print("v0 =", sp.N(v0, 30))
print("|v0| =", sp.N(abs(v0), 25))
print("F(v0,x0) =", sp.N(F.subs(subs), 20))
print("Fv(v0,x0) =", sp.N(Fv.subs(subs), 20))
print("Fvv(v0,x0) =", sp.N(Fvv.subs(subs), 25))
print("Fx(v0,x0) =", sp.N(Fx.subs(subs), 25))

print("\nNONDEGENERACY CHECK")
print("Fvv nonzero:", abs(complex(Fvv.subs(subs))) > 1e-10)
print("Fx nonzero:", abs(complex(Fx.subs(subs))) > 1e-10)
print("v0 nonzero:", abs(complex(v0)) > 1e-10)
