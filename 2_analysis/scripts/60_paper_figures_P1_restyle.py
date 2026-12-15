"""Paper P1 figures, restyled for the request of 2026-12-06 (P1_figuras_para_Vasco.docx). Same data as 33_paper_figures.py, which is left unchanged.

    EVTOL_DATASET=<path to eVTOL_dataset> python 60_paper_figures_P1_restyle.py [--only fig4 fig5 fig6 fig7]

Writes results/2_analysis/paper_figures_P1_restyle/paper_figures_full_names/ (PDF vector, PNG 600 dpi, one csv per panel; the supplement figure in supplementary/).
File names are those the LaTeX of the Overleaf project already uses.

Style: black and greys only (series differ by line type and marker shape), Arial metrics (Liberation Sans when Arial is not installed), 8 pt axis
titles and 7 pt values and legends at the final size, thin full box, ticks inward, no grid, legend below the graph without frame, 90 mm wide
panels (190 mm for a full-page figure). Checks at the end of every figure: text size, text against text, markers against markers and text,
no hyphen in the texts.
"""
from __future__ import annotations

import argparse
import itertools
import os
import sys
from pathlib import Path

import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "2_analysis" / "src"))
sys.path.insert(0, str(REPO / "2_analysis" / "notebooks"))
OUT = REPO / "results" / "2_analysis" / "paper_figures_P1_restyle" / "paper_figures_full_names"
SUPP = OUT / "supplementary"
FF = REPO / "results" / "2_analysis" / "family_F"
CSV = REPO / "results" / "2_analysis" / "freeze" / "csv"

W_PANEL, W_PAGE = 90.0, 190.0           # mm
AX_H = 50.0                             # mm, height of the axes box of every single panel
FS_TITLE, FS = 8.0, 7.0                 # axis titles; values and legends
FONT = ["Arial", "Liberation Sans", "DejaVu Sans"]
PERIODS = ["≤ 2011", "2012–2015", "2016–2019", "2020–2023", "2024–2026"]
PERIODS_2L = ["≤ 2011", "2012–\n2015", "2016–\n2019", "2020–\n2023", "2024–\n2026"]      # Fig 4 only: the labels of the five periods do not fit side by side
WIN = ["<= 2011", "2012-15", "2016-19", "2020-23", "2024-26 (partial)"]
BLACK, DARK, MID, LIGHT, BAND = "#000000", "#4D4D4D", "#8C8C8C", "#BDBDBD", "#DCDCDC"
MAIN_W = "w15"
LOG: list[str] = []
LABEL4 = {"HB": "Hoverbike"}
DIM_LABELS = {"Architecture": "Architecture", "Fuselage Shape": "Fuselage shape", "Boom count": "Boom count",
              "Fuselage Kinematics": "Fuselage kinematics", "Wing count": "Number of wings", "Wing Architecture": "Wing configuration",
              "Vertical Position": "Primary wing vertical position", "Longitudinal Position": "Primary wing longitudinal position",
              "Planform": "Primary wing planform", "Empennage Type": "Tail type", "Propulsor band": "Propulsor number interval",
              "Tilt share": "Tilt share", "Propulsor Enclosure": "Propulsor enclosure",
              "Tractor/Pusher Arrangement": "Tractor or pusher arrangement", "Mount locations": "Mount locations"}
LEVELS = {"5a": ("A0", "fig5a_balance_architecture"), "5b": ("A1t", "fig5b_balance_architecture_wings_number_tilt"),
          "5c": ("A0c", "fig5c_balance_architecture_propulsor_number")}
Y_BALANCE = "Effective number of configurations"
NAME_7A = "fig7a_fixed_wing_distributed_propulsion_share"
NAME_7B = "fig7b_fixed_wing_distributed_propulsion_balance"
NAME_S = "figS_exploratory_check_dQ_inside_fixed_wing_distributed_propulsion_family"


def rc():
    return mpl.rc_context({
        "font.family": "sans-serif", "font.sans-serif": FONT, "font.size": FS, "axes.labelsize": FS_TITLE, "xtick.labelsize": FS,
        "ytick.labelsize": FS, "legend.fontsize": FS, "axes.linewidth": 0.5, "xtick.major.width": 0.5, "ytick.major.width": 0.5,
        "xtick.major.size": 2.2, "ytick.major.size": 2.2, "xtick.direction": "in", "ytick.direction": "in", "xtick.top": True,
        "ytick.right": True, "lines.linewidth": 1.0, "lines.markersize": 3.6, "axes.labelpad": 2.0, "xtick.major.pad": 2.0,
        "ytick.major.pad": 2.0, "savefig.bbox": "standard", "pdf.fonttype": 42, "ps.fonttype": 42, "savefig.transparent": False,
        "savefig.facecolor": "white", "figure.facecolor": "white", "axes.facecolor": "white", "axes.grid": False,
        "axes.unicode_minus": True, "hatch.linewidth": 0.5, "mathtext.default": "regular"})


# ------------------------------------------------------------------------------------------------------------------ frame and checks
def frame(w=W_PANEL, bottom=11.0, left=13.5, right=3.0, top=3.0, legend_mm=0.0, axes_h=AX_H):
    """A figure of w mm; the axes box sits at fixed distances (mm) from the left, the right and the bottom (above the legend strip)."""
    h = bottom + axes_h + top + legend_mm
    fig = plt.figure(figsize=(w / 25.4, h / 25.4))
    ax = fig.add_axes([left / w, (bottom + legend_mm) / h, (w - left - right) / w, axes_h / h])
    box(ax)
    return fig, ax


def box(ax):
    """Full thin box, ticks inward on all four sides (set here because a library import resets the style)."""
    for sp in ax.spines.values():
        sp.set_visible(True)
        sp.set_linewidth(0.5)
    ax.tick_params(which="both", direction="in", top=True, right=True, width=0.5)


def legend_below(fig, handles, ncol=1, **kw):
    return fig.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.5, 0.004), ncol=ncol, frameon=False, handlelength=2.2,
                      handletextpad=0.5, columnspacing=1.6, labelspacing=0.3, borderaxespad=0.0, fontsize=FS, **kw)


def legend_mm(rows):
    return 3.25 * rows + 1.6


