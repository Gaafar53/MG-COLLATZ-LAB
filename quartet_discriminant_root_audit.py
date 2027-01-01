import mpmath as mp

mp.mp.dps = 100

# D(y) = 11y^5 - 54y^4 + 243y^3 - 832y^2 - 304y - 64
coeff = [mp.mpf(11), -54, 243, -832, -304, -64]

roots = mp.polyroots(
    coeff,
    maxsteps=2000,
    error=False
)

roots = sorted(roots, key=lambda z: abs(z))

print("DISCRIMINANT ROOT AUDIT")
print("D(y) = 11y^5 - 54y^4 + 243y^3 - 832y^2 - 304y - 64")

for i, y in enumerate(roots, 1):
    x_radius = mp.sqrt(abs(y))
    residual = (
        11*y**5 - 54*y**4 + 243*y**3
        - 832*y**2 - 304*y - 64
    )

    print(f"\nROOT {i}")
    print("y =", mp.nstr(y, 75))
    print("|y| =", mp.nstr(abs(y), 60))
    print("sqrt(|y|) =", mp.nstr(x_radius, 60))
    print("|D(y)| =", mp.nstr(abs(residual), 12))

print("\nORDERED RADII")
for i, y in enumerate(roots, 1):
    print(i, mp.nstr(mp.sqrt(abs(y)), 50))

print("\nREFERENCE RADIUS")
R0 = mp.mpf("0.51357755420886776041437189681585843532225191852766")
print("R0 =", mp.nstr(R0, 50))
print("R0^2 =", mp.nstr(R0**2, 50))
