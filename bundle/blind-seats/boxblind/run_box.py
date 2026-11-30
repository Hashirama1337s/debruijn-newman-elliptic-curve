# run_box.py -- Theorem-T box margins (blind seat). usage: run_box.py X [X ...] [--nsub 16] [--only j] [--tag name]
#   options for convergence: --prec P --du 1/8 --R 512 --cellw 1/40
import sys, time, json, math
import boxlib as L
from boxlib import arb, acb, fmpq, up, lo, fl, iv

args = sys.argv[1:]
def opt(name, default):
    if name in args:
        i = args.index(name); v = args[i + 1]; del args[i:i + 2]; return v
    return default
NSUB = int(opt("--nsub", "16"))
ONLY = opt("--only", None)
TAG = opt("--tag", "main")
PREC = int(opt("--prec", "128"))
DU = fmpq(opt("--du", "1/4"))
RBLK = int(opt("--R", "256"))
CELLW = opt("--cellw", None)
XS = [int(a) for a in args]
L.ctx.prec = PREC
if CELLW is not None:
    w = fmpq(CELLW); n = int((fmpq(7, 5) / w))
    assert n * w == fmpq(7, 5)
    L.CELLW = w; L.NCELL = n
    L.CELLS = [(fmpq(-1, 5) + k * w, fmpq(-1, 5) + (k + 1) * w) for k in range(n)]

Y0, Y1 = fmpq(374, 1000), fmpq(49, 100)
SEVEN5 = fmpq(7, 5)

t0 = time.time()
MOLL = L.Mollifier()
TAILS = json.load(open(L.DIR + "tails.json"))
BUP = arb(TAILS["B_upper_6/5"])
def tail12(N):
    k = str(N)
    if k not in TAILS["partial_lower"]:
        TAILS["partial_lower"][k] = L.partial_lower(N).str(radius=True)
        json.dump(TAILS, open(L.DIR + "tails.json", "w"), indent=1)
    return up(BUP - arb(TAILS["partial_lower"][k]))
print("setup %.1fs" % (time.time() - t0), flush=True)


def vmax(rows, ks, i):
    w = rows[ks[0]][i]
    for k in ks[1:]:
        w = up(w.union(rows[k][i]))
    return w


def per_x(x):
    Tlo, Thi = fmpq(x, 2), fmpq(x + 1, 2)
    t1 = time.time()
    KT = L.K_table(Tlo, Thi, du=DU)
    t2 = time.time()
    qThi = fl(L.q) * float(Thi)
    nA = min(L.NMAX, int(math.ceil(300 * qThi)))
    blocksB = L.make_blocks(nA, 768, RBLK)
    blocksM = [b for b in blocksB if b[0] <= L.N1]
    blocksE = L.make_blocks(L.NMAX, 768, RBLK)
    WB, WA, WM = L.weight_tables(KT, blocksB, blocksM)
    # v-cell j (j < NCELL) needs sigma-cells {j-1, j}; end cell needs {NCELL-1}
    kset = [[0]] + [[j - 1, j] for j in range(1, L.NCELL)] + [[L.NCELL - 1]]
    WBv = [[vmax(WB, ks, i) for i in range(len(blocksB))] for ks in kset]
    WAv = [[vmax(WA, ks, i) for i in range(len(blocksB))] for ks in kset]
    WMv = [[vmax(WM, ks, i) for i in range(len(blocksM))] for ks in kset]
    t3 = time.time()
    print("x=%d Ktable %.1fs (%d entries) weights %.1fs nA=%d blocks %d/%d" %
          (x, t2 - t1, len(KT), t3 - t2, nA, len(blocksB), len(blocksE)), flush=True)
    return dict(x=x, Tlo=Tlo, Thi=Thi, KT=KT, nA=nA, blocksB=blocksB, blocksM=blocksM, blocksE=blocksE,
                WBv=WBv, WAv=WAv, WMv=WMv, kset=kset, T12A=tail12(nA), T12E=tail12(L.NMAX))


