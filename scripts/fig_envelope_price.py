"""Figures for the opening example of Lecture 22 (content/slides/slides22.qmd).

Profit f(q; p) = p q - q^2/8, with the price p as the parameter. The optimum is
q* = 4p, and the maximum value function is V(p) = 2p^2.

  assets/fig/envelope-price.svg        left: f(q; p) against q for p = 2, 5, 8,
                                       peaks (8, 8), (20, 50), (32, 128); right:
                                       V(p) = 2p^2 with the same three points
                                       and its tangent at p = 5
  assets/fig/envelope-price-lines.svg  the same, but on the right the profit
                                       lines with q held fixed at 8, 20, 32,
                                       f = q p - q^2/8, each tangent to V(p)
                                       at the price where that q is optimal

  assets/fig/price-mc-4.svg            price 4 against marginal cost q/4, with
                                       profit (32) shaded
  assets/fig/price-mc-6.svg            the price rises from 4 to 6: direct
                                       effect (strip, 2 x 16 = 32) and indirect
                                       effect (triangle, 8 x 2 / 2 = 8)
  assets/fig/price-mc-5.svg            the price rises from 4 to 5: direct 16,
                                       indirect 2 (same axes as the last two)

The two envelope files share one layout, so on the slides the lines simply appear.
Same look as scripts/fig_envelope.py. Run from the project root:
  python3 scripts/fig_envelope_price.py
"""
import pathlib, subprocess

