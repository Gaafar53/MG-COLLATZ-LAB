import mpmath as mp
import itertools

mp.mp.dps = 110

x0 = mp.mpc(
    "-0.210483301504542396458202178555113851465813686518270733637920708014324754671",
    "-0.468464175764711386957684961144251839843044380779202146927964373416794298033"
)

K0 = mp.mpf(
    "2.542886191673313089043399301810229537978036126746645290610889103389503483071675441026421329676816841"
)

coeff = [
    mp.mpf("-0.2131033591623712062380188751738115860350177401079560559856135677483554873171246029558370717481529413"),
    mp.mpf("0.03790549346166035501294307693762443326764813002392602595731021805440504876161397269977942673476266792"),
    mp.mpf("-0.03045943264912453793362468217622282025100576334149468957380220043992465893886803044635694579804242046"),
    mp.mpf("-0.02812215556457575954111032823824245579749528614091022136566974857821522333915859089715199033132564877"),
    mp.mpf("-0.005833270315067950301667413356337674252049618535426679824698960461292172688925245663423992574468715249"),
    mp.mpf("0.0209076510486013682830694957295517850545666569727271225665270002689089154411213864831646664"),
]

def F(v, x):
    return (
        v**3 + (x*x-1)*v**2
        + (x**4-10*x*x-1)*v
        + (1-x*x)*(1+x*x)**2
    )

def Fv(v, x):
    return (
        3*v*v + 2*(x*x-1)*v
        + (x**4-10*x*x-1)
    )

def newton(v, x):
    for _ in range(100):
        fv = Fv(v, x)
        if abs(fv) < mp.mpf("1e-90"):
            break
        step = F(v, x)/fv
        v -= step
        if abs(step) < mp.mpf("1e-90"):
            break
    return v

def match(old, new):
    return min(
        itertools.permutations(new),
        key=lambda p: sum(abs(p[i]-old[i]) for i in range(3))
    )

def roots_initial(x):
    guesses = [1+2*x+x*x, 1-2*x+x*x, -1-x*x]
    return [newton(v, x) for v in guesses]

eps_values = ["1e-2", "1e-3", "1e-4", "1e-5"]
targets = [1-mp.mpf(e) for e in eps_values]

t = mp.mpf("0.0001")
branches = roots_initial(t*x0)

print("SEVENTH ORDER REMAINDER TEST")

for target, eps_text in zip(targets, eps_values):
    n = 3000
    old_t = t

    for j in range(1, n+1):
        tn = old_t + (target-old_t)*j/n
        x = tn*x0
        candidates = [newton(v, x) for v in branches]
        branches = list(match(branches, candidates))

    t = target
    eps = mp.mpf(eps_text)

    distance = abs(branches[0]-branches[2])
    K = distance/mp.sqrt(eps)

    polynomial = mp.mpf(1)
    power = eps

    for c in coeff:
        polynomial += c*power
        power *= eps

    predicted = K0*polynomial
    remainder = (K-predicted)/eps**7

    print("\nepsilon =", eps_text)
    print("K actual =", mp.nstr(K, 50))
    print("K predicted through order 6 =", mp.nstr(predicted, 50))
    print("remainder / epsilon^7 =", mp.nstr(remainder, 50))
    print("root residuals =", [
        mp.nstr(abs(F(v, t*x0)), 5) for v in branches
    ])
