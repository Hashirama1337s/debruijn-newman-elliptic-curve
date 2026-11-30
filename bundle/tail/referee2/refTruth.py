# Referee truth check of A's lower bound against the BLIND seat's certified balls (RESULTS.json; F2 Arb, independent code).
# Blind readout: Hrep_t = q^{1/2} int w xi(s_v) dv (RESULT.md "Readout"), same as A's C_0 = q^{1/2}.
# For each point: (i) A's D2 MARGIN on the point box and on the BAR-E0 subbox containing the point;
# (ii) one-sided: log q^{1/2} + log|gamma(S0)| + log MARGIN <= log|H_blind|;
# (iii) two-sided, complex: |H_blind/(q^{1/2} gamma(S0)) - e^{t alpha^2} D(s'')| <= ERR (A's total error budget).
import sys, json, math
sys.path.insert(0, "<LAB>/tail")
import tail_ec as te
import mpmath as mp
mp.mp.dps = 40
res = json.load(open("<SEATS>/ec-dbn-blind/RESULTS.json"))
pts = {}
for key in res:
    if isinstance(res[key], list):
        for r in res[key]:
            if isinstance(r, dict) and "re_40" in r and r.get("t") == "19/50":
                pts[(r["x"], r["y"])] = (mp.mpf(r["re_40"]), mp.mpf(r["im_40"]))
want = [("6000", "49/100"), ("6500", "374/1000"), ("9000", "374/1000"), ("9000", "49/100")]
cfg = te.Cfg(N1=768, P=(2, 3, 5), kind="deformed", mid="afe", glue=True, A=3.0, X=1.0, Tmin=1500.0)
t = mp.mpf(19) / 50
q = mp.sqrt(11) / (2 * mp.pi)
for (xs, ys) in want:
    if (xs, ys) not in pts:
        print(json.dumps(dict(x=xs, y=ys, missing=True))); continue
    re_, im_ = pts[(xs, ys)]
    H = mp.mpc(re_, im_)
    x = mp.mpf(xs); y = mp.mpf(ys.split("/")[0]) / mp.mpf(ys.split("/")[1])
    T = x / 2
    yf, Tf = float(y), float(T)
    m_pt, d_pt = te.box_margin(Tf, Tf, yf, yf, cfg, detail=True)
    # BAR-E0 geometry subbox containing y (16 subboxes of [0.374, 0.49])
    j = min(15, int((yf - 0.374) / (0.116 / 16)))
    ylo = 0.374 + 0.116 * j / 16; yhi = 0.374 + 0.116 * (j + 1) / 16
    m_bx, d_bx = te.box_margin(Tf, Tf * (1 + 1 / 4096), ylo, yhi, cfg, detail=True)
    S0 = (1 + y) / 2 - 1j * T
    lg0 = S0 * mp.log(q) + mp.loggamma(S0 + mp.mpf(1) / 2)
    alpha = -(mp.log(q) + mp.digamma(S0 + mp.mpf(1) / 2)) / 2
    s2 = S0 - t * alpha
    D = mp.fsum(mp.mpf(int(te.A_N[n])) / mp.sqrt(n) * mp.exp(t * mp.log(n) ** 2 / 4) * mp.power(n, -s2)
                for n in range(1, cfg.N1 + 1) if te.A_N[n])
    main = mp.exp(t * alpha**2) * D
    Hn = H / (mp.sqrt(q) * mp.exp(lg0))
    dev = abs(Hn - main)
    ERR = float((d_pt["errM"] + d_pt["EA"] + d_pt["MID"] + d_pt["EB"]).upper().mid())
    logH = float(mp.log(abs(H)))
    lb_pt = float(mp.log(mp.sqrt(q)) + mp.re(lg0) + mp.log(float(m_pt.lower().mid())))
    lb_bx = None
    if float(m_bx.lower().mid()) > 0:
        # the box bound is relative to |gamma(S0)| at the point inside the box: same normalisation (Theorem T)
        lb_bx = float(mp.log(mp.sqrt(q)) + mp.re(lg0) + mp.log(float(m_bx.lower().mid())))
    out = dict(x=xs, y=ys, logH_blind=logH, lb_point=lb_pt, lb_box=lb_bx, ok_point=lb_pt <= logH,
               ok_box=(lb_bx is None or lb_bx <= logH),
               true_norm_abs=float(abs(Hn)), MARGIN_point=float(m_pt.lower().mid()), MARGIN_box=float(m_bx.lower().mid()),
               rel_point=float(d_pt["rel"].mid()), rel_box=float(d_bx["rel"].mid()),
               main_complex_abs=float(abs(main)), dev_complex=float(dev), ERR=ERR, two_sided_ok=float(dev) <= ERR,
               dev_over_ERR=float(dev) / ERR, absD=float(abs(D)), LB=float(d_pt["LB"].mid()))
    print(json.dumps(out), flush=True)
