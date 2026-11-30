"""ap_big.py -- a_n of f11 = eta(z)^2 eta(11z)^2 for n <= 2e6 by the pentagonal theorem in numpy int64
(independent of PARI); writes ap_11a_eta.npy (a_p at primes, as int64 array indexed by n, zero elsewhere) and
compares with PARI's ellan file ellan_11a_2e6.txt if present."""
import numpy as np, sys, os, hashlib
M = 2_000_000
Mf = M - 1

def pent_terms(M, step):
    out = []
    m = 0
    while True:
        added = False
        for mm in ([0] if m == 0 else [m, -m]):
            e = step * (mm * (3 * mm - 1) // 2)
            if e <= M:
                out.append((e, -1 if mm % 2 else 1)); added = True
        if not added and m > 0:
            break
        m += 1
    return out

def mul(terms, dense):
    out = np.zeros_like(dense)
    L = len(dense)
    for e, c in terms:
        if c == 1:
            out[e:] += dense[:L - e]
        else:
            out[e:] -= dense[:L - e]
    return out

g = np.zeros(Mf + 1, dtype=np.int64)
for e, c in pent_terms(Mf, 1):
    g[e] += c
g = mul(pent_terms(Mf, 1), g)
g = mul(pent_terms(Mf, 11), g)
g = mul(pent_terms(Mf, 11), g)
a = np.zeros(M + 1, dtype=np.int64)
a[1:] = g          # a_n = g[n-1]
assert list(a[1:13]) == [1, -2, -1, 2, 1, 2, -2, 0, -2, -2, 1, -2]
assert int(np.abs(a).max()) < 2 ** 40
np.save("an_11a_eta.npy", a)
print("written an_11a_eta.npy, sha256", hashlib.sha256(a.tobytes()).hexdigest(), "max|a_n|", int(np.abs(a).max()))
if os.path.exists("ellan_11a_2e6.txt"):
    pari = np.array([int(s) for s in open("ellan_11a_2e6.txt").read().strip().split(",")], dtype=np.int64)
    n = min(len(pari), M)
    bad = np.nonzero(pari[:n] != a[1:n + 1])[0]
    print("PARI ellan vs eta, n=1..%d: mismatches %d -> %s" % (n, len(bad), "AGREE" if len(bad) == 0 else "DISAGREE at n=%d" % (bad[0] + 1)))
