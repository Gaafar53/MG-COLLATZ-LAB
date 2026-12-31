import math
def force_x(d,gap=1.0):
    # displaced zero at (0.5+d,0), neighbors at (0.5,+-gap), partner at (0.5-d,0)
    fx=0.0
    for (x,y) in [(0.5,gap),(0.5,-gap),(0.5-d,0.0)]:
        dx=(0.5+d)-x; dy=0.0-y
        r2=dx*dx+dy*dy
        fx+=dx/r2   # repulsion, log potential
    return fx

for d in [0.05,0.1,0.2,0.3]:
    print("displacement %.2f sideways force %+.3f"%(d,force_x(d)))
