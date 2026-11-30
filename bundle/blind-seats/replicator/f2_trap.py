"""F2: real-line Fourier quadrature of H_t(z) from the q-expansion, in Arb ball arithmetic (python-flint).

Object (REPLICATOR-SPEC):   Hrep_t(z) = int_R exp(t u^2) Phi(u) exp(i z u) du,
                            Phi(u) = 2 C exp(2u) sum_n a_n exp(-2 pi n exp(2u)/sqrt(11)),  C = 1 (derived in RESULT.md).
Derivation of C: Lambda_PARI(w) = 2 (sqrt11/2pi)^w Gamma(w) L(E,w) and int_0^inf f(iy/sqrt11) y^(w-1) dy
 = (sqrt11/2pi)^w Gamma(w) L(E,w) = Lambda_PARI(w)/2.  Put w = 1 + iz/2, y = exp(2u):  y^(w-1) dy = 2 exp(2u) exp(izu) du.
 So Hrep_0(z) = Lambda_PARI(1+iz/2)/2 = int_R 2 exp(2u) f(i exp(2u)/sqrt11) exp(izu) du, i.e. C = 1.

Method: trapezoid rule on the REAL u-line, nodes u_j = j*h, h = 1/m (exact rational), |j| <= J, using the
evenness Phi(-u) = Phi(u) (Fricke involution of 11a, eigenvalue w_11 = -1, root number +1; checked numerically in
controls) so that the sum is h*[Phi(0) + 2 sum_{j>=1} e^{t u_j^2} Phi(u_j) cos(z u_j)].
Rigorous error terms added as radii:
 (a) Arb rounding (automatic);
 (b) q-series truncation at each node: |sum_{n>M} a_n q^n| <= sum_{n>M} 2n r^n  (|a_n| <= d(n) sqrt n <= 2n, Hasse);
 (c) node truncation |j| > J: bounded by the super-exponentially decreasing majorant (log-concave, ratio test);
 (d) aliasing: by Poisson summation the trapezoid sum equals sum_k H_t(z - 2 pi k/h) exactly, so the error is
     sum_{k != 0} H_t(z - 2 pi k m); |H_t(X+iY)| <= exp(-theta |X|) * 2 int_0^inf e^{t u^2 + |Y| u} Phibar_theta(u) du
     for theta = pi/4 - delta (shift of contour used ONLY to bound the alias terms, not to evaluate),
     Phibar_theta(u) = 4 e^{2u} rho/(1-rho)^2, rho = exp(-2 pi e^{2u} sin(2 delta)/sqrt11).
"""
import sys, json, time, math
from flint import arb, acb, ctx, fmpz_poly

NMAX = 6000


