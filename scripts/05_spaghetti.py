"""Bonus: czy Tora objawia, że Latający Potwór Spaghetti jest jedynym Bogiem?

Metoda Drosnina w czystej postaci: bierzemy werset (Pwt 4,35)
    "יהוה הוא האלהים אין עוד מלבדו" — "Pan jest Bogiem, nie ma innego poza Nim"
i szukamy takiej szerokości tablicy, przy której obok niego ułożą się ELS-y
"ספגטי" (spaghetti), "מפלצת" (potwór) i "מעופפת" (latająca). Szerokość jest
dowolna — tak jak u Drosnina, który dobierał ją, aż obrazek "zagrał".
"""
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from biblecode.els import Hit, count_els, expected_count, find_els, find_els_array, load_torah, locate, normalize_hebrew  # noqa: E402
from biblecode.plot import plot_matrix  # noqa: E402
from biblecode.report import fmt  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "results"
VERSE = "יהוה הוא האלהים אין עוד מלבדו"
TERMS = {"ספגטי": "spaghetti", "מפלצת": "potwór", "מעופפת": "latająca"}
EXTRA = {"פסטפרי": "pastafari", "קציצות": "klopsiki", "פיראטים": "piraci", "אטריות": "makaron",
         "הספגטי": "(to) spaghetti", "פסטה אל": "pasta [to] Bóg"}
GOD = {"אין עוד מלבדו": "nie ma innego poza Nim", "יהוה הוא האלהים": "Pan jest Bogiem",
       "יהוה אחד": "Pan jest jeden", "אל אחד": "jeden Bóg"}
MARGIN_R, MARGIN_C = 10, 14
MAX_W = 60000

T = None
HITS = None
ANCHORS = None


def init():
    global T, HITS, ANCHORS
    T = load_torah()
    v = T.letters.find(normalize_hebrew(VERSE))
    ANCHORS = [("verse", v + np.arange(len(normalize_hebrew(VERSE))))] + \
              [(f"spaghetti{i}", np.array(h.positions)) for i, h in enumerate(find_els(T, "ספגטי"))]
    HITS = {w: find_els_array(T, w) for w in [*TERMS, *GOD]}


