"""Draw the README figures of debruijn-newman-elliptic-curve from the data the repository ships.

Usage:  python figures/make_figures.py <repo root>
Needs Python 3.11 and matplotlib 3.11 (standard library otherwise). Writes figures/*.svg next to this script.

Every plotted number is read from shipped files (paths relative to the repository root):
  bundle/e2/pieces_e2.txt, bundle/e2/run/<piece>.json
        the 50 certified walks of the finite region: heat setting t and the end points of every walk
  bundle/e2/run/combine_a.json      combined result (hardened combiner): pieces, evaluations, holds, winding certified
  bundle/THEOREM-EC.md              the classical start Delta = 1 (Step 1') and the stated bound 0.449938 (asserted)
  bundle/tail/e1/seg_01..11.jsonl   the 694 tail boxes: T range (x = 2T), the 16 y-subboxes, the certified margins
  bundle/tail/e1/verdict_e1.json    sealed verdict of the tail sweep: box count, smallest margin, worst box
  bundle/tail/step10_ec_out.json    the written bound beyond the last box (RESULT true)
The curves are de Bruijn's rule (README "How it works"): if every zero lies within Delta of the line, then after
turning the dial by s every zero lies within sqrt(Delta^2 - 2 s).
"""
import json
import os
import re
import sys
from fractions import Fraction as Fr
from math import sqrt

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
from matplotlib.patches import FancyBboxPatch, Rectangle

# ---------------------------------------------------------------- brand style (lab figure STYLE)
BG, BORDER, GRID, AXC, TXT, ACC = "#1c2026", "#2f353d", "#22272e", "#9aa4ae", "#e8edf2", "#39ff14"
CAT = ["#3987e5", "#d95926", "#199e70", "#c98500", "#d55181", "#0ca30c", "#9085e9", "#e66767"]
W_IN = 12.5  # 900 pt viewBox width

plt.rcParams.update({
    "svg.fonttype": "none", "svg.hashsalt": "moki-julio",
    "font.family": "sans-serif", "font.sans-serif": ["Segoe UI", "Helvetica", "Arial", "DejaVu Sans"],
    "font.size": 16, "axes.labelsize": 17, "xtick.labelsize": 15, "ytick.labelsize": 15,
    "axes.facecolor": BG, "figure.facecolor": "none", "savefig.facecolor": "none",
    "axes.edgecolor": AXC, "axes.labelcolor": TXT, "xtick.color": AXC, "ytick.color": AXC,
    "text.color": TXT, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 1.0,
    "axes.spines.top": False, "axes.spines.right": False, "legend.frameon": False,
    "legend.fontsize": 14, "lines.linewidth": 2.0, "axes.axisbelow": True,
})


def new_fig(h_in):
    fig = plt.figure(figsize=(W_IN, h_in))
    fig.patches.append(FancyBboxPatch((0.004, 0.006), 0.992, 0.988, boxstyle="round,pad=0,rounding_size=0.015",
                                      transform=fig.transFigure, facecolor=BG, edgecolor=BORDER, linewidth=1.5,
                                      zorder=-10))
    return fig


def title(fig, main, sub):
    h = fig.get_figheight()
    fig.text(0.035, 1 - 0.33 / h, main, fontsize=21, fontweight="bold", color=TXT, va="top")
    fig.text(0.035, 1 - 0.78 / h, sub, fontsize=15, color=AXC, va="top")


def save(fig, out, name):
    fig.savefig(os.path.join(out, name), format="svg", metadata={"Date": None, "Creator": None})
    plt.close(fig)
    print("wrote figures/" + name)


def jload(root, rel):
    with open(os.path.join(root, rel), encoding="utf-8") as fh:
        return json.load(fh)


def text(root, rel):
    with open(os.path.join(root, rel), encoding="utf-8") as fh:
        return fh.read()


def path_points(walk):
    return [tuple(Fr(c) for c in p.split(",")) for p in walk["path"].split(";")]


