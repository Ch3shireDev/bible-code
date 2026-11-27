"""Odtworzenie rewelacji Drosnina w Torze: każde słowo-klucz + słowa powiązane w jednej macierzy."""
import json
import sys
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from biblecode.analysis import analyze_claim  # noqa: E402
from biblecode.claims import CLAIMS  # noqa: E402
from biblecode.els import expected_count, load_torah, locate  # noqa: E402
from biblecode.report import fmt  # noqa: E402
from biblecode.plot import plot_matrix  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "results"
T = None


def init():
    global T
    T = load_torah()


def run(claim):
    n_keys, best = analyze_claim(T, claim.key, list(claim.related), max_key_hits=200)
    res = {"id": claim.id, "n_key": n_keys, "expected_key": expected_count(T, claim.key)}
    if best is None:
        return res
    res.update(key_start=best.key_hit.start, key_skip=best.key_hit.skip, width=best.width,
               where=locate(T, best.key_hit.start), score=best.score,
               terms=[{"term": t.term, "skip": t.hit.skip if t.hit else None,
                       "start": t.hit.start if t.hit else None, "area": t.area,
                       "n_in_window": t.n_in_window} for t in best.terms])
    hits = [best.key_hit] + [t.hit for t in best.terms if t.hit]
    labels = [f"{claim.key} — {claim.key_pl} (przeskok {best.key_hit.skip})"] + [
        f"{t.term} — {claim.related[t.term]} (przeskok {t.hit.skip})" for t in best.terms if t.hit]
    plot_matrix(T, hits, labels, best.width, OUT / "img" / f"claim_{claim.id}.png",
                f"{claim.title} — macierz o szerokości {best.width}")
    return res


if __name__ == "__main__":
    (OUT / "img").mkdir(parents=True, exist_ok=True)
    with Pool(min(len(CLAIMS), 12), initializer=init) as pool:
        results = pool.map(run, CLAIMS)
    (OUT / "claims.json").write_text(json.dumps(results, ensure_ascii=False, indent=1))

    md = ["# 2. Rewelacje Drosnina — odtworzenie w Torze (Koren, 304 805 liter)\n",
          "Dla każdego słowa-klucza szukamy wszystkich ELS (dowolny przeskok, oba kierunki), "
          "spośród nich (do 200 o najmniejszym przeskoku) wybieramy ten, przy którym słowa powiązane "
          "leżą najciaśniej. Tablica ma szerokość = |przeskok klucza|; słowa powiązane szukamy "
          "z dowolnym przeskokiem w wycinku 41 kolumn × (klucz ± 12 wierszy). "
          "**Pole** = liczba liter w najmniejszym prostokącie obejmującym klucz i dane słowo.\n",
          "| Rewelacja | Klucz | Trafień ELS w Torze | Oczekiwane w losowym tekście | Wybrany przeskok | Miejsce | Słowa powiązane (przeskok, pole) |",
          "|---|---|---:|---:|---:|---|---|"]
    by_id = {r["id"]: r for r in results}
    for c in CLAIMS:
        r = by_id[c.id]
        rel = "; ".join(f"{t['term']} = {c.related[t['term']]} ({t['skip']}, {t['area']})" if t["skip"]
                        else f"~~{t['term']}~~ = {c.related[t['term']]} (brak)" for t in r.get("terms", []))
        md.append(f"| {c.title} | {c.key} ({c.key_pl}) | {fmt(r['n_key'])} | {fmt(r['expected_key'])} | "
                  f"{r.get('key_skip', '—')} | {r.get('where', '—')} | {rel} |")
    md.append("\n## Macierze\n")
    for c in CLAIMS:
        if "key_skip" in by_id[c.id]:
            extra = f" **Zapowiedź: {c.outcome}**" if c.prediction else ""
            md.append(f"### {c.title}\n{extra}\n\n![{c.id}](img/claim_{c.id}.png)\n")
    (OUT / "02_rewelacje.md").write_text("\n".join(md))
    print("ok", len(results))
