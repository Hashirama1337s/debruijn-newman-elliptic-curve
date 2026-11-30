# coeffs.py -- a_n of 11.2.a.a from eta(z)^2 eta(11z)^2 (blind seat, ec-dbn-boxblind)
# f = q prod (1-q^n)^2 (1-q^{11n})^2 ; P(q) = prod(1-q^n)^2 = (sum_k (-1)^k q^{k(3k-1)/2})^2 (Euler pentagonal)
# a_n = [q^{n-1}] P(q) P(q^11).  Float FFT convolutions, rounded, with a rounding-residual guard.
import sys, hashlib
import numpy as np

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 2_000_000
OUT = "<SEATS>/ec-dbn-boxblind/an_eta.npy"

def pent(N):
    e = np.zeros(N, dtype=np.float64)
    k = 0
    while True:
        done = True
        for kk in ([k] if k == 0 else [k, -k]):
            g = kk * (3 * kk - 1) // 2
            if g < N:
                e[g] += (-1) ** (abs(kk) % 2)
                done = False
        if done and k > 0:
            break
        k += 1
    return e

def conv(a, b, N):
    L = 1
    while L < len(a) + len(b):
        L *= 2
    fa = np.fft.rfft(a, L); fb = np.fft.rfft(b, L)
    c = np.fft.irfft(fa * fb, L)[:N]
    r = np.rint(c)
    res = float(np.max(np.abs(c - r)))
    return r, res

N = NMAX  # need [q^0..q^{NMAX-1}]
e = pent(N)
P, r1 = conv(e, e, N)
Q = np.zeros(N); Q[::11] = P[: (N + 10) // 11]
F, r2 = conv(P, Q, N)
print("rounding residuals", r1, r2, flush=True)
assert r1 < 0.05 and r2 < 0.05
a = np.zeros(NMAX + 1, dtype=np.int64)
a[1:] = F[:NMAX].astype(np.int64)
print("a_1..a_13", a[1:14].tolist())
np.save(OUT, a)
print("sha256", hashlib.sha256(a.tobytes()).hexdigest())
# Hecke spot check (instrument check, not proof): a_mn = a_m a_n for coprime m,n; a_{p^2} = a_p^2 - p (p != 11)
rng = np.random.default_rng(1)
bad = 0
for _ in range(20000):
    m, n = rng.integers(2, 1400, size=2)
    if np.gcd(m, n) == 1 and m * n <= NMAX:
        bad += int(a[m * n] != a[m] * a[n])
for p in [2, 3, 5, 7, 13, 17, 19, 23, 1009]:
    bad += int(a[p * p] != a[p] ** 2 - p)
print("hecke spot mismatches", bad)
# Hasse bound check |a_p| <= 2 sqrt p for all primes p <= NMAX (sieve)
s = np.ones(NMAX + 1, dtype=bool); s[:2] = False
for i in range(2, int(NMAX ** 0.5) + 1):
    if s[i]:
        s[i * i :: i] = False
pr = np.nonzero(s)[0]
print("hasse violations", int(np.sum(a[pr].astype(np.float64) ** 2 > 4 * pr)))