def best_in_window(P, rmin, rmax, cmin, cmax, width, c0, vr, VC):
    R = P // width
    C = (P % width - c0 + width // 2) % width - width // 2
    ok = (R.min(1) >= rmin) & (R.max(1) <= rmax) & (C.min(1) >= cmin) & (C.max(1) <= cmax)
    if not ok.any():
        return None
    Rk, Ck = R[ok], C[ok]
    area = (np.maximum(Rk.max(1), vr.max()) - np.minimum(Rk.min(1), vr.min()) + 1) * \
           (np.maximum(Ck.max(1), VC.max()) - np.minimum(Ck.min(1), VC.min()) + 1)
    i = int(np.argmin(area))
    return int(np.flatnonzero(ok)[i]), int(area[i])


def box_for(anchor, width):
    """Okno wokół kotwicy; w nim muszą się zmieścić: spaghetti, potwór, latająca i jakieś 'Bóg jest jeden'."""
    name, vp = anchor
    vr, vc = vp // width, vp % width
    c0 = vc[0]
    VC = (vc - c0 + width // 2) % width - width // 2
    if VC.max() - VC.min() > 2 * MARGIN_C or vr.max() - vr.min() > 40:
        return None                      # kotwica nie jest zwartym kształtem przy tej szerokości
    win = (vr.min() - MARGIN_R, vr.max() + MARGIN_R, VC.min() - MARGIN_C, VC.max() + MARGIN_C)
    out = {}
    for term in TERMS:
        if name.startswith("spaghetti") and term == "ספגטי":
            continue
        b = best_in_window(HITS[term], *win, width, c0, vr, VC)
        if b is None:
            return None
        out[term] = b
    gods = {g: best_in_window(HITS[g], *win, width, c0, vr, VC) for g in GOD if not
            (name == "verse" and g in VERSE)}
    gods = {g: b for g, b in gods.items() if b}
    if name != "verse":
        if not gods:
            return None
        g = min(gods, key=lambda g: gods[g][1])
        out[g] = gods[g]
    return out


LOOSE_REL = {"מפלצת": "potwór", "מעופפת": "latająca", "יהוה אחד": "Pan jest jeden", "אל אחד": "jeden Bóg",
             "אין עוד מלבדו": "nie ma innego poza Nim", "הוא האלהים": "On jest Bogiem", "פסטה": "pasta",
             "קציצות": "klopsiki"}


def loose_job(args):
    """Etap 2 — reguły Drosnina: klucz 'ספגטי' w pionie (szerokość = przeskok / n, n ≤ 200),
    słowa powiązane z dowolnym przeskokiem w wycinku ±15 wierszy / ±25 kolumn."""
    from biblecode.analysis import analyze_key_hit
    i, n = args
    h = find_els(T, "ספגטי")[i]
    if abs(h.skip) % n or abs(h.skip) // n < 10:
        return None
    r = analyze_key_hit(T, h, list(LOOSE_REL), margin_rows=15, half_cols=25, width=abs(h.skip) // n)
    found = [t for t in r.terms if t.hit]
    return i, n, r.width, [(t.term, t.hit.start, t.hit.skip, t.area) for t in found]


def scan(ws):
    res = []
    for w in ws:
        for a in ANCHORS:
            b = box_for(a, w)
            if b:
                res.append((w, a[0], b))
    return res


if __name__ == "__main__":
    (OUT / "img").mkdir(parents=True, exist_ok=True)
    init()
    t = T
    chunks = np.array_split(np.arange(30, MAX_W), 96)
    with Pool(12, initializer=init) as pool:
        found = [x for part in pool.map(scan, chunks) for x in part]
    md = ["# 5. Bonus: Latający Potwór Spaghetti jest jedynym Bogiem\n",
          "Hebrajski: **מפלצת הספגטי המעופפת** (Latający Potwór Spaghetti). Najpierw — czy te słowa w ogóle "
          "są „zakodowane” w Torze (ELS, |przeskok| ≥ 2):\n",
          "| Słowo | Znaczenie | W Torze | Oczekiwane |", "|---|---|---:|---:|"]
    for w, pl in {**TERMS, **EXTRA, "מפלצת הספגטי": "potwór spaghetti"}.items():
        md.append(f"| {w} | {pl} | {count_els(t, w, min_skip=2)} | {fmt(expected_count(t, w, min_skip=2))} |")
    md.append(f"\nCała fraza „מפלצת הספגטי המעופפת” jako jeden ELS — oczywiście nie (oczekiwane "
              f"{expected_count(t, 'מפלצת הספגטי המעופפת'):.1e}). Ale Drosnin też nigdy nie znajdował całych zdań; "
              "znajdował słowa *blisko siebie*. Więc robimy dokładnie to samo.\n")
    md.append("Sprawdzamy wszystkie szerokości tablicy od 30 do "
              f"{fmt(MAX_W)} i dwa rodzaje kotwic: (1) werset Pwt 4,35 **{VERSE}** — „Pan jest Bogiem, nie ma "
              "innego poza Nim”, (2) każde z ELS-ów „ספגטי”. W oknie "
              f"±{MARGIN_R} wierszy / ±{MARGIN_C} kolumn wokół kotwicy muszą się w całości zmieścić: ספגטי (spaghetti), "
              "מפלצת (potwór), מעופפת (latająca) oraz — przy kotwicy-spaghetti — jedno z haseł „jedynego Boga”: "
              + ", ".join(f"{g} ({pl})" for g, pl in GOD.items()) + ".\n")
    md.append(f"**Liczba układów (szerokość × kotwica) spełniających warunek: {len(found)}.**\n")
    if found:
        found.sort(key=lambda x: sum(np.log10(a) for _, a in x[2].values()) / len(x[2]))
        w, aname, b = found[0]
        all_h = {term: find_els(t, term) for term in [*TERMS, *GOD]}
        anchor_pos = dict(ANCHORS)[aname]
        if aname == "verse":
            ah = Hit(normalize_hebrew(VERSE), int(anchor_pos[0]), 1)
            alabel = f"{VERSE} — Pan jest Bogiem, nie ma innego poza Nim (Pwt 4,35)"
        else:
            ah = Hit("ספגטי", int(anchor_pos[0]), int(anchor_pos[1] - anchor_pos[0]))
            alabel = f"ספגטי — spaghetti (przeskok {ah.skip})"
        hits = [ah] + [all_h[term][i] for term, (i, _) in b.items()]
        meaning = {**TERMS, **GOD}
        labels = [alabel] + [f"{term} — {meaning[term]} (przeskok {all_h[term][i].skip})" for term, (i, _) in b.items()]
        plot_matrix(t, hits, labels, w, OUT / "img" / "spaghetti.png",
                    f"Latający Potwór Spaghetti jest jedynym Bogiem — Tora, szerokość {w}",
                    pad_rows=1, pad_cols=2, max_cols=60)
        md.append("| Szerokość | Kotwica | Słowa (pole prostokąta) |")
        md.append("|---:|---|---|")
        for w2, a2, b2 in found[:20]:
            md.append(f"| {w2} | {a2} | " + "; ".join(f"{k}: {v[1]}" for k, v in b2.items()) + " |")
        md.append(f"\n![FSM](img/spaghetti.png)\n")
    # ---------------- etap 2: reguły Drosnina
    with Pool(12, initializer=init) as pool:
        loose = [x for x in pool.map(loose_job, [(i, n) for i in range(len(find_els(t, "ספגטי")))
                                                 for n in range(1, 201)]) if x]
    with_monster = [x for x in loose if any(term == "מפלצת" for term, *_ in x[3])]
    md.append("## Etap 2: reguły Drosnina\n")
    md.append(f"Luzujemy jak Drosnin: klucz „ספגטי” (każde z jego {len(find_els(t, 'ספגטי'))} wystąpień) stoi pionowo "
              "w tablicy o szerokości = przeskok / n dla n = 1…200, a słowa powiązane szukamy z dowolnym przeskokiem "
              "w wycinku ±15 wierszy / ±25 kolumn. Hasła: " + ", ".join(f"{k} ({v})" for k, v in LOOSE_REL.items()) +
              f".\n\nSprawdzonych układów: {len(loose)}; z „potworem” obok spaghetti: **{len(with_monster)}**.\n")
    def rank(x):
        terms = {term for term, *_ in x[3]}
        god = len(terms & {"יהוה אחד", "אל אחד", "אין עוד מלבדו", "הוא האלהים"})
        return (-god, sum(np.log10(a) for *_, a in x[3]) / len(x[3]))
    with_monster.sort(key=rank)
    md.append("| ספגטי nr | n | Szerokość | Słowa obok (pole prostokąta) |")
    md.append("|---:|---:|---:|---|")
    for i, n, w, terms in with_monster:
        md.append(f"| {i} | {n} | {w} | " + "; ".join(f"{term} = {LOOSE_REL[term]}: {a}" for term, _, _, a in terms) + " |")
    if with_monster:
        i, n, w, terms = with_monster[0]
        key = find_els(t, "ספגטי")[i]
        keep = [x for x in terms if x[0] in ("מפלצת", "יהוה אחד", "אל אחד", "אין עוד מלבדו", "הוא האלהים")]
        hits = [key] + [Hit(normalize_hebrew(term), st, sk) for term, st, sk, _ in keep]
        labels = [f"ספגטי — spaghetti (przeskok {key.skip})"] + [
            f"{term} — {LOOSE_REL[term]} (przeskok {sk})" for term, st, sk, _ in keep]
        plot_matrix(t, hits, labels, w, OUT / "img" / "spaghetti.png",
                    f"Tora: spaghetti · potwór · Pan jest jeden — szerokość {w}", pad_rows=1, pad_cols=2,
                    max_cols=55, max_rows=70)
        md.append(f"\n![Latający Potwór Spaghetti](img/spaghetti.png)\n")
        md.append(f"Najlepszy układ: ספגטי nr {i} (przeskok {key.skip}, początek: {locate(t, key.start)}), szerokość {w}. "
                  "Spaghetti, potwór, „Pan jest jeden” i „jeden Bóg” w jednym kadrze. "
                  + ("„יהוה אחד” to tu zwykły tekst — końcówka *Szema Israel* (Pwt 6,4): „Słuchaj, Izraelu, "
                     "Pan jest naszym Bogiem, Pan jest jeden”. ")
                  * any(term == "יהוה אחד" and st == t.letters.find(normalize_hebrew("שמע ישראל יהוה אלהינו יהוה אחד")) + 18
                        for term, st, _, _ in keep)
                  + "„Latającej” (מעופפת) nie ma — "
                  "ale Drosnin w takiej sytuacji po prostu brał inne słowo; np. dwuliterowe „עף” (leci) występuje "
                  "w tym jednym wycinku tablicy ponad 3 tysiące razy.\n")
    (OUT / "05_spaghetti.md").write_text("\n".join(md))
    print("ok", len(found), found[:3])
