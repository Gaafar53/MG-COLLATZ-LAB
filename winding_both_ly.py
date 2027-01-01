import math
for year in [0,100,500,1000,6283]:
    small=360*year/1000
    big=360*year/6283
    print("after %5d years: small loop %7.1f deg   big loop %7.1f deg" % (year,small,big))
