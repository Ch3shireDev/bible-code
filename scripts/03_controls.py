"""Kontrole, których Drosnin nigdy nie zrobił.

A. Liczba wystąpień ELS w Torze vs. oczekiwana dla losowego tekstu o tych samych częstościach liter.
B. "Żyjący premierzy": słowa o zabójstwie wokół nazwisk premierów Izraela, których nikt nie zabił.
C. Ta sama procedura na 10 Torach z potasowanymi literami i 10 z potasowanymi słowami.
"""
import json
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from biblecode.analysis import analyze_claim  # noqa: E402
from biblecode.claims import CLAIMS, FAMOUS, PM_CONTROL_TERMS, PRIME_MINISTERS  # noqa: E402
from biblecode.els import count_els, expected_count, load_neviim, load_torah, locate  # noqa: E402
from biblecode.plot import plot_matrix, plot_observed_vs_expected  # noqa: E402
from biblecode.report import fmt  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "results"
N_CTRL = 25
_T = None
_cache = {}


def text_for(kind, seed):
    global _T
    if _T is None:
        _T = load_torah()
    if kind == "torah":
        return _T
    if kind == "neviim":
        if "nev" not in _cache:
            _cache.clear()
            _cache["nev"] = load_neviim()
        return _cache["nev"]
    if (kind, seed) not in _cache:
        _cache.clear()
        _cache[(kind, seed)] = _T.shuffled(seed) if kind == "letters" else _T.word_shuffled(seed)
    return _cache[(kind, seed)]


def count_job(term):
    t = text_for("torah", 0)
    return term, count_els(t, term, min_skip=2), expected_count(t, term, min_skip=2)


def pm_job(item):
    surname, full = item
    t = text_for("torah", 0)
    n_keys, best = analyze_claim(t, surname, list(PM_CONTROL_TERMS), max_key_hits=200)
    if best is None:
        return surname, n_keys, None, None
    return surname, n_keys, best.score, {
        "key": [best.key_hit.start, best.key_hit.skip], "where": locate(t, best.key_hit.start),
        "terms": [[x.term, x.hit.start, x.hit.skip, x.area] if x.hit else [x.term, None, None, None]
                  for x in best.terms]}


def shuffle_job(args):
    claim, kind, seed = args
    t = text_for(kind, seed)
    n_keys, best = analyze_claim(t, claim.key, list(claim.related), max_key_hits=200)
    return claim.id, kind, seed, n_keys, (best.score if best else None)


SURNAMES = {  # nazwisko (jak Drosnin używał "כנדי") -> pełne imię i nazwisko
    "רבין": "יצחק רבין", "בן גוריון": "דוד בן גוריון", "שרת": "משה שרת", "אשכול": "לוי אשכול",
    "מאיר": "גולדה מאיר", "בגין": "מנחם בגין", "שמיר": "יצחק שמיר", "פרס": "שמעון פרס",
    "נתניהו": "בנימין נתניהו", "ברק": "אהוד ברק", "שרון": "אריאל שרון", "אולמרט": "אהוד אולמרט",
    "בנט": "נפתלי בנט", "לפיד": "יאיר לפיד",
}

