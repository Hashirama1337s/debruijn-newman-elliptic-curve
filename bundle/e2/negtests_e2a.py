"""negtests_e2a.py -- BAR-E2-amend1: N0-N6 as negtests_e2.py, run with cert_combine_e2a.py, plus N7 (detour): one piece's path in
the pieces file and in its JSON replaced by a three-point detour with the same end points -> must FAIL on "paths".
--- original docstring ---
negtests_e2.py -- coverage/chain negative tests of cert_combine_e2.py (BAR-E2 P6). Copies <run dir> into negtest/<id>/,
applies one defect, runs the combiner, and records whether it FAILED on the check the defect targets.
Usage: python negtests_e2.py <run dir> <pieces file> <X0> <X1> <YLO> <YHI> <piece_mid_chain> <out json>
  N0 honest copy (must HOLD); N1 one piece's JSON+ckpt removed (walks); N2 that piece also removed from the pieces file
  (coverage); N3 one piece duplicated in the pieces file (coverage); N4 a middle ckpt line deleted (chains);
  N5 one JSON argsum altered in the 10th digit (chains); N6 one JSON relabelled t = "21/50" (params)."""
import sys, os, json, shutil, subprocess
rd, pf, X0, X1, YLO, YHI, midp, outp = sys.argv[1:9]
HERE = os.path.dirname(os.path.abspath(__file__))
pieces = [l for l in open(pf) if l.strip()]
first = pieces[0].split("\t")[0]
res = {}
def run(tag, pfile, target):
    d = os.path.join(HERE, "negtest", tag)
    out = os.path.join(d, "combine.json")
    r = subprocess.run([sys.executable, os.path.join(HERE, "cert_combine_e2a.py"), d, pfile, X0, X1, YLO, YHI, "19/50", "30", "25", out],
                       capture_output=True, text=True)
    J = json.load(open(out))
    ok = (J["holds"] is True) if target is None else (J["holds"] is False and J["checks"][target] is False)
    res[tag] = {"holds": J["holds"], "target": target, "target_failed": None if target is None else (J["checks"][target] is False),
                "as_required": ok, "fails": J["fails"][:4]}
    print(tag, res[tag], flush=True)
def fresh(tag):
    d = os.path.join(HERE, "negtest", tag)
    if os.path.exists(d):
        shutil.rmtree(d)
    shutil.copytree(rd, d)
    return d
d = fresh("N0"); run("N0", pf, None)
d = fresh("N1"); os.remove(os.path.join(d, first + ".json")); os.remove(os.path.join(d, first + ".ckpt.jsonl")); run("N1", pf, "walks")
d = fresh("N2"); p2 = os.path.join(d, "pieces_N2.txt"); open(p2, "w", newline="\n").writelines(pieces[1:]); run("N2", p2, "coverage")
d = fresh("N3"); p3 = os.path.join(d, "pieces_N3.txt"); open(p3, "w", newline="\n").writelines(pieces + [pieces[1]]); run("N3", p3, "coverage")
d = fresh("N4"); cp = os.path.join(d, midp + ".ckpt.jsonl"); L = open(cp).readlines()
assert len(L) >= 2, "N4 needs a piece with >= 2 sub-segments"
k = len(L) // 2 if len(L) >= 3 else 0          # a middle line when there is one
open(cp, "w", newline="\n").writelines(L[:k] + L[k + 1:]); run("N4", pf, "chains")
d = fresh("N5"); jp = os.path.join(d, first + ".json"); J = json.load(open(jp)); s = J["argsum"]
i = [k for k, ch in enumerate(s) if ch.isdigit()][9]; J["argsum"] = s[:i] + str((int(s[i]) + 1) % 10) + s[i + 1:]
json.dump(J, open(jp, "w"), indent=1); run("N5", pf, "chains")
d = fresh("N6"); jp = os.path.join(d, first + ".json"); J = json.load(open(jp)); J["t"] = "21/50"; json.dump(J, open(jp, "w"), indent=1); run("N6", pf, "params")
d = fresh("N7"); p7 = os.path.join(d, "pieces_N7.txt"); n0, path0 = pieces[0].rstrip("\n").split("\t")
a, b = path0.split(";"); xa, ya = a.split(","); xb, yb = b.split(",")
det = "%s;%s,9/20;%s,9/20;%s" % (a, xa, xb, b)          # detour: up to y = 9/20, across, back down; same end points
open(p7, "w", newline="\n").writelines(["%s\t%s\n" % (n0, det)] + pieces[1:])
jp = os.path.join(d, n0 + ".json"); J = json.load(open(jp)); J["path"] = det; json.dump(J, open(jp, "w"), indent=1)
run("N7", p7, "paths")
allok = all(v["as_required"] for v in res.values())
json.dump({"tests": res, "all_as_required": allok}, open(outp, "w"), indent=1)
print("NEGTESTS =>", "ALL AS REQUIRED" if allok else "SOME NOT AS REQUIRED")