# ---------------------------------------------------------------- data
def setup(root):
    names = [l.split("\t")[0] for l in text(root, "bundle/e2/pieces_e2.txt").splitlines() if l.strip()]
    W = [jload(root, "bundle/e2/run/%s.json" % n) for n in names]
    comb = jload(root, "bundle/e2/run/combine_a.json")
    assert comb["holds"] and comb["winding_zero_certified"] and comb["pieces"] == len(W) == 50
    assert sum(w["points"] for w in W) == comb["points"]
    ts = {w["t"] for w in W}
    assert len(ts) == 1
    t0 = Fr(ts.pop())
    pts = [p for w in W for p in path_points(w)]
    xs, ys = {p[0] for p in pts}, {p[1] for p in pts}
    x0, x1, y_in, y_top = min(xs), max(xs), min(ys), max(ys)
    thm = text(root, "bundle/THEOREM-EC.md")
    delta0 = Fr(re.search(r"With Delta = (\d+) and t = 19/50", thm).group(1))
    lam = t0 + y_in ** 2 / 2
    assert "%.6f" % float(lam) in thm                       # 0.449938 as printed in the theorem record
    boxes = []
    for k in range(1, 12):
        for l in text(root, "bundle/tail/e1/seg_%02d.jsonl" % k).splitlines():
            if l.strip():
                b = json.loads(l)
                boxes.append((2 * b["T_lo"], 2 * b["T_hi"], min(float(m) for m in b["rel_lower"]),
                              b["y_edges"][0], b["y_edges"][-1]))
    boxes.sort()
    ver = jload(root, "bundle/tail/e1/verdict_e1.json")
    assert ver["verdict"] == "HOLDS" and ver["boxes"] == len(boxes) == 694
    assert all(boxes[i][1] == boxes[i + 1][0] for i in range(len(boxes) - 1))        # contiguous chain
    assert abs(min(b[2] for b in boxes) - ver["min_subbox_margin"]) < 1e-9
    assert jload(root, "bundle/tail/step10_ec_out.json")["RESULT"] is True
    return dict(W=W, comb=comb, t0=t0, x0=x0, x1=x1, y_in=y_in, y_top=y_top, delta0=delta0, lam=lam,
                boxes=boxes, ver=ver)


# ---------------------------------------------------------------- figure 1: the ceiling on zeros, turned down
def fig_ceiling(out, D):
    d0 = float(D["delta0"])
    fig = new_fig(7.2)
    title(fig, "Two turns of the heat dial, with a computer proof in between",
          "Proven ceiling on how far any zero can sit from the line, for the L-function of the curve 11a")
    ax = fig.add_axes([0.1, 0.13, 0.62, 0.66])
    n = 400
    t_end = d0 ** 2 / 2
    tt = [t_end * i / n for i in range(n + 1)]
    ax.plot(tt, [sqrt(max(d0 ** 2 - 2 * t, 0)) for t in tt], color=AXC, lw=2, ls=(0, (5, 4)),
            label="classical: start at distance %g, reach the line at t = %g" % (d0, t_end))
    t0, y_in, lam = float(D["t0"]), float(D["y_in"]), float(D["lam"])
    a = [t0 * i / n for i in range(n + 1)]
    ax.plot(a, [sqrt(d0 ** 2 - 2 * t) for t in a], color=ACC, lw=2.5, zorder=4, label="this work (curve 11a)")
    top = sqrt(d0 ** 2 - 2 * t0)
    ax.plot([t0, t0], [top, y_in], color=ACC, lw=2.5, zorder=4)
    b = [t0 + (lam - t0) * i / n for i in range(n + 1)]
    ax.plot(b, [sqrt(max(y_in ** 2 - 2 * (t - t0), 0)) for t in b], color=ACC, lw=2.5, zorder=4)
    ax.plot(lam, 0, marker="o", ms=10, color=ACC, mec=BG, mew=1.5, zorder=5)
    ax.annotate("computer proof at t = %.2f:\nno zeros between %.3f\nand %.4f" % (t0, y_in, top),
                (t0, (y_in + top) / 2), xytext=(0.15, 0.2), textcoords="data", fontsize=14, ha="left",
                va="center", arrowprops=dict(arrowstyle="-", color=AXC, lw=1, shrinkB=4))
    ax.set_xlim(0, 0.53)
    ax.set_ylim(0, 1.06)
    ax.set_xlabel("heat dial t  (z-scale)")
    ax.set_ylabel("proven ceiling on distance from the line")
    ax.legend(loc="upper right", fontsize=13, handlelength=2.4)
    fig.text(0.75, 0.76, "Every zero is on the line from:", fontsize=15, va="top")
    rows = [(ACC, "t = %.6f" % lam, "this work, curve 11a"), (AXC, "t = %g" % t_end, "classical bound, free")]
    for i, (col, s1, s2) in enumerate(rows):
        y = 0.67 - 0.12 * i
        fig.text(0.75, y, s1, fontsize=17, fontweight="bold", color=col, va="top")
        fig.text(0.75, y - 0.05, s2, fontsize=14, color=TXT, va="top")
    fig.text(0.75, 0.40, "So the de Bruijn-Newman\nconstant Λ of this L-function\nis at most %.6f\n(and at least 0).\n"
                         "Nothing here bears on BSD\nor the Riemann hypothesis." % lam, fontsize=14, color=AXC, va="top")
    save(fig, out, "heat-dial-ceiling.svg")


