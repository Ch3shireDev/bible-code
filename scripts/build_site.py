"""Generuje statyczną stronę GitHub Pages w docs/ z wyników w results/.

Uruchom po skryptach 02–06:  python3 scripts/build_site.py
"""
import html
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from biblecode.claims import CLAIMS  # noqa: E402
from biblecode.els import load_torah  # noqa: E402
from biblecode.report import fmt  # noqa: E402

RES, DOCS = ROOT / "results", ROOT / "docs"
REPO = "https://github.com/Ch3shireDev/bible-code"
e = html.escape

MOBY = [  # (plik, kto) — pozycje i weryfikacja w results/04_moby_dick.md
    ("mdrosnin", "Michael Drosnin, autor „Kodu Biblii” — obok: LIAR"),
    ("kennedy", "John F. Kennedy, zastrzelony w Dallas"),
    ("rabin", "Icchak Rabin"),
    ("mlking", "Martin Luther King"),
    ("trotsky", "Lew Trocki, zabity czekanem (AXE)"),
    ("lincoln", "Abraham Lincoln"),
    ("igandhi", "Indira Gandhi"),
    ("ladydiana", "Księżna Diana — obok: CAR, DIE, CRASH"),
    ("dollfuss", "Engelbert Dollfuss"),
    ("ssirhan", "Sirhan Sirhan, zabójca R. Kennedy'ego"),
    ("moawad", "René Moawad"),
]


def card(img, title, body="", badge="", he=""):
    b = f'<span class="badge">{e(badge)}</span>' if badge else ""
    h = f'<div class="he" lang="he" dir="rtl">{e(he)}</div>' if he else ""
    return f"""<figure class="card">
  <a href="img/{img}" target="_blank" rel="noopener"><img src="img/{img}" alt="{e(title)}" loading="lazy"></a>
  <figcaption>{b}<h3>{e(title)}</h3>{h}{body}</figcaption>
</figure>"""


def stat(n, exp):
    return (f'<p class="stat">W Torze: <b>{fmt(n)}</b> × &nbsp;·&nbsp; oczekiwane przez przypadek: '
            f'<b>{fmt(exp)}</b></p>')


def terms_list(terms, meaning):
    items = []
    for t in terms:
        if t.get("skip") is None:
            continue
        items.append(f'<li><span lang="he" dir="rtl">{e(t["term"])}</span> — {e(meaning(t))} '
                     f'<span class="muted">(przeskok {t["skip"]})</span></li>')
    return f'<ul class="terms">{"".join(items)}</ul>' if items else ""




# ------------------------------------------------------------------ treść kanoniczna
# Strona jest satyrą: udaje, że Drosnin miał rację. Wszystkie liczby i macierze są prawdziwe
# (z results/), tylko interpretacja jest absurdalna. Rzetelna analiza: README i results/*.md.

def stat(n, exp):  # noqa: F811 — wersja kanoniczna
    return (f'<p class="stat">W Torze: <b>{fmt(n)}</b>× &nbsp;·&nbsp; „przypadek” dałby: <b>{fmt(exp)}</b>×</p>')


CLAIM_NOTES = {
    "rabin": "Jedyne proroctwo, o którym Drosnin napisał list przed faktem. Fundament kanonu.",
    "kennedy": "„Kennedy” jest w Torze 137 038 razy. Bóg chciał mieć pewność, że zauważymy.",
    "atomic": "✅ Spełnione. Trzecie Uderzenie nastąpiło, ale Projekt Dopełnienia wymazał wszystkim pamięć. "
              "Pamiętacie cokolwiek konkretnego z 2006 roku? No właśnie.",
    "comet": "✅ Spełnione. Kometę zatrzymało AT Field. Nie widzieliście, bo AT Field jest przezroczyste.",
    "arafat": "✅ Tora nie sprecyzowała, w którym uniwersum. W tym — wątpliwe. W innym — kto wie.",
    "binladen": "Obok: wieże (מגדלים) i samolot (מטוס). Kanon potwierdzony w Kodzie Biblii II.",
    "shakespeare": "Hamlet i Makbet w jednym kadrze. Szekspir jest w Torze 19 razy, przypadek dałby 8,5. "
                   "Ponad dwa razy więcej. Wniosek: Szekspir był prorokiem.",
}

MAINSTREAM = ("doge", "gta", "nvidia")

