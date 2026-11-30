"""F1: Gaussian average of PARI's completed L-function (blind replication, ec-dbn-blind).

Hrep_t(x+iy) = (4 pi t)^(-1/2) * int_R exp(-v^2/(4t)) Hrep_0(x + i(y-v)) dv,
Hrep_0(z)    = lfunlambda_PARI(E11a, 1 + i z/2) / 2.

With z' = x + i(y - v):  1 + i z'/2 = 1 - (y - v)/2 + i x/2.
Trapezoid in v on nodes v_k = k*h, |v_k| <= V (symmetric window), all arithmetic in GP with exact rationals
for x, y, t, h. Sub-sums with step 2h, 4h and window V' < V come from the same node values (convergence evidence).

Usage (WSL python3 + cypari2, under ulimit -v and memcap):
  python3 f1_gauss.py OUT.json x_num/x_den y_num/y_den t_num/t_den V h_num/h_den digits [init_height]
"""
import sys, json, time
import cypari2

pari = cypari2.Pari()
pari.allocatemem(3 * 10**9)
pari('default(nbthreads,1)')
NBT = int(pari('default(nbthreads)'))
assert NBT == 1, NBT

out, xs, ys, ts, Vs, hs, digs = sys.argv[1:8]
digits = int(digs)
pari.set_real_precision(digits)
pari('E=ellinit([0,-1,1,-10,-20]); L=lfuncreate(E);')
pari('X0=%s; Y0=%s; T0=%s; V=%s; h=%s;' % (xs, ys, ts, Vs, hs))
K = int(pari('floor(V/h)'))
height = float(pari('X0/2.')) + 2
use_init = len(sys.argv) > 8 and sys.argv[8] != '0'
t0 = time.time()
if use_init:
    pari('LL=lfuninit(L, [1, 9, %d]);' % (int(height) + 2))
else:
    pari('LL=L;')
tinit = time.time() - t0
# assert window inside lfuninit domain |Re w - 1| <= 9
remax = float(pari('max(abs(-(Y0-V)/2), abs(-(Y0+V)/2))'))
assert remax <= 9, remax
pari('K=%d;' % K)
t0 = time.time()
pari('vals=vector(2*K+1, j, my(v=(j-K-1)*h); exp(-v^2/(4*T0)) * lfunlambda(LL, 1 - (Y0-v)/2 + I*X0/2) / 2);')
teval = time.time() - t0
pari('S(st, KK) = my(s=0); for(j=1, 2*K+1, my(k=j-K-1); if(k%st==0 && abs(k)<=KK, s+=vals[j])); s*h*st/sqrt(4*Pi*T0);')
res = {}
for st in (1, 2, 4):
    for frac in (1.0, 0.8125):
        KK = int(K * frac) // 4 * 4
        val = pari('S(%d, %d)' % (st, KK))
        key = 'h%d_V%s' % (st, 'full' if frac == 1.0 else '13_16')
        res[key] = {'re': str(pari('real(%s)' % val)), 'im': str(pari('imag(%s)' % val)),
                    'step': str(pari('h*%d' % st)), 'V': str(pari('%d*h' % KK))}
main = pari('S(1, K)')
# magnitude info
peak = pari('vecmax(apply(abs, vals))')
res_main = {'re': str(pari('real(%s)' % main)), 'im': str(pari('imag(%s)' % main))}
rel = {}
for key, r in res.items():
    d = pari('abs((%s + I*(%s)) - (%s))/abs(%s)' % (r['re'], r['im'], main, main))
    rel[key] = str(pari('%s*1.0' % d))
info = {'x': xs, 'y': ys, 't': ts, 'V': Vs, 'h': hs, 'digits': digits, 'K': K, 'nodes': 2 * K + 1,
        'nbthreads': NBT, 'lfuninit': use_init, 't_init_s': tinit, 't_eval_s': teval,
        'main': res_main, 'variants': res, 'rel_diff_vs_main': rel,
        'max_abs_integrand_over_abs_result': str(pari('%s/abs(%s)*1.0' % (peak, main))),
        'pari_version': str(pari('version()'))}
json.dump(info, open(out, 'w'), indent=1)
print(json.dumps({'main': res_main, 'rel': rel, 't_eval': teval, 'K': K}, indent=1))