# ---------------------------------------------------------------- figure 2: the walked rectangle and the tail strip
def fig_band(out, D):
    x0, x1, yi, yt = (float(D[k]) for k in ("x0", "x1", "y_in", "y_top"))
    ty0, ty1 = D["boxes"][0][3], D["boxes"][0][4]
    assert D["boxes"][0][0] == x1                            # the tail starts where the walk ends
    edge = sqrt(float(D["delta0"]) ** 2 - 2 * float(D["t0"]))
    comb = D["comb"]
    fig = new_fig(6.8)
    title(fig, "What the computer proved at t = %.2f" % float(D["t0"]),
          "Quarter x ≥ 0, y ≥ 0 of the complex plane (the rest follows by symmetry); the axes have different scales")
    ax = fig.add_axes([0.1, 0.14, 0.86, 0.64])
    xr = 7000
    ax.add_patch(Rectangle((x0, yi), x1 - x0, yt - yi, facecolor="#203b24", edgecolor="none", zorder=1))
    for w in D["W"]:                                         # the boundary, walk by walk, from the shipped paths
        P = path_points(w)
        ax.plot([float(p[0]) for p in P], [float(p[1]) for p in P], color=ACC, lw=2, zorder=3,
                solid_capstyle="butt")
        for p in P:                                          # piece ends: where one walk hands over to the next
            ax.plot(float(p[0]), float(p[1]), marker="|", ms=9, mew=1.5, color=TXT, zorder=4)
    ax.add_patch(Rectangle((x1, ty0), xr - x1, ty1 - ty0, facecolor="#1d2c3e", edgecolor=CAT[0], lw=1.5,
                           zorder=1))
    ax.add_patch(Rectangle((0, edge), xr, 0.6 - edge, facecolor="#2a3038", edgecolor="none", zorder=0.5))
    ax.axhline(edge, color=AXC, lw=1.5, ls=(0, (5, 4)), zorder=2)
    ax.axhline(0, color=TXT, lw=3, zorder=2)
    ax.text((x0 + x1) / 2, (yi + yt) / 2, "certified: no zeros in this box\n%d walks (ticks mark where one hands over), "
            "%s evaluations\nin ball arithmetic; the value winds around zero 0 times"
            % (comb["pieces"], format(comb["points"], ",")), ha="center", va="center", fontsize=13.5, color=TXT, zorder=5)
    ax.text((x1 + xr) / 2, (ty0 + ty1) / 2, "tail lemma:\n%d boxes up to\nx = 2·10¹², then\na written bound"
            % len(D["boxes"]), ha="center", va="center", fontsize=12.5, color=TXT, zorder=4)
    ax.text(x1 / 2, 0.555, "no zeros above %.4f (de Bruijn's rule, from the classical start)" % edge,
            ha="center", fontsize=14, color=TXT, va="center")
    ax.text(x1 / 2, yi / 2, "zeros may lie anywhere below %.3f;\nthe second turn of the dial, by %.3f²/2, "
            "brings them all to the line" % (yi, yi), ha="center", va="center", fontsize=14, color=AXC)
    ax.text(100, 0.012, "the line (where every zero must end up)", fontsize=13, color=TXT, va="bottom")
    ax.set_xlim(0, xr)
    ax.set_ylim(-0.02, 0.6)
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: format(int(v), ",")))
    ax.set_xticks([0, 1000, 2000, 3000, 4000, x1, 6000, 7000])
    ax.set_xlabel("real part x  (the tail strip continues to infinity)")
    ax.set_ylabel("imaginary part y")
    save(fig, out, "zero-free-band.svg")
    return edge


