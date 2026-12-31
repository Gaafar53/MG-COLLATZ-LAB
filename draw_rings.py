from mpmath import mp, zeta, zetazero, diff
mp.dps=15

zeros=[zetazero(n) for n in range(1,51)]
W,H=400,800
tmax=float(zeros[-1].imag)*1.05
def X(a): return W/2+(a-0.5)*300
def Y(t): return H-20-(t/tmax)*(H-40)

svg=[chr(60)+'svg width="%d" height="%d" xmlns="http://www.w3.org/2000/svg">'%(W,H)]
svg.append('<rect width="100%" height="100%" fill="black"/>')
svg.append('<line x1="%f" y1="0" x2="%f" y2="%d" stroke="gray"/>'%(X(0.5),X(0.5),H))
for rho in zeros:
    t=float(rho.imag)
    slope=float(abs(diff(zeta,rho)))
    r=0.5/slope          # halo radius for limit 0.5
    svg.append('<circle cx="%f" cy="%f" r="%f" fill="none" stroke="cyan" opacity="0.6"/>'%(
        X(0.5),Y(t),r*300))
    svg.append('<circle cx="%f" cy="%f" r="2" fill="yellow"/>'%(X(0.5),Y(t)))
svg.append('</svg>')
open("rings.svg","w").write("\n".join(svg))
print("rings.svg written, zeros",len(zeros))
