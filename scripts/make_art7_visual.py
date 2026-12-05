#!/usr/bin/env python3
"""
Generate the Art. 7 MiCA "redline" visual for the marketing audit sample.

Side-by-side comparison of a non-compliant crypto marketing post against a
compliant rewrite, with inline annotations pointing at each infringed
provision.

Every regulatory citation in this chart was verified against the consolidated
text of Regulation (EU) 2023/1114 (CELEX:32023R1114):

  Art. 7(1)(a)  marketing communications are clearly identifiable as such
  Art. 7(1)(b)  information is fair, clear and not misleading
  Art. 7(1)(c)  consistent with the crypto-asset white paper
  Art. 7(1)(d)  must state a white paper has been published + website address,
                telephone number and email address of the offeror
  Art. 7(1)(e)  mandatory statutory disclaimer statement
  Art. 7(2)     no marketing communications prior to publication of the WP
  Art. 8(3)     competent authorities shall NOT require prior approval

Regenerate with:

    python3 scripts/make_art7_visual.py

Output: examples/assets/art7_redline_visual.png  (300 DPI, white background so
it renders correctly in both GitHub light and dark themes)

Note: DejaVu Sans has no emoji coverage, so status marks are drawn as vector
shapes rather than glyphs. This keeps the output identical on every machine.
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Polygon, Rectangle
from PIL import Image

OUT = os.path.join(os.path.dirname(__file__), "..", "examples", "assets")
os.makedirs(OUT, exist_ok=True)

# Palette — same family used across the portfolio repos.
RED = "#E53E3E"
RED_BG = "#FFF5F5"
GREEN = "#38A169"
GREEN_BG = "#F0FFF4"
DARK = "#1F2328"
GREY = "#6E7781"
LIGHT_GREY = "#D0D7DE"

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})

# --------------------------------------------------------------------------
# Content
# --------------------------------------------------------------------------
DRAFT_LINES = [
    "Earn a GUARANTEED 12% APY!",
    "Zero risk. Fully APPROVED by",
    "CNMV under MiCA.",
]

# (needle, article, explanation) — needle must appear verbatim in a draft line
DRAFT_FLAGS = [
    ("GUARANTEED", "Art. 7(1)(b)", "Guaranteed return = misleading claim"),
    ("Zero risk.", "Art. 7(1)(b)", "Contradicts the mandatory risk warnings"),
    ("APPROVED by", "Art. 8(3)", "Title II is notified, never approved"),
]

REWRITE_LINES = [
    "Variable network rewards",
    "(est. 12% APR, not guaranteed).",
    "Capital at risk.",
    "White Paper notified to the CNMV",
    "(Art. 8 MiCA).",
]


# --------------------------------------------------------------------------
# Vector helpers (no emoji dependency)
# --------------------------------------------------------------------------
def draw_cross(ax, cx, cy, r, color, lw=3.2, z=9):
    """A crisp ✕ mark."""
    d = r * 0.7071
    ax.plot([cx - d, cx + d], [cy - d, cy + d], color=color, lw=lw,
            solid_capstyle="round", zorder=z)
    ax.plot([cx - d, cx + d], [cy + d, cy - d], color=color, lw=lw,
            solid_capstyle="round", zorder=z)


def draw_tick(ax, cx, cy, r, color, lw=3.2, z=9):
    """A crisp ✓ mark."""
    ax.plot([cx - r * 0.75, cx - r * 0.1, cx + r * 0.85],
            [cy + r * 0.05, cy - r * 0.6, cy + r * 0.75],
            color=color, lw=lw, solid_capstyle="round",
            solid_joinstyle="round", zorder=z)


def draw_warning(ax, cx, cy, r, color, z=9):
    """A warning triangle with an exclamation bar."""
    tri = Polygon([[cx, cy + r], [cx - r * 0.92, cy - r * 0.72],
                   [cx + r * 0.92, cy - r * 0.72]],
                  closed=True, facecolor=color, edgecolor="none", zorder=z)
    ax.add_patch(tri)
    ax.plot([cx, cx], [cy + r * 0.42, cy - r * 0.18], color="white", lw=2.4,
            solid_capstyle="round", zorder=z + 1)
    ax.plot([cx], [cy - r * 0.42], marker="o", ms=3.2, color="white",
            zorder=z + 1)


# --------------------------------------------------------------------------
# Layout primitives
# --------------------------------------------------------------------------
def card(ax, x, y, w, h, face, edge):
    ax.add_patch(FancyBboxPatch(
        (x, y), w, h, boxstyle="round,pad=0.0,rounding_size=0.32",
        linewidth=2.2, facecolor=face, edgecolor=edge, zorder=2))


def tweet_chrome(ax, x, y, w, h, edge, badge_text):
    """Fake profile row: avatar, display name, handle, badge."""
    cy = y + h - 0.46
    ax.add_patch(Circle((x + 0.52, cy), 0.22, facecolor=edge,
                        edgecolor="none", zorder=3))
    ax.text(x + 0.52, cy, "S", color="white", fontsize=10, fontweight="bold",
            ha="center", va="center", zorder=4)
    ax.text(x + 0.88, cy + 0.09, "SuperToken", color=DARK, fontsize=11,
            fontweight="bold", ha="left", va="center", zorder=4)
    ax.text(x + 0.88, cy - 0.20, "@supertoken  ·  2h", color=GREY, fontsize=8.2,
            ha="left", va="center", zorder=4)

    bw = 0.155 * len(badge_text) + 0.42
    ax.add_patch(FancyBboxPatch((x + w - bw - 0.16, cy - 0.17), bw, 0.34,
                                boxstyle="round,pad=0.02,rounding_size=0.1",
                                facecolor=edge, edgecolor="none", zorder=5))
    ax.text(x + w - bw / 2 - 0.16, cy, badge_text, color="white", fontsize=7.8,
            fontweight="bold", ha="center", va="center", zorder=6)

    ax.text(x + 0.52, y + 0.30, "Reposts 88        Likes 1.2K", color=GREY,
            fontsize=8.0, ha="left", va="center", zorder=4)


# --------------------------------------------------------------------------
# Main
# --------------------------------------------------------------------------
def build():
    fig = plt.figure(figsize=(13.4, 8.2))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 13.4)
    ax.set_ylim(0, 8.2)
    ax.axis("off")
    fig.patch.set_facecolor("white")

    # ---- Header -----------------------------------------------------------
    ax.text(6.7, 8.02, "Article 7 MiCA — Marketing Communications Audit (Title II)",
            color=DARK, fontsize=17, fontweight="bold", ha="center", va="center")
    ax.text(6.7, 7.60,
            "Regulation (EU) 2023/1114  ·  one commercial claim, two drafts",
            color=GREY, fontsize=10.2, ha="center", va="center", style="italic")

    # ---- Panel titles -----------------------------------------------------
    draw_cross(ax, 1.05, 7.04, 0.13, RED, lw=3.0)
    ax.text(1.32, 7.03, "NON-COMPLIANT DRAFT", color=RED, fontsize=13.5,
            fontweight="bold", ha="left", va="center")
    draw_tick(ax, 7.62, 7.03, 0.14, GREEN, lw=3.0)
    ax.text(7.92, 7.03, "COMPLIANT REWRITE", color=GREEN, fontsize=13.5,
            fontweight="bold", ha="left", va="center")

    # ======================================================================
    # LEFT PANEL — non-compliant
    # ======================================================================
    lx, ly, lw_, lh = 0.30, 2.55, 6.05, 4.10
    card(ax, lx, ly, lw_, lh, RED_BG, RED)
    tweet_chrome(ax, lx, ly, lw_, lh, RED, "4 VIOLATIONS")

    # draft copy
    left_text_x = lx + 0.34
    y0 = ly + lh - 1.32
    lines = []
    for i, line in enumerate(DRAFT_LINES):
        lines.append((line, ax.text(left_text_x, y0 - i * 0.44, line,
                                    color=DARK, fontsize=12.6, ha="left",
                                    va="center", zorder=4)))
    fig.canvas.draw()
    rend = fig.canvas.get_renderer()
    inv = ax.transData.inverted()

    def fragment_bbox(tobj, needle):
        full = tobj.get_text()
        if needle not in full:
            return None
        i = full.index(needle)
        bb = tobj.get_window_extent(rend)
        (dx0, dy0) = inv.transform((bb.x0, bb.y0))
        (dx1, dy1) = inv.transform((bb.x1, bb.y1))
        span = dx1 - dx0
        f0 = i / max(len(full), 1)
        f1 = (i + len(needle)) / max(len(full), 1)
        return (dx0 + span * f0, dy0, dx0 + span * f1, dy1)

    # annotation column (right side of left panel)
    ann_x = lx + 3.36
    ann_rows = [ly + 2.62, ly + 1.94, ly + 1.26]

    for idx, (needle, art, expl) in enumerate(DRAFT_FLAGS):
        target = None
        for full, tobj in lines:
            if needle in full:
                target = (tobj, needle)
                break
        if target is None:
            continue
        bb = fragment_bbox(*target)
        if bb is None:
            continue
        # underline + strike
        ax.plot([bb[0], bb[2]], [bb[1] - 0.035, bb[1] - 0.035], color=RED,
                lw=2.6, solid_capstyle="round", zorder=6)
        ax.plot([bb[0], bb[2]], [(bb[1] + bb[3]) / 2] * 2, color=RED, lw=1.2,
                alpha=0.7, ls=(0, (3, 2)), zorder=6)
        # annotation
        yr = ann_rows[idx]
        ax.annotate(art, xy=((bb[0] + bb[2]) / 2, bb[1] - 0.10),
                    xytext=(ann_x, yr), color=RED, fontsize=9.6,
                    fontweight="bold", ha="left", va="center",
                    arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.1,
                                    shrinkA=1, shrinkB=2,
                                    connectionstyle="arc3,rad=-0.20"),
                    zorder=7)
        ax.text(ann_x, yr - 0.22, expl, color=RED, fontsize=7.4, ha="left",
                va="center", style="italic", zorder=7)

    # missing-disclaimer block
    blk_y = ly + 0.62
    draw_cross(ax, lx + 0.42, blk_y + 0.30, 0.085, RED, lw=2.4)
    ax.text(lx + 0.60, blk_y + 0.30,
            "Art. 7(1)(e)  statutory disclaimer NOT present",
            color=RED, fontsize=8.8, fontweight="bold", ha="left", va="center",
            zorder=7)
    draw_cross(ax, lx + 0.42, blk_y + 0.02, 0.085, RED, lw=2.4)
    ax.text(lx + 0.60, blk_y + 0.02,
            "Art. 7(1)(d)  website · phone · email NOT present",
            color=RED, fontsize=8.8, fontweight="bold", ha="left", va="center",
            zorder=7)

    # ======================================================================
    # RIGHT PANEL — compliant
    # ======================================================================
    rx, ry, rw_, rh = 7.05, 2.55, 6.05, 4.10
    card(ax, rx, ry, rw_, rh, GREEN_BG, GREEN)
    tweet_chrome(ax, rx, ry, rw_, rh, GREEN, "PASSED")

    right_text_x = rx + 0.34
    ry0 = ry + rh - 1.32
    for i, line in enumerate(REWRITE_LINES):
        ax.text(right_text_x, ry0 - i * 0.42, line, color=DARK, fontsize=11.6,
                ha="left", va="center", zorder=4)

    # approval seal
    ax.text(rx + rw_ / 2, ry + 1.42, "APPROVED\nART. 7 GATE PASSED",
            color=GREEN, fontsize=14, fontweight="bold", ha="center",
            va="center", rotation=-11, alpha=0.26, zorder=3, linespacing=1.2)

    chk_y = ry + 0.62
    draw_tick(ax, rx + 0.44, chk_y + 0.30, 0.09, GREEN, lw=2.4)
    ax.text(rx + 0.62, chk_y + 0.30,
            "Art. 7(1)(b)  variable APR + explicit capital-at-risk warning",
            color=GREEN, fontsize=8.8, fontweight="bold", ha="left",
            va="center", zorder=7)
    draw_tick(ax, rx + 0.44, chk_y + 0.02, 0.09, GREEN, lw=2.4)
    ax.text(rx + 0.62, chk_y + 0.02,
            "Art. 8(3)  says “notified”, never “approved”",
            color=GREEN, fontsize=8.8, fontweight="bold", ha="left",
            va="center", zorder=7)

    # ---- Footer strip -----------------------------------------------------
    fy = 1.30
    ax.add_patch(FancyBboxPatch((0.30, fy), 12.80, 1.00,
                                boxstyle="round,pad=0.0,rounding_size=0.14",
                                facecolor=DARK, edgecolor="none", zorder=2))
    draw_tick(ax, 0.75, fy + 0.66, 0.11, "#4ADE80", lw=2.8)
    ax.text(1.00, fy + 0.66,
            "MANDATORY ART. 7(1)(e) DISCLAIMER INCLUDED  ·  "
            "PRE-PUBLICATION T+0 CHECK PASSED (Art. 7(2))",
            color="white", fontsize=10.2, fontweight="bold", ha="left",
            va="center", zorder=3)
    ax.text(1.00, fy + 0.30,
            "White paper link, telephone number and email address present "
            "(Art. 7(1)(d))  ·  campaign archived for CNMV / ESMA inspection",
            color="#C9D1D9", fontsize=8.4, ha="left", va="center", zorder=3)

    # ---- Divider ----------------------------------------------------------
    ax.plot([6.70, 6.70], [fy + 1.10, 7.25], color=LIGHT_GREY, lw=1.3,
            ls=(0, (4, 4)), zorder=1)

    # ---- Bottom notes -----------------------------------------------------
    ax.text(6.7, 0.88,
            "Illustrative sample — fictional issuer and token. Not legal advice; "
            "see README for scope and disclaimers.",
            color=GREY, fontsize=8.0, ha="center", va="center", style="italic")
    ax.text(6.7, 0.60,
            "Source: Regulation (EU) 2023/1114 (MiCA) — Art. 7(1)(a)–(e), "
            "Art. 7(2), Art. 8(3).",
            color=GREY, fontsize=8.0, ha="center", va="center")

    tmp = os.path.join(OUT, "_art7_tmp.png")
    fig.savefig(tmp, dpi=300, facecolor="white")
    plt.close(fig)

    img = Image.open(tmp).convert("RGB")
    final = os.path.join(OUT, "art7_redline_visual.png")
    img.save(final, dpi=(300, 300), optimize=True)
    os.remove(tmp)

    print(f"written: {final}")
    print(f"size:    {img.size[0]}x{img.size[1]} px @ 300 dpi")


if __name__ == "__main__":
    build()
