import mpmath as mp

mp.mp.dps = 100

def D(y):
    return (
        11*y**5 - 54*y**4 + 243*y**3
        - 832*y**2 - 304*y - 64
    )

y0 = mp.mpc(
    "-0.17515546376265830413674955984831495915584279166690414336335805615089722781",
    "-0.197207772703121379868571598548457822524587807448403771616226859943781150911"
)

q0 = mp.mpf(
    "0.0695703421004378923586550481820221881233201770"
)

yc = mp.conj(y0)

print("CONJUGATE ROOT AUDIT")
print("D(y0) =", mp.nstr(D(y0), 15))
print("D(conj(y0)) =", mp.nstr(D(yc), 15))

print("\nPRODUCT")
print("y0 * conj(y0) =", mp.nstr(y0*yc, 70))
print("q0 =", mp.nstr(q0, 70))
print("product error =", mp.nstr(abs(y0*yc-q0), 15))

print("\nMODULUS")
print("|y0|^2 =", mp.nstr(abs(y0)**2, 70))
print("difference =", mp.nstr(abs(y0)**2-q0, 15))

print("\nRADIUS")
print("fourth root =", mp.nstr(q0**mp.mpf("0.25"), 70))
