"""Memy objawione: ta sama procedura co dla Drosnina, tylko hasła są głupie.

Cel: pokazać, że metoda "znajduje" wszystko, o co się ją zapyta. Każdy klucz: do 200 wystąpień
o najmniejszym przeskoku, szerokość tablicy = przeskok / n (n ≤ 3), słowa powiązane z dowolnym
przeskokiem w wycinku ±12 wierszy / ±20 kolumn. Wybieramy obrazek, który "najlepiej wygląda".
"""
import json
import sys
from dataclasses import dataclass
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from biblecode.analysis import analyze_key_hit, candidate_widths  # noqa: E402
from biblecode.els import count_els, expected_count, find_els, load_torah, locate  # noqa: E402
from biblecode.plot import plot_matrix  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "results"


@dataclass
class Meme:
    id: str
    title: str
    key: str
    key_pl: str
    related: dict[str, str]
    required: tuple = ()      # bez tych słów obrazek się nie liczy
    max_hits: int = 200
    max_n: int = 3


MEMES = [
    Meme("doge", "Kupujcie Dogecoina", "דוגקוין", "Dogecoin",
         {"קנה": "kupuj", "ירח": "Księżyc", "כלב": "pies", "עשיר": "bogaty"},
         required=("קנה",), max_hits=10, max_n=20),
    Meme("gta", "Data premiery GTA VI", "גיטיאיי", "GTA",
         {"שישה": "sześć", "נדחה": "przełożona", "תשפז": "rok 5787 (2026/27)", "תשפח": "rok 5788 (2027/28)",
          "תשפט": "rok 5789 (2028/29)", "תשצ": "rok 5790 (2029/30)"},
         max_hits=10, max_n=3),
    Meme("nvidia", "Krach akcji Nvidii", "אנבידיה", "Nvidia",
         {"קריסה": "krach", "קרס": "runęło", "נפל": "spadło", "מניה": "akcja", "בועה": "bańka",
          "תשפז": "rok 5787 (2026/27)"},
         max_hits=100, max_n=3),
    Meme("asuka", "Trump jest Asuką Langley Soryu", "טראמפ", "Trump",
         {"אסוקה": "Asuka", "לנגלי": "Langley", "טייס": "pilot", "באקה": "baka"},
         required=("אסוקה",), max_hits=1000, max_n=10),
    Meme("eva", "Asuka pilotuje robota przeciw Aniołom", "אסוקה", "Asuka",
         {"רובוט": "robot", "מלאכים": "Anioły", "יחידה": "jednostka", "טוקיו": "Tokio"},
         required=("רובוט",), max_hits=2000, max_n=10),
    Meme("trump", "Trump jest dziewczynką z anime", "טראמפ", "Trump",
         {"אנימה": "anime", "ילדה": "dziewczynka", "חמודה": "słodka", "קוואי": "kawaii"}),
    Meme("bibi", "Netanjahu jest femboyem", "נתניהו", "Netanjahu",
         {"פמבוי": "femboy", "חצאית": "spódniczka", "ביבי": "Bibi"}),
    Meme("epstein", "Epstein didn't kill himself", "אפשטין", "Epstein",
         {"לא התאבד": "nie popełnił samobójstwa", "נרצח": "zamordowany", "רצחו": "zabili go"}),
    Meme("drosnin", "Drosnin jest kłamcą (Tora sama to mówi)", "דרוסנין", "Drosnin",
         {"שקרן": "kłamca", "שקר": "kłamstwo", "רמאי": "oszust", "ספר": "książka"}),
    Meme("ai", "Sztuczna inteligencja przejmie władzę", "מלאכותית", "sztuczna",
         {"בינה": "inteligencja", "תשלוט": "będzie rządzić", "קלוד": "Claude", "עולם": "świat"}),
    Meme("bitcoin", "Bitcoin to the moon", "ביטקוין", "Bitcoin",
         {"ירח": "Księżyc", "קנה": "kupuj", "עשיר": "bogaty"}),
    Meme("musk", "Musk poleci na Marsa", "מאסק", "Musk",
         {"מאדים": "Mars", "טסלה": "Tesla", "טיל": "rakieta"}),
    Meme("rick", "Never gonna give you up", "אסטלי", "Astley",
         {"ריק": "Rick", "לעולם": "nigdy", "יוותר": "odpuści"}),
    Meme("flat", "Ziemia jest płaska", "שטוחה", "płaska",
         {"ארץ": "ziemia", "כדור": "kula (zaprzeczenie?)", "קצה": "krawędź"}),
    Meme("skibidi", "Skibidi toilet", "סקיבידי", "skibidi",
         {"אסלה": "sedes", "ראש": "głowa"}),
    Meme("ohio", "Only in Ohio", "אוהיו", "Ohio",
         {"מוזר": "dziwne", "רק": "tylko"}),
    Meme("shrek", "Shrek is love, Shrek is life", "שרק", "Shrek",
         {"אהבה": "miłość", "חיים": "życie", "ביצה": "bagno"}),
    Meme("norris", "Chuck Norris jest bogiem", "נוריס", "Norris",
         {"צאק": "Chuck", "אלהים": "Bóg"}),
    Meme("cats", "Koty rządzą internetem", "חתול", "kot",
         {"שולט": "rządzi", "רשת": "sieć"}),
    Meme("pineapple", "Ananas na pizzy to grzech", "אננס", "ananas",
         {"פיצה": "pizza", "חטא": "grzech", "תועבה": "obrzydliwość"}),
    Meme("sandals", "Skarpetki do sandałów", "סנדלים", "sandały",
         {"גרביים": "skarpetki", "גרב": "skarpetka", "חטא": "grzech"}),
    Meme("pierogi", "Pierogi są boskie", "פיירוגי", "pierogi",
         {"אלהים": "Bóg", "טעים": "smaczne", "טוב": "dobre", "סבתא": "babcia"}),
    Meme("monday", "Poniedziałek jest zły", "יום שני", "poniedziałek",
         {"רע": "zły", "שנאה": "nienawiść", "קפה": "kawa"}),
]

