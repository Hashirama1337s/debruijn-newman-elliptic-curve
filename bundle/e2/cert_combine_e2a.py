"""cert_combine_e2a.py -- BAR-E2-amend1 combiner (REFEREE-THEOREM-1 fixes 2b(i)-(iii)): as cert_combine_e2.py, plus (i) every
piece path must have exactly two points (check "paths"; a multi-point detour with the right end points no longer passes), (ii) the
evaluator form is recorded: run_e2.sh must carry the sealed hash and set ECDBN_FORM=11a, and cert_core_ec.py's default must be 11a.
It checks structure and consistency (sub-segments, chains, logs, coverage, the winding sum), NOT the step arithmetic of the walks.
--- original docstring ---
cert_combine_e2.py -- BAR-E2 combiner. Unlike the A45 combiner it trusts nothing a walk declares: for every piece it
re-derives the walker's sub-segments from the sealed path and chunk, checks the checkpoint chain against them, ties the last
checkpoint to the JSON, checks the log (hash header of every invocation, one DONE, no failure), then checks exact coverage of
the four edges and the winding enclosure.
Usage: python cert_combine_e2.py <run dir> <pieces file> <X0> <X1> <YLO> <YHI> <tnum/tden> <c> <chunk> <out json>
Pinned hashes of the evaluator and walker are read from <run dir>/PINNED_SHA256.txt (written by the run script from the
pinned files) and must equal the constants below."""
import sys, os, json, math
from fractions import Fraction as F
from decimal import Decimal, getcontext
getcontext().prec = 80
PIN = {"cert_core_ec.py": "6657436467dab218fe9464a6b198590fe47d887b6b9175aad7b458b28a6e901d",
       "cert_wind_ec.py": "022cb66540f04da943f06c3174c9a8eead9ee5f166093c4c366768f71c518c06"}
PI = Decimal("3.14159265358979323846264338327950288419716939937510582097494459")
rd, pf, X0, X1, YLO, YHI, TT, CC, CH, outp = sys.argv[1:11]
X0, X1, YLO, YHI, CH = F(X0), F(X1), F(YLO), F(YHI), F(CH)
CC = float(CC)

