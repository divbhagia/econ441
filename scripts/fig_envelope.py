"""Figures for the envelope-theorem lecture (content/slides/slides21.qmd).

All use the deck's example: profit pi(L, w) = 12 sqrt(L) - w L, with the
output price set to 1 so that w is the real wage (the 12 makes whole-number
wages give round answers). The curve for wage w peaks at L* = 36/w^2 with
pi* = 36/w; eliminating w, the peaks lie on pi = 6 sqrt(L).

  assets/fig/labor-demand.svg the optimal choice as a function of the
                              parameter, L*(w) = 36/w^2
  assets/fig/profit-wage.svg  a wage rise from 3 to 4, split into the
                              direct effect (same L = 4, profit 12 -> 8) and
                              the indirect effect (the firm re-chooses
                              L = 2.25, profit 8 -> 9)
  assets/fig/envelope.svg     profit curves for w = 3, 4, 5, each with a
                              dotted horizontal tangent at its peak, and the
                              maximum-value function through the peaks (after
                              the TikZ figure in older-version/lectures/
                              Lecture11/Slides11.tex)

Run from the project root:  python3 scripts/fig_envelope.py
"""
import pathlib, subprocess

import matplotlib
matplotlib.use("svg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager, patheffects

# Same faces as the slides (assets/slides.scss): Lato for text, and a Computer
# Modern look for symbols, like the MathJax equations. Lato ships with TeX
# Live, so take it from the TeX tree; text is saved as paths, so the SVGs do
# not need the font at view time.
_lato = subprocess.run(["kpsewhich", "Lato-Regular.ttf"], capture_output=True,
                       text=True).stdout.strip()
for _f in pathlib.Path(_lato).parent.glob("Lato-*.ttf"):
    font_manager.fontManager.addfont(str(_f))

INK, MAROON, GRAY = "#393a3b", "#912040", "#6b6b6b"
# Sizes are chosen for the width each figure is shown at in the deck, so that
# its text comes out close to the slides' body text (34px): a 5.5in canvas
# shown 620-640px wide is about 1.6px per point.
TEXT, MATH = 18, 21
plt.rcParams.update({
    "font.family": "Lato", "mathtext.fontset": "cm",
    "svg.fonttype": "path", "font.size": TEXT, "axes.labelsize": MATH,
    "axes.edgecolor": INK, "axes.labelcolor": INK, "axes.linewidth": 1.1,
    "xtick.color": INK, "ytick.color": INK,
    "svg.hashsalt": "envelope",  # stable ids, so reruns give identical files
})
GUIDE = dict(color=GRAY, lw=1.0, ls=(0, (3, 3)), zorder=1)


def profit(L, w):
    return 12 * np.sqrt(L) - w * L


def finish(fig, ax, name, ylabel, xlabel="$L$", ylabelsize=MATH):
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel, fontsize=ylabelsize)
    # Computer Modern is drawn much lighter than the slides' MathJax font, so
    # give every symbol a hairline outline in its own color.
    for t in fig.findobj(matplotlib.text.Text):
        if "$" in t.get_text():
            t.set_path_effects([patheffects.withStroke(
                linewidth=0.55, foreground=t.get_color())])
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    fig.tight_layout(pad=0.4)
    fig.savefig(f"assets/fig/{name}.svg", metadata={"Date": None})
    plt.close(fig)


# ---------------------------------------------------------------------------
# labor-demand.svg
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(5.5, 4.3))
X0, X1, Y1 = 2, 8.5, 9.5
w = np.linspace(X0, X1, 400)
ax.plot(w, 36 / w**2, color=INK, lw=2.2)
for wi in (3, 4, 6):
    Li = 36 / wi**2
    ax.plot([wi, wi], [0, Li], **GUIDE)
    ax.plot([X0, wi], [Li, Li], **GUIDE)
    ax.plot(wi, Li, "o", color=MAROON, ms=8, zorder=5)
