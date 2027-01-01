import mpmath as mp

mp.mp.dps = 40

gamma = mp.mpf("25")

def contribution(a):
    return 2 * (
        -1/a**2
        + (4*gamma**2-a**2)/(4*gamma**2+a**2)**2
    )

print("gamma =", gamma)
print("a                  contribution")

for a0 in ["0.5", "0.1", "0.05", "0.01", "0.005", "0.001"]:
    a = mp.mpf(a0)
    print(
        mp.nstr(a, 8),
        mp.nstr(contribution(a), 20)
    )
