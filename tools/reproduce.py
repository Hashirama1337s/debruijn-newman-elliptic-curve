#!/usr/bin/env python
"""reproduce.py -- re-run the checks of this repository in a fresh work folder and compare every output with the
shipped file.

Usage:   python tools/reproduce.py [WORK_DIR] [--quick]
         (default WORK_DIR = ./work next to tools/; it must not exist yet). --quick skips the steps marked (slow).
Needs:   Python 3.11 with gmpy2 2.3.1, mpmath 1.3.0, python-flint 0.9.0, numpy 2.4.4 and matplotlib 3.11 (figures).
Time:    about 10 minutes on one core (about 1 minute with --quick).

What it does: copies the repository (without .git and work folders) into WORK_DIR, restores the lab paths of the
path-patched copies there (tools/pathpatch.py restore, PATCHES.md), then runs each step below with the shipped programs
and compares each output with the shipped file under the canonical rule of tools/canon.py (run-time values such as
"secs" removed; every digit of every enclosure, margin and count must agree). Exit 0 = every step PASS.

Step table:
  S1  coefficient array a_n, n <= 2e6 (probe/ap_big.py)        file sha256 equals the pin in THEOREM-EC.md
  S2  finite region: hardened combiner on the 50 stored walks   e2/run/combine_a.json (HOLDS)
  S3  combiner negative tests N0-N7                             e2/negtest_a.json (all as required)
  S4  amendment verdict                                          e2/verdict_e2a.json
  S5  re-walk the right edge x = 5000 from scratch               e2/run/e2_right.json, .ckpt.jsonl
  S6  re-walk the left edge x = 0 from scratch                   e2/run/e2_left.json, .ckpt.jsonl
  S7  low positive control (one zero in [5,15] x [-1/5,1/5])     e2/low/wind_low_e2.json
  S8  tail Step 10 numbers (beyond x = 2e12)                     tail/step10_ec_out.json
  S9  tail sweep, segment 3 (holds the smallest margin) (slow)   tail/e1/seg_03.jsonl
  S10 tail sweep verdict (all 694 boxes, Step 10, controls)      tail/e1/verdict_e1.json
  S11 high-x positive control: winding 5, refusal, score (slow)  e3/wind_high_e3.json, e3/score_e3.json
  S12 figures                                                    figures/*.svg (byte-identical)
"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import canon      # noqa: E402
import pathpatch  # noqa: E402

AN_FILE_SHA = '070da475d789126806f17d6930a91ef7100d2b3b2850acf92639b74708314bbd'
PY = sys.executable
ENV = dict(os.environ, ECDBN_FORM='11a', OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1')


def shipped(rel):
    """The shipped file as the lab wrote it (path placeholders restored)."""
    return pathpatch.restore_bytes(open(os.path.join(ROOT, rel), 'rb').read())


def run(cmd, cwd, log, ok_codes=(0,)):
    t = time.time()
    with open(log, 'wb') as fh:
        r = subprocess.run(cmd, cwd=cwd, env=ENV, stdout=fh, stderr=subprocess.STDOUT)
    if r.returncode not in ok_codes:
        raise RuntimeError('%s exited %d (log %s)' % (' '.join(cmd), r.returncode, log))
    return time.time() - t


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    quick = '--quick' in sys.argv
    work = os.path.abspath(args[0] if args else os.path.join(ROOT, 'work'))
    if os.path.exists(work):
        sys.exit('work folder %s exists; give a new one' % work)
    shutil.copytree(ROOT, work, ignore=shutil.ignore_patterns('.git', 'work', '__pycache__'))
    for rel in pathpatch.patched_files():
        pathpatch.restore_file(os.path.join(work, rel))
    B = os.path.join(work, 'bundle')
    RB = os.path.join(work, 'rb')
    os.makedirs(RB)
    rows, bad = [], 0

    def check(step, kind, produced_path, expected_rel, secs):
        nonlocal bad
        st, hp, he, diffs = canon.compare(kind, open(produced_path, 'rb').read(), shipped(expected_rel), [work, ROOT])
        ok = st.startswith('IDENTICAL')
        bad += not ok
        rows.append((step, expected_rel, st, hp[:16], he[:16], secs))
        for d in diffs:
            print('    ' + d)

    def walk(step, folder, name, path, expected_dir, ok_codes=(0,)):
        d = os.path.join(RB, step)
        os.makedirs(d)
        for f in ('cert_core_ec.py', 'cert_wind_ec.py'):
            shutil.copyfile(os.path.join(B, folder, f), os.path.join(d, f))
        s = run([PY, '-I', 'cert_wind_ec.py', name, '19', '50', '1/2', path, '30', '25'], d,
                os.path.join(d, name + '.log'), ok_codes)
        return d, s

    # S1
    s = run([PY, '-I', 'ap_big.py'], os.path.join(B, 'probe'), os.path.join(RB, 'S1_ap_big.log'))
    h = hashlib.sha256(open(os.path.join(B, 'probe', 'an_11a_eta.npy'), 'rb').read()).hexdigest()
    ok = h == AN_FILE_SHA
    bad += not ok
    rows.append(('S1', 'probe/an_11a_eta.npy (not shipped; pinned in THEOREM-EC.md)', 'IDENTICAL' if ok else 'DIFFERENT',
                 h[:16], AN_FILE_SHA[:16], s))
    # S2-S4
    s = run([PY, '-I', 'e2/cert_combine_e2a.py', 'e2/run', 'e2/pieces_e2.txt', '0', '5000', '374/1000', '1/2', '19/50',
             '30', '25', 'e2/run/combine_a.json'], B, os.path.join(RB, 'S2_combine.log'))
    check('S2', 'json', os.path.join(B, 'e2/run/combine_a.json'), 'bundle/e2/run/combine_a.json', s)
    s = run([PY, '-I', 'e2/negtests_e2a.py', 'e2/run', 'e2/pieces_e2.txt', '0', '5000', '374/1000', '1/2', 'e2_b01',
             'e2/negtest_a.json'], B, os.path.join(RB, 'S3_negtests.log'))
    check('S3', 'json', os.path.join(B, 'e2/negtest_a.json'), 'bundle/e2/negtest_a.json', s)
    s = run([PY, '-I', 'e2/verdict_e2a.py'], B, os.path.join(RB, 'S4_verdict.log'))
    check('S4', 'json', os.path.join(B, 'e2/verdict_e2a.json'), 'bundle/e2/verdict_e2a.json', s)
    # S5-S7
    for step, name, path in (('S5', 'e2_right', '5000,187/500;5000,1/2'), ('S6', 'e2_left', '0,1/2;0,187/500')):
        d, s = walk(step, 'e2/run', name, path, 'e2/run')
        check(step, 'json', os.path.join(d, name + '.json'), 'bundle/e2/run/%s.json' % name, s)
        check(step, 'jsonl', os.path.join(d, name + '.ckpt.jsonl'), 'bundle/e2/run/%s.ckpt.jsonl' % name, 0)
    d, s = walk('S7', 'e2/low', 'wind_low_e2', '5,-1/5;15,-1/5;15,1/5;5,1/5;5,-1/5', 'e2/low')
    check('S7', 'json', os.path.join(d, 'wind_low_e2.json'), 'bundle/e2/low/wind_low_e2.json', s)
    # S8-S10
    T = os.path.join(B, 'tail')
    s = run([PY, '-I', 'step10_ec.py'], T, os.path.join(RB, 'S8_step10.log'))
    check('S8', 'json', os.path.join(T, 'step10_ec_out.json'), 'bundle/tail/step10_ec_out.json', s)
    if not quick:
        s = run([PY, '-I', 'sweep_e1.py', '3125', '3750', os.path.join(RB, 'seg_03'), '1200'], T,
                os.path.join(RB, 'S9_sweep.log'))
        check('S9', 'jsonl', os.path.join(RB, 'seg_03.jsonl'), 'bundle/tail/e1/seg_03.jsonl', s)
    s = run([PY, '-I', 'verdict_e1.py'], T, os.path.join(RB, 'S10_verdict.log'))
    check('S10', 'json', os.path.join(T, 'e1/verdict_e1.json'), 'bundle/tail/e1/verdict_e1.json', s)
    # S11
    if not quick:
        E = os.path.join(B, 'e3')
        for f in ('wind_high_e3.json', 'wind_high_e3.ckpt.jsonl', 'wind_high_e3.log', 'refuse_e3.log', 'score_e3.json'):
            os.remove(os.path.join(E, f))
        s = run([PY, '-I', 'cert_wind_ec.py', 'wind_high_e3', '19', '50', '1/2',
                 '4996,-1/2;5000,-1/2;5000,1/2;4996,1/2;4996,-1/2', '30', '25'], E, os.path.join(E, 'wind_high_e3.log'))
        s += run([PY, '-I', 'cert_wind_ec.py', 'refuse_e3', '19', '50', '1/2', '49962/10,0;49963/10,0', '30', '25'], E,
                 os.path.join(E, 'refuse_e3.log'), ok_codes=(1,))
        s += run([PY, '-I', 'score_e3.py'], E, os.path.join(RB, 'S11_score.log'))
        check('S11', 'json', os.path.join(E, 'wind_high_e3.json'), 'bundle/e3/wind_high_e3.json', s)
        check('S11', 'json', os.path.join(E, 'score_e3.json'), 'bundle/e3/score_e3.json', 0)
    # S12
    s = run([PY, '-I', os.path.join(work, 'figures', 'make_figures.py'), work], work, os.path.join(RB, 'S12_figures.log'))
    for f in sorted(os.listdir(os.path.join(ROOT, 'figures'))):
        if f.endswith('.svg'):
            check('S12', 'bytes', os.path.join(work, 'figures', f), 'figures/' + f, s)
            s = 0

    print('| step | compared with (shipped) | result | sha256 produced | sha256 shipped | seconds |')
    print('|---|---|---|---|---|---|')
    for r in rows:
        print('| %s | `%s` | %s | %s | %s | %.0f |' % r)
    print('reproduce: %s (%d comparisons)' % ('ALL PASS' if not bad else '%d FAILED' % bad, len(rows)))
    return 0 if not bad else 1


if __name__ == '__main__':
    sys.exit(main())