ax.text(3.5, 6.6, r"$L^{\!*}(w) = 36/w^2$", color=INK, ha="left", va="center",
        fontsize=MATH)
ax.set_xlim(X0, X1)
ax.set_ylim(0, Y1)
ax.set_xticks([3, 4, 6])
ax.set_yticks([1, 2.25, 4])
ax.set_yticklabels(["1", "2.25", "4"])
finish(fig, ax, "labor-demand", r"$L^{\!*}$", xlabel="$w$")

# ---------------------------------------------------------------------------
# profit-wage.svg. Axes are zoomed in on the two peaks.
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(5.5, 4.3))
X0, X1, Y0, Y1 = 0.5, 8.5, 6, 12.7
L = np.linspace(X0, X1, 400)
for w, (lx, ly) in ((3, (6.0, 11.55)), (4, (5.45, 6.5))):
    ax.plot(L, profit(L, w), color=INK, lw=2.2)
    ax.text(lx, ly, f"$w = {w}$", color=INK, ha="left", va="bottom",
            fontsize=MATH)

old, same_L, new = (4.0, 12.0), (4.0, 8.0), (2.25, 9.0)
for (x, y) in (old, same_L, new):   # guide lines to the axes
    ax.plot([x, x], [Y0, y], **GUIDE)
    ax.plot([X0, x], [y, y], **GUIDE)

arrow = dict(arrowstyle="-|>", color=MAROON, lw=2.6, mutation_scale=20,
             shrinkA=6, shrinkB=6)
ax.annotate("", xy=same_L, xytext=old, arrowprops=arrow, zorder=4)
ax.annotate("", xy=new, xytext=same_L, arrowprops=arrow, zorder=4)
ax.text(4.25, 10.1, "direct\neffect", color=MAROON, ha="left", va="center",
        linespacing=1.15, fontsize=TEXT - 1)
ax.text((old[0] + new[0]) / 2, 7.6, "indirect\neffect", color=MAROON,
        ha="center", va="top", linespacing=1.15, fontsize=TEXT - 1)
for pt in (old, same_L, new):
    ax.plot(*pt, "o", color=INK, ms=8, zorder=5)

ax.set_xlim(X0, X1)
ax.set_ylim(Y0, Y1)
ax.set_xticks([2.25, 4])
ax.set_xticklabels(["2.25", "4"])
ax.set_yticks([8, 9, 12])
finish(fig, ax, "profit-wage", "profit", ylabelsize=TEXT)

# ---------------------------------------------------------------------------
# envelope.svg
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(5.6, 4.3))
L = np.linspace(0, 16, 600)
for w, (lx, ly) in ((3, (12.6, 6.9)), (4, (8.3, 3.7)), (5, (5.55, 1.0))):
    ax.plot(L, profit(L, w), color=INK, lw=2.2)
    ax.text(lx, ly, f"$w = {w}$", color=INK, ha="left", va="center",
            fontsize=MATH)
    Ls, Vs = 36 / w**2, 36 / w
    # horizontal tangent at the peak: the curve is flat there
    ax.plot([Ls - 1.4, Ls + 1.4], [Vs, Vs], color=MAROON, lw=2.0,
            ls=(0, (1, 1.6)), zorder=4)
    ax.plot([Ls], [Vs], "o", color=MAROON, ms=8, zorder=5)

# Maximum-value function through the peaks, from w = 5.8 to w = 2.64.
Lv = np.linspace(36 / 5.8**2, 36 / 2.64**2, 100)
ax.plot(Lv, 6 * np.sqrt(Lv), color=MAROON, lw=2.8, ls=(0, (5, 2.5)))
ax.text(5.6, 13.5, r"$\pi^{\!*}(w)$", color=MAROON, ha="left", va="center",
        fontsize=MATH + 1)

ax.set_xlim(0, 16.4)
ax.set_ylim(0, 14.6)
ax.set_xticks([0, 4, 8, 12, 16])
ax.set_yticks([0, 3, 6, 9, 12])
finish(fig, ax, "envelope", r"$\pi(L, w)$")