def coeffs_eta(N):
    """a_1..a_N of q prod (1-q^n)^2 (1-q^{11n})^2 via the pentagonal number theorem and fmpz_poly products."""
    P = [0] * (N + 1)
    k = 0
    while True:
        done = True
        for kk in ([k, -k] if k else [0]):
            e = kk * (3 * kk - 1) // 2
            if e <= N:
                P[e] += (-1) ** (abs(kk) % 2)
                done = False
        if done and k > 0:
            break
        k += 1
    P11 = [0] * (N + 1)
    for e in range(0, N // 11 + 1):
        P11[11 * e] = P[e]
    A = fmpz_poly(P)
    B = fmpz_poly(P11)
    prod = (A * A)
    prod = fmpz_poly([int(c) for c in prod.coeffs()[:N + 1]])
    prod = prod * B
    prod = fmpz_poly([int(c) for c in prod.coeffs()[:N + 1]])
    prod = prod * B
    c = [int(x) for x in prod.coeffs()[:N]]
    c += [0] * (N - len(c))
    return [0] + c  # a_n = coefficient of q^(n-1) of the product; index n


AN = None
AN_ARB = None


def get_an():
    global AN, AN_ARB
    if AN is None:
        AN = coeffs_eta(NMAX)
        AN_ARB = [arb(a) for a in AN]
    return AN


def tail_bound_q(r, M):
    """sum_{n>M} 2 n r^n for 0<r<1 (arb, rigorous upper bound)."""
    return 2 * r ** (M + 1) * ((M + 1) - M * r) / (1 - r) ** 2


def phi_node(u, P):
    """Phi(u) as an arb ball for real arb u (u >= 0 advised), rigorous incl. q-series truncation."""
    get_an()
    Y = (2 * u).exp()
    c = 2 * arb.pi() / arb(11).sqrt()
    q = (-c * Y).exp()
    lq = float(c * Y)  # -ln q (approx), used only to choose M
    M = int(((P + 40) * math.log(2) + 2 * math.log(P + 10)) / lq) + 5
    if M > NMAX - 1:
        raise ValueError('need more coefficients: M=%d' % M)
    s = AN_ARB[M]
    for n in range(M - 1, 0, -1):
        s = s * q + AN_ARB[n]
    s = s * q
    rq = arb(q.upper())
    tb = tail_bound_q(rq, M)
    s = s + arb(0, tb.upper())
    return 2 * Y * s, M


def phibar0(u):
    """Rigorous upper majorant of |Phi(u)| for real u >= 0 (arb)."""
    r = (-(2 * arb.pi() / arb(11).sqrt()) * (2 * u).exp()).exp()
    return 4 * (2 * u).exp() * r / (1 - r) ** 2


def alias_B(t, Yabs, delta, prec=128):
    """Upper bound of 2 int_0^inf e^{t u^2 + |Y| u} Phibar_theta(u) du, theta = pi/4 - delta. Returns float upper."""
    old = ctx.prec
    ctx.prec = prec
    try:
        s2d = (2 * arb(delta)).sin()
        c = 2 * arb.pi() / arb(11).sqrt()
        tot = arb(0)
        step = arb(1) / 200
        a = arb(0)
        for i in range(1200):  # [0, 6]
            b = a + step
            rho_a = (-(c * (2 * a).exp() * s2d)).exp()
            sup = (t * b * b + Yabs * b).exp() * 4 * (2 * b).exp() * rho_a / (1 - rho_a) ** 2
            tot += sup * step
            a = b
        # tail u >= 6: rho <= exp(-c e^{12} s2d) astronomically small; bound int_6^inf by 1e-100
        tot += arb('1e-100')
        return float((2 * tot).upper())
    finally:
        ctx.prec = old


def build_weights(t, P, m, U, verbose=True):
    """W_j = h c_j e^{t u_j^2} Phi(u_j), j = 0..J, u_j = j/m. t: arb. Returns list, J, stats."""
    old = ctx.prec
    ctx.prec = P
    h = arb(1) / m
    J = int(U * m)
    W = []
    Ms = []
    t0 = time.time()
    for j in range(J + 1):
        u = arb(j) / m
        ph, M = phi_node(u, P)
        Ms.append(M)
        w = h * (t * u * u).exp() * ph
        if j > 0:
            w = 2 * w
        W.append(w)
        if verbose and j % 2000 == 0:
            print('  node', j, '/', J, 'M', M, '%.1fs' % (time.time() - t0), flush=True)
    ctx.prec = old
    return W, J, {'J': J, 'M_max': max(Ms), 't_build_s': time.time() - t0}


def node_trunc_bound(t, m, J, yabs, P):
    """2h sum_{j>J} e^{t u_j^2 + |y| u_j} phibar0(u_j) (factor 2 for the +-u pair). Rigorous via ratio test."""
    old = ctx.prec
    ctx.prec = 128
    try:
        h = arb(1) / m
        terms = []
        for j in (J + 1, J + 2, J + 3):
            u = arb(j) / m
            terms.append(2 * h * (t * u * u + yabs * u).exp() * phibar0(u))
        r1 = terms[1] / terms[0]
        r2 = terms[2] / terms[1]
        assert r1 < 1 and r2 <= r1 + arb('1e-30'), (r1, r2)
        return terms[0] / (1 - r1)
    finally:
        ctx.prec = old


def alias_bound(t, m, x, yabs, delta, P):
    old = ctx.prec
    ctx.prec = 128
    try:
        B = arb(alias_B(t, yabs, delta))
        theta = arb.pi() / 4 - arb(delta)
        Om = 2 * arb.pi() * m
        assert Om > abs(x)
        return 2 * B * (-(theta * (Om - abs(arb(x))))).exp() / (1 - (-(theta * Om)).exp()), float(B)
    finally:
        ctx.prec = old


def eval_H(W, m, z, P):
    """sum_j W_j cos(z u_j) with u_j = j/m, z acb. cos via e^{+-i z u_j} by repeated multiplication."""
    old = ctx.prec
    ctx.prec = P
    try:
        z = acb(z)
        e1 = (acb(0, 1) * z / m).exp()
        e2 = (acb(0, -1) * z / m).exp()
        p1 = acb(1)
        p2 = acb(1)
        s = acb(0)
        for j, w in enumerate(W):
            if j % 32 == 0:  # restart: rectangular complex balls inflate radii by up to sqrt2 per product
                p1 = (acb(0, 1) * z * j / m).exp()
                p2 = (acb(0, -1) * z * j / m).exp()
            else:
                p1 = p1 * e1
                p2 = p2 * e2
            s += w * (p1 + p2)
        return s / 2
    finally:
        ctx.prec = old


def eval_H_real(W, m, x, P):
    """sum_j W_j cos(x u_j) for real x (arb). Returns arb."""
    old = ctx.prec
    ctx.prec = P
    try:
        e1 = (acb(0, 1) * acb(x) / m).exp()
        p1 = acb(1)
        s = arb(0)
        for j, w in enumerate(W):
            if j % 32 == 0:  # restart: rectangular complex balls inflate radii by up to sqrt2 per product
                p1 = (acb(0, 1) * acb(x) * j / m).exp()
            else:
                p1 = p1 * e1
            s += w * p1.real
        return s
    finally:
        ctx.prec = old


def choose_params(xmax, ymax, P, delta=0.01, Bguess=1e8):
    """m (h=1/m) and U so that alias and node-truncation terms are below 2^-P (re-verified rigorously after)."""
    theta = math.pi / 4 - delta
    need = (P + 30) * math.log(2) + math.log(2 * Bguess)
    Om = xmax + need / theta
    m = int(math.ceil(Om / (2 * math.pi))) + 1
    # U: phibar0 ~ 4 e^{2U} exp(-1.894 e^{2U}) e^{t U^2 + y U}
    U = 0.5
    while True:
        val = math.log(4) + 2 * U - 2 * math.pi * math.exp(2 * U) / math.sqrt(11) + 0.5 * U * U + ymax * U + math.log(m)
        if val < -(P + 30) * math.log(2):
            break
        U += 0.01
    return m, U


def ball_str(a, d):
    return a.str(d, radius=True)


def run_points(t_str, zs, P=None, delta=0.01, tag='', U_extra=0.0, m_scale=1.0):
    """zs: list of (x_str, y_str). Returns dict of results."""
    num, den = [int(v) for v in t_str.split('/')]
    xs = [float(eval(x)) for x, y in zs]
    ys = [float(eval(y)) for x, y in zs]
    xmax = max(abs(v) for v in xs)
    ymax = max(abs(v) for v in ys)
    if P is None:
        P = max(256, int(math.ceil((math.pi * xmax / 4) / math.log(2))) + 230)
    m, U = choose_params(xmax, ymax, P, delta)
    m = int(math.ceil(m * m_scale))
    U += U_extra
    ctx.prec = P
    t = arb(num) / den
    print('F2 params: P=%d bits, m=%d (h=1/m), U=%.3f' % (P, m, U), flush=True)
    W, J, st = build_weights(t, P, m, U)
    out = {'P_bits': P, 'm': m, 'h': '1/%d' % m, 'U': U, 'J': J, 'delta': delta, **st, 'points': []}
    for (x_s, y_s), x, y in zip(zs, xs, ys):
        ctx.prec = P
        nx = [int(v) for v in x_s.split('/')] if '/' in x_s else [int(x_s), 1]
        ny = [int(v) for v in y_s.split('/')] if '/' in y_s else [int(y_s), 1]
        z = acb(arb(nx[0]) / nx[1], arb(ny[0]) / ny[1])
        t1 = time.time()
        H = eval_H(W, m, z, P)
        e_nodes = node_trunc_bound(t, m, J, abs(y), P)
        e_alias, B = alias_bound(t, m, x, abs(y), delta, P)
        ctx.prec = P
        extra = float((e_nodes + e_alias).upper())
        Hre = H.real + arb(0, (e_nodes + e_alias).upper())
        Him = H.imag + arb(0, (e_nodes + e_alias).upper())
        res = {'z': [x_s, y_s], 't': t_str,
               're': ball_str(Hre, 100), 'im': ball_str(Him, 100),
               're_mid': Hre.mid().str(50, radius=False), 'im_mid': Him.mid().str(50, radius=False),
               'rad_re': Hre.rad().str(3), 'rad_im': Him.rad().str(3),
               'rel_rad': float((max(Hre.rad(), Him.rad())) / abs(H).lower()) if abs(H).lower() > 0 else None,
               'err_node_trunc': e_nodes.upper().str(3), 'err_alias': e_alias.upper().str(3), 'alias_B': B,
               'abs_H': float(abs(H)), 't_eval_s': time.time() - t1}
        out['points'].append(res)
        print(json.dumps(res), flush=True)
    return out


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'points':
        outf, t_str = sys.argv[2], sys.argv[3]
        zs = [tuple(p.split(',')) for p in sys.argv[4].split(';')]
        kw = {}
        for a in sys.argv[5:]:
            k, v = a.split('=')
            kw[k] = int(v) if k == 'P' else float(v)
        r = run_points(t_str, zs, **kw)
        json.dump(r, open(outf, 'w'), indent=1)


def scan_zeros(W, m, P, a_num, b_num, den, n_grid, width_den, slack=0.0):
    """Sign changes of sum_j W_j cos(x u_j) on [a_num/den, b_num/den], grid of n_grid steps (exact rationals),
    then bisection to brackets of width <= 1/width_den. Returns grid signs and brackets."""
    from fractions import Fraction as Fr
    a, b = Fr(a_num, den), Fr(b_num, den)
    ctx.prec = P

    def val(fr):
        return eval_H_real(W, m, arb(fr.numerator) / fr.denominator, P)

    def sgn(v):
        if v - slack > 0:
            return 1
        if v + slack < 0:
            return -1
        return 0
    grid = [a + (b - a) * k / n_grid for k in range(n_grid + 1)]
    vals = [val(g) for g in grid]
    sg = [sgn(v) for v in vals]
    undecided = [str(g) for g, s in zip(grid, sg) if s == 0]
    brackets = []
    for k in range(n_grid):
        if sg[k] * sg[k + 1] == -1:
            lo, hi, slo = grid[k], grid[k + 1], sg[k]
            while hi - lo > Fr(1, width_den):
                mid = (lo + hi) / 2
                sm = sgn(val(mid))
                if sm == 0:
                    raise RuntimeError('undecided sign at %s' % mid)
                if sm == slo:
                    lo = mid
                else:
                    hi = mid
            vlo, vhi = val(lo), val(hi)
            brackets.append({'lo': str(lo), 'hi': str(hi), 'lo_float': float(lo), 'hi_float': float(hi),
                             'sign_lo': sgn(vlo), 'sign_hi': sgn(vhi),
                             'H_lo': vlo.str(12, radius=True), 'H_hi': vhi.str(12, radius=True)})
    return {'interval': [str(a), str(b)], 'grid_step': str((b - a) / n_grid), 'n_sign_changes': len(brackets),
            'undecided_grid_points': undecided, 'brackets': brackets,
            'grid_signs': ''.join('+' if s > 0 else ('-' if s < 0 else '0') for s in sg)}


if __name__ == '__main__' and sys.argv[1] == 'pointsscan':
    # pointsscan OUT t "x,y;..." P=.. xmax=.. scans="a_num:b_num:den:n_grid:width_den|..."
    outf, t_str, zstr = sys.argv[2], sys.argv[3], sys.argv[4]
    kw = dict(a.split('=') for a in sys.argv[5:])
    num, den = [int(v) for v in t_str.split('/')]
    P = int(kw['P'])
    xmax = float(kw['xmax'])
    m, U = choose_params(xmax, 0.5, P, 0.01)
    if 'm' in kw:
        m = int(kw['m'])
    if 'U' in kw:
        U = float(kw['U'])
    ctx.prec = P
    t = arb(num) / den
    print('F2 params: P=%d bits, m=%d (h=1/m), U=%.3f' % (P, m, U), flush=True)
    W, J, st = build_weights(t, P, m, U)
    out = {'t': t_str, 'P_bits': P, 'm': m, 'h': '1/%d' % m, 'U': U, 'delta': 0.01, **st, 'points': [], 'scans': []}
    if zstr:
        for p in zstr.split(';'):
            x_s, y_s = p.split(',')
            nx = [int(v) for v in x_s.split('/')] if '/' in x_s else [int(x_s), 1]
            ny = [int(v) for v in y_s.split('/')] if '/' in y_s else [int(y_s), 1]
            x, y = nx[0] / nx[1], ny[0] / ny[1]
            ctx.prec = P
            z = acb(arb(nx[0]) / nx[1], arb(ny[0]) / ny[1])
            t1 = time.time()
            H = eval_H(W, m, z, P)
            e_nodes = node_trunc_bound(t, m, J, abs(y), P)
            e_alias, B = alias_bound(t, m, x, abs(y), 0.01, P)
            ctx.prec = P
            ex = (e_nodes + e_alias).upper()
            Hre = H.real + arb(0, ex)
            Him = H.imag + arb(0, ex)
            res = {'z': [x_s, y_s], 't': t_str, 're': Hre.str(60, radius=True), 'im': Him.str(60, radius=True),
                   'rad_re': Hre.rad().str(3), 'rad_im': Him.rad().str(3),
                   'rel_rad': (max(Hre.rad(), Him.rad()) / abs(H).lower()).str(3),
                   'err_node_trunc': e_nodes.upper().str(3), 'err_alias': e_alias.upper().str(3), 'alias_B': B,
                   'abs_H': abs(H).str(5), 't_eval_s': time.time() - t1}
            out['points'].append(res)
            print(json.dumps(res), flush=True)
            json.dump(out, open(outf, 'w'), indent=1)
    if 'scans' in kw:
        for sc in kw['scans'].split('|'):
            a_num, b_num, dd, ng, wd = [int(v) for v in sc.split(':')]
            t1 = time.time()
            # rigorous slack for scan values: node truncation + alias at y = 0 (same for every x in range)
            e_nodes = node_trunc_bound(t, m, J, 0.0, P)
            e_alias, B = alias_bound(t, m, b_num / dd, 0.0, 0.01, P)
            slack = (e_nodes + e_alias).upper()
            ctx.prec = P
            r = scan_zeros(W, m, P, a_num, b_num, dd, ng, wd, slack=slack)
            r['slack_included_in_sign_test'] = slack.str(3)
            r['t_scan_s'] = time.time() - t1
            out['scans'].append(r)
            print(json.dumps({k: v for k, v in r.items() if k != 'grid_signs'}), flush=True)
            json.dump(out, open(outf, 'w'), indent=1)
    json.dump(out, open(outf, 'w'), indent=1)
    print('DONE', flush=True)