def subbox(X, ya, yb):
    Tlo, Thi = X["Tlo"], X["Thi"]
    yab = iv(ya, yb); Tb = iv(Tlo, Thi)
    dy = arb(yb - ya)
    psi2 = acb(1 + yab / 2, Tb).digamma()
    psi1 = acb(1 - yab / 2, Tb).digamma()
    Ral = -(L.logq + psi2.real) / 2
    Ial = psi2.imag / 2
    Rbe = (L.logq + psi1.real) / 2
    RalL, RalU, RbeL, RbeU = lo(Ral), up(Ral), lo(Rbe), up(Rbe)
    expmain = lo((L.t * (Ral * Ral - Ial * Ial)).exp())
    sig = lo((1 + arb(ya)) / 2 - L.t * Ral)
    LB, S = MOLL.LB(sig)
    main = lo(expmain * LB)
    # Taylor constant and Gaussian width
    Tl = arb(Tlo)
    cT = (1 / (Tl * Tl) + L.PI / Tl) / 8
    a = L.a0 - cT; sa = a.sqrt()
    # rho = |gamma(s0)|/|gamma(S0)|: monotone decreasing in y and T (checked), sup at (ya, Tlo)
    yA = arb(ya)
    logrho0 = -yA * L.logq + acb(1 - yA / 2, Tl).lgamma().real - acb(1 + yA / 2, Tl).lgamma().real
    dlr_y = -L.logq - (psi1.real + psi2.real) / 2
    dlr_T = -psi1.imag + psi2.imag
    assert fl(up(dlr_y)) < 0 and fl(up(dlr_T)) < 0
    Lmin = lo(-dlr_y)
    rho0 = up(logrho0.exp())
    vB_lo = arb(ya + SEVEN5); vA_hi = arb(yb - SEVEN5)
    # ---- ERR_M (n <= N1): TM' (a0, v >= v_B) + TAY'
    errM = arb(0)
    sa0 = L.a0.sqrt()
    for n in range(1, L.N1 + 1):
        an = abs(int(L.AN[n]))
        if an == 0:
            continue
        ln = arb(n).log()
        b = Ral + ln / 2
        TM = L.gint(L.a0, sa0, up(b), vB_lo, None)
        TAY = up(L.F(L.a0, b) * ((L.a0 / a).sqrt() * (b * b / 4 * (1 / a - 1 / L.a0)).exp() - 1))
        errM += an * (-(2 + yA) / 2 * ln).exp() * (TM + TAY)
    errM = up(errM)
    # ---- E_A (n > N1, v <= v_A) and E_B (all n, v >= v_B; rho-coupled)
    EA = arb(0); EB = arb(0)
    for (nl, nh, As) in X["blocksE"]:
        if As == 0:
            continue
        Llo = arb(nl).log(); Lhi = arb(nh).log()
        if nl > L.N1:
            bL = lo(RalL + Llo / 2)
            EA += As * (-(2 + yA) / 2 * Llo).exp() * L.gint(a, sa, bL, None, vA_hi)
        bU = up(RbeU - Llo / 2)
        cpl = (dy * (Lhi / 2 - Lmin)).exp()
        cpl = cpl if fl(cpl) > 1 else arb(1)
        EB += As * (-(2 - yA) / 2 * Llo).exp() * up(cpl) * L.gint(a, sa, bU, vB_lo, None)
    NE = L.NMAX
    vAb = yab - SEVEN5; vBb = yab + SEVEN5
    bNA = RalL + arb(NE).log() / 2
    denA = bNA - 2 * a * vAb; assert fl(lo(denA)) > 0
    EA_tail = up(L.W * (-a * vAb * vAb + Ral * vAb).exp() / denA * X["T12E"])
    bNB = RbeU - arb(NE).log() / 2
    denB = 2 * a * vBb - bNB; assert fl(lo(denB)) > 0
    EB_tail = up(L.W * (-a * vBb * vBb + Rbe * vBb).exp() / denB * X["T12E"])
    EA = up(EA + EA_tail); EB = up(EB + EB_tail)
    # ---- MID (region M)
    # fixed v-grid anchored at ya (no y-union overlap): v-cell j = [2 s_j - 1 + ya, 2 s_{j+1} - 1 + ya], j < NCELL,
    # carries sigma_v in [s_j - dy/2, s_{j+1}] -> weight max over sigma-cells {j-1, j}; end cell [7/5+ya, 7/5+yb]
    # carries sigma_v in [6/5 - dy/2, 6/5] -> cell NCELL-1. Union of v-cells = [ya-7/5, yb+7/5] contains M(y), all y.
    assert yb - ya <= 2 * L.CELLW
    dyh = (yb - ya) / 2
    vcells = [(arb(2 * s0 - 1 + ya), arb(2 * s1 - 1 + ya)) for (s0, s1) in L.CELLS]
    vcells.append((arb(SEVEN5 + ya), arb(SEVEN5 + yb)))
    sigmin = [max(s0 - dyh, fmpq(-1, 5)) for (s0, s1) in L.CELLS] + [fmpq(6, 5) - dyh]   # B side sigma_v >=
    sigpmin = [1 - s1 for (s0, s1) in L.CELLS] + [fmpq(-1, 5)]                          # A side 1-sigma_v >=
    NV = len(vcells)
    MB = arb(0); MA = arb(0); MM = arb(0)
    for i, (nl, nh, As) in enumerate(X["blocksB"]):
        if As == 0:
            continue
        Llo = arb(nl).log(); Lhi = arb(nh).log()
        # B side
        bhi = up(RbeU - Llo / 2); blo = lo(RbeL - Lhi / 2)
        cpl = (dy * (Lhi / 2 - Lmin)).exp()
        cpl = cpl if fl(cpl) > 1 else arb(1)
        fB = up(As * (-(2 - yA) / 2 * Llo).exp() * cpl)
        sB = arb(0)
        for j in range(NV):
            sB += X["WBv"][j][i] * L.gsup(a, sa, blo, bhi, *vcells[j])
        MB += fB * sB
        # A / M side (dual)
        bhiA = up(RalU + Lhi / 2); bloA = lo(RalL + Llo / 2)
        fA = up(As * (-(2 + yA) / 2 * Llo).exp())
        sA = arb(0)
        if nl > L.N1:
            for j in range(NV):
                sA += X["WAv"][j][i] * L.gsup(a, sa, bloA, bhiA, *vcells[j])
            MA += fA * sA
        else:
            for j in range(NV):
                sA += X["WMv"][j][i] * L.gsup(a, sa, bloA, bhiA, *vcells[j])
            MM += fA * sA
    # Rankin tails beyond nA (n > nA): weight <= K_c n^{-c} (c > 0), n^{-sigma} <= nA^{-(sigma+c-6/5)} n^{-6/5}
    nA = X["nA"]; lnA = arb(nA).log()
    tB = arb(0); tA = arb(0)
    for j in range(NV):
        for side in ("B", "A"):
            ks = X["kset"][j] if side == "B" else [L.mirror(k) for k in X["kset"][j]]
            smin = sigmin[j] if side == "B" else sigpmin[j]
            best = None
            for c in L.CSET:
                if c > 0 and all((k, c) in X["KT"] for k in ks) and c + smin >= L.SIG_R:
                    Kc = X["KT"][(ks[0], c)]
                    for k in ks[1:]:
                        Kc = up(Kc.union(X["KT"][(k, c)]))
                    v = Kc * (-(arb(c + smin - L.SIG_R)) * lnA).exp()
                    if best is None or fl(v) < fl(best):
                        best = up(v)
            assert best is not None
            if side == "B":
                tB += best * L.gsup(a, sa, RbeL, RbeU, *vcells[j])
            else:
                tA += best * L.gsup(a, sa, RalL, RalU, *vcells[j])
    MB = up(MB + tB * X["T12A"]); MA = up(MA + tA * X["T12A"]); MM = up(MM)
    ERR = up(errM + EA + MA + MM + rho0 * (MB + EB))
    rel = lo(1 - ERR / main)
    piece = lambda v: up(v / main)
    return dict(y_lo=str(ya), y_hi=str(yb), rel_lower=rel, main_lower=main, expmain_lower=expmain, LB_M=LB,
                S=S, sig=sig, rho_upper=rho0, ERR=ERR, ERR_M=errM, E_A=EA, MID_A=MA, MID_M=MM,
                MID_B=MB, E_B=EB, rho_MID_B=up(rho0 * MB), rho_E_B=up(rho0 * EB),
                rankin_tail_B=up(tB * X["T12A"]), rankin_tail_A=up(tA * X["T12A"]),
                EA_tail=EA_tail, EB_tail=EB_tail,
                rel_pieces=dict(ERR_M=piece(errM), E_A=piece(EA), MID_A=piece(MA), MID_M=piece(MM),
                                rho_MID_B=piece(rho0 * MB), rho_E_B=piece(rho0 * EB)),
                Re_alpha=Ral, Im_alpha=Ial, Re_beta=Rbe, a=a)


