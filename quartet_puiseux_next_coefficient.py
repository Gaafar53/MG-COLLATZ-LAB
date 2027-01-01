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

def F(v, x):
    return (
        v**3 +(x*x-1)*v**2
        +(x**4-10*x*x-1)*v
        +(1-x*x)*(1+x*x)**2
    )

Fv = lambda v,x: (
    3*v**2 + 2*(x*x-1)*v + (x**4-10*x*x-1)
)

Fvv = lambda v,x: 6*v+2*(x*x-1)

Fx = lambda v,x: (
    2*x*v**2
    +(4*x**3-20*x)*v
    +2*x*(1-2*x*x-3*x**4)
)

Fvx = lambda v,x: 4*x*v+4*x**3-20*x

Fvvv = lambda v,x: mp.mpf(6)

# معاملات التوسع:
# v = v0 + C*h^(1/2) + D*h + ...
C2 = -2*Fx(v0,x0)/Fvv(v0,x0)
C = mp.sqrt(C2)

D = -(
    Fvx(v0,x0)
    + Fvvv(v0,x0)*C2/6
)/(Fvv(v0,x0))

print("C =", mp.nstr(C, 45))
print("D =", mp.nstr(D, 45))
print("|C| =", mp.nstr(abs(C), 35))
print("|D| =", mp.nstr(abs(D), 35))

print("F residual =", mp.nstr(abs(F(v0,x0)), 8))
print("Fv residual =", mp.nstr(abs(Fv(v0,x0)), 8))