def subs_of(path):
    """exact copy of the sub-segment rule of cert_wind_ckpt.py / cert_wind_ec.py"""
    pts = [tuple(F(c) for c in p.split(",")) for p in path.split(";")]
    out = []
    for seg in range(len(pts) - 1):
        (xa, ya), (xb, yb) = pts[seg], pts[seg + 1]
        if ya == yb:
            cuts = [xa]
            lo, hi = min(xa, xb), max(xa, xb)
            m = (lo // CH + 1) * CH
            inner = []
            while m < hi:
                inner.append(m); m += CH
            cuts += (inner if xb > xa else inner[::-1]) + [xb]
            for i in range(len(cuts) - 1):
                out.append(((cuts[i], ya), (cuts[i + 1], ya)))
        else:
            assert xa == xb
            out.append(((xa, ya), (xb, yb)))
    return pts, out

checks = {"walks": True, "chains": True, "logs": True, "params": True, "coverage": True, "paths": True, "form": True, "winding": False}
fails = []
pieces = [l.rstrip("\n").split("\t") for l in open(pf) if l.strip()]
names = [p[0] for p in pieces]
if len(set(names)) != len(names):
    checks["coverage"] = False; fails.append("coverage: duplicate piece names")
pinned = dict(l.split() for l in open(os.path.join(rd, "PINNED_SHA256.txt")) if l.strip())
if pinned != PIN:
    checks["logs"] = False; fails.append("logs: PINNED_SHA256.txt differs from the sealed hashes")
A = Decimal(0); R = 0.0; npts_tot = 0; nsum_tot = 0
edges = {"bottom": [], "top": [], "right": [], "left": []}
RUN_E2_SHA = "b95a6fcca56d719cb2b084d7f34b03b930653d578105601a386025e715973ace"
import hashlib
_here = os.path.dirname(os.path.abspath(__file__))
_rs = open(os.path.join(_here, "run_e2.sh"), "rb").read()
_core = open(os.path.join(rd, "cert_core_ec.py")).read()
form_ok = (hashlib.sha256(_rs).hexdigest() == RUN_E2_SHA and b"ECDBN_FORM=11a" in _rs
           and 'FORM = os.environ.get("ECDBN_FORM", "11a")' in _core)
if not form_ok:
    checks["form"] = False; fails.append("form: run_e2.sh hash / ECDBN_FORM=11a / evaluator default not as sealed")
for name, path in pieces:
    pts, subs = subs_of(path)
    if len(pts) != 2:
        checks["paths"] = False; fails.append("paths: %s has %d points (exactly 2 required)" % (name, len(pts)))
    jp, cp, lp = (os.path.join(rd, name + e) for e in (".json", ".ckpt.jsonl", ".log"))
    if not (os.path.exists(jp) and os.path.exists(cp) and os.path.exists(lp)):
        checks["walks"] = False; fails.append("walks: %s missing output" % name); continue
    J = json.load(open(jp))
    if not (J.get("name") == name and J.get("t") == TT and float(J.get("c")) == CC and J.get("path") == path):
        checks["params"] = False; fails.append("params: %s (t=%s c=%s path=%s)" % (name, J.get("t"), J.get("c"), J.get("path")))
    C = [json.loads(l) for l in open(cp) if l.strip()]
    ok = [c["done"] for c in C] == list(range(1, len(subs) + 1))
    for i, c in enumerate(C[:len(subs)]):
        e = (F(c["end"][0]), F(c["end"][1]))
        if e != subs[i][1]:
            ok = False
        prev = C[i - 1]["npts"] if i else 0
        if c["npts"] < prev + 2:
            ok = False
    if ok and C:
        last = C[-1]
        ok = ok and last["argsum"] == J["argsum"] and last["npts"] == J["points"] and float(J["argrad"]) >= float(last["argrad"])
    if not ok:
        checks["chains"] = False; fails.append("chains: %s checkpoint chain does not match its %d sub-segments or its JSON" % (name, len(subs)))
    L = open(lp, errors="replace").read()
    hdr = [l for l in L.splitlines() if l.startswith("SHA256 ")]
    want = "SHA256 cert_core_ec.py=%s cert_wind_ec.py=%s" % (PIN["cert_core_ec.py"], PIN["cert_wind_ec.py"])
    if not hdr or any(h.strip() != want for h in hdr) or L.count("DONE %s " % name) != 1 or "Traceback" in L or "cannot certify" in L:
        checks["logs"] = False; fails.append("logs: %s (hash headers %d, DONE lines %d)" % (name, len(hdr), L.count("DONE %s " % name)))
    A += Decimal(J["argsum"]); R += float(J["argrad"]); npts_tot += int(J["points"]); nsum_tot += len(subs)
    (xa, ya), (xb, yb) = pts[0], pts[-1]
    if ya == yb == YLO and xb > xa:
        edges["bottom"].append((xa, xb))
    elif ya == yb == YHI and xb < xa:
        edges["top"].append((xb, xa))
    elif xa == xb == X1 and ya == YLO and yb == YHI:
        edges["right"].append((ya, yb))
    elif xa == xb == X0 and ya == YHI and yb == YLO:
        edges["left"].append((yb, ya))
    else:
        checks["coverage"] = False; fails.append("coverage: %s is not on an edge in the counterclockwise direction" % name)
def tiles(iv, lo, hi):
    iv = sorted(iv)
    return bool(iv) and iv[0][0] == lo and iv[-1][1] == hi and all(iv[i][1] == iv[i + 1][0] for i in range(len(iv) - 1)) and all(a < b for a, b in iv)
cov = {"bottom": tiles(edges["bottom"], X0, X1), "top": tiles(edges["top"], X0, X1),
       "right": tiles(edges["right"], YLO, YHI), "left": tiles(edges["left"], YLO, YHI)}
for k, v in cov.items():
    if not v:
        checks["coverage"] = False; fails.append("coverage: %s edge not tiled exactly once" % k)
Rinfl = R * (1 + (len(pieces) + 4) * 2.0 ** -52) * (1 + 2.0 ** -50)
checks["winding"] = bool(abs(A) + Decimal(Rinfl) < PI)
res = {"ecdbn_form": "11a" if form_ok else "UNVERIFIED", "form_evidence": "run_e2.sh sha256 %s sets ECDBN_FORM=11a; cert_core_ec.py default 11a" % RUN_E2_SHA, "pieces": len(pieces), "points": npts_tot, "subsegments": nsum_tot, "argsum_total": str(A), "argrad_total": Rinfl,
       "winding_zero_certified": checks["winding"], "edges": {k: [[str(a), str(b)] for a, b in sorted(v)] for k, v in edges.items()},
       "coverage": cov, "checks": checks, "fails": fails, "holds": all(checks.values())}
json.dump(res, open(outp, "w"), indent=1)
for f_ in fails:
    print("FAIL-CHECK", f_)
print("checks:", checks)
print("argsum total %s  radius %.3e  (|A| + R < pi: %s)" % (A, Rinfl, checks["winding"]))
print("ecdbn_form:", res["ecdbn_form"])
print("E2 COMBINE (amend1) =>", "HOLDS" if res["holds"] else "FAILED")
