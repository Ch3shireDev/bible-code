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


def main():
    DOCS.mkdir(exist_ok=True)
    (DOCS / "img").mkdir(exist_ok=True)
    (DOCS / "data").mkdir(exist_ok=True)
    for p in (RES / "img").glob("*.png"):
        shutil.copy2(p, DOCS / "img" / p.name)
    T = load_torah()
    (DOCS / "data" / "torah.txt").write_text(T.letters, encoding="utf-8")
    (DOCS / ".nojekyll").write_text("")

    claims = {r["id"]: r for r in json.loads((RES / "claims.json").read_text())}
    memes = json.loads((RES / "memes.json").read_text())
    ctrl = json.loads((RES / "controls.json").read_text())

    # --- Drosnin
    drosnin_cards = []
    for c in CLAIMS:
        r = claims[c.id]
        if "key_skip" not in r:
            continue
        body = stat(r["n_key"], r["expected_key"]) + terms_list(r["terms"], lambda t: c.related[t["term"]])
        if c.prediction:
            body += f'<p class="fail">❌ {e(c.outcome)}</p>'
        drosnin_cards.append(card(f"claim_{c.id}.png", c.title, body,
                                  "PRZEPOWIEDNIA" if c.prediction else "TRAFIONE?!", f"{c.key} · {c.key_pl}"))

    # --- memy
    meme_cards = []
    for m in memes:
        if "width" not in m:
            continue
        body = stat(m["n_key"], m["expected_key"]) + terms_list(m["terms"], lambda t: t["pl"])
        meme_cards.append(card(f"meme_{m['id']}.png", m["title"], body, "OBJAWIONE", f"{m['key']} · {m['key_pl']}"))

    moby_cards = [card(f"moby_{k}.png", who, "", "MOBY DICK") for k, who in MOBY]

    # --- premierzy
    pms = sorted(ctrl["pms"], key=lambda x: (x[2] is None, x[2] if x[2] is not None else 0))
    names = {"רבין": "Icchak Rabin", "פרס": "Szimon Peres", "בגין": "Menachem Begin", "נתניהו": "Binjamin Netanjahu",
             "שרון": "Ariel Szaron", "אשכול": "Lewi Eszkol", "לפיד": "Jair Lapid", "בנט": "Naftali Bennett",
             "שמיר": "Icchak Szamir", "אולמרט": "Ehud Olmert", "מאיר": "Golda Meir", "ברק": "Ehud Barak",
             "שרת": "Mosze Szaret", "בן גוריון": "Dawid Ben Gurion"}
    pm_rows = "".join(
        f'<tr{" class=hl" if s == "רבין" else ""}><td>{i}</td><td>{e(names[s])} <span lang="he">{e(s)}</span></td>'
        f'<td>{"tak" if s == "רבין" else "nie"}</td><td>{fmt(sc) if sc is not None else "—"}</td></tr>'
        for i, (s, n, sc, _) in enumerate(pms, 1))
    rabin_rank = [p[0] for p in pms].index("רבין") + 1

    counts = ctrl["counts"]
    big = sorted(o / x for _, o, x in counts if x > 5)
    median_ratio = big[len(big) // 2]

    page = TEMPLATE
    for k, v in {
        "{{DROSNIN}}": "\n".join(drosnin_cards),
        "{{MEMES}}": "\n".join(meme_cards),
        "{{MOBY}}": "\n".join(moby_cards),
        "{{PM_ROWS}}": pm_rows,
        "{{RABIN_RANK}}": str(rabin_rank),
        "{{N_PM}}": str(len(pms)),
        "{{MEDIAN}}": fmt(median_ratio),
        "{{N_BIG}}": str(len(big)),
        "{{REPO}}": REPO,
    }.items():
        page = page.replace(k, v)
    (DOCS / "index.html").write_text(page, encoding="utf-8")
    print("docs/index.html", len(page) // 1024, "KB;", len(drosnin_cards), "rewelacji,", len(meme_cards), "memów")


TEMPLATE = r"""<!doctype html>
<html lang="pl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Kod Biblii — wszystko się zgadza</title>
<meta name="description" content="Weryfikacja „Kodu Biblii” Drosnina: ELS w Torze, Moby Dick i memy objawione.">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>📜</text></svg>">
<style>
:root{--bg:#f7f3ea;--paper:#fffdf8;--ink:#1f2328;--muted:#6e7781;--line:#e3dccd;--accent:#c8102e;--blue:#2a78d6;--good:#008300}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
[lang=he]{font-family:"Noto Sans Hebrew","Arial Hebrew","David",system-ui,sans-serif}
a{color:var(--blue)}
header.hero{background:#1b1a17;color:#f7f3ea;padding:64px 20px 56px;text-align:center}
.hero .kicker{display:inline-block;background:var(--accent);color:#fff;font-weight:800;letter-spacing:.08em;padding:4px 10px;font-size:13px;transform:rotate(-2deg)}
.hero h1{font-family:Georgia,"Times New Roman",serif;font-size:clamp(36px,6vw,68px);line-height:1.05;margin:18px auto 14px;max-width:900px}
.hero p{max-width:720px;margin:0 auto;color:#d8d2c4;font-size:19px}
nav{position:sticky;top:0;z-index:5;background:rgba(247,243,234,.95);backdrop-filter:blur(6px);border-bottom:1px solid var(--line)}
nav ul{display:flex;gap:4px 18px;flex-wrap:wrap;justify-content:center;list-style:none;margin:0;padding:10px 16px}
nav a{color:var(--ink);text-decoration:none;font-weight:600;font-size:15px}
nav a:hover{color:var(--accent)}
main{max-width:1180px;margin:0 auto;padding:0 20px 80px}
section{padding:56px 0 8px}
h2{font-family:Georgia,"Times New Roman",serif;font-size:clamp(28px,4vw,40px);margin:0 0 8px}
.lead{font-size:19px;max-width:820px;margin:0 0 24px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(330px,1fr));gap:20px;align-items:start}
.card{margin:0;background:var(--paper);border:1px solid var(--line);border-radius:10px;overflow:hidden;box-shadow:0 1px 2px rgba(0,0,0,.04)}
.card img{display:block;width:100%;height:340px;object-fit:contain;object-position:top;background:#fff;border-bottom:1px solid var(--line)}
.card figcaption{padding:14px 16px 16px}
.card h3{margin:6px 0 2px;font-size:19px;line-height:1.3}
.card .he{font-size:16px;color:var(--muted)}
.badge{display:inline-block;background:var(--accent);color:#fff;font-size:11px;font-weight:800;letter-spacing:.06em;padding:2px 7px;border-radius:3px}
.stat{font-size:14px;margin:8px 0 4px;color:var(--muted)}
.stat b{color:var(--ink)}
.terms{margin:6px 0 0;padding-left:18px;font-size:14px}
.muted{color:var(--muted)}
.fail{margin:8px 0 0;font-weight:700;color:var(--accent);font-size:15px}
.feature{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:28px;align-items:center;background:var(--paper);border:1px solid var(--line);border-radius:12px;padding:24px}
.feature img{width:100%;border-radius:6px;border:1px solid var(--line);background:#fff}
@media (max-width:820px){.feature{grid-template-columns:1fr}}
.callout{background:#fff4d6;border-left:4px solid #eda100;padding:14px 18px;border-radius:6px;margin:18px 0}
table{border-collapse:collapse;width:100%;font-size:15px;background:var(--paper)}
th,td{text-align:left;padding:7px 10px;border-bottom:1px solid var(--line)}
th{font-size:13px;text-transform:uppercase;letter-spacing:.04em;color:var(--muted)}
tr.hl td{background:#fde8ea;font-weight:700}
.two{display:grid;grid-template-columns:1fr 1fr;gap:28px;align-items:start}
@media (max-width:820px){.two{grid-template-columns:1fr}}
.steps{counter-reset:s;list-style:none;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px}
.steps li{background:var(--paper);border:1px solid var(--line);border-radius:10px;padding:14px 16px}
.steps li::before{counter-increment:s;content:counter(s);display:inline-grid;place-items:center;width:28px;height:28px;border-radius:50%;background:var(--ink);color:#fff;font-weight:700;margin-bottom:6px}
/* wyszukiwarka */
.finder{background:var(--paper);border:1px solid var(--line);border-radius:12px;padding:22px}
.finder form{display:flex;gap:10px;flex-wrap:wrap}
.finder input{flex:1 1 240px;font-size:24px;padding:10px 14px;border:2px solid var(--ink);border-radius:8px;direction:rtl;font-family:"Noto Sans Hebrew","Arial Hebrew",system-ui,sans-serif}
.finder button{font-size:17px;font-weight:700;padding:10px 20px;border:0;border-radius:8px;background:var(--accent);color:#fff;cursor:pointer}
.finder button:disabled{opacity:.5;cursor:wait}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0 4px}
.chips button{background:#efe8d8;color:var(--ink);font-size:14px;font-weight:600;padding:5px 10px;border-radius:999px}
.chips button span{font-family:"Noto Sans Hebrew","Arial Hebrew",system-ui,sans-serif}
#out{margin-top:16px}
.result-head{font-size:18px}
.result-head b{font-size:22px}
.hits{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0}
.hits button{font:13px ui-monospace,monospace;background:#fff;border:1px solid var(--line);border-radius:6px;padding:3px 8px;cursor:pointer;color:var(--ink)}
.hits button.on{background:var(--blue);color:#fff;border-color:var(--blue)}
.matrix{display:inline-grid;gap:2px;direction:rtl;margin-top:8px;font-family:"Noto Sans Hebrew","Arial Hebrew",system-ui,sans-serif}
.matrix span{width:26px;height:26px;display:grid;place-items:center;font-size:16px;color:#9aa1a9;border-radius:4px}
.matrix span.k{background:var(--blue);color:#fff;font-weight:700}
.matrixwrap{overflow-x:auto;padding-bottom:6px}
.progress{height:6px;background:#efe8d8;border-radius:3px;overflow:hidden;margin-top:12px}
.progress i{display:block;height:100%;width:0;background:var(--accent)}
footer{border-top:1px solid var(--line);padding:30px 20px;text-align:center;color:var(--muted);font-size:14px}
</style>
</head>
<body>
<header class="hero">
  <span class="kicker">SZOKUJĄCE ODKRYCIE</span>
  <h1>Tora objawia: Latający Potwór Spaghetti jest jedynym Bogiem</h1>
  <p>…a Trump jest dziewczynką z anime, Netanjahu femboyem, a Epstein nie popełnił samobójstwa.
  Wszystko „zakodowane” w 304&nbsp;805 literach Tory metodą z bestsellera <i>Kod Biblii</i> Michaela Drosnina.
  Sprawdziliśmy w Pythonie, jak to działa — i dlaczego to bzdura.</p>
</header>
<nav><ul>
  <li><a href="#fsm">Potwór Spaghetti</a></li>
  <li><a href="#metoda">Metoda</a></li>
  <li><a href="#drosnin">Rewelacje Drosnina</a></li>
  <li><a href="#memy">Memy objawione</a></li>
  <li><a href="#prawda">Dlaczego to bzdura</a></li>
  <li><a href="#moby">Moby Dick</a></li>
  <li><a href="#szukaj">Znajdź swoją przepowiednię</a></li>
</ul></nav>
<main>

<section id="fsm">
  <div class="feature">
    <a href="img/spaghetti.png" target="_blank" rel="noopener"><img src="img/spaghetti.png" alt="Macierz ELS: spaghetti, potwór, jeden Bóg"></a>
    <div>
      <span class="badge">OBJAWIENIE</span>
      <h2>Spaghetti · potwór · „Pan jest jeden”</h2>
      <p>Ułóż Torę w wiersze po 5721 liter i patrz: pionowo, co 45&nbsp;768 liter, czyta się
      <b lang="he">ספגטי</b> (spaghetti). Po skosie — <b lang="he">מפלצת</b> (potwór). Obok — <b lang="he">אל אחד</b>
      (jeden Bóg). A na samym dole, zwykłym tekstem, końcówka modlitwy <i>Szema Israel</i> (Pwt 6,4):
      <b lang="he">יהוה אחד</b> — „Pan jest jeden”.</p>
      <p class="callout">Prawda: przy uczciwych, ścisłych regułach takiego układu <b>nie ma ani jednego</b>.
      Pojawia się dopiero po poluzowaniu reguł do poziomu Drosnina — a „latającej” (<span lang="he">מעופפת</span>)
      i tak zabrakło. Ale słowo <span lang="he">עף</span> („leci”) jest w tym wycinku tablicy 3&nbsp;552 razy.
      Pastafarianie mogą wybrać dowolne.</p>
    </div>
  </div>
</section>

<section id="metoda">
  <h2>Jak „znaleźć” przepowiednię</h2>
  <p class="lead">Metoda z <i>Kodu Biblii</i> (1997) nazywa się ELS — <i>equidistant letter sequence</i>,
  ciąg liter w równych odstępach. Każdy może to zrobić w domu:</p>
  <ol class="steps">
    <li>Weź hebrajski tekst Tory (wydanie Koren, 304&nbsp;805 liter) i wyrzuć spacje.</li>
    <li>Szukaj słowa, czytając co <i>n</i>-tą literę — w przód lub w tył, dla dowolnego <i>n</i>.</li>
    <li>Ułóż tekst w tabelę o szerokości <i>n</i>: znalezione słowo staje się pionową kolumną.</li>
    <li>Rozejrzyj się wokół i wypisz wszystko, co pasuje do historii. Nie pasuje? Zmień pisownię, szerokość albo hasło.</li>
  </ol>
  <p>W 1997 r. weryfikacja wymagała superkomputera i cierpliwości. Dziś Python przeszukuje całą Torę
  w sekundę na słowo — <a href="#szukaj">spróbuj sam niżej</a>.</p>
</section>

<section id="drosnin">
  <h2>Rewelacje Drosnina — odtworzone</h2>
  <p class="lead">Wszystkie poniższe układy znalazł nasz program, tą samą metodą co w książce.
  Najsłynniejszy — <span lang="he">יצחק רבין</span> co 4772 litery, krzyżujący się z „zabójca, który zabije” —
  jest dokładnie tam, gdzie pisał Drosnin. Zwróć uwagę na liczby pod obrazkami: <b>ile razy słowo jest w Torze</b>
  i <b>ile razy byłoby w zupełnie losowym tekście</b>.</p>
  <div class="grid">
{{DROSNIN}}
  </div>
</section>

<section id="memy">
  <h2>Memy objawione</h2>
  <p class="lead">Skoro metoda działa na Rabina, działa na wszystko. Te same reguły, te same 304&nbsp;805 liter,
  tylko hasła głupsze. Gdy jakiegoś słowa zabrakło, robiliśmy jak Drosnin: braliśmy synonim.</p>
  <div class="grid">
{{MEMES}}
  </div>
</section>

<section id="prawda">
  <h2>Dlaczego to bzdura</h2>
  <div class="two">
    <div>
      <h3>Każde słowo jest w Torze tyle razy, ile daje przypadek</h3>
      <p>Z częstości liter da się policzyć, ile razy słowo „powinno” wystąpić jako ELS w losowym tekście.
      Dla {{N_BIG}} haseł (przepowiednie Drosnina, słowa powiązane, sławni ludzie) mediana stosunku
      <i>w Torze / oczekiwane</i> wynosi <b>{{MEDIAN}}</b>. Kennedy (<span lang="he">כנדי</span>) jest w Torze
      137&nbsp;038 razy — wybierz to jedno, przy którym obrazek wygląda najlepiej.</p>
      <a href="img/observed_vs_expected.png" target="_blank" rel="noopener"><img src="img/observed_vs_expected.png" alt="Obserwowane vs oczekiwane" style="width:100%;border:1px solid var(--line);border-radius:6px;background:#fff"></a>
    </div>
    <div>
      <h3>„Żyjący premierzy”</h3>
      <p>Nazwiska wszystkich premierów Izraela i słowa „zabójca”, „zabije”, „zamordowany”, „umrze”.
      Zamordowany został tylko Rabin. W rankingu „najmocniejszej przepowiedni” jest
      <b>{{RABIN_RANK}}. na {{N_PM}}</b>.</p>
      <table><thead><tr><th>#</th><th>Premier</th><th>Zamordowany</th><th>Wynik (mniej = „mocniej”)</th></tr></thead>
      <tbody>{{PM_ROWS}}</tbody></table>
      <h3>Potasowana Tora</h3>
      <p>Te same hasła w 25 Torach z wymieszanymi literami i 25 z wymieszanymi słowami — tekstach,
      w których z definicji nie ma żadnego przesłania. Łączny test: brak istotnej różnicy
      (p = 0,07 i 0,24). Szczegóły w <a href="{{REPO}}/blob/master/results/03_kontrole.md">raporcie</a>.</p>
      <h3>Przepowiednie, które się nie spełniły</h3>
      <p>Atomowy holokaust w 2000 lub 2006 r., kometa w 2006/2010/2012, zastrzelenie Arafata — w Torze
      „zakodowane” równie pięknie jak trafienia.</p>
    </div>
  </div>
</section>

<section id="moby">
  <h2>Moby Dick też przepowiada zamachy</h2>
  <p class="lead">Drosnin w 1997 r.: <i>„Kiedy krytycy znajdą w Moby Dicku zaszyfrowaną wiadomość o zamachu
  na premiera, uwierzę im”</i>. Matematyk Brendan McKay znalazł ich kilkanaście. Nasz program potwierdził
  wszystkie jego pozycje litera po literze — i znalazł bonus: <b>M DROSNIN</b> krzyżuje się ze zwykłym
  słowem <b>LIAR</b> (kłamca).</p>
  <div class="grid">
{{MOBY}}
  </div>
</section>

<section id="szukaj">
  <h2>Znajdź swoją przepowiednię</h2>
  <p class="lead">Wpisz słowo po hebrajsku. Przeszukamy całą Torę (304&nbsp;805 liter) w Twojej przeglądarce
  i powiemy, ile razy słowo jest „zakodowane” — oraz ile razy byłoby w losowym tekście.</p>
  <div class="finder">
    <form id="f"><input id="q" lang="he" dir="rtl" placeholder="למשל: ספגטי" autocomplete="off" aria-label="Słowo po hebrajsku">
      <button id="go" type="submit">Szukaj</button></form>
    <div class="chips" id="chips"></div>
    <div class="progress" hidden id="prog"><i></i></div>
    <div id="out" aria-live="polite"></div>
  </div>
</section>
</main>
<footer>
  <p>Kod, dane i pełne raporty: <a href="{{REPO}}">{{REPO}}</a>. Tekst: Tora w wydaniu Koren.
  Moby Dick: wersja Brendana McKaya (1997).</p>
  <p>Wszystkie przepowiednie na tej stronie są dziełem czystego przypadku. Dokładnie tak jak te z książki.</p>
</footer>
<script>
const ALPH = "אבגדהוזחטיכלמנסעפצקרשת";
const FIN = {"ך":"כ","ם":"מ","ן":"נ","ף":"פ","ץ":"צ"};
const EXAMPLES = [["ספגטי","spaghetti"],["פיקאצו","Pikachu"],["שופן","Chopin"],["לך ולנסה","Wałęsa"],
  ["קופרניקוס","Kopernik"],["פירוגי","pierogi"],["חתול","kot"],["טראמפ","Trump"],["פולין","Polska"],["ורשה","Warszawa"]];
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
  const ncol = c1 - c0 + 1;
  const el = document.createElement("div"); el.className = "matrix";
  el.style.gridTemplateColumns = `repeat(${ncol}, 26px)`;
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
  if (word.length < 3) { out.innerHTML = "<p>Wpisz co najmniej 3 hebrajskie litery.</p>"; return; }
  go.disabled = true; prog.hidden = false; bar.style.width = "0";
  out.innerHTML = "<p class='muted'>Wczytuję Torę i szukam…</p>";
  await load();
  const r = await search(word, f => bar.style.width = (100 * f) + "%");
  const exp = expected(word, r.D);
  go.disabled = false; prog.hidden = true;
  const lim = r.D < r.dFull ? ` (przeskoki do ${fmt(r.D)}, żeby nie zawiesić przeglądarki)` : "";
  out.innerHTML = `<p class="result-head"><b dir="rtl" lang="he">${word}</b> jest w Torze jako ELS
    <b>${fmt(r.count)}</b> razy${lim}. W losowym tekście o tych samych częstościach liter byłoby średnio
    <b>${fmt(exp)}</b>.${r.plain ? ` Do tego ${r.plain}× z przeskokiem 1 (litery obok siebie, także na styku słów).` : ""}</p>
    <p class="muted">${r.count === 0 ? "Nie ma — Drosnin zmieniłby teraz pisownię." :
      (r.count > 2 * exp + 3 ? "Więcej niż przeciętnie — gratulacje, w sam raz na bestseller." :
      "Czyli dokładnie tyle, ile daje przypadek. Ale obrazek i tak wygląda groźnie:")}</p>`;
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