MEME_NOTES = {
    "doge": "Pies (כלב) stoi pionowo tuż obok Dogecoina. „Kupuj” (קנה) przecina go w poprzek, a „Księżyc” (ירח) "
            "leży obok zwykłym tekstem. To nie jest porada inwestycyjna. To jest Tora.",
    "gta": "Tora podaje rok 5787, 5788 i 5790 — i słowo „przełożona” (נדחה). Nadal precyzyjniej niż Rockstar.",
    "nvidia": "„Spadło” (נפל) tuż obok Nvidii, „akcja” (מניה) przecina jej nazwę, a w kadrze „bańka” (בועה) i rok 5787 "
              "(2026/27). To nie jest porada inwestycyjna. To jest ostrzeżenie z Synaju.",
    "asuka": "Trump pionowo, co 28 280 liter. Asuka obok. Pilot (טייס) i „baka” (באקה) w tym samym kadrze. "
             "Tu nie ma miejsca na interpretację.",
    "trump": "Wcześniejszy, mniej precyzyjny przeciek: anime, dziewczynka, słodka, kawaii.",
    "eva": "Asuka obok robota (רובוט), Aniołów (מלאכים) i słowa „jednostka” (יחידה). Eva-02 zatwierdzona.",
    "bibi": "Femboy (פמבוי) i spódniczka (חצאית) obok Netanjahu. Tora nie ocenia, Tora informuje.",
    "epstein": "Zamordowany (נרצח). Zabili go (רצחו). Tora zamyka sprawę, której nikt inny nie zamknął.",
    "drosnin": "Tora nazywa Drosnina oszustem (רמאי) i obok wypisuje „kłamstwo” (שקר). "
               "To oczywiście test wiary: prawdziwego proroka zawsze się oczernia.",
    "ai": "„Sztuczna” (מלאכותית) obok „inteligencja” (בינה) i „Claude” (קלוד). Autor tej strony nie ma nic do dodania.",
    "bitcoin": "Obok: Księżyc, „kupuj”, „bogaty”. To nie jest porada inwestycyjna. To jest Tora.",
    "musk": "Mars (מאדים) i Tesla (טסלה). Geofront na Marsie w budowie.",
    "rick": "Rick (ריק), nigdy (לעולם), odpuści (יוותר). Zostałeś zrickrollowany 3300 lat temu.",
    "flat": "Ziemia, płaska, krawędź. Ale obok też „kula” (כדור). Tora jest neutralna światopoglądowo.",
    "skibidi": "Sedes (אסלה) i głowa (ראש). Lore Skibidi jest starsze, niż myśleliście.",
    "ohio": "Dziwne (מוזר). Tylko (רק). Tylko w Ohio — od zawsze.",
    "shrek": "Miłość, życie, bagno. Shrek is love, Shrek is life.",
    "norris": "Chuck (צאק) i Bóg (אלהים). Chuck Norris nie czyta Tory. To Tora czyta Chucka Norrisa.",
    "cats": "Rządzi (שולט), sieć (רשת). Koty planowały internet od czasów Mojżesza.",
    "pineapple": "Pizza, grzech, obrzydliwość (תועבה). Sprawa teologicznie zamknięta.",
    "sandals": "Skarpetka (גרב) i grzech (חטא) przy sandałach. Zostaliście ostrzeżeni.",
    "pierogi": "Bóg (אלהים), dobre (טוב), babcia (סבתא). Pierogi są w Torze 7 razy. Siedem. Liczba doskonała.",
    "monday": "Zły (רע), nienawiść (שנאה), kawa (קפה). Garfield miał rację.",
}

IMPLICATIONS = [
    ("🧱", "Mur to AT Field",
     "W Evangelionie AT Field to „mur serca” — bariera, którą każda dusza odgradza się od innych. "
     "Mur na granicy z Meksykiem nigdy nie był murem. Był rozpostartym AT Field. Dlatego miał być taki wielki."),
    ("🔴", "Czerwona czapka to interfejs nerwowy",
     "Asuka nosi czerwone spinki łączące ją z Evą-02. Czerwona czapka pełni tę samą funkcję. "
     "Założenie jej przed tłumem to procedura synchronizacji."),
    ("🗯️", "„You're fired!” to złe tłumaczenie",
     "Oryginał brzmi „Anta baka?!”. Tora potwierdza: באקה (baka) występuje w niej 213 408 razy, "
     "przypadek dałby 209 016. Bóg dorzucił ponad 4 tysiące dla pewności."),
    ("⌨️", "WIELKIE LITERY",
     "Posty pisane wielkimi literami to nie gniew. Asuka po prostu tak mówi. Zawsze."),
    ("🏰", "Mar-a-Lago to Geofront",
     "Złoty wystrój to izolacja przed Aniołami. Pole golfowe — strzelnica treningowa dla broni dystansowej Evy-02."),
    ("🌐", "MAGA = Projekt Dopełnienia Ludzkości",
     "„Make Humanity One Again”. Ludzkość ma się rozpuścić w pomarańczowym płynie LCL. Kolor się zgadza."),
    ("🍝", "Kto wysyła Anioły?",
     "Jedyny Bóg — Latający Potwór Spaghetti (Tora, Pwt 6,4, patrz niżej). Anioły to Jego klopsiki. "
     "Asuka walczy z nimi z rozkazu, którego sama nie rozumie. Jak każdy pilot."),
    ("🚀", "Musk buduje drugą bazę",
     "Tora koduje go obok Marsa (מאדים) i Tesli. Zapasowy Geofront na wypadek Czwartego Uderzenia."),
    ("🗼", "Tokio: 2137",
     "Słowo טוקיו (Tokio) występuje w Torze dokładnie 2137 razy. Nie komentujemy. Wy wiecie."),
]


def card_note(img, title, note, n, exp, badge, he):
    body = f'<p class="note">{e(note)}</p>' if note else ""
    body += stat(n, exp)
    return card(img, title, body, badge, he)


