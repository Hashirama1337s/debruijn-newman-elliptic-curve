# pari_an.py -- run in WSL python3 with cypari2: ellan on Cremona 11a1 [0,-1,1,-10,-20], compare to an_eta.npy
import sys
import numpy as np
import cypari2
p = cypari2.Pari()
p.allocatemem(2 * 10**9)
p('default(nbthreads,1)')
print("nbthreads =", p('default(nbthreads)'))
N = int(sys.argv[1])
E = p('ellinit([0,-1,1,-10,-20])')
print("conductor", p.ellglobalred(E)[0])
v = p.ellan(E, N)
a = np.array([int(x) for x in v], dtype=np.int64)
eta = np.load('<SEATS-WSL>/ec-dbn-boxblind/an_eta.npy')
m = min(len(a), len(eta) - 1)
diff = np.nonzero(a[:m] != eta[1:m + 1])[0]
print("compared n = 1..%d ; mismatches %d" % (m, len(diff)))
if len(diff):
    print("first mismatches", diff[:10] + 1)
# L-value control: L(E,1)
print("L(E,1) =", p('lfun(ellinit([0,-1,1,-10,-20]),1)'))
