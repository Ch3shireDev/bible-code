"""Rysowanie macierzy ELS w stylu ilustracji z książki Drosnina."""
from __future__ import annotations

import re

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch, Rectangle

from .els import HEBREW, Hit, Text

# kolejność kategorii — stała (slot 1 = klucz)
PALETTE = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#008300", "#6250d6", "#e34948"]
INK, MUTED, SURFACE = "#1f2328", "#8b949e", "#ffffff"


def _vis(s: str) -> str:
    """matplotlib nie ma algorytmu bidi — odwracamy czysto hebrajskie napisy."""
    return s[::-1] if any("א" <= c <= "ת" for c in s) and not any(c.isascii() and c.isalpha() for c in s) else s


def plot_matrix(text: Text, hits: list[Hit], labels: list[str], width: int, path, title: str,
                pad_rows: int = 2, pad_cols: int = 3, max_cols: int = 45, max_rows: int = 50):
    rtl = text.alphabet == HEBREW
    key = hits[0]
    c_key = key.start % width
    # współrzędne względem kolumny klucza (cylinder)
    def rc(p):
        r, c = divmod(p, width)
        return r, (c - c_key + width // 2) % width - width // 2

    cells = {}
    for n, h in enumerate(hits):
        for p in h.positions:
            cells.setdefault(rc(p), []).append(n)
    rows = [r for r, _ in cells]
    cols = [c for _, c in cells]
    r0, r1 = min(rows) - pad_rows, max(rows) + pad_rows
    c0, c1 = min(cols) - pad_cols, max(cols) + pad_cols
    if c1 - c0 + 1 > max_cols:          # przytnij wokół klucza
        c0, c1 = -max_cols // 2, max_cols // 2
    if r1 - r0 + 1 > max_rows:
        kr = [rc(p)[0] for p in key.positions]
        r0, r1 = min(kr) - pad_rows, min(kr) - pad_rows + max_rows - 1
    nr, nc = r1 - r0 + 1, c1 - c0 + 1
    fig, ax = plt.subplots(figsize=(nc * 0.3, nr * 0.3), dpi=110)
    ax.set_facecolor(SURFACE)
    for r in range(r0, r1 + 1):
        for c in range(c0, c1 + 1):
            col = (c + c_key) % width
            p = r * width + col
            if not (0 <= p < text.N):
                continue
            x = (c1 - c) if rtl else (c - c0)
            y = r1 - r
            owners = cells.get((r, c), [])
            if owners:
                ax.add_patch(Rectangle((x - .46, y - .46), .92, .92, color=PALETTE[owners[0] % 8],
                                       alpha=.9, lw=0))
                if len(owners) > 1:   # litera wspólna dla dwóch słów — obwódka
                    ax.add_patch(Rectangle((x - .46, y - .46), .92, .92, fill=False,
                                           ec=PALETTE[owners[1] % 8], lw=2.5))
            ax.text(x, y, text.letters[p], ha="center", va="center", fontsize=9,
                    color="white" if owners else MUTED, fontweight="bold" if owners else "normal",
                    family="DejaVu Sans")
    ax.set_xlim(-.6, nc - .4)
    ax.set_ylim(-.6, nr - .4)
    ax.set_aspect("equal")
    ax.axis("off")
    handles = [Patch(color=PALETTE[i % 8], label=_vis(lab)) for i, lab in enumerate(labels)]
    ax.legend(handles=handles, loc="upper left", bbox_to_anchor=(0, -.01), ncol=1,
              frameon=False, fontsize=8, labelcolor=INK)
    ax.set_title(_vis(title), fontsize=10, color=INK, loc="left")
    fig.savefig(path, facecolor=SURFACE, bbox_inches="tight", pad_inches=.15)
    plt.close(fig)


def plot_observed_vs_expected(names: list[str], observed: list[int], expected: list[float], path, title: str,
                              highlight: set[str] = frozenset()):
    """Log-log: obserwowane vs oczekiwane; szare pasmo = 95% przedział Poissona dla czystego przypadku."""
    import numpy as np
    from scipy.stats import poisson
    e = np.array(expected, float)
    o = np.array(observed, float)
    fig, ax = plt.subplots(figsize=(7.5, 6), dpi=110)
    xs = np.logspace(np.log10(max(e.min(), 0.3)), np.log10(e.max() * 1.5), 200)
    lo, hi = poisson.ppf(0.025, xs), poisson.ppf(0.975, xs)
    ax.fill_between(xs, np.maximum(lo, 0.5), hi, color="#d0d7de", alpha=.6, lw=0, label="95% przedział dla przypadku")
    ax.plot(xs, xs, color=MUTED, lw=1, ls="--", label="obserwowane = oczekiwane")
    m = (o > 0) & (e > 0.3)
    hl = np.array([n in highlight for n in names])
    ax.scatter(e[m & ~hl], o[m & ~hl], s=16, color=PALETTE[0], alpha=.45, lw=0, label="pozostałe słowa")
    ax.scatter(e[m & hl], o[m & hl], s=40, color=PALETTE[1], edgecolor=SURFACE, lw=1.5, zorder=3,
               label="klucze Drosnina")
    for n, x, y, h in zip(names, e, o, hl):
        if h and y > 0 and x > 0.3:
            ax.annotate(n, (x, y), xytext=(5, -3), textcoords="offset points", fontsize=7.5, color=INK)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("oczekiwana liczba ELS w losowym tekście (te same częstości liter)", color=INK)
    ax.set_ylabel("liczba ELS w Torze (|przeskok| ≥ 2)", color=INK)
    ax.set_title(title, fontsize=10, color=INK, loc="left")
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    ax.grid(True, color="#e6e8eb", lw=.6)
    ax.legend(frameon=False, fontsize=8, loc="upper left")
    fig.savefig(path, facecolor=SURFACE, bbox_inches="tight", pad_inches=.15)
    plt.close(fig)
