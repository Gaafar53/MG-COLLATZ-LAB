import math
LT=chr(60)
svg=[]
svg.append(LT+'svg xmlns="http://www.w3.org/2000/svg" width="600" height="600">')
svg.append(LT+'rect width="600" height="600" fill="white"/>')
svg.append(LT+'text x="120" y="30" font-size="18">small R=159 ly, big R=1000 ly'+LT+'/text>')
# scale 0.25 px per ly
svg.append(LT+'circle cx="300" cy="300" r="250" fill="none" stroke="purple" stroke-width="2"/>')
svg.append(LT+'circle cx="300" cy="300" r="40" fill="none" stroke="green" stroke-width="2"/>')
svg.append(LT+'circle cx="300" cy="300" r="4" fill="red"/>')
# dots after 1000 years: small back at start (right), big at 57.3 deg
svg.append(LT+'circle cx="340" cy="300" r="6" fill="green"/>')
x=300+250*math.cos(math.radians(57.3)); y=300-250*math.sin(math.radians(57.3))
svg.append(LT+'circle cx="%.0f" cy="%.0f" r="6" fill="purple"/>'%(x,y))
svg.append(LT+'/svg>')
open('both_ly.svg','w').write("\n".join(svg))
print("wrote both_ly.svg")