def _marker_boxes(fig, ax):
    """Display boxes of every marker drawn inside the axes (not the legend): (x0, y0, x1, y1, artist id, centre)."""
    out = []
    for ln in ax.lines:
        if ln.get_marker() in (None, "None", "", " ") or not ln.get_visible():
            continue
        xy = ax.transData.transform(np.column_stack([np.asarray(ln.get_xdata(), float), np.asarray(ln.get_ydata(), float)]))
        r = (ln.get_markersize() + ln.get_markeredgewidth()) * fig.dpi / 72 / 2
        for x, y in xy:
            if np.isfinite(x) and np.isfinite(y):
                out.append((x - r, y - r, x + r, y + r, id(ln), (x, y), r))
    return out


def finish(fig, name, dest: Path = None, legends=()):
    """Check, then save PDF and PNG 600 dpi. Checks: text size, text outside the page, text against text, marker against marker and text, hyphens."""
    dest = dest or OUT
    fig.canvas.draw()
    rend = fig.canvas.get_renderer()
    page = fig.bbox
    texts = []
    for t in fig.findobj(mpl.text.Text):
        s = t.get_text()
        if not s.strip() or not t.get_visible() or s.startswith("$\\mathdefault"):
            continue
        texts.append((t, t.get_window_extent(rend)))
        if t.get_fontsize() < FS - 1e-6:
            LOG.append(f"{name}: text under 7 pt: {s!r}")
        if "-" in s and not any(ch.isdigit() for ch in s.split("-")[0][-1:]):
            LOG.append(f"{name}: hyphen in the text: {s!r}")
        bb = texts[-1][1]
        if bb.x0 < page.x0 - 0.5 or bb.x1 > page.x1 + 0.5 or bb.y0 < page.y0 - 0.5 or bb.y1 > page.y1 + 0.5:
            LOG.append(f"{name}: text outside the page: {s!r}")
    for (t1, b1), (t2, b2) in itertools.combinations(texts, 2):
        if b1.x0 < b2.x1 - 0.3 and b2.x0 < b1.x1 - 0.3 and b1.y0 < b2.y1 - 0.3 and b2.y0 < b1.y1 - 0.3:
            LOG.append(f"{name}: texts overlap: {t1.get_text()!r} / {t2.get_text()!r}")
    for ax in fig.axes:
        mk = _marker_boxes(fig, ax)
        for a, b in itertools.combinations(mk, 2):
            if a[4] == b[4]:
                continue
            d = np.hypot(a[5][0] - b[5][0], a[5][1] - b[5][1])
            if d < 0.5:                       # the same place: a ring around its point, drawn on purpose
                continue
            if d < (a[6] + b[6]) * 0.999:
                inv = ax.transData.inverted().transform([a[5], b[5]])
                LOG.append(f"{name}: markers touch at data {inv[0].round(4).tolist()} and {inv[1].round(4).tolist()}, distance {d:.1f} < {a[6] + b[6]:.1f} px")
        for m in mk:
            for t, bb in texts:
                if t.axes is ax or t.axes is None:
                    if m[0] < bb.x1 and bb.x0 < m[2] and m[1] < bb.y1 and bb.y0 < m[3]:
                        LOG.append(f"{name}: a marker touches the text {t.get_text()!r}")
    dest.mkdir(parents=True, exist_ok=True)
    fig.savefig(dest / f"{name}.pdf", format="pdf")
    fig.savefig(dest / f"{name}.png", format="png", dpi=600)
    plt.close(fig)


# ------------------------------------------------------------------------------------------------------------------ pieces of the style
def period_axis(ax, ns=None, labels=PERIODS):
    ax.set_xticks(range(5))
    ax.set_xticklabels(labels if ns is None else [f"{c}\nn {int(n)}" for c, n in zip(labels, ns)], linespacing=1.15)
    ax.set_xlim(-0.5, 4.5)
    ax.set_xlabel("Period")


def sty_all(**kw):
    return dict(color=BLACK, marker="o", markerfacecolor=BLACK, markeredgecolor=BLACK, linestyle="-", markersize=3.6, **kw)


def sty_prot(**kw):
    return dict(color=DARK, marker="s", markerfacecolor="white", markeredgecolor=DARK, markeredgewidth=0.8, linestyle=(0, (4, 2)), markersize=3.4, **kw)


DODGE = 0.13          # period units (1.9 mm): the two series are drawn this far left and right of the period, so that their markers never touch


def untested(ax, x4, y3, y4, marker, ms, dx=0.0):
    """2024-2026: a hollow grey marker, joined by a thin dashed grey segment to the last tested period."""
    ax.plot([3 + dx, x4 + dx], [y3, y4], color=MID, linewidth=0.7, linestyle=(0, (3, 1.6)), zorder=3)
    ax.plot([x4 + dx], [y4], marker=marker, markersize=ms, markerfacecolor="white", markeredgecolor=MID, markeredgewidth=0.8, linestyle="none", zorder=5)


def ring(ax, x, y, ms):
    """The value is below the range expected by chance (or the condition is met): a larger black ring around the point."""
    ax.plot([x], [y], marker="o", markersize=ms, markerfacecolor="none", markeredgecolor=BLACK, markeredgewidth=0.8, linestyle="none", zorder=6)


def two_series(ax, all_df, prot_df, val, lo, hi, wlo=None, whi=None, met_all=None, met_prot=None, prot_band=True, dx=DODGE, bands_follow=True):
    x = np.arange(5)
    a, p = all_df.reset_index(drop=True), prot_df.reset_index(drop=True)
    xa, xp = x - dx, x + dx
    # each series carries its own range with it, so a ring is read against the edge right under it (5d: both read against the band of all designs, centred)
    ax.fill_between(xa if bands_follow else x, a[lo], a[hi], color=BAND, linewidth=0, zorder=1)
    if prot_band:
        for col in (lo, hi):
            ax.plot(xp if bands_follow else x, p[col], color=DARK, linewidth=0.6, linestyle=(0, (1, 1.8)), dash_capstyle="round", zorder=2)
    c = slice(0, 4)
    if wlo is not None:         # bars: 2.5th and 97.5th percentile of the 1000 rarefaction draws of 40 designs, all designs only
        ax.errorbar(xa[c], a[val][c], yerr=[a[val][c] - a[wlo][c], a[whi][c] - a[val][c]], fmt="none", color=BLACK, ecolor=BLACK, elinewidth=0.5, capsize=1.4,
                    capthick=0.5, zorder=3)
        ax.errorbar(xa[4:], a[val][4:], yerr=[a[val][4:] - a[wlo][4:], a[whi][4:] - a[val][4:]], fmt="none", color=MID, ecolor=MID, elinewidth=0.5,
                    capsize=1.4, capthick=0.5, zorder=3)
    ax.plot(xp[c], p[val][c], zorder=4, **sty_prot())
    untested(ax, 4, p[val][3], p[val][4], "s", 3.4, dx)
    ax.plot(xa[c], a[val][c], zorder=4.1, **sty_all())
    untested(ax, 4, a[val][3], a[val][4], "o", 3.6, -dx)
    for i, m in enumerate(met_all if met_all is not None else []):
        if m:
            ring(ax, xa[i], a[val][i], 7.0)
    for i, m in enumerate(met_prot if met_prot is not None else []):
        if m:
            ring(ax, xp[i], p[val][i], 9.5)


