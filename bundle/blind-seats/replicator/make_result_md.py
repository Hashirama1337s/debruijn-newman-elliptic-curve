"""Write RESULT.md: fixed prose (RESULT_PROSE.txt) + tables generated from RESULTS.json (no hand-typed numbers)."""
import json

d = json.load(open('RESULTS.json'))
L = []
L.append('## Results table (generated from RESULTS.json by make_result_md.py)\n')
L.append('Values are F2 Arb balls printed to 40 significant digits; the printed ball is a rigorous enclosure '
         '(arb widens the radius to cover the decimal conversion). "internal radius" is the ball radius before printing.\n')
L.append('| t | z | Re Hrep_t(z) (40 digits) | Im Hrep_t(z) (40 digits) | internal radius (re, im) | F2 variant overlaps | F1(60 dig) vs F2 rel | F1(80 dig) vs F2 rel |')
L.append('|---|---|---|---|---|---|---|---|')
for r in d['points']:
    f1 = r.get('F1_60dig_h1_20', {}).get('rel_diff_vs_F2', r.get('F1_t0_pari_lfunlambda_90dig', {}).get('rel_diff_vs_F2', '-'))
    f1b = r.get('F1_80dig_h1_10', {}).get('rel_diff_vs_F2', '-')
    L.append('| %s | %s | %s | %s | %s, %s | %s | %s | %s |' % (
        r['t'], r['z'], r['re_40'], r['im_40'], r['radius_re_internal_ball_before_decimal_print'],
        r['radius_im_internal_ball_before_decimal_print'], r['F2_variant']['balls_overlap'], f1, f1b))
L.append('\nFor t = 0 rows the F1 column is PARI lfunlambda(1+iz/2)/2 at 90 digits (direct, no averaging).')
L.append('Differences below about 1e-60 are not resolvable: the stored F2 strings carry 60 digits.\n')
L.append('## Zeros of Hrep_{19/50}(x), x real\n')
for k, z in d['zeros'].items():
    L.append('- %s: %d sign change(s) on a grid of step %s (variant run: %d on step %s). Brackets (F2, rigorous signs):' % (
        k, z['count_sign_changes'], z['grid_step'], z['variant_count'], z['variant_grid_step']))
    for b, v in zip(z['brackets'], z['bracket_endpoint_values_F2']):
        L.append('  - [%s, %s] = [%s, %s]; H at ends %s, %s' % (b[0], b[1], b[2], b[3], v[0], v[1]))
    if 'F1_signs_at_bracket_ends' in z:
        L.append('  - F1 signs at the same endpoints: ' + ', '.join('%s:%+d' % (p[0], p[1]) for p in z['F1_signs_at_bracket_ends']))
    if 'F1_grid_scan' in z:
        L.append('  - F1 grid scan (step 1/20): %d sign change(s) at %s' % (z['F1_grid_scan']['n_sign_changes'], z['F1_grid_scan']['changes_at']))
L.append('\n## Controls (from RESULTS.json)\n')
c = d['controls']
L.append('- a_n: eta product vs PARI ellan, n <= 6000: %s' % c['a_n_eta_vs_ellan_6000'])
L.append('- Evenness Phi(-u) = Phi(u) (balls overlap at u = 1/4, 1/2, 4/5, 300 bits): %s' % c['evenness_Phi'])
L.append('- F2 at t = 0 vs PARI lfunlambda/2 (90 digits), relative difference upper bound: %s' % c['F2_t0_vs_pari_rel'])
L.append('- Null (a_2 -> -1), relative difference lower bound vs PARI: %s' % c['null_a2_perturbed_rel'])
L.append('- PARI relation lfunlambda(s+1/2) = 2 (sqrt11/2pi)^(1/2) xi(s), relative error (Dirichlet sum truncated at n = 6000): %s' % c['pari_relation_lfunlambda_eq_2_sqrt(sqrt11/2pi)_xi'])
L.append('- L(E,1) = %s ; first zeros of L(E,s) (t = 0, s-scale) = %s' % (c['L_E_1'], c['first_zeros_t0']))
L.append('- lfuninit vs plain lfunlambda at height 4500 (window edges): %s' % c['lfuninit_vs_plain_h4500'])
L.append('- PARI %s, nbthreads = %s' % (c['pari_version'], c['pari_nbthreads']))
L.append('\n## Script hashes (sha256)\n')
for f, h in d['sha256'].items():
    L.append('- %s %s' % (f, h))
prose = open('RESULT_PROSE.txt', encoding='utf-8').read()
open('RESULT.md', 'w', encoding='utf-8').write(prose + '\n' + '\n'.join(L) + '\n')
print('written')
