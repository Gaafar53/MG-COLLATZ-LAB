def fake_xi(s, beta, gamma):
    # quadruple: beta+-i gamma, (1-beta)+-i gamma
    return ((s-(beta+1j*gamma))*(s-(beta-1j*gamma))*
            (s-((1-beta)+1j*gamma))*(s-((1-beta)-1j*gamma)))

for beta in [0.5,0.7]:
    print("fake zero beta=%.1f gamma=20" % beta)
    for a in [0.1,0.3,0.5,0.7,0.9]:
        v=abs(fake_xi(a+20j,beta,20))
        print(" a=%.1f size %.3f" % (a,v))