def legend_handles():
    return [Line2D([], [], **sty_all(), label="All designs"),
            Line2D([], [], **sty_prot(), label="Designs under protection"),
            Line2D([], [], color=MID, marker="o", markerfacecolor="white", markeredgecolor=MID, markeredgewidth=0.8, linestyle=(0, (3, 1.6)),
                   linewidth=0.7, label="2024–2026 (incomplete)"),
            mpl.patches.Patch(facecolor=BAND, edgecolor="none", label="Range expected by chance, all designs"),
            Line2D([], [], color=DARK, linewidth=0.6, linestyle=(0, (1, 1.8)), dash_capstyle="round", label="Range expected by chance, designs under protection"),
            Line2D([], [], marker="o", markersize=7.0, markerfacecolor="none", markeredgecolor=BLACK, markeredgewidth=0.8, linestyle="none",
                   label="Below the range")]


# ------------------------------------------------------------------------------------------------------------------ tables
def load_tables():
    bal = pd.read_csv(FF / "percentiles_balance.csv")
    dis = pd.read_csv(FF / "percentiles_disparity.csv")
    return bal, dis


def pick_bal(bal, level, base):
    s = bal[(bal["level"] == level) & (bal["base"] == base)].set_index("window").reindex(WIN)
    # a ring only where the period is tested: the two earliest periods are the reference and 2024-2026 is incomplete
    s["met"] = s["below band"].astype(bool) & ~s.index.str.contains("partial") & ~s.index.isin(WIN[:2])
    return s.reset_index()


def pick_dis(dis, level, base):
    s = dis[(dis["level"] == level) & (dis["base"] == base) & (dis["weighting"] == MAIN_W)].set_index("window").reindex(WIN)
    s["met"] = s["below band"].astype(bool) & ~s.index.str.contains("partial") & ~s.index.isin(WIN[:2])
    return s.reset_index()


def with_period(df):
    df = df.copy()
    df.insert(0, "period", PERIODS)
    return df


# ------------------------------------------------------------------------------------------------------------------ Fig 4
def spread(ys, gap, lo, hi):
    ys = np.asarray(ys, float)
    o = np.argsort(ys, kind="stable")
    p = ys[o].copy()
    p[0] = max(p[0], lo)
    for i in range(1, len(p)):
        p[i] = max(p[i], p[i - 1] + gap)
    if p[-1] > hi:
        p[-1] = hi
        for i in range(len(p) - 2, -1, -1):
            p[i] = min(p[i], p[i + 1] - gap)
    out = np.empty_like(p)
    out[o] = p
    return out


def fig4(ctx):
    """Brief of 2026-12-06: the three largest architectures in black, solid line, circle / square / triangle; the others light grey, thin line;
    direct labels to the right of the last point (a short leader line where a label had to be moved); n under every period; the two baseline
    periods and 2024-2026 are hollow markers, one line joins all five periods (2026-12-15). Legend below: only the hollow marker."""
    from viz import figures_part3 as p3
    from viz import thesis_q6 as q6
    share, _, _ = p3.joined_shares(ctx)
    n_win = q6._data(ctx)["n_win"]
    label = {"SLC": "SLC", "TR": "TP", "CVT": "CVT", "TW": "TW", "MR": "MR", "PTC": "PTC", "TB": "TF", "Other": "Other"}
    style = {"SLC": ("o", BLACK), "TR": ("s", BLACK), "CVT": ("^", BLACK),
             "TW": ("D", LIGHT), "MR": ("v", LIGHT), "PTC": ("o", LIGHT), "TB": ("s", LIGHT), "Other": ("^", LIGHT)}
    import thesis_style as ts
    acol = {c: ts.ARCH[label[c]] if label[c] != "Other" else ts.ARCH["Other"] for c in label}      # architecture colours of the thesis figure (2026-12-15)
    codes = [c for c in label if c in share.columns]
    assert set(codes) == set(share.columns), f"fig4: architecture without a style: {set(share.columns) - set(codes)}"
    fig, ax = frame(bottom=18.0, right=11.5, legend_mm=legend_mm(1))
    x = np.arange(5)
    # grey points closer than 1 percentage point in the same period are moved apart sideways (0.07 period each) so that they never touch
    xs = {c: x.astype(float).copy() for c in codes}
    grey = [c for c in codes if style[c][1] != BLACK]
    for i in range(5):
        pts = sorted(grey, key=lambda c: share[c].iloc[i])
        groups, cur = [], [pts[0]]
        for c in pts[1:]:
            if abs(share[c].iloc[i] - share[cur[-1]].iloc[i]) * 100 < 1.0:
                cur.append(c)
            else:
                groups.append(cur)
                cur = [c]
        groups.append(cur)
        for g in groups:
            for j, c in enumerate(g):
                xs[c][i] += (j - (len(g) - 1) / 2) * 0.14
                if len(g) > 1:
                    LOG.append(f"fig4: {label[c]} in {PERIODS[i]} moved {xs[c][i] - i:+.2f} period sideways (near {', '.join(label[k] for k in g if k != c)})")
    for c in codes[::-1]:
        m = style[c][0]
        main = style[c][1] == BLACK
        col = acol[c]
        al = 1.0 if main else 0.65
        y = share[c].to_numpy(float) * 100
        ms, lw, z = (3.8, 1.0, 4) if main else (3.0, 0.5, 3)
        ax.plot(xs[c], y, color=col, linewidth=lw, linestyle="-", alpha=al, zorder=z)      # one line through all five periods
        for j in range(5):       # hollow in the two baseline periods and in 2024-2026 (incomplete), filled in the tested 2016-2019 and 2020-2023
            fill = col if j in (2, 3) else "white"
            ax.plot([xs[c][j]], [y[j]], marker=m, markersize=ms, markerfacecolor=fill, markeredgecolor=col, markeredgewidth=0.6 if not main else 0.8,
                    linestyle="none", alpha=al, zorder=z + 0.5)
    ax.set_ylim(0, 40)
    ax.set_yticks([0, 10, 20, 30, 40])
    ax.set_ylabel("Share of all designs (%)")
    period_axis(ax, n_win, labels=PERIODS_2L)
    # direct labels right of the last period, outside the box; spread so that two labels are never closer than one text line (2.6 points = 3.3 mm)
    last = np.array([share[c].iloc[4] * 100 for c in codes])
    pos = spread(last, 2.6, 0.8, 39.2)
    x_lab = 4.5 + 0.22
    for c, y0, y1 in zip(codes, last, pos):
        main = style[c][1] == BLACK
        ax.annotate(label[c], xy=(4.5, y0), xytext=(x_lab, y1), textcoords="data", ha="left", va="center", fontsize=FS, color=acol[c], fontweight="bold" if main else "normal",
                    annotation_clip=False, arrowprops=None)
        ax.plot([xs[c][4] + 0.12, 4.5, x_lab - 0.03], [y0, y0, y1], color=acol[c], linewidth=0.4, clip_on=False, zorder=1, solid_capstyle="butt") if abs(y1 - y0) > 0.3 else \
            ax.plot([xs[c][4] + 0.12, x_lab - 0.03], [y0, y0], color=acol[c], linewidth=0.4, clip_on=False, zorder=1, solid_capstyle="butt")
    hs = [Line2D([], [], marker="o", markersize=3.8, color="none", markerfacecolor="white", markeredgecolor=BLACK, markeredgewidth=0.8, linestyle="none",
                 label="Not tested: baseline periods and 2024–2026 (incomplete)")]
    legend_below(fig, hs, ncol=1)
    finish(fig, "fig4_architecture_shares")
    with_period(share.assign(designs=list(n_win)).round(4).reset_index(drop=True)).rename(columns={"TR": "TP", "TB": "TF"}).to_csv(
        OUT / "fig4_architecture_shares.csv", index=False)


