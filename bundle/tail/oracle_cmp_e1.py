"""oracle_cmp_e1.py -- BAR-E1 P4: Lemma A pointwise bound U(sigma, T) (tail_ec.U_pointwise, Table 3 AFE: A = 3, X = 1,
T_min = 1500) against PARI |L_an(sigma + iT)| from e1/oracle_<T>.txt. Writes e1/oracle_cmp.json."""
import sys, os, json, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import tail_ec as te
from flint import arb
afe = te.AFE(A=3.0, Tmin=1500.0)
rows = []
for T in (2500, 4000, 6000):
    for line in open(os.path.join(HERE, "e1", "oracle_%d.txt" % T)):
        s, Tt, v = line.split()
        num, den = (s.split("/") + ["1"])[:2]
        sig = arb(int(num)) / int(den)
        U, _ = te.U_pointwise(afe, sig, arb(int(Tt)), X=1.0)
        Lv = float(v)
        Uf = float(U.lower().mid())
        rows.append({"sigma": s, "T": int(Tt), "absL_pari": v, "U_lower_end": Uf, "pass": Uf >= Lv, "ratio": Uf / Lv})
        print(rows[-1], flush=True)
sha = lambda p: hashlib.sha256(open(os.path.join(HERE, p), "rb").read()).hexdigest()
json.dump({"rows": rows, "n": len(rows), "all_pass": all(r["pass"] for r in rows),
           "instrument_sha256": {"tail_ec.py": sha("tail_ec.py"), "oracle_cmp_e1.py": sha("oracle_cmp_e1.py")}},
          open(os.path.join(HERE, "e1", "oracle_cmp.json"), "w"), indent=1)
