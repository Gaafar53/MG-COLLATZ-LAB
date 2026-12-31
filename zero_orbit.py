def orbit(a,t):
    pts={(round(a,3),round(t,3)),(round(1-a,3),round(t,3)),
         (round(a,3),round(-t,3)),(round(1-a,3),round(-t,3))}
    return sorted(pts)

for a,t in [(0.7,20.0),(0.5,20.0),(0.9,14.1)]:
    o=orbit(a,t)
    print("zero at",a,t,"images:",len(o),o)
