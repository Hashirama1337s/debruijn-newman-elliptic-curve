"""make_pieces_e2.py -- sealed generator of the BAR-E2 walk pieces for the rectangle [X0, X1] x [YLO, YHI] (counterclockwise).
Bottom edge (y = YLO, left to right) and top edge (y = YHI, right to left) are cut where the cost model (cost per unit
length proportional to x) gives equal work: cut points X1 sqrt(i/K), rounded to the nearest multiple of 25 (the walker's
chunk), duplicates removed; right edge (x = X1, up) and left edge (x = X0, down) are one piece each.
Usage: python make_pieces_e2.py <X1> <K> <out pieces file> [YLO=374/1000] [YHI=1/2] [X0=0] [prefix=e2]
Each line: name<TAB>path, path = "xa,ya;xb,yb" with exact rationals."""
import sys, math
from fractions import Fraction as F
X1 = F(sys.argv[1]); K = int(sys.argv[2]); out = sys.argv[3]
YLO = F(sys.argv[4]) if len(sys.argv) > 4 else F(374, 1000)
YHI = F(sys.argv[5]) if len(sys.argv) > 5 else F(1, 2)
X0 = F(sys.argv[6]) if len(sys.argv) > 6 else F(0)
pre = sys.argv[7] if len(sys.argv) > 7 else "e2"
def r(v):
    return str(v.numerator) if v.denominator == 1 else "%d/%d" % (v.numerator, v.denominator)
cuts = sorted(set([X0, X1] + [F(int(round(float(X1) * math.sqrt(i / K) / 25.0)) * 25) for i in range(1, K)]))
cuts = [c for c in cuts if X0 <= c <= X1]
lines = []
for i in range(len(cuts) - 1):
    a, b = cuts[i], cuts[i + 1]
    lines.append(("%s_b%02d" % (pre, i + 1), "%s,%s;%s,%s" % (r(a), r(YLO), r(b), r(YLO))))
lines.append(("%s_right" % pre, "%s,%s;%s,%s" % (r(X1), r(YLO), r(X1), r(YHI))))
for i in range(len(cuts) - 1, 0, -1):
    a, b = cuts[i], cuts[i - 1]
    lines.append(("%s_t%02d" % (pre, i), "%s,%s;%s,%s" % (r(a), r(YHI), r(b), r(YHI))))
lines.append(("%s_left" % pre, "%s,%s;%s,%s" % (r(X0), r(YHI), r(X0), r(YLO))))
with open(out, "w", newline="\n") as fh:
    for n, p in lines:
        fh.write("%s\t%s\n" % (n, p))
print("%d pieces written to %s (bottom/top cuts: %s)" % (len(lines), out, ", ".join(r(c) for c in cuts)))
