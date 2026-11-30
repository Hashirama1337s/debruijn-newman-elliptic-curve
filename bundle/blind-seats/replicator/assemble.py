"""Collect F1 / F2 runs into RESULTS.json (blind seat ec-dbn-blind). Windows python-flint."""
import json, math, hashlib, os
from flint import arb, acb, ctx

ctx.prec = 12000
R = 'runs/'


def pstr(s):
    return s.replace(' ', '').replace('E', 'e')


def load(f):
    return json.load(open(R + f))


def f2_point(f, x, y):
    d = load(f)
    for p in d['points']:
        if p['z'] == [x, y]:
            return arb(p['re']), arb(p['im']), dict(d, _pt=p)
    raise KeyError((f, x, y))


def f1_val(f):
    d = load(f)
    return acb(arb(pstr(d['main']['re'])), arb(pstr(d['main']['im']))), d


def relabs(a, b):
    """|a-b|/|b| as float-ish string."""
    return (abs(a - b) / abs(b)).mid().str(3)


def tail_ratio(x, t, V0=13, V1=16):
    a = 0.5 * math.log(math.sqrt(11) * max(x, 1) / (4 * math.pi))
    return math.exp(-(V1 ** 2 - V0 ** 2) / (4 * t) + a * (V1 - V0))


# (label, t, x, y, F2 main file, F2 variant file, F1 main, F1 prec80)
POINTS = [
    ('19/50', '10', '1/5', 'f2_t38_small.json', 'f2v_t38_small.json', 'f1_t38_10_2.json', 'f1p80_t38_10_2.json'),
    ('19/50', '100', '374/1000', 'f2_t38_small.json', 'f2v_t38_small.json', 'f1_t38_100_374.json', 'f1p80_t38_100_374.json'),
    ('19/50', '800', '1/2', 'f2_t38_small.json', 'f2v_t38_small.json', 'f1_t38_800_5.json', 'f1p80_t38_800_5.json'),
    ('19/50', '3000', '374/1000', 'f2_t38_big.json', 'f2v_t38_big.json', 'f1_t38_3000_374.json', 'f1p80_t38_3000_374.json'),
    ('19/50', '6000', '49/100', 'f2_t38_big.json', 'f2v_t38_big.json', 'f1_t38_6000_49.json', 'f1p80_t38_6000_49.json'),
    ('19/50', '9000', '374/1000', 'f2_t38_big.json', 'f2v_t38_big.json', 'f1_t38_9000_374.json', 'f1p80_t38_9000_374.json'),
    ('19/50', '9000', '1/2', 'f2_t38_big.json', 'f2v_t38_big.json', 'f1_t38_9000_5.json', 'f1p80_t38_9000_5.json'),
    ('21/50', '100', '374/1000', 'f2_t42_100.json', 'f2v_t42_100.json', 'f1_t42_100_374.json', 'f1p80_t42_100_374.json'),
    ('0', '127/10', '1/10', 'f2_t0_small.json', 'f2v_t0_small.json', None, None),
    ('0', '50', '3/10', 'f2_t0_small.json', 'f2v_t0_small.json', None, None),
    # brief defaults not in the spec (extra; F2 only)
    ('19/50', '3000', '2/5', 'f2_t38_big.json', 'f2v_t38_big.json', None, None),
    ('19/50', '6500', '374/1000', 'f2_t38_big.json', 'f2v_t38_big.json', None, None),
    ('19/50', '9000', '49/100', 'f2_t38_big.json', 'f2v_t38_big.json', None, None),
]
pari0 = json.load(open(R + 'f1_controls.json'))['Hrep0']
PKEY = {('127/10', '1/10'): '127/10+1/10*I', ('50', '3/10'): '50+3/10*I'}

rows = []
for t, x, y, f2m, f2v, f1m, f1p in POINTS:
    re, im, dm = f2_point(f2m, x, y)
    re2, im2, dv = f2_point(f2v, x, y)
    H = acb(re, im)
    H2 = acb(re2, im2)
    row = {'t': t, 'z': '%s + %s i' % (x, y), 'x': x, 'y': y,
           'value_re': re.str(40, radius=True), 'value_im': im.str(40, radius=True),
           're_40': re.mid().str(40, radius=False), 'im_40': im.mid().str(40, radius=False),
           'radius_re_certified_printed_ball': re.rad().str(3), 'radius_im_certified_printed_ball': im.rad().str(3),
           'radius_re_internal_ball_before_decimal_print': dm['_pt']['rad_re'], 'radius_im_internal_ball_before_decimal_print': dm['_pt']['rad_im'],
           'error_terms_in_ball': {'node_trunc': dm['_pt']['err_node_trunc'], 'alias': dm['_pt']['err_alias']},
           'rel_radius': (max(re.rad(), im.rad()) / abs(H).lower()).str(3),
           'abs_value': abs(H).str(6),
           'F2_main': {'file': f2m, 'P_bits': dm['P_bits'], 'h': dm['h'], 'U': dm['U']},
           'F2_variant': {'file': f2v, 'P_bits': dv['P_bits'], 'h': dv['h'], 'U': dv['U'],
                          'balls_overlap': bool(re.overlaps(re2) and im.overlaps(im2)),
                          'rel_diff_midpoints': relabs(H2.mid(), H.mid())}}
    if f1m:
        v1, d1 = f1_val(f1m)
        row['F1_60dig_h1_20'] = {'file': f1m, 're': d1['main']['re'], 'im': d1['main']['im'],
                                 'rel_diff_vs_F2': relabs(v1, H.mid()),
                                 'rel_step_h_vs_2h': d1['rel_diff_vs_main']['h2_Vfull'],
                                 'rel_V13_vs_V16': d1['rel_diff_vs_main']['h1_V13_16']}
        tr = tail_ratio(float(eval(x)), float(eval(t)))
        row['F1_60dig_h1_20']['V16_tail_estimate_rel'] = '%.2e' % (float(pstr(d1['rel_diff_vs_main']['h1_V13_16'])) * tr)
        if os.path.exists(R + f1p):
            v2, d2 = f1_val(f1p)
            row['F1_80dig_h1_10'] = {'file': f1p, 're': d2['main']['re'], 'im': d2['main']['im'],
                                     'rel_diff_vs_F2': relabs(v2, H.mid()), 'rel_diff_vs_F1_60': relabs(v2, v1)}
    if (x, y) in PKEY and t == '0':
        p = pari0[PKEY[(x, y)]]
        vp = acb(arb(pstr(p['re_90'])), arb(pstr(p['im_90'])))
        row['F1_t0_pari_lfunlambda_90dig'] = {'re': p['re_90'], 'im': p['im_90'], 'rel_diff_vs_F2': relabs(vp, H.mid()),
                                              'pari_60_vs_90': p['rel_diff']}
    rows.append(row)
    print(t, x, y, row['re_40'][:25], row['rel_radius'], row['F2_variant']['balls_overlap'],
          row.get('F1_60dig_h1_20', {}).get('rel_diff_vs_F2'), row.get('F1_80dig_h1_10', {}).get('rel_diff_vs_F2'))