T = None


def init():
    global T
    T = load_torah()


def run(m: Meme):
    keys = find_els(T, m.key, min_skip=2, max_hits=m.max_hits)
    best = None
    for kh in keys:
        for w in candidate_widths(kh.skip, max_n=m.max_n):
            r = analyze_key_hit(T, kh, list(m.related), width=w)
            if any(t.hit is None for t in r.terms if t.term in m.required):
                continue
            if best is None or r.score < best.score:
                best = r
    res = {"id": m.id, "title": m.title, "key": m.key, "key_pl": m.key_pl,
           "n_key": count_els(T, m.key, min_skip=2), "expected_key": expected_count(T, m.key, min_skip=2)}
    if best is None:
        return res
    found = [t for t in best.terms if t.hit]
    res.update(skip=best.key_hit.skip, width=best.width, where=locate(T, best.key_hit.start),
               terms=[{"term": t.term, "pl": m.related[t.term], "skip": t.hit.skip if t.hit else None,
                       "area": t.area} for t in best.terms])
    hits = [best.key_hit] + [t.hit for t in found]
    labels = [f"{m.key} — {m.key_pl} (przeskok {best.key_hit.skip})"] + [
        f"{t.term} — {m.related[t.term]} (przeskok {t.hit.skip})" for t in found]
    plot_matrix(T, hits, labels, best.width, OUT / "img" / f"meme_{m.id}.png",
                f"„{m.title}” — Tora, szerokość {best.width}")
    return res


if __name__ == "__main__":
    (OUT / "img").mkdir(parents=True, exist_ok=True)
    with Pool(12, initializer=init) as pool:
        results = pool.map(run, MEMES, chunksize=1)
    (OUT / "memes.json").write_text(json.dumps(results, ensure_ascii=False, indent=1))
    for r in results:
        print(r["id"], r["n_key"], round(r["expected_key"], 2), r.get("width"),
              [(t["term"], t["skip"], t["area"]) for t in r.get("terms", [])])