# ------------------------------------------------------------------------------------------------------------------ Fig 5, 7b
def balance_axes(ax, bal, level, zoom):
    a, p = pick_bal(bal, level, "all designs"), pick_bal(bal, level, "actively protected")
    hi = float(np.nanmax(pd.concat([a[["D2 high", "D2 permutation high"]], p[["D2", "D2 permutation high"]]]).to_numpy()))
    two_series(ax, a, p, "D2", "D2 permutation low", "D2 permutation high", "D2 low", "D2 high", a["met"].tolist(), p["met"].tolist())
    if zoom:
        lo = float(np.nanmin(pd.concat([a[["D2 low", "D2 permutation low"]], p[["D2", "D2 permutation low"]]]).to_numpy()))
        f = 0.03 if zoom == "tight" else 0.04
        ax.set_ylim(lo - f * (hi - lo), hi + f * (hi - lo))
    else:
        ax.set_ylim(0, hi * 1.1)
    ax.set_ylabel(Y_BALANCE)
    period_axis(ax)
    return a, p


def balance_panel(bal, level, name, zoom, legend=False, dest=None):
    rows = 6
    fig, ax = frame(legend_mm=legend_mm(rows) if legend else 0.0)
    a, p = balance_axes(ax, bal, level, zoom)
    if legend:
        legend_below(fig, legend_handles(), ncol=1)
    finish(fig, name)
    csv = pd.concat([with_period(a).assign(base="all designs"), with_period(p).assign(base="designs under protection")])
    csv = csv.replace({"F — Lift + Cruise + CVT* family": "fixed-wing family with distributed propulsors", "Lift + Cruise + CVT* family": "fixed-wing family with distributed propulsors"})
    csv.to_csv(OUT / f"{name}.csv", index=False)
    return a, p


def thesis_reading_dis(dis):
    a = pick_dis(dis, "A0", "all designs")
    t = pd.read_csv(FF / "percentiles_disparity_protected_vs_all.csv").set_index("level").loc["A"]
    q = pick_dis(dis, "A0", "actively protected")
    p = a.copy()
    p["Q"] = q["Q"].to_numpy()
    p["ΔQ"] = p["Q"] - a["Q of the earliest windows"]
    p.loc[3, "ΔQ"] = float(t["ΔQ"])
    p["met"] = False
    p.loc[3, "met"] = bool(t["below band"])
    return a, p


def disparity_panel(dis, name="fig5d_disparity"):
    a, p = thesis_reading_dis(dis)
    fig, ax = frame()
    two_series(ax, a, p, "ΔQ", "ΔQ permutation low", "ΔQ permutation high", None, None, a["met"].tolist(), p["met"].tolist(), prot_band=False, bands_follow=False)
    ax.axhline(0, color=MID, linewidth=0.5, zorder=2)
    top = float(np.nanmax(pd.concat([a[["ΔQ permutation high", "ΔQ"]], p[["ΔQ"]]]).to_numpy()))
    bot = float(np.nanmin(pd.concat([a[["ΔQ permutation low", "ΔQ"]], p[["ΔQ"]]]).to_numpy()))
    pad = 0.06 * (top - bot)
    ax.set_ylim(bot - pad, top + pad)
    ax.set_ylabel("ΔQ against the two earliest periods")
    period_axis(ax)
    finish(fig, name)
    pd.concat([with_period(a).assign(base="all designs"),
               with_period(p).assign(base="designs under protection, read against the all designs baseline and range")]).to_csv(OUT / f"{name}.csv", index=False)


def fig5_legend():
    """One legend for the four panels, 190 mm wide, in two columns of three, to sit below the panels."""
    fig = plt.figure(figsize=(W_PAGE / 25.4, legend_mm(3) / 25.4))
    legend_below(fig, legend_handles(), ncol=2)
    finish(fig, "fig5_legend")


def fig5(bal, dis):
    for _, (level, name) in LEVELS.items():
        balance_panel(bal, level, name, zoom="tight" if level in ("A0", "A1t") else True)
    disparity_panel(dis)
    fig5_legend()


