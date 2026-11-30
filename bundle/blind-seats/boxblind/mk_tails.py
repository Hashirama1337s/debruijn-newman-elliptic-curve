# mk_tails.py -- B(6/5) upper bound (Euler product, own prime-tail bound) and partial-sum lower bounds
import json, time
import boxlib as L
t0 = time.time()
B2 = L.B_upper(L.SIG_R, L.NMAX)
print("B_upper(6/5), P=2e6:", B2.str(radius=True), "%.1fs" % (time.time() - t0), flush=True)
B1 = L.B_upper(L.SIG_R, 1000000)
print("B_upper(6/5), P=1e6:", B1.str(radius=True), flush=True)
pl = L.partial_lower(L.NMAX)
pl2 = L.partial_lower(L.NMAX, nsing=100000, R=16384)
print("partial_lower(2e6) R=4096:", pl.str(radius=True), " R=16384:", pl2.str(radius=True))
out = {"B_upper_6/5": B2.str(radius=True), "B_upper_6/5_P1e6": B1.str(radius=True),
       "partial_lower": {str(L.NMAX): pl.str(radius=True)}}
json.dump(out, open(L.DIR + "tails.json", "w"), indent=1)
print("tail(2e6) <=", L.up(B2 - pl).str(radius=True), "DONE %.1fs" % (time.time() - t0))
