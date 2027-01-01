years=1000
print("one turn in",years,"years")
print("degrees per year %.4f" % (360/years))
print("degrees per day %.6f" % (360/(years*365.25)))
print("arcseconds per day %.3f" % (360*3600/(years*365.25)))
for year in [1027,1500,2027,3027]:
    print("year %d angle %.1f degrees" % (year,360*(year-1027)/1000))
