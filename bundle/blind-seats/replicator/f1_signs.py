"""F1 values of Hrep_t(x) at real x (Gaussian average of PARI lfunlambda), for zero brackets.
Usage: python3 f1_signs.py OUT.json t V h digits init_height "x1;x2;..."      (x as exact rationals)
       python3 f1_signs.py OUT.json t V h digits init_height grid:a:b:n          (n+1 grid points on [a,b])
Same formula as f1_gauss.py: (4 pi t)^(-1/2) h sum_k exp(-v_k^2/(4t)) lfunlambda(1 - (0 - v_k)/2 + i x/2)/2.
"""
import sys, json, time
import cypari2
pari = cypari2.Pari()
pari.allocatemem(3 * 10**9)
pari('default(nbthreads,1)')
assert int(pari('default(nbthreads)')) == 1
out, ts, Vs, hs, digs, hinit, xl = sys.argv[1:8]
pari.set_real_precision(int(digs))
pari('L=lfuncreate(ellinit([0,-1,1,-10,-20]));')
if int(hinit) > 0:
    pari('LL=lfuninit(L,[1,9,%d]);' % int(hinit))
else:
    pari('LL=L;')
pari('T0=%s; V=%s; h=%s; K=floor(V/h);' % (ts, Vs, hs))
pari('F(X0)=my(s=0); for(k=-K,K, my(v=k*h); s+=exp(-v^2/(4*T0))*lfunlambda(LL, 1+v/2+I*X0/2)/2); s*h/sqrt(4*Pi*T0);')
if xl.startswith('grid:'):
    _, a, b, n = xl.split(':')
    xs = ['(%s)+((%s)-(%s))*%d/%s' % (a, b, a, k, n) for k in range(int(n) + 1)]
else:
    xs = xl.split(';')
res = []
t0 = time.time()
for x in xs:
    v = pari('F(%s)' % x)
    re, im = pari('real(%s)' % v), pari('imag(%s)' % v)
    sg = int(pari('sign(real(%s))' % v))
    res.append({'x': str(pari('%s' % x)), 'x_float': float(pari('(%s)*1.' % x)), 're': str(re), 'im': str(im), 'sign': sg})
json.dump({'t': ts, 'V': Vs, 'h': hs, 'digits': digs, 'points': res, 'seconds': time.time() - t0}, open(out, 'w'), indent=1)
signs = ''.join('+' if r['sign'] > 0 else ('-' if r['sign'] < 0 else '0') for r in res)
ch = [(res[i]['x_float'], res[i + 1]['x_float']) for i in range(len(res) - 1) if res[i]['sign'] * res[i + 1]['sign'] < 0]
print(json.dumps({'signs': signs, 'sign_changes': ch, 'seconds': time.time() - t0}))
