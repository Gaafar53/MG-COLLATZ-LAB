def f(a,d):
    # zeros at 0.5+d and 0.5-d, same height, look along a
    return (a-(0.5+d))*(a-(0.5-d))

for d in [0.4,0.3,0.2,0.1,0.05,0.0]:
    center=f(0.5,d)
    slope=(f(0.5+d+0.001,d)-f(0.5+d-0.001,d))/0.002 if d>0 else 0.0
    print("displacement %.2f center value %+.4f slope at zero %.3f"%(d,center,slope))
