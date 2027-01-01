import mpmath as mp
import itertools

mp.mp.dps = 110

x0 = mp.mpc(
    "-0.210483301504542396458202178555113851465813686518270733637920708014324754671",
    "-0.468464175764711386957684961144251839843044380779202146927964373416794298033"
)

def F(v, x):
    return (
        v**3
        +(x*x-1)*v**2
        +(x**4-10*x*x-1)*v
        +(1-x*x)*(1+x*x)**2
    )

def Fv(v, x):
    return (
        3*v*v
        +2*(x*x-1)*v
        +(x**4-10*x*x-1)
    )

def newton(v, x):
    for _ in range(150):
        fv = Fv(v, x)
        if abs(fv) < mp.mpf("1e-85"):
            break
        step = F(v, x)/fv
        v -= step
        if abs(step) < mp.mpf("1e-85"):
            break
    return v

def roots_initial(x):
    guesses = [
        1+2*x+x*x,
        1-2*x+x*x,
        -1-x*x
    ]
    return [newton(v, x) for v in guesses]

def match(old, new):
    return min(
        itertools.permutations(new),
        key=lambda p: sum(abs(p[i]-old[i]) for i in range(3))
    )

# Known expansion coefficients.
K0 = mp.mpf(
    "2.542886191673313089043399301810229537978036126746645290610889103389503483071675441026421329676816841"
)

alpha = mp.mpf(
    "-0.2131033591623712062380188751738115860350177401079560559856135677483554873171246029558370717481529413"
)

beta = mp.mpf(
    "0.03790549346166035501294307693762443326764813002392602595731021805440504876161397269977942673476266792"
)

gamma = mp.mpf(
    "-0.03045943264912453793362468217622282025100576334149468957380220043992465893886803044635694579804242046"
)

delta = mp.mpf(
    "-0.02812215556457575954111032823824245579749528614091022136566974857821522333915859089715199033132564877"
)

eta = mp.mpf(
    "-0.005833270315067950301667413356337674252049618535426679824698960461292172688925245663423992574468715249"
)

T6 = mp.mpf(
    "0.0209076510486013682830694957295517850545666569727271225665270002689089154411213864831646664"
)

expected = mp.mpf(
    "0.062471041357473508663825738339073774699485544245987388146418115121402999531857775"
)

def prediction(e):
    return K0 * (
        1
        + alpha*e
        + beta*e**2
        + gamma*e**3
        + delta*e**4
        + eta*e**5
        + T6*e**6
    )

# Start from the same regular region, then continue roots.
t = mp.mpf("0.0001")
branches = roots_initial(t*x0)

print("INITIAL RESIDUALS")
for v in branches:
    print(mp.nstr(abs(F(v, t*x0)), 8))

targets = [
    mp.mpf("0.99"),
    mp.mpf("0.999"),
    mp.mpf("0.9999"),
    mp.mpf("0.99999"),
    mp.mpf("0.999999")
]

print("\nINDEPENDENT SEVENTH-ORDER TEST")
print("Expected limit =", mp.nstr(expected, 35))

for target in targets:
    n = 3000

    for k in range(1, n+1):
        tn = t + (target-t)*mp.mpf(k)/n
        x = tn*x0

        candidates = [newton(v, x) for v in branches]
        branches = list(match(branches, candidates))

    t = target
    eps = 1-t

    distances = [
        abs(branches[0]-branches[1]),
        abs(branches[0]-branches[2]),
        abs(branches[1]-branches[2])
    ]

    d = distances[1]
    measured = d/mp.sqrt(eps)
    predicted = prediction(eps)

    quotient = (measured-predicted)/eps**7

    residuals = [
        abs(F(v, t*x0)) for v in branches
    ]

    print("\nepsilon =", mp.nstr(eps, 8))
    print("pair distances =", [
        mp.nstr(z, 18) for z in distances
    ])
    print("measured K =", mp.nstr(measured, 35))
    print("predicted through order 6 =", mp.nstr(predicted, 35))
    print("(measured-predicted)/eps^7 =", mp.nstr(quotient, 35))
    print("root residual max =", mp.nstr(max(residuals), 8))
    print("distance pair = 0-2")
    print("other/selected ratio =", mp.nstr(
        max(distances[0], distances[2])/d, 12
    ))