# ------------------------------------------------------------------------------------------------------------------ Fig 7a, 7b
def fig7(ctx, bal):
    from lib import dominant_design as dd
    f = pd.read_csv(CSV / "q7_condition1_family.csv")
    f = f[f["priority year"].between(2016, 2023)]
    yrs = f["priority year"].astype(int).to_numpy()
    sa, sp = f["F share"].to_numpy(float) * 100, f["F share in force"].to_numpy(float) * 100
    rows = 3
    fig, ax = frame(bottom=11.0, legend_mm=legend_mm(rows))
    ax.axhline(50, color=MID, linewidth=0.5, linestyle=(0, (4, 2)), zorder=2)
    d7 = 0.21          # years (1.9 mm): the two series are drawn this far right and left of the year
    ax.plot(yrs + d7, sp, zorder=4, **sty_prot())
    ax.plot(yrs - d7, sa, zorder=4.1, **sty_all())
    met = {}
    for key, share, ms, off in (("all", sa, 7.0, -d7), ("prot", sp, 9.5, d7)):
        met[key] = sorted(dd.condition1_years(pd.DataFrame({"priority year": yrs, "read": True, "above 50 %": share > 50})))
        for yr in met[key]:
            ring(ax, yr + off, share[list(yrs).index(yr)], ms)
    ax.text(yrs[0] - 0.42, 51.0, "50 %", ha="left", va="bottom", fontsize=FS, color=BLACK)
    top, iy = float(sa.max()), int(np.argmax(sa))
    ax.annotate(f"{top:.1f} %", (yrs[iy], top), xytext=(yrs[iy], 33), ha="center", va="top", fontsize=FS, color=BLACK,
                arrowprops=dict(arrowstyle="-", color=MID, lw=0.5, shrinkA=1, shrinkB=4))
    ax.set_xlim(yrs[0] - 0.5, yrs[-1] + 0.5)
    ax.set_xticks(yrs)
    ax.set_xticklabels([str(y) for y in yrs])
    ax.set_ylim(0, 75)
    ax.set_yticks([0, 20, 40, 60])
    ax.set_ylabel("Share of the family (%)")
    ax.set_xlabel("Priority year")
    hs = [Line2D([], [], **sty_all(), label="All designs"), Line2D([], [], **sty_prot(), label="Designs under protection"),
          Line2D([], [], marker="o", markersize=7.0, markerfacecolor="none", markeredgecolor=BLACK, markeredgewidth=0.8, linestyle="none",
                 label="Designs under protection, two consecutive years above 50 %")]
    legend_below(fig, hs, ncol=1)
    LOG.append("fig7a: ring = designs under protection in " + ", ".join(map(str, met["prot"])) + " (a pair of consecutive priority years above 50 %). "
               + ("The all designs series has no ring (no two consecutive years above 50 %)." if not met["all"] else
                  "CHECK: the all designs series also meets the condition in " + ", ".join(map(str, met["all"])) + "."))
    finish(fig, NAME_7A)
    f[["priority year", "F share", "F share in force"]].rename(columns={"F share": "share of the family, all designs (fraction)",
                                                                       "F share in force": "share of the family, designs under protection (fraction)"}
                                                                ).to_csv(OUT / f"{NAME_7A}.csv", index=False)
    balance_panel(bal, "family_b", NAME_7B, zoom=False, legend=True)


# ------------------------------------------------------------------------------------------------------------------ Fig S
def figS(dataset_root: Path):
    d = dataset_root / "07_results" / "72_weight_sensitivity"
    if not (d / "test2_explore_per_dimension.csv").exists() or not (d / "test2_summary.csv").exists():
        LOG.append("figS: test2_explore_per_dimension.csv or test2_summary.csv not found: not made")
        return
    t = pd.read_csv(d / "test2_explore_per_dimension.csv")
    sm = pd.read_csv(d / "test2_summary.csv").set_index("cohort")
    periods = (("2016-19", "o", "2016–2019"), ("2020-23", "s", "2020–2023"))
    w, bottom, left, right, legend_h, top = W_PAGE, 12.0, 62.0, 4.0, legend_mm(1), 3.0
    h_top, h_dim, gap = 20.0, 130.0, 6.0
    h = bottom + legend_h + h_dim + gap + h_top + top
    fig = plt.figure(figsize=(w / 25.4, h / 25.4))
    ax_d = fig.add_axes([left / w, (bottom + legend_h) / h, (w - left - right) / w, h_dim / h])
    ax_c = fig.add_axes([left / w, (bottom + legend_h + h_dim + gap) / h, (w - left - right) / w, h_top / h], sharex=ax_d)
    box(ax_c)
    box(ax_d)

    def mk(m, first):
        return dict(linestyle="none", marker=m, markersize=4.2, markerfacecolor=BLACK if first else "white", markeredgecolor=BLACK if first else DARK,
                    markeredgewidth=0.8, zorder=4)
    ek = dict(linestyle="none", marker="|", markersize=4.5, color=MID, markeredgewidth=0.9, zorder=3)
    for k, (coh, m, lab) in enumerate(periods):
        ax_c.plot([sm.loc[coh, "baseline (architecture 0): dQ"]], [1 - k + 0.09], **mk(m, k == 0))
        ax_c.vlines([sm.loc[coh, "baseline: band edge"]], 1 - k - 0.21, 1 - k - 0.05, color=MID, linewidth=0.9, zorder=3)
    ax_c.set_yticks([1, 0])
    ax_c.set_yticklabels([p[2] for p in periods])
    ax_c.set_ylim(-0.6, 1.6)
    ax_c.tick_params(axis="y", length=0)
    ax_c.tick_params(axis="x", labelbottom=False)
    n = len(t)
    y = np.arange(n)[::-1]
    for k, (coh, m, _) in enumerate(periods):
        off = 0.27 if k == 0 else -0.27
        # the lower edge of the range is a short tick just under the point (a point can lie on its own edge, and the two must not touch)
        ax_d.plot(t[f"{coh}: dQ"], y + off + 0.09, **mk(m, k == 0))
        ax_d.vlines(t[f"{coh}: band edge"], y + off - 0.21, y + off - 0.05, color=MID, linewidth=0.9, zorder=3)
    ax_d.set_yticks(y)
    missing = [x for x in t["dimension"] if x not in DIM_LABELS]
    assert not missing, f"figS: no paper label for {missing}"
    ax_d.set_yticklabels([DIM_LABELS[x] for x in t["dimension"]])
    ax_d.set_ylim(-0.7, n - 0.3)
    ax_d.set_xlabel("ΔQ inside the family, architecture weight 0")
    ax_d.tick_params(axis="y", length=0)
    for a_ in (ax_c, ax_d):
        a_.axvline(0, color=MID, linewidth=0.5, zorder=1)
    hs = [Line2D([], [], **mk("o", True), label="2016–2019"), Line2D([], [], **mk("s", False), label="2020–2023"),
          Line2D([], [], **ek, label="Lower edge of the range expected by chance")]
    legend_below(fig, hs, ncol=3)
    edge, dq = sm["baseline: band edge"], sm["baseline (architecture 0): dQ"]
    above = bool((dq > edge).all()) and bool((t["2016-19: dQ"] > t["2016-19: band edge"]).all()) and bool((t["2020-23: dQ"] > t["2020-23: band edge"]).all())
    LOG.append("figS: " + ("every point sits above the lower edge of the range expected by chance (no convergence inside the family)." if above
                           else "CHECK: some point is not above the lower edge."))
    finish(fig, NAME_S, dest=SUPP)
    t.assign(**{"figure label": t["dimension"].map(DIM_LABELS)}).to_csv(SUPP / f"{NAME_S}.csv", index=False)
    sm[["baseline (architecture 0): dQ", "baseline: band edge"]].to_csv(SUPP / f"{NAME_S}_by_period.csv")


