import mpmath as mp

mp.mp.dps = 60

x0 = mp.mpc(
    "-0.210483301504542396458202178555113851465813686518270733637920708014324754671",
    "-0.468464175764711386957684961144251839843044380779202146927964373416794298033"
)

C = mp.mpc(
    "1.21304672539803096309493430754389591440843504",
    "-1.29467280970698513610900271275751656113962472"
)

E = mp.mpc(
    "0.746759577239409559780859944588461504287784176",
    "-1.1964498381672253405798935915131461840264526"
)

K0 = 2*abs(C)*mp.sqrt(abs(x0))
alpha = mp.re((E/C)*(-x0))

measured = {
    "0.999": mp.mpf("2.54234439039572941200352547356"),
    "0.9999": mp.mpf("2.54283200287818786690878876761"),
    "0.99999": mp.mpf("2.54288077270705781525555339509")
}

print("K0 =", mp.nstr(K0, 30))
print("alpha =", mp.nstr(alpha, 30))

for ts, value in measured.items():
    eps = 1-mp.mpf(ts)
    predicted = K0*(1+alpha*eps)

    print("\nt =", ts)
    print("measured =", mp.nstr(value, 25))
    print("predicted =", mp.nstr(predicted, 25))
    print("measured-predicted =", mp.nstr(value-predicted, 15))
