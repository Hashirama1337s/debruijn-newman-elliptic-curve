# truth_pari.py -- (WSL python3 + cypari2) truth control: H_t(x+iy)/(C0 gamma(S0)) from PARI lfun, and the
# main term e^{t alpha^2} D(s'') at the same point. usage: truth_pari.py x y [x y ...]
# Also prints lfun(E, 0.8+40i) for the AFE control C1b.
import sys, json
import cypari2
pari = cypari2.Pari()
pari.allocatemem(2 * 10**9)
pari('default(nbthreads,1)')
print("nbthreads =", pari('default(nbthreads)'), flush=True)
pari('default(realprecision, 38)')
pari('E = ellinit([0,-1,1,-10,-20]); q = sqrt(11)/(2*Pi); t = 19/50;')
print("lfun(E,0.8+40i) =", pari('lfun(E, 0.8 + 40*I)'), flush=True)
pari('g(s) = s*log(q) + lngamma(s + 1/2);')
pari('w(v) = exp(-v^2/(4*t))/sqrt(4*Pi*t);')
pari('an = ellan(E, 768); d(n) = an[n]/sqrt(n)*exp(t*log(n)^2/4);')
res = []
args = [float(a) for a in sys.argv[1:]]
for i in range(0, len(args), 2):
    x, y = args[i], args[i + 1]
    pari('T = %r; y = %r; s0 = (1-y)/2 + I*T; S0 = 1 - s0;' % (x / 2, y))
    pari('LI = lfuninit(E, [9/2, 18/5, T + 1]);')
    # xi(s)/gamma(S0) with xi(s) = xi(1-s) (root number +1); L(s) = L_E(s+1/2); always evaluate at Re(s) >= 1/2
    pari('xr(v) = my(s = s0 + v/2); if(real(s) >= 1/2, exp(g(s) - g(S0))*lfun(LI, s + 1/2), exp(g(1-s) - g(S0))*lfun(LI, 3/2 - s));')
    H1 = pari('intnum(v = -12, 12, w(v)*xr(v))')
    H2 = pari('h = 1/50; h*sum(k = -600, 600, w(k*h)*xr(k*h))')   # trapezoid, independent rule
    pari('al = -(log(q) + psi(S0 + 1/2))/2; spp = S0 - t*al;')
    M = pari('exp(t*al^2)*sum(n = 1, 768, d(n)*n^(-spp))')
    r = dict(x=x, y=y, H_intnum=str(H1), H_trap=str(H2), rule_diff=str(pari.abs(H1 - H2)),
             main=str(M), absH=str(pari.abs(H1)), abs_main=str(pari.abs(M)), dev=str(pari.abs(H1 - M)),
             alpha=str(pari('al')))
    print(r, flush=True)
    res.append(r)
json.dump(res, open('<SEATS-WSL>/ec-dbn-boxblind/truth_out.json', 'w'), indent=1)
print("DONE")