# ------------------------------------------------------------------------------------------------------------------ Fig S2, S3
S2_NAME, S3_NAME = "S_class_mix_vs_directory", "S_directory_categories"
S2_TITLE = {"LC": "(a) Separate\nLift + Cruise", "VT": "(b) Vectored\nthrust", "WM": "(c) Multicopter", "ER": "(d) Rotorcraft",
            "HB": "(e) Hoverbike /\npersonal flying\nvehicle"}


def fig_supp_s2(ctx):
    """Fig S2: share of each directory category per period, designs of the patent dataset (solid, black, filled circle) against the entries of the
    VFS directory (dashed, dark grey, hollow square). 2024-2026: hollow grey markers, no line to 2020-2023. Same data as the builder
    viz.figures_part1.fig_class_mix_ts (viz.thesis_q4.class_mix)."""
    from viz import thesis_q4 as q4
    mix = q4.class_mix(ctx)
    wins = list(ctx.WIN_NAMES)
    order = ["LC", "VT", "WM", "ER", "HB"]
    w, left, right, bottom, top = W_PAGE, 14.0, 2.0, 19.0, 13.0
    gap, h_ax = 3.0, 50.0
    legend_h = legend_mm(2)
    h = bottom + legend_h + h_ax + top
    fig = plt.figure(figsize=(w / 25.4, h / 25.4))
    aw = (w - left - right - 4 * gap) / 5
    x = np.arange(5)
    rows = []
    for i, code in enumerate(order):
        ax = fig.add_axes([(left + i * (aw + gap)) / w, (bottom + legend_h) / h, aw / w, h_ax / h])
        box(ax)
        for src, st, name in ((q4.SRC_PATENT, "all", "patent dataset"), (q4.SRC_DIR, "dir", "directory")):
            m = mix[(mix["source"] == src) & (mix["code"] == code)].set_index("window").reindex(wins)
            v = m["share"].to_numpy(float) * 100
            dx = -0.14 if st == "all" else 0.14          # the two sources are drawn a little apart sideways so that their markers never touch
            if st == "all":
                ax.plot(x + dx, v, color=BLACK, linestyle="-", linewidth=1.0, zorder=3)
                for j in range(5):       # filled in the tested periods 2016-2019 and 2020-2023, hollow in the others (baseline, incomplete)
                    ax.plot([x[j] + dx], [v[j]], marker="o", markersize=3.4, markeredgecolor=BLACK, markeredgewidth=0.8, linestyle="none", zorder=4,
                            markerfacecolor=BLACK if j in (2, 3) else "white")
            else:
                ax.plot(x + dx, v, color=DARK, linestyle=(0, (4, 2)), linewidth=1.0, zorder=3)
                ax.plot(x + dx, v, marker="s", markersize=3.2, markerfacecolor=DARK, markeredgecolor=DARK, linestyle="none", zorder=4)
            for j in range(5):
                rows.append(dict(panel=f"S2{'abcde'[i]}", category=VFS_NAME[code], period=PERIODS[j], source=name, designs_or_entries=m["aircraft"].iloc[j]
                                 if "aircraft" in m else np.nan, period_total=m["cohort total"].iloc[j] if "cohort total" in m else np.nan,
                                 share_percent=round(float(v[j]), 2)))
        ax.set_xticks(x)
        ax.set_xticklabels(PERIODS, rotation=90, va="top")
        ax.set_xlim(-0.5, 4.5)
        ax.set_ylim(0, 75)
        ax.set_yticks([0, 25, 50, 75])
        if i:
            ax.tick_params(labelleft=False)
        else:
            ax.set_ylabel("Share of the period (%)")
        ax.set_xlabel("Period", labelpad=3)
        ax.set_title(S2_TITLE[code], fontsize=FS, loc="left", pad=3, linespacing=1.15)
    hs = [Line2D([], [], color=BLACK, marker="o", markersize=3.4, label="Designs of the patent dataset (priority year)"),
          Line2D([], [], color=DARK, marker="s", markersize=3.2, linestyle=(0, (4, 2)), label="Directory of announced aircraft (development year)"),
          Line2D([], [], marker="o", markersize=3.4, markerfacecolor="white", markeredgecolor=BLACK, markeredgewidth=0.8, linestyle="none",
                 label="Not tested: baseline periods and 2024–2026 (incomplete)")]
    legend_below(fig, hs, ncol=2)
    finish(fig, S2_NAME, dest=SUPP)
    pd.DataFrame(rows).to_csv(SUPP / f"{S2_NAME}.csv", index=False)


VFS_NAME = {"LC": "Separate Lift + Cruise", "VT": "Vectored thrust", "WM": "Multicopter", "ER": "Rotorcraft", "HB": "Hoverbike / personal flying vehicle"}


