"""Procedura Drosnina, zautomatyzowana.

1. Szukamy słowa-klucza (np. "יצחק רבין") jako ELS z dowolnym przeskokiem.
2. Tekst układamy w tablicę o szerokości wiersza = |przeskok| klucza, więc klucz
   staje się pionową kolumną liter.
3. W okolicy szukamy słów "powiązanych" (dowolny przeskok, w tym zwykły tekst)
   i mierzymy, jak ciasno leżą — pole najmniejszego prostokąta obejmującego klucz
   i słowo powiązane (mniej = "bardziej niesamowite").
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np

from .els import Hit, Text, count_els, find_els, find_els_in_cells, picture_cells


def box_areas(key: Hit, hits: list[Hit], width: int) -> np.ndarray:
    """Pole prostokąta (wiersze x kolumny) obejmującego klucz i każde z trafień; tablica zawinięta w cylinder."""
    if not hits:
        return np.array([])
    kp = np.array(key.positions)
    kr, kc = kp // width, kp % width
    c0 = kc[0]
    starts = np.array([h.start for h in hits])
    skips = np.array([h.skip for h in hits])
    k = len(hits[0].word)
    P = starts[:, None] + skips[:, None] * np.arange(k)[None, :]
    R = P // width
    C = (P % width - c0 + width // 2) % width - width // 2   # kolumna względem klucza
    KC = (kc - c0 + width // 2) % width - width // 2
    rmin = np.minimum(R.min(1), kr.min())
    rmax = np.maximum(R.max(1), kr.max())
    cmin = np.minimum(C.min(1), KC.min())
    cmax = np.maximum(C.max(1), KC.max())
    return (rmax - rmin + 1) * (cmax - cmin + 1)


@dataclass
class TermResult:
    term: str
    hit: Hit | None
    area: int | None          # pole prostokąta klucz+termin
    n_in_window: int


@dataclass
class ClaimResult:
    key_hit: Hit
    width: int
    terms: list[TermResult] = field(default_factory=list)

    @property
    def score(self) -> float:
        """Średni log10 pola po terminach (brak terminu = kara jak cała tablica)."""
        vals = [np.log10(t.area) if t.area else 8.0 for t in self.terms]
        return float(np.mean(vals)) if vals else 0.0


def analyze_key_hit(text: Text, key: Hit, related: list[str], margin_rows: int = 12,
                    half_cols: int = 20, width: int | None = None) -> ClaimResult:
    w = width or abs(key.skip)
    cells = picture_cells(key, w, margin_rows, half_cols)
    res = ClaimResult(key, w)
    for term in related:
        hits = find_els_in_cells(text, term, cells)
        areas = box_areas(key, hits, w)
        if len(areas):
            i = int(np.argmin(areas))
            res.terms.append(TermResult(term, hits[i], int(areas[i]), len(hits)))
        else:
            res.terms.append(TermResult(term, None, None, 0))
    return res


def analyze_claim(text: Text, key: str, related: list[str], max_key_hits: int = 25,
                  key_max_skip: int | None = None, **kw) -> tuple[int, ClaimResult | None]:
    """Zwraca liczbę wszystkich trafień klucza i najlepszy (najciaśniejszy) układ z terminami powiązanymi.

    Tak jak Drosnin: spośród wszystkich wystąpień klucza wybieramy to, które "najlepiej wygląda".
    Przy bardzo częstych kluczach bierzemy `max_key_hits` z najmniejszym przeskokiem.
    """
    n_keys = count_els(text, key, max_skip=key_max_skip)
    keys = find_els(text, key, min_skip=2, max_skip=key_max_skip, max_hits=max_key_hits)
    best = None
    for kh in keys:
        r = analyze_key_hit(text, kh, related, **kw)
        if best is None or r.score < best.score:
            best = r
    return n_keys, best


def candidate_widths(skip: int, max_n: int = 3) -> list[int]:
    """Szerokości tablicy, przy których klucz jest pionową (lub prawie pionową) linią — jak u Drosnina."""
    s = abs(skip)
    ws = {s // n for n in range(1, max_n + 1) if s % n == 0 and s // n >= 8}
    if s < 40:                          # krótki przeskok: klucz leży w poziomie, szerokość dowolna
        ws |= set(range(10, 400, 3))
    return sorted(ws)


def analyze_key_hit_best_width(text: Text, key: Hit, related: list[str], **kw) -> ClaimResult:
    best = None
    for w in candidate_widths(key.skip):
        r = analyze_key_hit(text, key, related, width=w, **kw)
        if best is None or r.score < best.score:
            best = r
    return best
