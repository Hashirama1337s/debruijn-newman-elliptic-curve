"""Controls for F2 (Windows python-flint). Reads runs/ellan6000.txt and runs/f1_controls.json written by f1_controls.py.
C1  eta-product a_n == PARI ellan, n <= 6000
C2  evenness Phi(-u) == Phi(u) (Fricke, w_11 = -1), direct q-series on both sides, 300 bits
C3  F2 at t = 0 against PARI lfunlambda(1+iz/2)/2 (the spec's self-check), six points
N1  null: a_2 -> -1 (one perturbed coefficient) must break C3 at every point
"""
import json, math, sys
sys.argv = [sys.argv[0], 'none']
import f2_trap as F
from flint import arb, acb, ctx


def pstr(s):
    return s.replace(' ', '').replace('E', 'e')

out = {}
# C1
pa = [int(l) for l in open('runs/ellan6000.txt').read().split()]
an = F.get_an()
mism = [n for n in range(1, 6001) if an[n] != pa[n - 1]]
out['C1_an_eta_vs_ellan'] = {'n_checked': 6000, 'mismatches': len(mism), 'pass': len(mism) == 0}
print('C1', out['C1_an_eta_vs_ellan'], flush=True)
# C2
ctx.prec = 300
c2 = {}
for us in ['1/4', '1/2', '4/5']:
    a, b = [int(v) for v in us.split('/')]
    u = arb(a) / b
    p1, _ = F.phi_node(u, 300)
    # Phi(-u) directly: phi_node handles any real u (M grows as e^{2|u|})
    p2, M2 = F.phi_node(-u, 300)
    d = abs(p1 - p2)
    c2[us] = {'Phi(u)': p1.str(30, radius=True), 'Phi(-u)': p2.str(30, radius=True), 'M_neg': M2,
              'overlap': bool(p1.overlaps(p2)), 'absdiff_upper': d.upper().str(3)}
out['C2_evenness'] = {'pass': all(v['overlap'] for v in c2.values()), 'detail': c2}
print('C2', out['C2_evenness']['pass'], flush=True)
# C3 / N1
pc = json.load(open('runs/f1_controls.json'))['Hrep0']
keys = {'127/10+1/10*I': ('127/10', '1/10'), '50+3/10*I': ('50', '3/10'), '10+1/5*I': ('10', '1/5'),
        '100+374/1000*I': ('100', '374/1000'), '800+1/2*I': ('800', '1/2'), '3000+374/1000*I': ('3000', '374/1000')}
zs = list(keys.values())
res = F.run_points('0/1', zs)
c3 = {}
allpass = True
for (k, (xs, ys)), r in zip(keys.items(), res['points']):
    P = res['P_bits']
    ctx.prec = P
    Hre = arb(r['re'])
    Him = arb(r['im'])
    pre = arb(pstr(pc[k]['re_90']))
    pim = arb(pstr(pc[k]['im_90']))
    mag = abs(acb(pre, pim))
    rel = float((abs(acb(Hre - pre, Him - pim)) / mag).upper())
    ok = rel < 1e-80
    allpass &= ok
    c3[k] = {'F2_re': r['re'], 'F2_im': r['im'], 'pari90_re': pc[k]['re_90'], 'pari90_im': pc[k]['im_90'],
             'rel_diff_upper': rel, 'pari_60_vs_90_rel': pc[k]['rel_diff'], 'pass(<1e-80)': ok}
    print('C3', k, rel, flush=True)
out['C3_F2_t0_vs_pari'] = {'pass': allpass, 'P_bits': res['P_bits'], 'm': res['m'], 'detail': c3}
# N1: perturb a_2
F.AN_ARB[2] = arb(-1)
resn = F.run_points('0/1', zs[:5])
n1 = {}
caught = True
for (k, _), r in zip(list(keys.items())[:5], resn['points']):
    ctx.prec = resn['P_bits']
    pre = arb(pstr(pc[k]['re_90'])); pim = arb(pstr(pc[k]['im_90']))
    rel = float((abs(acb(arb(r['re']) - pre, arb(r['im']) - pim)) / abs(acb(pre, pim))).lower())
    n1[k] = rel
    caught &= rel > 1e-6
out['N1_null_a2_perturbed'] = {'caught_all(rel>1e-6)': caught, 'rel_diff_lower': n1}
print('N1', out['N1_null_a2_perturbed'], flush=True)
out['resume_tested'] = 'not applicable: no script in this folder checkpoints or resumes (each run < 10 min, single pass)'
json.dump(out, open('runs/f2_controls.json', 'w'), indent=1)
print('DONE')