def fig_supp_s3(ctx):
    """Fig S3: the two conditions of the dominant design on the directory categories: (a) share of Vectored thrust per priority year against 50 %,
    (b) effective number of configurations per period against the range expected by chance. Same data as viz.figures_part3.fig_directory_categories."""
    from viz import figures_part3 as p3
    from viz import thesis_q7 as q7
    from viz import frames
    r = p3.analysis_iii.directory(ctx, q7._data(ctx))
    vy = p3._vt_yearly(ctx)
    win = list(ctx.WIN_NAMES)
    bal = r["balance"].set_index("window").reindex(win)
    w, left, bottom, top = W_PAGE, 14.0, 12.0, 13.0
    legend_h = legend_mm(2)
    h_ax = 55.0
    h = bottom + legend_h + h_ax + top
    fig = plt.figure(figsize=(w / 25.4, h / 25.4))
    wa, gap, rb = 108.0, 24.0, 2.0
    a1 = fig.add_axes([left / w, (bottom + legend_h) / h, wa / w, h_ax / h])
    a2 = fig.add_axes([(left + wa + gap) / w, (bottom + legend_h) / h, (w - left - wa - gap - rb) / w, h_ax / h])
    box(a1)
    box(a2)
    d = 0.2
    csv_a = []
    for base, off, label in (("in force", +d, "designs under protection"), ("all", -d, "all designs")):
        t = vy[base]
        yrs, y, rd = t["priority year"].to_numpy(), t["VT share"].to_numpy(float) * 100, t["read"].to_numpy(bool)
        prot = base == "in force"
        first = int(np.argmax(rd))
        c = DARK if prot else BLACK
        ls = (0, (4, 2)) if prot else "-"
        mk = "s" if prot else "o"
        ms = 3.2 if prot else 3.4
        a1.plot(yrs[:first + 1] + off, y[:first + 1], color=MID, linewidth=0.7, linestyle=ls, zorder=2)
        a1.plot(yrs[first:] + off, y[first:], color=c, linewidth=1.0, linestyle=ls, zorder=3)
        a1.plot((yrs + off)[~rd], y[~rd], marker=mk, markersize=ms, markerfacecolor="white", markeredgecolor=MID, markeredgewidth=0.8, linestyle="none", zorder=4)
        a1.plot((yrs + off)[rd], y[rd], marker=mk, markersize=ms, markerfacecolor="white" if prot else BLACK, markeredgecolor=c, markeredgewidth=0.8,
                linestyle="none", zorder=4.1)
        for yy, nn, sh, rr in zip(yrs, t["designs"], y, rd):
            csv_a.append(dict(panel="S3a", base=label, priority_year=int(yy), designs=int(nn), vectored_thrust_share_percent=round(float(sh), 2),
                              tested=bool(rr)))
    y0, y1 = int(vy["all"]["priority year"].iloc[0]), int(vy["all"]["priority year"].iloc[-1])
    a1.axhline(50, color=MID, linewidth=0.5, linestyle=(0, (4, 2)), zorder=1)
    a1.text(y0 - 0.4, 48.5, "50 %", ha="left", va="top", fontsize=FS, color=BLACK)
    rows = ((17, r["met_all"], "Condition met, all designs", BLACK), (6, r["met"], "Condition met, designs under protection", DARK))
    for yy, met, lab, col in rows:
        for a, b in p3._runs(met):
            a1.plot([a - 0.4, b + 0.4], [yy, yy], color=col, linewidth=2.6, solid_capstyle="butt", zorder=4)
        runs = p3._runs(met)
        if runs:
            a1.text(runs[0][0] - 0.65, yy, lab, ha="right", va="center", fontsize=FS, color=BLACK)
    a1.set_xlim(y0 - 0.5, y1 + 0.5)
    a1.set_xticks(range(y0, y1 + 1, 1))
    a1.set_xticklabels([str(y) if (y - y0) % 2 == 0 else "" for y in range(y0, y1 + 1)])
    a1.set_ylim(0, 105)
    a1.set_yticks([0, 20, 40, 60, 80, 100])
    a1.set_ylabel("Share of Vectored thrust (%)")
    a1.set_xlabel("Priority year")
    a1.set_title("(a) Share condition: share of Vectored thrust", fontsize=FS, loc="left", pad=3, linespacing=1.15)
    # (b)
    x = np.arange(5)
    lo, hi = bal["D2 permutation low"].to_numpy(float), bal["D2 permutation high"].to_numpy(float)
    v, wl, wh = bal["D2"].to_numpy(float), bal["D2 low"].to_numpy(float), bal["D2 high"].to_numpy(float)
    a2.fill_between(x, lo, hi, color=BAND, linewidth=0, zorder=1)
    a2.errorbar(x[:4], v[:4], yerr=[v[:4] - wl[:4], wh[:4] - v[:4]], fmt="none", ecolor=BLACK, elinewidth=0.5, capsize=1.4, capthick=0.5, zorder=3)
    a2.errorbar(x[4:], v[4:], yerr=[v[4:] - wl[4:], wh[4:] - v[4:]], fmt="none", ecolor=MID, elinewidth=0.5, capsize=1.4, capthick=0.5, zorder=3)
    a2.plot(x[:4], v[:4], zorder=4, **sty_all())
    a2.plot(x[4:], v[4:], marker="o", markersize=3.6, markerfacecolor="white", markeredgecolor=MID, markeredgewidth=0.8, linestyle="none", zorder=4)
    met = [bool(bal["below band"].iloc[i]) and i in (2, 3) for i in range(5)]
    for i, m in enumerate(met):
        if m:
            ring(a2, x[i], v[i], 7.0)
    a2.set_xticks(x)
    a2.set_xticklabels(PERIODS_2L, linespacing=1.1)
    a2.set_xlim(-0.5, 4.5)
    a2.set_ylim(0, float(np.nanmax(np.r_[wh, hi])) * 1.12)
    a2.set_ylabel("Effective number of configurations")
    a2.set_xlabel("Period")
    a2.set_title("(b) Concentration condition:\neffective number of\nconfigurations", fontsize=FS, loc="left", pad=3, linespacing=1.15)
    hs = [Line2D([], [], **sty_all(), label="All designs with a directory category"),
          Line2D([], [], **sty_prot(), label="Designs under protection (a)"),
          Line2D([], [], marker="o", markersize=3.6, markerfacecolor="white", markeredgecolor=MID, markeredgewidth=0.8, linestyle="none",
                 label="Under 20 designs in the year (a), or 2024–2026 (incomplete) (b): not tested"),
          mpl.patches.Patch(facecolor=BAND, edgecolor="none", label="Range expected by chance, all designs (b)"),
          ]
    if any(met):         # the ring entry only when a ring is drawn in (b)
        hs.append(Line2D([], [], marker="o", markersize=7.0, markerfacecolor="none", markeredgecolor=BLACK, markeredgewidth=0.8, linestyle="none", label="Below the range (b)"))
    legend_below(fig, hs, ncol=2)
    LOG.append("figS3: ring in (b) " + ("drawn for " + ", ".join(PERIODS[i] for i, m in enumerate(met) if m) if any(met) else "none (no period below the range)"))
    finish(fig, S3_NAME, dest=SUPP)
    pd.DataFrame(csv_a).to_csv(SUPP / f"{S3_NAME}_a_share_per_year.csv", index=False)
    out = with_period(bal.reset_index()[["window", "aircraft", "top archetype", "top share", "D2", "D2 low", "D2 high", "D2 permutation low", "D2 permutation high",
                                         "below band"]])
    out.insert(0, "panel", "S3b")
    out.to_csv(SUPP / f"{S3_NAME}_b_effective_number.csv", index=False)


