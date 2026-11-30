"""Controls on the PARI side (WSL python3 + cypari2), blind seat ec-dbn-blind.
1. ellan(E,6000) -> runs/ellan6000.txt (compared with the eta-product a_n by f2_controls.py)
2. lfunlambda(s+1/2) = 2 (sqrt11/2pi)^(1/2) xi(s), xi from an own Dirichlet sum at Re s large
3. L(E,1) and first zero against LMFDB (opened 2026-11-29: L(1) ~ 0.2538418608, gamma_1 ~ 6.36261389471)
4. Hrep_0(z) = lfunlambda(1+iz/2)/2 at two precisions for the t=0 points and the F2 t=0 cross-check
5. lfuninit vs plain lfunlambda at the edges of the F1 window at height 4500
"""
import json, sys, time
import cypari2
pari = cypari2.Pari()
pari.allocatemem(3 * 10**9)
pari('default(nbthreads,1)')
out = {'nbthreads': int(pari('default(nbthreads)')), 'pari_version': str(pari('version()'))}
assert out['nbthreads'] == 1
pari.set_real_precision(60)
pari('E=ellinit([0,-1,1,-10,-20]); L=lfuncreate(E);')
an = [int(a) for a in pari('ellan(E,6000)')]
open('runs/ellan6000.txt', 'w').write('\n'.join(str(a) for a in an) + '\n')
out['ellan_first12'] = an[:12]
# 2. relation at s = 10+3i and 6-2i
rel = {}
for s in ['10+3*I', '6-2*I']:
    lhs = pari('lfunlambda(L, %s + 1/2)' % s)
    pari('s0=%s; Ls=sum(n=1,6000, ellak(E,n)/n^(s0+1/2)); xi=(sqrt(11)/(2*Pi))^s0*gamma(s0+1/2)*Ls;' % s)
    rhs = pari('2*(sqrt(11)/(2*Pi))^(1/2)*xi')
    rel[s] = str(pari('abs((%s)/(%s)-1)*1.' % (lhs, rhs)))
out['relation_rel_err'] = rel
out['L_E_1'] = str(pari('lfun(L,1)'))
out['first_zeros'] = str(pari('lfunzeros(L, 12)'))
# 4. Hrep_0 at two precisions
pts = ['127/10+1/10*I', '50+3/10*I', '10+1/5*I', '100+374/1000*I', '800+1/2*I', '3000+374/1000*I']
h0 = {}
for p in pts:
    vals = []
    for dg in (60, 90):
        pari.set_real_precision(dg)
        pari('L=lfuncreate(ellinit([0,-1,1,-10,-20]));')
        v = pari('lfunlambda(L, 1 + I*(%s)/2)/2' % p)
        vals.append((str(pari('real(%s)' % v)), str(pari('imag(%s)' % v))))
    pari.set_real_precision(90)
    d = pari('abs((%s+I*(%s))-(%s+I*(%s)))/abs(%s+I*(%s))*1.' % (vals[0][0], vals[0][1], vals[1][0], vals[1][1], vals[1][0], vals[1][1]))
    h0[p] = {'re_60': vals[0][0], 'im_60': vals[0][1], 're_90': vals[1][0], 'im_90': vals[1][1], 'rel_diff': str(d)}
    print(p, h0[p]['re_90'][:40], h0[p]['rel_diff'], flush=True)
out['Hrep0'] = h0
# 5. lfuninit vs plain at height 4500, window edges for y=0.374, V=16
pari.set_real_precision(60)
pari('L=lfuncreate(ellinit([0,-1,1,-10,-20])); Li=lfuninit(L,[1,9,4504]);')
chk = {}
for sig in ['1-(374/1000-16)/2', '1-(374/1000+16)/2', '1-(1/2+16)/2', '1']:
    a = pari('lfunlambda(Li, %s + 4500*I)' % sig)
    b = pari('lfunlambda(L, %s + 4500*I)' % sig)
    chk[sig] = str(pari('abs((%s)/(%s)-1)*1.' % (a, b)))
    print('init-vs-plain', sig, chk[sig], flush=True)
out['lfuninit_vs_plain_h4500'] = chk
json.dump(out, open('runs/f1_controls.json', 'w'), indent=1)
print(json.dumps({k: v for k, v in out.items() if k != 'Hrep0'}, indent=1))
