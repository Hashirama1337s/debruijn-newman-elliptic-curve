"""ctl_e2.py -- BAR-E2 instrument controls record (run before the seal on the pinned hashes): combiner honest pass and N0-N6 on a
real small rectangle (ctltest/, [5,60] x [374/1000, 1/2], t = 19/50), and a forced walker resume (resumetest/: killed after
sub-segment 1, resumed; argsum equal to the uninterrupted walk). Writes ctl_e2_out.json."""
import json, os, hashlib
D = os.path.dirname(os.path.abspath(__file__))
sha = lambda p: hashlib.sha256(open(os.path.join(D, p), "rb").read()).hexdigest()
c = json.load(open(os.path.join(D, "ctltest_combine.json")))
n = json.load(open(os.path.join(D, "ctltest_negtests.json")))
u = json.load(open(os.path.join(D, "resumetest", "u.json"))); r = json.load(open(os.path.join(D, "resumetest", "r2.json")))
log = open(os.path.join(D, "resumetest", "r2.log")).read()
res_ok = ("resuming after sub-segment 1" in log) and u["argsum"][:30] == r["argsum"][:30] and u["points"] == r["points"]
out = {"combiner_honest_holds": c["holds"], "negtests_all_as_required": n["all_as_required"], "resume_tested": bool(res_ok),
       "resume_argsum_uninterrupted": u["argsum"], "resume_argsum_resumed": r["argsum"],
       "instrument_sha256": {p: sha(p) for p in ("cert_combine_e2.py", "negtests_e2.py", "make_pieces_e2.py", "run_e2.sh",
                                               "../cert/cert_core_ec.py", "../cert/cert_wind_ec.py")}}
out["all_controls_pass"] = bool(out["combiner_honest_holds"] and out["negtests_all_as_required"] and out["resume_tested"])
json.dump(out, open(os.path.join(D, "ctl_e2_out.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