import matplotlib
matplotlib.use("svg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager

_lato = subprocess.run(["kpsewhich", "Lato-Regular.ttf"], capture_output=True,
                       text=True).stdout.strip()
for _f in pathlib.Path(_lato).parent.glob("Lato-*.ttf"):
    font_manager.fontManager.addfont(str(_f))

INK, MAROON, GRAY = "#393a3b", "#912040", "#6b6b6b"
# Sized to match the body text of the PDF deck (scripts/build_slides_pdf.py),
# which is 11.96pt Lato with 11.5pt XCharter maths. The figure is placed at
# width=1100 of reveal's 1280px canvas, i.e. 1100/1280 of the 503.9pt-wide PDF
# page = 433pt, so one point of its 8.8in (633.6pt) canvas prints at 0.684pt:
# TEXT = 11.96 / 0.684 = 17.5. Computer Modern has a smaller x-height than
# XCharter (0.43 against 0.47 em), so MATH is set a little larger, 18.5.
# On the web deck this comes out slightly smaller than the 34px body text.
TEXT, MATH = 17.5, 18.5
plt.rcParams.update({
    "font.family": "Lato", "mathtext.fontset": "cm",
    "svg.fonttype": "path", "font.size": TEXT, "axes.labelsize": MATH,
    "axes.edgecolor": INK, "axes.labelcolor": INK, "axes.linewidth": 1.1,
    "xtick.color": INK, "ytick.color": INK,
    "svg.hashsalt": "envelope-price",  # stable ids, so reruns give identical files
})
GUIDE = dict(color=GRAY, lw=1.0, ls=(0, (3, 3)), zorder=1)
# Prices well apart (2, 5, 8) and tangents drawn across the whole panel:
# neighbouring tangents to V = 2p^2 cross halfway between their prices, only
# (half the spacing)^2 * 2 below the curve, so close prices such as 3, 4, 5
# leave all three lying on top of it.
PRICES = (2, 5, 8)
MID = 5                # the price whose tangent is drawn on its own
Y1 = 148


def profit(q, p):
    return p * q - q**2 / 8


def draw(name, lines):
    # lines=False: one tangent to V, at p = MID, with its slope pointed out.
    # lines=True: the fixed-q profit lines for all three prices (the middle one
    # is that same tangent).
    # Wide and low, so V(p) is not so steep that the tangents crowd it.
    fig, (left, right) = plt.subplots(1, 2, figsize=(8.8, 3.5))

    # Left: profit against q, one curve per price.
    q = np.linspace(0, 64, 800)
    for p, (lx, ly) in zip(PRICES, ((8.8, 18.0), (33.5, 40.0), (47.5, 112.0))):
        f = profit(q, p)
        left.plot(q[f > -5], f[f > -5], color=INK, lw=2.2)
        left.text(lx, ly, f"$p = {p}$", color=INK, ha="left", va="center",
                  fontsize=MATH)
        qs, vs = 4 * p, 2 * p**2
        left.plot([qs - 4.8, qs + 4.8], [vs, vs], color=MAROON, lw=2.0,
                  ls=(0, (1, 1.6)), zorder=4)
        left.plot([qs, qs], [0, vs], **GUIDE)
        left.plot([0, qs], [vs, vs], **GUIDE)
        left.plot(qs, vs, "o", color=MAROON, ms=8, zorder=5)
    left.set_xlim(0, 64)
    left.set_xticks([0, 8, 20, 32, 48, 64])
    left.set_xlabel("$q$")
    left.set_ylabel("$f(q; p)$")

    # Right: the maximum value function and its tangent(s), which are the
    # fixed-q profit lines.
    X1 = 9
    p = np.linspace(0, X1, 400)
    right.plot(p, 2 * p**2, color=INK, lw=2.6)
    for pi in PRICES:
        qs, vs = 4 * pi, 2 * pi**2
        right.plot([pi, pi], [0, vs], **GUIDE)
        right.plot([0, pi], [vs, vs], **GUIDE)
        if lines or pi == MID:
            pl = np.linspace(0, X1, 50)
            right.plot(pl, profit(qs, pl), color=MAROON, lw=2.0,
                       ls=(0, (4, 2)), zorder=3)
        if lines:
            right.text(pi - 0.25, vs + 4, f"$q = {qs}$", color=MAROON,
                       ha="right", va="bottom", fontsize=MATH)
        right.plot(pi, vs, "o", color=MAROON, ms=8, zorder=5)
    if not lines:
        right.annotate(f"slope\n$= V'({MID})$", xy=(6.5, profit(4 * MID, 6.5)),
                       xytext=(6.5, 25), color=MAROON, ha="center",
                       va="center", fontsize=TEXT, linespacing=1.15,
                       arrowprops=dict(arrowstyle="-|>", color=MAROON, lw=1.6,
                                       mutation_scale=14, shrinkA=4,
                                       shrinkB=3))
    right.set_xlim(0, X1)
    right.set_xticks([0, *PRICES])
    right.set_xlabel("$p$")
    right.set_ylabel("$V(p)$")

    for ax in (left, right):
        ax.set_ylim(0, Y1)
        ax.set_yticks([2 * pi**2 for pi in PRICES])
        for side in ("top", "right"):
            ax.spines[side].set_visible(False)
    # Fixed margins rather than tight_layout, so both files put the axes in
    # exactly the same place and the lines simply appear on the slides.
    fig.subplots_adjust(left=0.1, right=0.985, bottom=0.2, top=0.97,
                        wspace=0.28)
    fig.savefig(f"assets/fig/{name}.svg", metadata={"Date": None})
    plt.close(fig)


draw("envelope-price", lines=False)
draw("envelope-price-lines", lines=True)


# Shown at width=620 beside text, so 1pt of the 5.5in canvas prints at 0.616pt
# in the PDF deck; same target sizes as above.
MC_TEXT, MC_MATH = 19.4, 20.5


def draw_mc(new=None):
    P0, Q0 = 4, 16
    LIGHT, TINT, SHADE = "#f2e4e8", "#d99aab", "#c4c5c6"
    fig, ax = plt.subplots(figsize=(5.5, 4.1))
    ax.fill([0, Q0, 0], [0, P0, P0], color=LIGHT, lw=0)
    if new:
        q1 = 4 * new
        ax.fill([0, Q0, Q0, 0], [P0, P0, new, new], color=TINT, lw=0)
        ax.fill([Q0, Q0, q1], [P0, new, new], color=SHADE, lw=0)
        ax.plot([Q0, Q0], [0, new], **GUIDE)
        ax.plot([q1, q1], [0, new], **GUIDE)
    else:
        ax.plot([Q0, Q0], [0, P0], **GUIDE)
    q = np.linspace(0, 29, 50)
    ax.plot(q, q / 4, color=INK, lw=2.4)
    for pr in (P0, new) if new else (P0,):
        ax.axhline(pr, color=MAROON, lw=2.2)
        ax.plot(4 * pr, pr, "o", color=MAROON, ms=8, zorder=5)
    ax.text(28.7, P0 - 0.15, "$p = 4$", color=MAROON, ha="right", va="top",
            fontsize=MC_MATH)
    if new:
        ax.text(28.7 if new == 5 else 0.7, new + 0.1, f"$p = {new}$",
                color=MAROON, ha="right" if new == 5 else "left", va="bottom",
                fontsize=MC_MATH)
    ax.text(25.6, 6.6, "$MC$", color=INK, ha="right", va="bottom",
            fontsize=MC_MATH)
    if new:
        ax.text(8, (P0 + new) / 2, "direct", color=INK, ha="center",
                va="center", fontsize=MC_TEXT)
        tip, at = {6: ((18, 5.6), (12.5, 6.65)), 5: ((17, 4.75), (12, 5.9))}[new]
        ax.annotate("indirect", xy=tip, xytext=at, color=INK,
                    ha="center", va="center", fontsize=MC_TEXT,
                    arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.6,
                                    mutation_scale=14, shrinkA=2, shrinkB=0))
    else:
        ax.annotate("", xy=(5, P0), xytext=(5, 5 / 4),
                    arrowprops=dict(arrowstyle="<|-|>", color=INK, lw=1.6,
                                    mutation_scale=14, shrinkA=0, shrinkB=0))
        ax.annotate("$p - MC$", xy=(5.2, 2.7), xytext=(5, 5.2), color=INK,
                    ha="left", va="center", fontsize=MC_MATH,
                    arrowprops=dict(arrowstyle="-", color=GRAY, lw=1.0,
                                    shrinkA=2, shrinkB=0))
    ax.set_xlim(0, 29)
    ax.set_ylim(0, 7.2)
    ax.set_xticks([0, Q0] + ([q1] if new else []))
    ax.set_yticks([P0] + ([new] if new else []))
    ax.tick_params(labelsize=MC_TEXT)
    ax.set_xlabel("$q$", fontsize=MC_MATH)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    fig.subplots_adjust(left=0.09, right=0.985, bottom=0.19, top=0.985)
    fig.savefig(f"assets/fig/price-mc-{new or P0}.svg", metadata={"Date": None})
    plt.close(fig)


for new in (None, 6, 5):
    draw_mc(new)
