"""Wyzwanie Drosnina: "Kiedy krytycy znajdą w Moby Dicku zaszyfrowaną wiadomość o zamachu
na premiera, uwierzę im" (Newsweek, 9.06.1997). Brendan McKay znalazł ich kilkanaście.
Tu weryfikujemy jego pozycje i dokładamy słowa powiązane tą samą procedurą co dla Tory.
"""
import sys
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from biblecode.analysis import analyze_key_hit_best_width  # noqa: E402
from biblecode.els import Hit, count_els, expected_count, load_moby  # noqa: E402
from biblecode.plot import plot_matrix  # noqa: E402
from biblecode.report import fmt  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "results"

# (klucz, start wg McKaya (1-based, tylko litery), przeskok, opis, słowa powiązane)
MCKAY = [
    ("IGANDHI", 13258, 102857, "Indira Gandhi, premier Indii, zastrzelona 1984", ["SHOT", "KILLED", "DIE", "BODYGUARD"]),
    ("MOAWAD", 44533, 90073, "René Moawad, prezydent Libanu, zabity bombą 1989", ["BOMB", "KILLED", "DIE", "LEBANON"]),
    ("TROTSKY", 836052, -61095, "Lew Trocki, zabity czekanem w Meksyku 1940", ["MEXICO", "AXE", "KILLED", "DIE"]),
    ("MLKING", 234760, -26026, "Martin Luther King, zastrzelony 1968", ["SHOT", "KILLED", "MEMPHIS", "DIE"]),
    ("DOLLFUSS", 787845, 19000, "Engelbert Dollfuss, kanclerz Austrii, zastrzelony 1934", ["SHOT", "KILLED", "NAZI", "DIE"]),
    ("SSIRHAN", 4547, 127000, "Sirhan Sirhan, zabójca Roberta Kennedy'ego", ["KENNEDY", "SHOT", "GUN", "KILLED"]),
    ("KENNEDY", 93063, 13798, "John F. Kennedy, zastrzelony w Dallas 1963", ["SHOT", "HEAD", "DALLAS", "OSWALD", "DIE"]),
    ("LINCOLN", 642829, -1450, "Abraham Lincoln, zastrzelony 1865", ["SHOT", "KILLED", "BOOTH", "DEAD"]),
    ("RABIN", 327517, -4, "Icchak Rabin, zastrzelony 1995", ["AMIR", "SHOT", "KILLED", "ISRAEL", "DEAD"]),
    ("LADYDIANA", 70577, 37310, "Księżna Diana, zginęła w wypadku 1997", ["DODI", "PARIS", "CAR", "DIE", "CRASH"]),
    ("MDROSNIN", 812846, -25936, "Michael Drosnin, autor „Kodu Biblii”", ["LIAR", "HOAX", "FOOL", "BOOK", "CODE"]),
]
T = None


def init():
    global T
    T = load_moby()


def run(item):
    key, start1, skip, desc, rel = item
    h = Hit(key, start1 - 1, skip)
    ok = "".join(T.letters[p] for p in h.positions) == key
    r = analyze_key_hit_best_width(T, h, rel)
    hits = [h] + [x.hit for x in r.terms if x.hit]
    labels = [f"{key} (przeskok {skip})"] + [f"{x.term} (przeskok {x.hit.skip})" for x in r.terms if x.hit]
    plot_matrix(T, hits, labels, r.width, OUT / "img" / f"moby_{key.lower()}.png",
                f"Moby Dick: {desc} — szerokość {r.width}")
    n_all = count_els(T, key)
    return key, ok, desc, r.width, [(x.term, x.hit.skip if x.hit else None, x.area) for x in r.terms], \
        n_all, expected_count(T, key)


if __name__ == "__main__":
    (OUT / "img").mkdir(parents=True, exist_ok=True)
    with Pool(min(len(MCKAY), 12), initializer=init) as pool:
        res = pool.map(run, MCKAY)
    t = load_moby()
    md = ["# 4. Moby Dick przepowiada zamachy\n",
          f"Tekst: wersja Moby Dicka użyta przez McKaya w 1997 r. ({fmt(t.N)} liter A–Z). "
          "Drosnin w Newsweeku: *„Kiedy krytycy znajdą w Moby Dicku zaszyfrowaną wiadomość o zamachu na premiera, "
          "uwierzę im”*. Pozycje kluczy pochodzą z tabeli McKaya; nasz kod sprawdza je litera po literze, "
          "a słowa powiązane dobiera ta sama procedura co dla Tory (szerokość tablicy = przeskok / n).\n",
          "| Klucz | Kto | Zweryfikowano | Wszystkich ELS klucza w Moby Dicku | Oczekiwane | Szerokość | Słowa powiązane (przeskok, pole) |",
          "|---|---|---|---:|---:|---:|---|"]
    for key, ok, desc, w, terms, n_all, e in res:
        rel = "; ".join(f"{a} ({s}, {ar})" if s else f"~~{a}~~" for a, s, ar in terms)
        md.append(f"| {key} | {desc} | {'✅' if ok else '❌'} | {n_all} | {fmt(e)} | {w} | {rel} |")
    md.append("\n## Macierze\n")
    for key, ok, desc, *_ in res:
        md.append(f"### {desc}\n\n![{key}](img/moby_{key.lower()}.png)\n")
    (OUT / "04_moby_dick.md").write_text("\n".join(md))
    print("ok")
