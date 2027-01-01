import mpmath as mp

mp.mp.dps = 90

K0 = mp.mpf("2.5428861916733130890433993018102295")

coeffs = [
    mp.mpf("-0.21310335916237120623801887517381159"),
    mp.mpf("0.037905493461660355012943076937624433"),
    mp.mpf("-0.03045943264912453793362468217622282"),
    mp.mpf("-0.028122155564575759541110328238242456"),
    mp.mpf("-0.0058332703150679503016674133563376743"),
]

data = [
    ("0.999",    "2.5423443903957294120035254735607627"),
    ("0.9999",   "2.5428320028781878669087887676108219"),
    ("0.99999",  "2.5428807727070578152555533950890879"),
    ("0.999999", "2.5428856497758200651295083769662972"),
    ("0.9999999","2.5428861374835551116176461489428443"),
    ("0.99999999","2.5428861862543372045504113335591511"),
]

print("INDEPENDENT ROOT DATA VS PUISEUX EXPANSION")
print("eps | measured | predicted | error/eps^6")

for t_text, measured_text in data:
    eps = 1-mp.mpf(t_text)
    measured = mp.mpf(measured_text)

    polynomial = mp.mpf(1)
    for n, c in enumerate(coeffs, 1):
        polynomial += c*eps**n

    predicted = K0*polynomial
    error = measured-predicted

    print(
        t_text,
        mp.nstr(measured, 24),
        mp.nstr(predicted, 24),
        mp.nstr(error/eps**6, 12)
    )