# ------------------------------------------------------------------------------------------------------------------ Fig 6
TONES = [("#333333", ""), ("#808080", ""), ("#C4C4C4", ""), ("white", "/////")]      # bottom (largest in 2020-2023) to top
OTHER = ("white", "")


def fig6(ctx):
    from viz import frames, thesis_q6 as q6
    from viz import thesis_latex_part4 as p4
    pmix = q6._data(ctx)["pmix5"]
    wins = list(ctx.WIN_NAMES)
    k = len(wins)
    cols = {"SLC": ("fig6a_modal_SLC", "fig6_legend_SLC"), "TR": ("fig6b_modal_TP", "fig6_legend_TP"), "CVT": ("fig6c_modal_CVT", "fig6_legend_CVT")}
    for c, (fname, lname) in cols.items():
        m = pmix[pmix["code"] == c]
        lastw = m[m["window"] == "2020-23"].sort_values("aircraft", ascending=False)
        ordc = [kk for kk in lastw["configuration"] if not frames.cfg_outside(kk)]
        keep = ordc[:3] if len(ordc) > 4 else ordc[:4]
        frac = lambda kk: (m[m["configuration"].isin(kk)].groupby("window")["aircraft"].sum().reindex(wins).fillna(0)       # noqa: E731
                           / m.groupby("window")["class aircraft"].first().reindex(wins))
        comp = pd.DataFrame({p4.LAYOUT_NAME[kk]: frac([kk]) for kk in keep})
        rest = frac([kk for kk in m["configuration"].unique() if kk not in keep])
        if rest.sum() > 0:
            comp[p4.OTHER_NAME[c]] = rest
        ns = m.groupby("window")["class aircraft"].first().reindex(wins).to_numpy()
        fig, ax = frame(bottom=14.5)
        bottom = np.zeros(k)
        handles, rows = [], []
        for i, name in enumerate(comp.columns):
            vals = comp[name].fillna(0).to_numpy(float)
            face, hatch = OTHER if name == p4.OTHER_NAME[c] else TONES[min(i, len(TONES) - 1)]
            for xi in range(k):
                if vals[xi] <= 0:
                    continue
                inc = xi == k - 1
                ax.bar(xi, vals[xi] * 100, bottom=bottom[xi] * 100, width=0.78, facecolor=face, edgecolor=BLACK, hatch=hatch, linewidth=0.6,
                       linestyle=(0, (3, 1.6)) if inc else "-", zorder=3)
                if vals[xi] >= 0.08:
                    dark = face != "white" and int(face[1:3], 16) < 0x90
                    ax.text(xi, (bottom[xi] + vals[xi] / 2) * 100, f"{100 * vals[xi]:.0f}", ha="center", va="center", fontsize=FS,
                            color="white" if dark else BLACK, zorder=5,
                            bbox=dict(boxstyle="square,pad=0.08", fc="white", ec="none") if hatch else None)
            bottom = bottom + vals
            handles.append((name, face, hatch))
            rows.append(pd.DataFrame({"period": PERIODS, "layout": name, "share of the architecture's designs (fraction)": vals,
                                      "designs of the architecture": ns}))
        period_axis(ax, ns)
        ax.set_xlim(-0.5, k - 0.5)
        ax.set_ylim(0, 100)
        ax.set_yticks([0, 20, 40, 60, 80, 100])
        ax.set_ylabel("Share of the architecture's designs (%)")
        ax.axvline(1.5, color=MID, linewidth=0.5, linestyle=(0, (1, 1.8)), zorder=4)
        finish(fig, fname)
        pd.concat(rows).to_csv(OUT / f"{fname}.csv", index=False)
        legend_strip(lname, handles[::-1])


def legend_strip(name, handles):
    h_mm = legend_mm((len(handles) + 1) // 2)
    fig = plt.figure(figsize=(W_PANEL / 25.4, h_mm / 25.4))
    hs = [mpl.patches.Patch(facecolor=f, edgecolor=BLACK, hatch=ha, linewidth=0.6, label=n[:1].upper() + n[1:]) for n, f, ha in handles]
    fig.legend(handles=hs, loc="center", ncol=2, frameon=False, handlelength=1.6, handleheight=1.0, columnspacing=1.4, labelspacing=0.35,
               fontsize=FS, borderaxespad=0.1)
    finish(fig, name)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", nargs="*", default=None, choices=["fig4", "fig5", "fig6", "fig7", "supp"])
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    SUPP.mkdir(parents=True, exist_ok=True)
    from viz import config, thesis
    ctx = thesis.context(config.load())
    bal, dis = load_tables()
    todo = a.only or ["fig4", "fig5", "fig6", "fig7", "supp"]
    with rc():
        if "fig4" in todo:
            fig4(ctx)
        if "fig5" in todo:
            fig5(bal, dis)
        if "fig6" in todo:
            fig6(ctx)
        if "fig7" in todo:
            fig7(ctx, bal)
            figS(Path(os.environ.get("EVTOL_DATASET", REPO.parent / "eVTOL_dataset")))
        if "supp" in todo:
            fig_supp_s2(ctx)
            fig_supp_s3(ctx)
    (OUT / "log.txt").write_text(f"figures: {todo}\n" + "\n".join(LOG) + "\n", encoding="utf-8")
    print("\n".join(LOG) if LOG else "no warnings")


if __name__ == "__main__":
    main()