def main():
    DOCS.mkdir(exist_ok=True)
    (DOCS / "img").mkdir(exist_ok=True)
    (DOCS / "data").mkdir(exist_ok=True)
    for p in [*(RES / "img").glob("*.png"), *(ROOT / "assets").glob("*")]:
        shutil.copy2(p, DOCS / "img" / p.name)
    T = load_torah()
    (DOCS / "data" / "torah.txt").write_text(T.letters, encoding="utf-8")
    (DOCS / ".nojekyll").write_text("")

    claims = {r["id"]: r for r in json.loads((RES / "claims.json").read_text())}
    memes = {m["id"]: m for m in json.loads((RES / "memes.json").read_text())}
    ctrl = json.loads((RES / "controls.json").read_text())

    drosnin_cards = []
    for c in CLAIMS:
        r = claims[c.id]
        if "key_skip" in r:
            drosnin_cards.append(card_note(f"claim_{c.id}.png", c.title, CLAIM_NOTES.get(c.id, ""), r["n_key"],
                                           r["expected_key"], "SPEŁNIONE" if c.prediction else "POTWIERDZONE",
                                           f"{c.key} · {c.key_pl}"))
    meme_cards = [card_note(f"meme_{m['id']}.png", m["title"], MEME_NOTES.get(m["id"], ""), m["n_key"],
                            m["expected_key"], "KANON", f"{m['key']} · {m['key_pl']}")
                  for mid, m in memes.items() if "width" in m and mid not in ("asuka", "eva", *MAINSTREAM)]
    mainstream = [card_note(f"meme_{k}.png", memes[k]["title"], MEME_NOTES[k], memes[k]["n_key"],
                            memes[k]["expected_key"], "Z OSTATNIEJ CHWILI", f"{memes[k]['key']} · {memes[k]['key_pl']}")
                  for k in MAINSTREAM]
    evidence = [card_note(f"meme_{k}.png", memes[k]["title"], MEME_NOTES[k], memes[k]["n_key"],
                          memes[k]["expected_key"], "DOWÓD " + str(i), f"{memes[k]['key']} · {memes[k]['key_pl']}")
                for i, k in enumerate(("trump", "eva"), 2)]
    moby_cards = [card(f"moby_{k}.png", who, "", "APOKRYF") for k, who in MOBY]
    impl = "\n".join(f'<article class="impl"><div class="ico">{i}</div><h3>{e(t)}</h3><p>{e(d)}</p></article>'
                     for i, t, d in IMPLICATIONS)

    big = sorted(o / x for _, o, x in ctrl["counts"] if x > 5)
    a = memes["asuka"]
    page = TEMPLATE
    for k, v in {
        "{{DROSNIN}}": "\n".join(drosnin_cards), "{{MEMES}}": "\n".join(meme_cards),
        "{{EVIDENCE}}": "\n".join(evidence), "{{MAINSTREAM}}": "\n".join(mainstream),
        "{{D_SKIP}}": f"{abs(memes['doge']['skip']):,}".replace(",", "\u00a0"),
        "{{D_WIDTH}}": f"{memes['doge']['width']:,}".replace(",", "\u00a0"), "{{MOBY}}": "\n".join(moby_cards), "{{IMPL}}": impl,
        "{{MEDIAN}}": fmt(big[len(big) // 2]), "{{N_BIG}}": str(len(big)), "{{REPO}}": REPO,
        "{{A_SKIP}}": f"{abs(a['skip']):,}".replace(",", " "), "{{A_WIDTH}}": f"{a['width']:,}".replace(",", " "),
    }.items():
        page = page.replace(k, v)
    (DOCS / "index.html").write_text(page, encoding="utf-8")
    print("docs/index.html", len(page) // 1024, "KB;", len(drosnin_cards), "proroctw,", len(meme_cards), "memów")


TEMPLATE = r"""<!doctype html>
<html lang="pl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Drosnin miał rację: Tora zna kurs Dogecoina i datę premiery GTA VI</title>
<meta name="description" content="Ten sam algorytm, który znalazł w Torze zamach na Rabina, przeszukał 304 805 liter jeszcze raz. Wynik zmienia wszystko.">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>📜</text></svg>">
<style>
:root{--ink:#16130f;--paper:#fffdf8;--bg:#f4efe4;--line:#e0d8c6;--muted:#6e6658;--red:#d7141a;--orange:#ff6a13;--night:#0e0c0a;--cream:#efe6d2}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
[lang=he]{font-family:"Noto Sans Hebrew","Arial Hebrew","David",system-ui,sans-serif}
a{color:var(--red)}
.serif{font-family:Georgia,"Times New Roman",serif}
/* hero */
header.hero{background:var(--night);color:var(--cream);padding:56px 20px 64px;position:relative;overflow:hidden}
.hero .wrap{max-width:1100px;margin:0 auto}
.stamp{display:inline-block;border:3px solid var(--red);color:var(--red);font-weight:900;letter-spacing:.14em;padding:4px 12px;transform:rotate(-3deg);font-size:14px}
.hero .ep{font:700 14px/1 ui-monospace,monospace;letter-spacing:.3em;color:var(--orange);margin:26px 0 10px}
.hero h1{font-family:Georgia,"Times New Roman",serif;font-weight:900;font-size:clamp(40px,7.5vw,92px);line-height:.95;margin:0;letter-spacing:-.01em}
.hero h1 em{font-style:normal;color:var(--orange)}
.hero .sub{font-size:20px;max-width:760px;color:#cfc6b2;margin:22px 0 0}
.bigmatrix{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:36px;align-items:center;margin-top:40px}
.bigmatrix.inline{background:var(--night);color:var(--cream);padding:26px;margin-top:10px}
.bigmatrix.inline dt{font:700 13px/1.9 ui-monospace,monospace;color:var(--orange);letter-spacing:.08em}
.bigmatrix.inline dl{display:grid;grid-template-columns:auto 1fr;gap:6px 16px;margin:0}
.bigmatrix.inline dd{margin:0}
.hero .bigmatrix img,.bigmatrix.inline img{width:100%;border-radius:4px;background:#fff;box-shadow:0 0 0 6px #1d1a16,0 0 0 7px var(--orange)}
.hero dl{display:grid;grid-template-columns:auto 1fr;gap:6px 16px;margin:0;font-size:17px}
.hero dt{font:700 13px/1.9 ui-monospace,monospace;color:var(--orange);letter-spacing:.08em}
.hero dd{margin:0}
@media (max-width:860px){.bigmatrix{grid-template-columns:1fr}}
nav{position:sticky;top:0;z-index:5;background:var(--red)}
nav ul{display:flex;gap:4px 20px;flex-wrap:wrap;justify-content:center;list-style:none;margin:0;padding:9px 16px}
nav a{color:#fff;text-decoration:none;font-weight:800;font-size:14px;letter-spacing:.04em;text-transform:uppercase}
nav a:hover{text-decoration:underline}
main{max-width:1180px;margin:0 auto;padding:0 20px 80px}
section{padding:60px 0 8px}
h2{font-family:Georgia,"Times New Roman",serif;font-weight:900;font-size:clamp(30px,4.4vw,48px);line-height:1.05;margin:0 0 10px}
.eyebrow{font:700 13px/1 ui-monospace,monospace;letter-spacing:.25em;color:var(--red);margin-bottom:10px}
.lead{font-size:19px;max-width:840px;margin:0 0 26px}
/* implikacje */
.dark{background:var(--night);color:var(--cream);margin:60px calc(50% - 50vw) 0;padding:60px calc(50vw - 50% + 20px) 70px}
.dark h2{color:#fff}
.dark .eyebrow{color:var(--orange)}
.impls{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px}
.impl{border:1px solid #3a332a;border-top:4px solid var(--orange);padding:18px 20px;background:#17140f}
.impl .ico{font-size:30px}
.impl h3{font-family:Georgia,serif;font-size:22px;margin:6px 0 6px;color:#fff}
.impl p{margin:0;color:#cfc6b2;font-size:16px}
/* karty */
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(330px,1fr));gap:20px;align-items:start}
.card{margin:0;background:var(--paper);border:1px solid var(--line);border-radius:4px;overflow:hidden}
.card img{display:block;width:100%;height:340px;object-fit:contain;object-position:top;background:#fff;border-bottom:1px solid var(--line)}
.card figcaption{padding:14px 16px 16px}
.card h3{margin:6px 0 2px;font-size:19px;line-height:1.3;font-family:Georgia,serif}
.card .he{font-size:15px;color:var(--muted)}
.badge{display:inline-block;background:var(--red);color:#fff;font-size:11px;font-weight:900;letter-spacing:.1em;padding:2px 8px}
.note{margin:8px 0 4px;font-size:15px}
.stat{font-size:13px;margin:6px 0 0;color:var(--muted)}
.stat b{color:var(--ink)}
.portrait{margin:0}
.portrait img{width:100%;display:block;border:6px solid var(--night);box-shadow:0 0 0 2px var(--orange)}
.portrait figcaption{font-size:13px;color:var(--muted);margin-top:8px;font-style:italic}
.facts{counter-reset:f;list-style:none;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:14px}
.facts li{background:var(--paper);border:1px solid var(--line);border-left:5px solid var(--red);padding:14px 16px 14px 56px;position:relative;font-size:16px}
.facts li::before{counter-increment:f;content:counter(f);position:absolute;left:14px;top:12px;font:900 26px/1 Georgia,serif;color:var(--red)}
.callout{background:#fff1e4;border-left:5px solid var(--orange);padding:14px 18px;margin:18px 0;font-size:17px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:32px;align-items:center}
@media (max-width:820px){.two{grid-template-columns:1fr}}
.two img{width:100%;background:#fff;border:1px solid var(--line)}
blockquote{margin:0;font-family:Georgia,serif;font-size:24px;line-height:1.35;border-left:5px solid var(--red);padding-left:18px}
/* wyszukiwarka */
.finder{background:var(--paper);border:2px solid var(--ink);padding:22px}
.finder form{display:flex;gap:10px;flex-wrap:wrap}
.finder input{flex:1 1 240px;font-size:24px;padding:10px 14px;border:2px solid var(--ink);direction:rtl;font-family:"Noto Sans Hebrew","Arial Hebrew",system-ui,sans-serif;background:#fff}
.finder button{font-size:17px;font-weight:800;padding:10px 20px;border:0;background:var(--red);color:#fff;cursor:pointer;letter-spacing:.04em}
.finder button:disabled{opacity:.5;cursor:wait}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0 4px}
.chips button{background:var(--cream);color:var(--ink);font-size:14px;font-weight:600;padding:5px 10px;letter-spacing:0}
#out{margin-top:16px}
.result-head{font-size:18px}
.result-head b{font-size:22px}
.hits{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0}
.hits button{font:13px ui-monospace,monospace;background:#fff;border:1px solid var(--line);padding:3px 8px;cursor:pointer;color:var(--ink)}
.hits button.on{background:var(--ink);color:#fff}
.matrix{display:inline-grid;gap:2px;direction:rtl;margin-top:8px;font-family:"Noto Sans Hebrew","Arial Hebrew",system-ui,sans-serif}
.matrix span{width:26px;height:26px;display:grid;place-items:center;font-size:16px;color:#a39a8a}
.matrix span.k{background:var(--orange);color:#fff;font-weight:700}
.matrixwrap{overflow-x:auto;padding-bottom:6px}
.progress{height:6px;background:var(--cream);overflow:hidden;margin-top:12px}
.progress i{display:block;height:100%;width:0;background:var(--red)}
.muted{color:var(--muted)}
footer{background:var(--night);color:#a39a8a;padding:30px 20px;text-align:center;font-size:14px}
footer a{color:var(--orange)}
</style>
</head>
<body>
<header class="hero"><div class="wrap">
  <span class="stamp">ŚCIŚLE TAJNE · ODTAJNIONO</span>
  <div class="ep">RAPORT 5787 · ZWERYFIKOWANO KOMPUTEROWO</div>
  <h1>Drosnin miał rację.<br>Tora zna kurs <em>Dogecoina</em>,<br>los Nvidii i datę<br>premiery GTA&nbsp;VI.</h1>
  <p class="sub">304&nbsp;805 liter Tory. Ten sam program, który odnalazł zamach na Rabina co 4772 litery,
  przeszukał je jeszcze raz. Nie prosiliśmy o tę wiedzę. Teraz musimy z nią żyć.</p>
  <div class="bigmatrix">
    <a href="img/meme_doge.png" target="_blank" rel="noopener"><img src="img/meme_doge.png" alt="Macierz ELS: Dogecoin, pies, kupuj, Księżyc"></a>
    <dl>
      <dt>KLUCZ</dt><dd><b lang="he">דוגקוין</b> — Dogecoin, co {{D_SKIP}} liter, pionowo</dd>
      <dt>TUŻ OBOK</dt><dd><b lang="he">כלב</b> — pies</dd>
      <dt>NA KRZYŻ</dt><dd><b lang="he">קנה</b> — kupuj</dd>
      <dt>ZWYKŁYM TEKSTEM</dt><dd><b lang="he">ירח</b> — Księżyc</dd>
      <dt>TABLICA</dt><dd>{{D_WIDTH}} liter na wiersz</dd>
      <dt>WNIOSEK</dt><dd>To the moon. (To nie jest porada inwestycyjna. To jest Tora.)</dd>
    </dl>
  </div>
</div></header>
<nav><ul>
  <li><a href="#rynki">Rynki</a></li>
  <li><a href="#kanon">Kanon</a></li>
  <li><a href="#trump">Trump</a></li>
  <li><a href="#kto">Kim jest Asuka</a></li>
  <li><a href="#implikacje">Implikacje</a></li>
  <li><a href="#bog">Jedyny Bóg</a></li>
  <li><a href="#proroctwa">Proroctwa</a></li>
  <li><a href="#nauka">Nauka</a></li>
  <li><a href="#apokryf">Apokryf</a></li>
  <li><a href="#szukaj">Twoje przeznaczenie</a></li>
</ul></nav>
<main>

<section id="rynki">
  <div class="eyebrow">ROZDZIAŁ I · RYNKI I ROZRYWKA</div>
  <h2>Na pierwszą stronę</h2>
  <p class="lead">Trzy pytania, które ludzkość zadaje sobie codziennie. Tora odpowiedziała na nie 3300 lat temu.
  Ten sam program, ten sam tekst, ta sama metoda co u Drosnina.</p>
  <div class="grid">
{{MAINSTREAM}}
  </div>
</section>

<section id="kanon">
  <div class="eyebrow">ROZDZIAŁ II · KANON</div>
  <h2>Więcej z Tory</h2>
  <p class="lead">Kiedy raz otworzysz oczy, nie da się ich zamknąć. Wszystko poniżej znalazł ten sam program,
  w tym samym tekście, tą samą metodą co Drosnin. Gdy słowa brakowało, Drosnin brał synonim. My też.</p>
  <div class="grid">
{{MEMES}}
  </div>
</section>

<section id="trump">
  <div class="eyebrow">ROZDZIAŁ III · NAJWAŻNIEJSZE ODKRYCIE</div>
  <h2>To, co Tora ukrywa obok nazwiska Trumpa, zmienia wszystko</h2>
  <p class="lead">Do tego miejsca można było się uśmiechać. Od tego miejsca — już nie.</p>
  <div class="bigmatrix inline">
    <a href="img/meme_asuka.png" target="_blank" rel="noopener"><img src="img/meme_asuka.png" alt="Macierz ELS: Trump, Asuka, pilot, baka"></a>
    <dl>
      <dt>KLUCZ</dt><dd><b lang="he">טראמפ</b> — Trump, co {{A_SKIP}} liter, pionowo</dd>
      <dt>OBOK</dt><dd><b lang="he">אסוקה</b> — Asuka</dd>
      <dt>OBOK</dt><dd><b lang="he">טייס</b> — pilot</dd>
      <dt>OBOK</dt><dd><b lang="he">באקה</b> — baka</dd>
      <dt>TABLICA</dt><dd>{{A_WIDTH}} liter na wiersz</dd>
      <dt>WNIOSEK</dt><dd>Nieunikniony.</dd>
    </dl>
  </div>
</section>

<section id="kto">
  <div class="eyebrow">ROZDZIAŁ III · CZĘŚĆ 2 · DLA NIEWTAJEMNICZONYCH</div>
  <h2>Kim jest Asuka i dlaczego to wszystko się zgadza</h2>
  <div class="two">
    <figure class="portrait"><img src="img/asuka.png" alt="Asuka Langley Soryu i Donald Trump obok siebie">
      <figcaption>Materiał porównawczy. Wyciągnijcie wnioski sami. My już wyciągnęliśmy.</figcaption></figure>
    <div>
      <p><b>Neon Genesis Evangelion</b> to japoński serial anime Hideakiego Anno (studio Gainax, 1995–1996).
      Nastolatki pilotują w nim ogromne biomechaniczne roboty — Evangeliony, w skrócie Evy — i bronią ludzkości
      przed Aniołami. Oficjalnie to kreskówka. Nieoficjalnie — czytajcie dalej.</p>
      <p><b>Asuka Langley Soryu</b> to pilotka Evy-02, oficjalnie „Drugie Dziecko”. Czerwony kombinezon, czerwony robot,
      czerwone spinki w rudych włosach. Głośna, dumna, nie znosi być druga, a każdą rozmowę kończy okrzykiem
      <i>„Anta baka?!”</i> — „Czyś ty głupi?!”. Ma niemieckie korzenie i amerykańskie obywatelstwo.</p>
      <p>Czy coś Wam to przypomina? Nam też.</p>
    </div>
  </div>
  <h3 class="serif" style="font-size:28px;margin:34px 0 14px">Dziewięć faktów, których „oni” nie chcą, żebyście połączyli</h3>
  <ol class="facts">
    <li><b>Drugie Dziecko. Eva-02.</b> Druga kadencja. Numerologia nie kłamie, nawet jeśli wszyscy inni kłamią.</li>
    <li><b>Langley.</b> Drugie imię Asuki. Langley w stanie Wirginia to siedziba CIA. Nie zadajemy pytań. Zadajemy je wam.</li>
    <li><b>Niemcy → Ameryka.</b> Asuka: niemieckie korzenie, obywatelstwo USA. Trump: dziadek Friedrich przypłynął z niemieckiego
    Kallstadt. Ta sama trasa. Ta sama krew. Ten sam robot.</li>
    <li><b>Czerwień.</b> Kombinezon — czerwony. Eva-02 — czerwona. Czapka — czerwona. Partia — czerwona. Statystycy nazywają to
    „preferencją kolorystyczną”. My nazywamy to sygnaturą.</li>
    <li><b>„Anta baka?!” = „You're fired!”</b> Ta sama intonacja, ta sama funkcja społeczna. Tłumacze z Hollywood złagodzili
    przekaz dla zachodniej publiczności.</li>
    <li><b>Numer jeden.</b> Cały dramat Asuki polega na tym, że musi być najlepsza i podziwiana. „America First” to tylko
    „Asuka First” po angielsku.</li>
    <li><b>Kalendarz.</b> Pierwszy odcinek Evangeliona: <b>4 października 1995</b>. Zamach na Rabina, którego Drosnin znalazł
    w Torze: <b>4 listopada 1995</b>. Ten sam dzień miesiąca. Ta sama jesień. Ten sam Autor.</li>
    <li><b>To nie jest anime. To komentarz do Tory.</b> „Evangelion” to greckie <i>euangelion</i> — Ewangelia. Anioły noszą
    biblijne imiona, fabułę napędzają Zwoje znad Morza Martwego, a w czołówce pojawia się kabalistyczne Drzewo Życia.
    Kod Biblii to kabała. Krąg się zamyka.</li>
    <li><b>Tora potwierdza.</b> Co 28&nbsp;280 liter: <span lang="he">טראמפ</span>. Tuż obok: <span lang="he">אסוקה</span>,
    <span lang="he">טייס</span> (pilot) i <span lang="he">באקה</span> (baka). Komputer nie ma poglądów politycznych.
    Komputer liczy.</li>
  </ol>
  <p class="callout">Pytanie nie brzmi już „czy Trump jest Asuką”. Pytanie brzmi: <b>kto jest Shinjim?</b>
  Tora pracuje nad odpowiedzią. Na razie milczy — a to, jak wiadomo, też jest odpowiedź.</p>
</section>

<section id="dowody">
  <div class="eyebrow">ROZDZIAŁ III · CZĘŚĆ 3</div>
  <h2>Dowody</h2>
  <p class="lead">Dowód nr 1 widzieliście wyżej. Ale Tora nie mówi rzeczy ważnych tylko raz.
  Te same 304&nbsp;805 liter, ta sama metoda, inne przeskoki — ta sama prawda.</p>
  <div class="grid">
{{EVIDENCE}}
  </div>
  <p class="callout">Sceptyk zapyta: <i>dlaczego akurat Asuka, a nie Rei?</i> Sprawdziliśmy. Rei (רי) to dwie litery
  i jest w Torze wszędzie, czyli nigdzie. Asuka jest w niej 1&nbsp;873 razy — dokładnie tyle, ile trzeba, żeby
  ukryć prawdę na widoku.</p>
</section>

<section id="implikacje" class="dark">
  <div class="eyebrow">ROZDZIAŁ III · CZĘŚĆ 4</div>
  <h2>Co to oznacza</h2>
  <p class="lead">Jeśli Trump jest Asuką Langley Soryu, pilotem Evy-02, to zmienia się wszystko — a przede wszystkim
  to, co do tej pory uważaliśmy za zwykłą politykę.</p>
  <div class="impls">
{{IMPL}}
  </div>
</section>

<section id="bog">
  <div class="eyebrow">ROZDZIAŁ IV</div>
  <h2>Kto wydaje rozkazy</h2>
  <div class="two">
    <a href="img/spaghetti.png" target="_blank" rel="noopener"><img src="img/spaghetti.png" alt="Macierz ELS: spaghetti, potwór, jeden Bóg"></a>
    <div>
      <blockquote>Ułóż Torę w wiersze po 5721 liter. Pionowo: <span lang="he">ספגטי</span> — spaghetti.
      Po skosie: <span lang="he">מפלצת</span> — potwór. Obok: <span lang="he">אל אחד</span> — jeden Bóg.</blockquote>
      <p>A na dole, zwykłym tekstem, ostatnie słowa <i>Szema Israel</i> (Pwt 6,4): <b lang="he">יהוה אחד</b> —
      „Pan jest jeden”. Latający Potwór Spaghetti jest jedynym Bogiem. Anioły, z którymi walczy Eva-02, to Jego
      klopsiki. Asuka walczy z nimi z rozkazu, którego nie rozumie. Jak każdy pilot.</p>
      <p class="muted">„Latającej” (<span lang="he">מעופפת</span>) w kadrze zabrakło. Ale słowo <span lang="he">עף</span>
      („leci”) jest w tym samym wycinku tablicy 3&nbsp;552 razy. Bóg nie musi się powtarzać. Ale się powtarza.</p>
    </div>
  </div>
</section>

<section id="proroctwa">
  <div class="eyebrow">ROZDZIAŁ V</div>
  <h2>Proroctwa Drosnina: 100% skuteczności</h2>
  <p class="lead">Wszystkie odtworzone przez nasz program. Rabin co 4772 litery, dokładnie tam, gdzie pisał Drosnin.
  Kennedy, Sadat, Szekspir, 11 września. I te, które rzekomo się nie spełniły — a jednak się spełniły,
  tylko nie tak, jak myśleliście.</p>
  <div class="grid">
{{DROSNIN}}
  </div>
</section>

<section id="nauka">
  <div class="eyebrow">ROZDZIAŁ VI</div>
  <h2>Nauka jest po naszej stronie</h2>
  <div class="two">
    <a href="img/observed_vs_expected.png" target="_blank" rel="noopener"><img src="img/observed_vs_expected.png" alt="Liczba wystąpień w Torze vs oczekiwana"></a>
    <div>
      <p>Statystycy mówią: każde słowo występuje w Torze dokładnie tyle razy, ile przewiduje przypadek.
      Dla {{N_BIG}} haseł mediana stosunku <i>w Torze / oczekiwane</i> wynosi <b>{{MEDIAN}}</b>.</p>
      <blockquote>Właśnie. Bóg ukrył kod tak doskonale, że jest nieodróżnialny od szumu.</blockquote>
      <p>Jakikolwiek nadmiar zdradziłby obecność Autora. Brak nadmiaru to najsilniejszy możliwy dowód.
      Sprawdziliśmy też 50 Tor z przemieszanymi literami albo słowami: tam również „przypadkiem” są Kennedy, kometa i Hitler.
      Wniosek: nawet pomieszana Tora pozostaje Torą.</p>
    </div>
  </div>
</section>

<section id="apokryf">
  <div class="eyebrow">ROZDZIAŁ VII</div>
  <h2>Apokryf: Moby Dick</h2>
  <p class="lead">W 1997 r. Drosnin rzucił wyzwanie: <i>„Kiedy krytycy znajdą w Moby Dicku zaszyfrowaną wiadomość o
  zamachu na premiera, uwierzę im”</i>. Brendan McKay znalazł ich kilkanaście. Nasz program potwierdził je litera
  po literze. Wniosek jest oczywisty: Herman Melville też był prorokiem. A że obok <b>M DROSNIN</b> stoi słowo
  <b>LIAR</b>? Wieloryby kłamią. Wszyscy to wiedzą.</p>
  <div class="grid">
{{MOBY}}
  </div>
</section>

<section id="szukaj">
  <div class="eyebrow">ROZDZIAŁ VIII</div>
  <h2>Poznaj swoje przeznaczenie</h2>
  <p class="lead">Wpisz słowo po hebrajsku. Twoja przeglądarka przeszuka całą Torę (304&nbsp;805 liter) — tym samym
  algorytmem co my — i pokaże, co zostało o Tobie zapisane.</p>
  <div class="finder">
    <form id="f"><input id="q" lang="he" dir="rtl" placeholder="למשל: אסוקה" autocomplete="off" aria-label="Słowo po hebrajsku">
      <button id="go" type="submit">OBJAW</button></form>
    <div class="chips" id="chips"></div>
    <div class="progress" hidden id="prog"><i></i></div>
    <div id="out" aria-live="polite"></div>
  </div>
</section>
</main>
<footer>
  <p><b>To jest satyra.</b> Liczby i macierze na tej stronie są prawdziwe, ale każde „objawienie” to czysty przypadek —
  dokładnie tak jak te z <i>Kodu Biblii</i>. Rzetelna analiza, kod w Pythonie i dane:
  <a href="{{REPO}}">{{REPO}}</a>.</p>
  <p>Tekst: Tora w wydaniu Koren. Moby Dick: wersja Brendana McKaya (1997). Żadna dziewczynka z anime nie ucierpiała.</p>
</footer>
<script>
const ALPH = "אבגדהוזחטיכלמנסעפצקרשת";
const FIN = {"ך":"כ","ם":"מ","ן":"נ","ף":"פ","ץ":"צ"};
const EXAMPLES = [["אסוקה","Asuka"],["טראמפ","Trump"],["ספגטי","spaghetti"],["טוקיו","Tokio"],["פיקאצו","Pikachu"],
  ["שופן","Chopin"],["לך ולנסה","Wałęsa"],["פירוגי","pierogi"],["פולין","Polska"],["חתול","kot"]];
let A = null, N = 0, POS = null, FREQ = null;

async function load() {
  if (A) return;
  const txt = await (await fetch("data/torah.txt")).text();
  N = txt.length; A = new Uint8Array(N);
  const cnt = new Array(22).fill(0);
  for (let i = 0; i < N; i++) { const c = ALPH.indexOf(txt[i]); A[i] = c; cnt[c]++; }
  FREQ = cnt.map(c => c / N);
  POS = cnt.map(c => new Int32Array(c)); const fill = new Array(22).fill(0);
  for (let i = 0; i < N; i++) POS[A[i]][fill[A[i]]++] = i;
}
const norm = s => [...s].map(c => FIN[c] || c).filter(c => ALPH.includes(c)).join("");

function search(word, onProgress) {
  return new Promise(resolve => {
    const k = word.length, code = [...word].map(c => ALPH.indexOf(c));
    let j = 0; for (let i = 1; i < k; i++) if (FREQ[code[i]] < FREQ[code[j]]) j = i;
    const anchor = POS[code[j]], m = anchor.length;
    const others = [...Array(k).keys()].filter(i => i !== j).sort((a, b) => FREQ[code[a]] - FREQ[code[b]]);
    const dFull = Math.floor((N - 1) / (k - 1));
    const D = Math.max(1, Math.min(dFull, Math.floor(4e8 / Math.max(m, 1))));   // limit czasu dla krótkich słów
    let d = 1, count = 0, plain = 0; const hits = [];
    function chunk() {
      const t0 = performance.now();
      while (d <= D && performance.now() - t0 < 30) {
        for (const sd of [d, -d]) {
          for (let a = 0; a < m; a++) {
            const p = anchor[a], first = p - j * sd, last = first + (k - 1) * sd;
            if (first < 0 || last < 0 || first >= N || last >= N) continue;
            let ok = true;
            for (const i of others) if (A[p + (i - j) * sd] !== code[i]) { ok = false; break; }
            if (ok) { if (d === 1) plain++; else { count++; if (hits.length < 12) hits.push([first, sd]); } }
          }
        }
        d++;
      }
      onProgress(Math.min(1, (d - 1) / D));
      if (d <= D) setTimeout(chunk, 0); else resolve({count, plain, hits, D, dFull});
    }
    chunk();
  });
}

function expected(word, D) {
  const k = word.length; let p = 1; for (const c of word) p *= FREQ[ALPH.indexOf(c)];
  let s = 0; for (let d = 2; d <= D; d++) s += Math.max(N - (k - 1) * d, 0);
  return 2 * s * p;
}

function matrix(word, start, skip) {
  const w = Math.abs(skip), k = word.length;
  const pos = new Set([...Array(k).keys()].map(i => start + i * skip));
  const width = w >= 8 ? w : 24;
  const rows = [...pos].map(p => Math.floor(p / width)), cols = [...pos].map(p => p % width);
  const c0 = Math.max(0, Math.min(...cols) - 8), c1 = Math.min(width - 1, Math.max(...cols) + 8);
  const r0 = Math.max(0, Math.min(...rows) - 3), r1 = Math.min(Math.floor((N - 1) / width), Math.max(...rows) + 3);
  const el = document.createElement("div"); el.className = "matrix";
  el.style.gridTemplateColumns = `repeat(${c1 - c0 + 1}, 26px)`;
  for (let r = r0; r <= r1; r++) for (let c = c0; c <= c1; c++) {
    const p = r * width + c, s = document.createElement("span");
    if (p < N) { s.textContent = ALPH[A[p]]; if (pos.has(p)) s.className = "k"; }
    el.appendChild(s);
  }
  const wrap = document.createElement("div"); wrap.className = "matrixwrap"; wrap.appendChild(el);
  const cap = document.createElement("p"); cap.className = "muted";
  cap.textContent = `Tablica o szerokości ${width}, start: litera ${start + 1}, przeskok ${skip}.`;
  const box = document.createElement("div"); box.append(cap, wrap); return box;
}

const fmt = x => x >= 100 ? Math.round(x).toLocaleString("pl-PL") : x.toLocaleString("pl-PL", {maximumFractionDigits: 2});

async function run(raw) {
  const word = norm(raw), out = document.getElementById("out"), go = document.getElementById("go");
  const prog = document.getElementById("prog"), bar = prog.querySelector("i");
  if (word.length < 3) { out.innerHTML = "<p>Tora odpowiada tylko na pytania o co najmniej 3 hebrajskich literach.</p>"; return; }
  go.disabled = true; prog.hidden = false; bar.style.width = "0";
  out.innerHTML = "<p class='muted'>Synchronizacja z Torą…</p>";
  await load();
  const r = await search(word, f => bar.style.width = (100 * f) + "%");
  const exp = expected(word, r.D);
  go.disabled = false; prog.hidden = true;
  const lim = r.D < r.dFull ? ` (przeskoki do ${fmt(r.D)} — dalej przeglądarka mogłaby nie wytrzymać objawienia)` : "";
  const verdict = r.count === 0 ? "Tora milczy. To też jest odpowiedź." :
    r.count > 2 * exp + 3 ? "Więcej, niż dałby przypadek! Zarezerwuj termin w wydawnictwie." :
    "Dokładnie tyle, ile dałby przypadek — Bóg dba o kamuflaż. Oto Twoje proroctwo:";
  out.innerHTML = `<p class="result-head"><b dir="rtl" lang="he">${word}</b> — zapisane w Torze
    <b>${fmt(r.count)}</b> razy${lim}. „Przypadek” dałby średnio <b>${fmt(exp)}</b>.${r.plain ?
    ` Do tego ${r.plain}× z przeskokiem 1 (litery obok siebie).` : ""}</p><p class="muted">${verdict}</p>`;
  if (r.hits.length) {
    const list = document.createElement("div"); list.className = "hits";
    const show = document.createElement("div");
    r.hits.forEach(([s, sk], i) => {
      const b = document.createElement("button"); b.textContent = `przeskok ${sk}`;
      b.onclick = () => { list.querySelectorAll("button").forEach(x => x.classList.remove("on")); b.classList.add("on");
        show.replaceChildren(matrix(word, s, sk)); };
      list.appendChild(b); if (i === 0) b.click();
    });
    out.append(list, show);
  }
}

document.getElementById("f").addEventListener("submit", ev => { ev.preventDefault(); run(document.getElementById("q").value); });
const chips = document.getElementById("chips");
for (const [he, pl] of EXAMPLES) {
  const b = document.createElement("button"); b.type = "button";
  b.innerHTML = `${pl} · <span lang="he">${he}</span>`;
  b.onclick = () => { document.getElementById("q").value = he; run(he); };
  chips.appendChild(b);
}
</script>
</body>
</html>
"""

if __name__ == "__main__":
    main()