def ser(v):
    if isinstance(v, dict):
        return {k: ser(w) for k, w in v.items()}
    if isinstance(v, arb):
        return v.str(radius=True)
    return v


if __name__ == "__main__":
    for x in XS:
        X = per_x(x)
        out = dict(x=x, T_box=[str(X["Tlo"]), str(X["Thi"])], tag=TAG, prec=L.ctx.prec, du=str(DU), R=RBLK,
                   cellw=str(L.CELLW), nA=X["nA"], subboxes=[])
        h = (Y1 - Y0) / NSUB
        js = range(NSUB) if ONLY is None else [int(o) for o in ONLY.split(",")]
        for j in js:
            ts = time.time()
            r = subbox(X, Y0 + j * h, Y0 + (j + 1) * h)
            print("x=%d j=%d y=[%s,%s] rel>=%.10f  (%.1fs)  pieces %s" % (
                x, j, r["y_lo"], r["y_hi"], fl(r["rel_lower"]), time.time() - ts,
                {k: "%.5f" % fl(v) for k, v in r["rel_pieces"].items()}), flush=True)
            r["j"] = j
            out["subboxes"].append(ser(r))
        json.dump(out, open(L.DIR + "part_%s_%d.json" % (TAG, x), "w"), indent=1)
    print("DONE %.1fs" % (time.time() - t0), flush=True)