if __name__ == "__main__":
    (OUT / "img").mkdir(parents=True, exist_ok=True)
    T = load_torah()
    terms = sorted({c.key for c in CLAIMS} | {r for c in CLAIMS for r in c.related} | set(FAMOUS)
                   | set(PRIME_MINISTERS))
    with Pool(12) as pool:
        counts = pool.map(count_job, terms)
        pms = pool.map(pm_job, list(SURNAMES.items()))
        jobs = [(c, kind, s) for c in CLAIMS for kind in ("letters", "words") for s in range(N_CTRL)]
        shuf = pool.map(shuffle_job, jobs, chunksize=1)
        torah_scores = pool.map(shuffle_job, [(c, "torah", 0) for c in CLAIMS])
        nev_scores = pool.map(shuffle_job, [(c, "neviim", 0) for c in CLAIMS])

    json.dump({"counts": counts, "pms": pms, "shuffles": shuf, "torah": torah_scores, "neviim": nev_scores},
              open(OUT / "controls.json", "w"), ensure_ascii=False, indent=1)

    md = ["# 3. Kontrole\n"]
    # ---------- A
    cnt = {t: (o, e) for t, o, e in counts}
    md += ["## A. Ile razy słowo „powinno” wystąpić?\n",
           "Dla słowa o literach o częstościach p₁…pₖ w tekście długości N liczba oczekiwanych ELS "
           "(wszystkie przeskoki, oba kierunki) to 2·Σ_d (N − (k−1)d)·p₁⋯pₖ. "
           "Jeżeli Tora zawiera ukryty kod, słowa „proroczych” powinny pojawiać się częściej niż losowo.\n",
           "![obserwowane vs oczekiwane](img/observed_vs_expected.png)\n",
           "| Słowo | Znaczenie | W Torze | Oczekiwane | Stosunek |", "|---|---|---:|---:|---:|"]
    meaning = {**{c.key: c.key_pl for c in CLAIMS}, **{r: v for c in CLAIMS for r, v in c.related.items()},
               **FAMOUS, **{k: v[0] for k, v in PRIME_MINISTERS.items()}}
    for t, (o, e) in sorted(cnt.items(), key=lambda x: -x[1][1]):
        md.append(f"| {t} | {meaning.get(t, '')} | {fmt(o)} | {fmt(e)} | {fmt(o / e) if e > 0 else '—'} |")
    obs = np.array([o for o, e in cnt.values()])
    exp = np.array([e for o, e in cnt.values()])
    big, rare = exp > 5, exp < 1
    from scipy.stats import poisson
    k_rare, mu_rare = int(obs[rare].sum()), float(exp[rare].sum())
    p_rare = float(poisson.sf(k_rare - 1, mu_rare))
    rare_found = [t for t in cnt if cnt[t][1] < 1 and cnt[t][0] > 0]
    md.append(f"\nLiczymy tylko prawdziwe ELS (|przeskok| ≥ 2) — zwykły tekst się nie liczy. "
              f"Dla słów z oczekiwaną liczbą > 5 (n = {big.sum()}) mediana stosunku obserwowane/oczekiwane = "
              f"**{fmt(float(np.median(obs[big] / exp[big])))}**. Dla rzadkich słów (oczekiwane < 1, n = {rare.sum()}) "
              f"suma oczekiwanych = {fmt(mu_rare)}, znaleziono łącznie **{k_rare}** "
              f"({', '.join(meaning.get(t, t) for t in rare_found)}); prawdopodobieństwo co najmniej tylu "
              f"przy czystym przypadku (Poisson) = {fmt(p_rare)}.\n")
    fam = [t for t in FAMOUS]
    found = [t for t in fam if cnt[t][0] > 0]
    md.append(f"**Sławni ludzie, których Drosnin nie pokazywał:** z {len(fam)} nazwisk w Torze "
              f"„zakodowanych” jest {len(found)}: " + ", ".join(f"{FAMOUS[t]} ({cnt[t][0]}×)" for t in found) + ".\n")
    sel = [t for t in terms if cnt[t][1] > 0]
    plot_observed_vs_expected([meaning.get(t, t) for t in sel], [cnt[t][0] for t in sel], [cnt[t][1] for t in sel],
                              OUT / "img" / "observed_vs_expected.png",
                              "Każde słowo pojawia się w Torze tyle razy, ile wynika z rachunku prawdopodobieństwa",
                              highlight={c.key_pl for c in CLAIMS})

    # ---------- B
    pms_sorted = sorted(pms, key=lambda x: (x[2] is None, x[2] if x[2] is not None else 0))
    md += ["## B. „Żyjący premierzy”\n",
           "Nazwiska wszystkich premierów Izraela + słowa „רוצח” (zabójca), „ירצח” (zabije), „נרצח” (zamordowany), "
           "„ימות” (umrze) — tą samą procedurą co dla Rabina. Zamordowany został tylko Rabin. "
           "Wynik = średni log₁₀ pola prostokąta (mniej = ciaśniej = „bardziej proroczo”).\n",
           "| Miejsce | Nazwisko | Zamordowany? | Trafień ELS | Wynik | Pola prostokątów |", "|---:|---|---|---:|---:|---|"]
    for rank, (s, n, score, det) in enumerate(pms_sorted, 1):
        full = SURNAMES[s]
        pl, killed = PRIME_MINISTERS[full]
        areas = ", ".join(f"{a[0]}: {a[3]}" for a in det["terms"]) if det else "—"
        md.append(f"| {rank} | {s} ({pl}) | {'**tak**' if killed else 'nie'} | {fmt(n)} | "
                  f"{fmt(score) if score is not None else '—'} | {areas} |")
    best_pm = pms_sorted[0]
    if best_pm[3]:
        from biblecode.els import Hit
        det = best_pm[3]
        kh = Hit(T.norm(best_pm[0]), *det["key"])
        hits = [kh] + [Hit(T.norm(a[0]), a[1], a[2]) for a in det["terms"] if a[1] is not None]
        labs = [f"{best_pm[0]} — {PRIME_MINISTERS[SURNAMES[best_pm[0]]][0]} (przeskok {kh.skip})"] + [
            f"{a[0]} — {PM_CONTROL_TERMS[a[0]]} (przeskok {a[2]})" for a in det["terms"] if a[1] is not None]
        plot_matrix(T, hits, labs, abs(kh.skip), OUT / "img" / "pm_best.png",
                    f"Najbardziej „proroczy” premier: {PRIME_MINISTERS[SURNAMES[best_pm[0]]][0]}")
        md.append(f"\n![najlepszy premier](img/pm_best.png)\n")
    full_found = [(k, cnt[k][0], cnt[k][1]) for k in PRIME_MINISTERS]
    md.append("Pełne imiona i nazwiska premierów (jak „יצחק רבין”): " + "; ".join(
        f"{PRIME_MINISTERS[k][0]}: {o}× (oczek. {fmt(e)})" for k, o, e in full_found) +
        f". Suma oczekiwanych: {fmt(sum(e for _, _, e in full_found))}, znaleziono: {sum(o for _, o, _ in full_found)}. "
        f"Szansa, że losowy tekst tej długości zawiera „יצחק רבין” jako ELS, to 1 − e^(−{fmt(cnt['יצחק רבין'][1])}) ≈ "
        f"{100 * (1 - np.exp(-cnt['יצחק רבין'][1])):.0f}% — niewiele, ale Drosnin nie publikował haseł, których szukał bez skutku, "
        "i pokazywał tylko te, które wyszły (a gdyby Rabin nie wyszedł, szukałby samego „רבין” albo „ראש הממשלה”).\n")

    # ---------- C
    md += ["## C. Tora potasowana i Księgi Prorockie\n",
           f"Ta sama procedura (najlepsze z ≤200 wystąpień klucza, słowa powiązane w wycinku macierzy) na "
           f"{N_CTRL} tekstach z przemieszanymi **literami** Tory, {N_CTRL} z przemieszanymi **słowami** Tory oraz na "
           "**Księgach Prorockich** (Joz–Iz, prawdziwy hebrajski tekst biblijny tej samej długości, który nikt nie "
           "uważa za zaszyfrowany — odpowiednik „Wojny i pokoju” McKaya). Wynik = średni log₁₀ pola (mniej = lepiej). "
           "p = (1 + liczba kontroli z wynikiem ≤ Tora) / (1 + liczba kontroli, w których klucz w ogóle wystąpił).\n",
           "| Rewelacja | Tora | Litery: klucz jest / lepsze | p (litery) | Słowa: klucz jest / lepsze | p (słowa) | Prorocy |",
           "|---|---:|---:|---:|---:|---:|---:|"]
    tor = {cid: score for cid, _, _, _, score in torah_scores}
    nev = {cid: score for cid, _, _, _, score in nev_scores}
    agg = {}
    for cid, kind, seed, n, score in shuf:
        agg.setdefault((cid, kind), []).append(score)
    pvals = {"letters": [], "words": []}
    nev_better = 0
    for c in CLAIMS:
        ts = tor[c.id]
        row = [c.title, fmt(ts) if ts is not None else "—"]
        for kind in ("letters", "words"):
            sc = [x for x in agg[(c.id, kind)] if x is not None]
            better = sum(1 for x in sc if ts is not None and x <= ts)
            p = (1 + better) / (1 + len(sc))
            if len(sc) >= 10:
                pvals[kind].append(p)
            row += [f"{len(sc)}/{N_CTRL} / {better}", fmt(p) if len(sc) >= 10 else "(za mało)"]
        nv = nev[c.id]
        if nv is not None and ts is not None and nv <= ts:
            nev_better += 1
        row.append((fmt(nv) + (" ✔" if nv is not None and ts is not None and nv <= ts else "")) if nv is not None else "brak klucza")
        md.append("| " + " | ".join(row) + " |")
    from scipy.stats import combine_pvalues
    lines = []
    for kind, name in (("letters", "przemieszane litery"), ("words", "przemieszane słowa")):
        pv = pvals[kind]
        stat, pc = combine_pvalues(pv, method="fisher")
        lines.append(f"- **{name}:** {len(pv)} rewelacji z wystarczającą liczbą kontroli; p < 0,05 w "
                     f"{sum(x < 0.05 for x in pv)} (przypadkiem oczekiwalibyśmy ~{fmt(0.05 * len(pv))}); "
                     f"łączne p (Fisher) = {fmt(pc)}.")
    md += ["", *lines,
           f"- **Księgi Prorockie** dały układ co najmniej tak ciasny jak Tora w {nev_better} z {len(CLAIMS)} rewelacji "
           "(✔ w tabeli).", ""]
    (OUT / "03_kontrole.md").write_text("\n".join(md))
    print("ok")
