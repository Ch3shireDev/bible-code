"""Silnik ELS (Equidistant Letter Sequence) — metoda z "Kodu Biblii" Drosnina.

Tekst traktujemy jako jeden ciąg liter bez spacji i interpunkcji.
Słowo w jest "zakodowane" z przeskokiem d, jeśli istnieje pozycja p taka, że
text[p + i*d] == w[i] dla i = 0..len(w)-1. Ujemne d = czytanie wstecz.
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

import numpy as np

DATA = Path(__file__).resolve().parent.parent / "data"

HEBREW = "אבגדהוזחטיכלמנסעפצקרשת"
FINALS = str.maketrans("ךםןףץ", "כמנפצ")  # litery końcowe -> zwykłe (standard w badaniach ELS)


def normalize_hebrew(s: str) -> str:
    s = s.translate(FINALS)
    return re.sub(r"[^א-ת]", "", s)


def normalize_latin(s: str) -> str:
    return re.sub(r"[^A-Z]", "", s.upper())


@dataclass
class Text:
    name: str
    letters: str          # ciąg liter po normalizacji
    alphabet: str
    words: list[str] | None = None

    def __post_init__(self):
        self.idx = {c: i for i, c in enumerate(self.alphabet)}
        self.arr = np.frombuffer(bytes(self.idx[c] for c in self.letters), dtype=np.uint8)
        self.N = len(self.letters)
        counts = np.bincount(self.arr, minlength=len(self.alphabet))
        self.freq = counts / self.N
        self._pos = {}

    def norm(self, w: str) -> str:
        return normalize_hebrew(w) if self.alphabet == HEBREW else normalize_latin(w)

    def positions(self, letter: int) -> np.ndarray:
        if letter not in self._pos:
            self._pos[letter] = np.flatnonzero(self.arr == letter)
        return self._pos[letter]

    def shuffled(self, seed: int) -> "Text":
        """Ta sama torba liter w losowej kolejności (kontrola: tekst bez żadnego 'kodu')."""
        rng = np.random.default_rng(seed)
        perm = rng.permutation(self.arr)
        return Text(f"{self.name}-shuffle{seed}", "".join(self.alphabet[i] for i in perm), self.alphabet)

    def word_shuffled(self, seed: int) -> "Text":
        """Te same słowa w losowej kolejności (zachowuje statystykę słów, niszczy 'kod')."""
        rng = np.random.default_rng(seed)
        ws = list(self.words)
        rng.shuffle(ws)
        return Text(f"{self.name}-wordshuffle{seed}", "".join(ws), self.alphabet, ws)


def load_torah() -> Text:
    raw = (DATA / "torah_koren.txt").read_text(encoding="utf-8")
    words = [normalize_hebrew(w) for w in raw.split()]
    words = [w for w in words if w]
    return Text("Tora (Koren)", "".join(words), HEBREW, words)


def load_moby() -> Text:
    raw = (DATA / "moby_dick_mckay.txt").read_text(encoding="latin-1")
    words = [normalize_latin(w) for w in raw.split()]
    words = [w for w in words if w]
    return Text("Moby Dick", "".join(words), "ABCDEFGHIJKLMNOPQRSTUVWXYZ", words)


@dataclass(frozen=True)
class Hit:
    word: str
    start: int   # pozycja pierwszej litery (0-based)
    skip: int    # może być ujemny

    @property
    def positions(self) -> list[int]:
        return [self.start + i * self.skip for i in range(len(self.word))]

    @property
    def span(self) -> tuple[int, int]:
        p = self.positions
        return min(p), max(p)


def _els_iter(text: Text, word: str, min_skip: int = 1, max_skip: int | None = None,
              window: tuple[int, int] | None = None):
    """Generator (przeskok, tablica pozycji startowych) — bez tworzenia obiektów, oszczędnie dla pamięci.

    Przeskoki rosną: d, -d, d+1, -(d+1), ... — pierwsze trafienia mają najmniejszy |przeskok|.
    Algorytm: kotwiczymy na najrzadszej literze słowa i dla każdego przeskoku d
    kaskadowo filtrujemy kandydatów (numpy) — ok. 1 s na słowo dla pełnego zakresu.
    """
    w = text.norm(word)
    k = len(w)
    if k < 2:
        raise ValueError("słowo musi mieć >= 2 litery")
    codes = [text.idx[c] for c in w]
    N, arr = text.N, text.arr
    lo_w, hi_w = window if window else (0, N)
    lo_w, hi_w = max(lo_w, 0), min(hi_w, N)
    dmax = (hi_w - lo_w - 1) // (k - 1)
    max_skip = dmax if max_skip is None else min(max_skip, dmax)
    j = min(range(k), key=lambda i: text.freq[codes[i]])
    anchor = text.positions(codes[j])
    anchor = anchor[np.searchsorted(anchor, lo_w):np.searchsorted(anchor, hi_w)]
    order = sorted(range(k), key=lambda i: text.freq[codes[i]])[1:]
    for d in range(min_skip, max_skip + 1):
        for sd in (d, -d):
            first = anchor - j * sd
            last = first + (k - 1) * sd
            c = anchor[(np.minimum(first, last) >= lo_w) & (np.maximum(first, last) < hi_w)]
            for i in order:
                if c.size == 0:
                    break
                c = c[arr[c + (i - j) * sd] == codes[i]]
            if c.size:
                yield sd, c - j * sd


def count_els(text: Text, word: str, min_skip: int = 1, max_skip: int | None = None) -> int:
    """Liczba wystąpień ELS — bez trzymania ich w pamięci (słowa 3-literowe mają ich dziesiątki milionów)."""
    return int(sum(c.size for _, c in _els_iter(text, word, min_skip, max_skip)))


def find_els(text: Text, word: str, min_skip: int = 1, max_skip: int | None = None,
             window: tuple[int, int] | None = None, max_hits: int | None = None) -> list[Hit]:
    """Wystąpienia słowa jako ELS, |skip| w [min_skip, max_skip], w obu kierunkach.

    min_skip=1 obejmuje zwykły tekst (przeskok 1). `window=(lo, hi)` ogranicza
    wyszukiwanie do trafień, których wszystkie litery leżą w [lo, hi).
    `max_hits` — zatrzymaj się po tylu trafieniach (to będą te o najmniejszym |przeskoku|).
    """
    w = text.norm(word)
    hits: list[Hit] = []
    for sd, starts in _els_iter(text, word, min_skip, max_skip, window):
        hits.extend(Hit(w, int(a), sd) for a in starts)
        if max_hits is not None and len(hits) >= max_hits:
            return hits[:max_hits]
    return hits


def find_els_array(text: Text, word: str, min_skip: int = 1, max_skip: int | None = None) -> np.ndarray:
    """Pozycje wszystkich liter wszystkich ELS jako tablica (n_trafień × długość słowa), int32."""
    k = len(text.norm(word))
    parts = [(starts[:, None] + sd * np.arange(k)[None, :]).astype(np.int32)
             for sd, starts in _els_iter(text, word, min_skip, max_skip)]
    return np.concatenate(parts) if parts else np.zeros((0, k), np.int32)


def find_els_in_cells(text: Text, word: str, cells: np.ndarray) -> list[Hit]:
    """Wszystkie ELS słowa (dowolny przeskok, oba kierunki), których WSZYSTKIE litery
    leżą w zbiorze pozycji `cells` — czyli są widoczne na wyciętym fragmencie macierzy.

    Para (pierwsza litera, druga litera) wyznacza przeskok; resztę sprawdzamy maską.
    """
    w = text.norm(word)
    k = len(w)
    codes = [text.idx[c] for c in w]
    cells = np.unique(cells)
    cells = cells[(cells >= 0) & (cells < text.N)]
    inside = np.zeros(text.N, dtype=bool)
    inside[cells] = True
    lett = text.arr[cells]
    P0 = cells[lett == codes[0]]
    P1 = cells[lett == codes[1]]
    if P0.size == 0 or P1.size == 0:
        return []
    S = np.repeat(P0, P1.size)
    D = np.tile(P1, P0.size) - S
    m = D != 0
    S, D = S[m], D[m]
    for i in range(2, k):
        q = S + i * D
        ok = (q >= 0) & (q < text.N)
        S, D, q = S[ok], D[ok], q[ok]
        ok = inside[q] & (text.arr[q] == codes[i])
        S, D = S[ok], D[ok]
        if S.size == 0:
            return []
    return [Hit(w, int(s), int(d)) for s, d in zip(S, D)]


def picture_cells(key: "Hit", width: int, margin_rows: int = 12, half_cols: int = 20) -> np.ndarray:
    """Pozycje liter na 'obrazku' wokół klucza: wiersze klucza ± margin, kolumny ± half_cols."""
    lo, hi = key.span
    r0, r1 = lo // width - margin_rows, hi // width + margin_rows
    c_key = key.start % width
    hc = min(half_cols, width // 2)
    dc = np.arange(-hc, hc + 1)
    cols = (c_key + dc) % width
    rows = np.arange(r0, r1 + 1)
    return (rows[:, None] * width + cols[None, :]).ravel()


def expected_count(text: Text, word: str, max_skip: int | None = None, min_skip: int = 1) -> float:
    """Oczekiwana liczba trafień ELS w tekście losowym o tych samych częstościach liter."""
    w = text.norm(word)
    k = len(w)
    p = float(np.prod([text.freq[text.idx[c]] for c in w]))
    dmax = (text.N - 1) // (k - 1)
    max_skip = dmax if max_skip is None else min(max_skip, dmax)
    d = np.arange(min_skip, max_skip + 1)
    starts = np.maximum(text.N - (k - 1) * d, 0)
    return float(2 * starts.sum() * p)  # 2 = oba kierunki


# ---------------------------------------------------------------- macierze (cylinder)

def cyl_dist(a: int, b: int, width: int) -> float:
    """Odległość euklidesowa między literami w tablicy o szerokości `width` (tekst zawinięty)."""
    ra, ca = divmod(a, width)
    rb, cb = divmod(b, width)
    dc = abs(ca - cb)
    dc = min(dc, width - dc)
    return float(np.hypot(ra - rb, dc))


def hit_distance(h1: Hit, h2: Hit, width: int) -> float:
    return min(cyl_dist(a, b, width) for a in h1.positions for b in h2.positions)


def cluster_box(hits: list[Hit], width: int) -> tuple[int, int]:
    """Wymiary (wiersze, kolumny) najmniejszego prostokąta w tablicy, który obejmuje wszystkie litery."""
    pos = [p for h in hits for p in h.positions]
    rows = [p // width for p in pos]
    cols = sorted(p % width for p in pos)
    # najmniejszy łuk na cylindrze obejmujący wszystkie kolumny
    gaps = [(cols[(i + 1) % len(cols)] - cols[i]) % width for i in range(len(cols))]
    colspan = width - max(gaps) + 1 if len(cols) > 1 else 1
    return max(rows) - min(rows) + 1, colspan


def render_matrix(text: Text, hits: list[Hit], width: int, pad: int = 3, rtl: bool = True,
                  max_cols: int = 40) -> str:
    """Tablica tekstowa z zaznaczonymi trafieniami (litery trafień w [ ], reszta małą kropką)."""
    pos = {p: h for h in hits for p in h.positions}
    rows = [p // width for p in pos]
    r0, r1 = min(rows) - pad, max(rows) + pad
    c_all = [p % width for p in pos]
    c0 = max(min(c_all) - pad, 0)
    c1 = min(max(c_all) + pad, width - 1)
    if c1 - c0 + 1 > max_cols:
        c1 = c0 + max_cols - 1
    marks = {}
    for n, h in enumerate(hits):
        for p in h.positions:
            marks[p] = "ABCDEFGHIJ"[n % 10]
    lines = []
    for r in range(max(r0, 0), min(r1, (text.N - 1) // width) + 1):
        cells = []
        for c in range(c0, c1 + 1):
            p = r * width + c
            if p >= text.N:
                cells.append("  ")
                continue
            ch = text.letters[p]
            cells.append((ch + marks[p]) if p in marks else (ch + " "))
        if rtl:
            cells.reverse()
        lines.append(" ".join(cells))
    return "\n".join(lines)


def locate(text: Text, pos: int) -> str:
    """Zamienia pozycję litery na (księga, przybliżone miejsce) — dla Tory."""
    if text.alphabet != HEBREW:
        return f"litera {pos}"
    books = [("Rodzaju", 78064), ("Wyjścia", 63529), ("Kapłańska", 44790),
             ("Liczb", 63530), ("Powtórzonego Prawa", 54892)]
    acc = 0
    for name, n in books:
        if pos < acc + n:
            return f"Księga {name}, {100 * (pos - acc) / n:.0f}% księgi"
        acc += n
    return "?"


def load_neviim() -> Text:
    """Kontrola: Joz, Sdz, 1-2 Sm, 1-2 Krl, Iz (Sefaria, „Tanach with Text Only”) przycięte do 304 805 liter."""
    raw = (DATA / "neviim_control.txt").read_text(encoding="utf-8")
    words = [normalize_hebrew(w) for w in raw.split()]
    words = [w for w in words if w]
    letters = "".join(words)[:304805]
    return Text("Prorocy (Newiim)", letters, HEBREW, words)