# ---------------------------------------------------------------- figure 3: the tail margin, box by box
def fig_margin(out, D):
    B = D["boxes"]
    ver = D["ver"]
    fig = new_fig(6.4)
    title(fig, "The far region: every box clears zero",
          "Certified margin of the tail lemma in each of the %d boxes (worst of its 16 heights); above 0 = no zeros"
          % len(B))
    ax = fig.add_axes([0.1, 0.15, 0.86, 0.62])
    for lo, hi, m, _, _ in B:
        ax.plot([lo, hi], [m, m], color=ACC, lw=2, solid_capstyle="butt")
    for i in range(len(B) - 1):
        ax.plot([B[i][1], B[i][1]], [B[i][2], B[i + 1][2]], color=ACC, lw=1, alpha=0.6)
    ax.axhline(0, color=TXT, lw=2)
    wlo, whi = ver["worst_box"]
    mmin = ver["min_subbox_margin"]
    mfloor = int(mmin * 1e5) / 1e5                           # a lower bound is printed rounded down
    ax.annotate("smallest margin %.5f\n(x from %s to %s)" % (mfloor, format(int(2 * wlo), ","), format(int(2 * whi) + 1, ",")),
                (2 * wlo, mmin), xytext=(1.2e5, 0.12), textcoords="data", fontsize=14, va="center",
                arrowprops=dict(arrowstyle="-", color=AXC, lw=1, shrinkB=3))
    ax.text(B[-1][1] * 0.6, 0.06, "beyond x = 2·10¹²:\na written bound\n(no boxes needed)", fontsize=13, color=AXC,
            ha="right", va="bottom")
    ax.set_xscale("log")
    ax.set_xlim(B[0][0] * 0.9, B[-1][1] * 1.1)
    ax.set_ylim(-0.05, 1.05)
    ax.set_xlabel("real part x  (log scale; each step is one interval-arithmetic box)")
    ax.set_ylabel("certified margin (lower bound)")
    save(fig, out, "tail-margin.svg")


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: python make_figures.py <repo root>")
    root = sys.argv[1]
    here = os.path.dirname(os.path.abspath(__file__))
    out = here if os.path.basename(here) == "figures" else os.path.join(here, "figures")
    os.makedirs(out, exist_ok=True)
    D = setup(root)
    fig_ceiling(out, D)
    edge = fig_band(out, D)
    fig_margin(out, D)
    print("t0 = %s, inner edge %s, top %s, x in [%s, %s], bound %s = %.6f"
          % (D["t0"], D["y_in"], D["y_top"], D["x0"], D["x1"], D["lam"], float(D["lam"])))
    print("de Bruijn edge at t0: %.7f  walks: %d  evaluations: %d  tail boxes: %d  min margin: %s  worst x: [%.1f, %.1f]"
          % (edge, D["comb"]["pieces"], D["comb"]["points"], len(D["boxes"]), D["ver"]["min_subbox_margin"],
             2 * D["ver"]["worst_box"][0], 2 * D["ver"]["worst_box"][1]))


if __name__ == "__main__":
    main()