# zeros
zeros = {}
for lab, f, fv in [('[5,15]', 'f2_t38_small.json', 'f2v_t38_small.json'), ('[8996,9000]', 'f2_t38_big.json', 'f2v_t38_big.json')]:
    s = load(f)['scans'][0]
    sv = load(fv)['scans'][0]
    zeros[lab] = {'t': '19/50', 'count_sign_changes': s['n_sign_changes'], 'grid_step': s['grid_step'],
                  'brackets': [[b['lo'], b['hi'], b['lo_float'], b['hi_float']] for b in s['brackets']],
                  'bracket_endpoint_values_F2': [[b['H_lo'], b['H_hi']] for b in s['brackets']],
                  'variant_count': sv['n_sign_changes'], 'variant_grid_step': sv['grid_step'],
                  'variant_brackets': [[b['lo'], b['hi'], b['lo_float'], b['hi_float']] for b in sv['brackets']],
                  'undecided_grid_points': s['undecided_grid_points'] + sv['undecided_grid_points']}
for lab, f in [('[5,15]', 'f1z_5_15_ends.json'), ('[8996,9000]', 'f1z_8996_9000_ends.json')]:
    if os.path.exists(R + f):
        d = load(f)
        zeros[lab]['F1_signs_at_bracket_ends'] = [(p['x'], p['sign'], p['re'][:30]) for p in d['points']]
if os.path.exists(R + 'f1z_5_15_grid.json'):
    d = load('f1z_5_15_grid.json')
    sg = [p['sign'] for p in d['points']]
    zeros['[5,15]']['F1_grid_scan'] = {'step': '1/20', 'n_sign_changes': sum(1 for i in range(len(sg) - 1) if sg[i] * sg[i + 1] < 0),
                                       'changes_at': [(d['points'][i]['x_float'], d['points'][i + 1]['x_float'])
                                                      for i in range(len(sg) - 1) if sg[i] * sg[i + 1] < 0]}

ctrl1 = json.load(open(R + 'f1_controls.json'))
ctrl2 = json.load(open(R + 'f2_controls.json'))
sha = {f: hashlib.sha256(open(f, 'rb').read()).hexdigest() for f in
       ['f1_gauss.py', 'f1_signs.py', 'f1_controls.py', 'f2_trap.py', 'f2_controls.py', 'assemble.py', 'run_f1_batch.sh']}
out = {
    'seat': 'ec-dbn-blind (blind replication of Hrep_t(z) for 11.2.a.a)',
    'object': 'Hrep_t(z) = int_R e^{t u^2} Phi(u) e^{izu} du with Hrep_0(z) = lfunlambda_PARI(E11a, 1+iz/2)/2',
    'C_constant_F2': '1  (Phi(u) = 2 e^{2u} sum a_n exp(-2 pi n e^{2u}/sqrt 11))',
    'reported_value_source': 'F2 (Arb ball arithmetic, rigorous radius incl. q-tail, node-tail and aliasing bounds); F1 = independent PARI Gaussian average, agreement shown',
    'points': rows,
    'zeros': zeros,
    'controls': {
        'a_n_eta_vs_ellan_6000': ctrl2['C1_an_eta_vs_ellan'],
        'evenness_Phi': ctrl2['C2_evenness']['pass'],
        'F2_t0_vs_pari_rel': {k: v['rel_diff_upper'] for k, v in ctrl2['C3_F2_t0_vs_pari']['detail'].items()},
        'null_a2_perturbed_rel': ctrl2['N1_null_a2_perturbed'],
        'pari_relation_lfunlambda_eq_2_sqrt(sqrt11/2pi)_xi': ctrl1['relation_rel_err'],
        'L_E_1': ctrl1['L_E_1'], 'first_zeros_t0': ctrl1['first_zeros'],
        'lfuninit_vs_plain_h4500': ctrl1['lfuninit_vs_plain_h4500'],
        'pari_version': ctrl1['pari_version'], 'pari_nbthreads': ctrl1['nbthreads'],
    },
    'resume_tested': 'not applicable (no checkpoint/resume path in any script)',
    'sha256': sha,
}
json.dump(out, open('RESULTS.json', 'w'), indent=1)
print('zeros', json.dumps({k: (v['count_sign_changes'], v['variant_count']) for k, v in zeros.items()}))
