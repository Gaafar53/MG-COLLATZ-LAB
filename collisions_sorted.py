import sympy as sp, cmath
x=sp.symbols("x")
D=11*x**10-54*x**8+243*x**6-832*x**4-304*x**2-64
roots=[complex(z) for z in sp.nroots(D,n=50,maxsteps=500) if abs(complex(z))>1e-20]
for z in sorted(roots,key=abs):
    print("modulus %.6f angle %7.2f deg  z=%s"%(abs(z),cmath.phase(z)*180/cmath.pi,z))
