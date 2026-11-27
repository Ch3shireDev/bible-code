# Kod Biblii — sprawdzam

W 1997 r. Michael Drosnin wydał *Kod Biblii* (*The Bible Code*): w Torze ukryte mają być zapowiedzi
przyszłych zdarzeń — zamachu na Rabina, Kennedy'ego, wojny w Zatoce, a w przyszłości „atomowego
holokaustu”. Metoda: wyrzuć spacje, czytaj co *n*-tą literę (ELS, *equidistant letter sequence*),
ułóż tekst w tabelę o szerokości *n* i szukaj „powiązanych” słów w pobliżu.

W 1997 r. trudno to było sprawdzić. Dziś cała Tora przeszukuje się w Pythonie w około sekundę na słowo.

**Wynik w jednym zdaniu:** wszystko, co pokazał Drosnin, da się odtworzyć — i dokładnie tak samo da się
to znaleźć w przemieszanej Torze, w Księgach Prorockich i w *Moby Dicku*; każde słowo występuje w Torze
tyle razy, ile przewiduje zwykły rachunek prawdopodobieństwa. A do tego Tora „objawia”, że
Latający Potwór Spaghetti jest jedynym Bogiem.

![Latający Potwór Spaghetti w Torze](results/img/spaghetti.png)

*Tora, tablica o szerokości 5721: „ספגטי” (spaghetti, pionowo), „מפלצת” (potwór), „אל אחד” (jeden Bóg),
a na dole, zwykłym tekstem, „יהוה אחד” — końcówka Szema Israel, „Pan jest jeden” (Pwt 6,4).*

## Wyniki

Szczegółowe raporty: [rewelacje](results/02_rewelacje.md) · [kontrole](results/03_kontrole.md) ·
[Moby Dick](results/04_moby_dick.md) · [Latający Potwór Spaghetti](results/05_spaghetti.md).

### 1. Rewelacje Drosnina da się odtworzyć

Wszystkie 17 haseł z *Kodu Biblii* i *Kodu Biblii II* (Rabin, Kennedy, Sadat, Clinton, Nixon, kometa
Shoemaker-Levy, Oklahoma City, wojna w Zatoce, Hitler, Szekspir, Edison, Newton, Einstein, 11 września,
„atomowy holokaust”, kometa uderzająca w Ziemię, zabójstwo Arafata) jest w Torze, przy każdym da się
ułożyć obrazek ze słowami powiązanymi. Macierze: [results/02_rewelacje.md](results/02_rewelacje.md).

![Rabin](results/img/claim_rabin.png)

### 2. …ale każde słowo występuje dokładnie tyle razy, ile daje przypadek

![obserwowane vs oczekiwane](results/img/observed_vs_expected.png)

Dla 86 słów z oczekiwaną liczbą wystąpień > 5 mediana stosunku *obserwowane / oczekiwane* to **1,01**.
Dla 28 rzadkich haseł (oczekiwane < 1) suma oczekiwanych to 3,02, a znalazło się 4 (Rabin, Einstein,
Icchak Szamir, „atomowy holokaust”) — p = 0,36, czyli nic nadzwyczajnego. A z 38 sławnych ludzi, których
Drosnin nie pokazywał, w Torze „zakodowanych” jest 26: m.in. Chopin, Maria Curie (4×), Lech Wałęsa (12×),
Stalin, Mozart, Elvis, Madonna, Trump, Putin i Pikachu (63×).

Kluczowy mechanizm: krótkie słowa występują jako ELS dziesiątki tysięcy razy (Kennedy, כנדי: 137 038 razy),
a Drosnin wybierał z nich to jedno, przy którym obrazek „wyszedł”. „יצחק רבין” jest rzadki (oczekiwane
0,10 w losowym tekście, ~9% szans), ale Drosnin nie publikował listy haseł, których szukał bez skutku — pokazywał tylko te, które
się znalazły.

### 3. Tak samo wychodzi w tekstach bez żadnego kodu

- **„Żyjący premierzy”**: nazwiska premierów Izraela + „zabójca / zabije / zamordowany / umrze”. Rabin
  (jedyny zamordowany) jest na **3. miejscu z 14** — „ciaśniej” zabójstwo „zapowiadają” Szimon Peres
  i Menachem Begin, obaj zmarli śmiercią naturalną.
- **Tora z przemieszanymi literami / słowami** (po 25 tekstów): Fisher łącznie p = 0,07 (litery)
  i p = 0,24 (słowa) — brak istotnej różnicy. Pojedyncze p < 0,05 (3 z 14 przy literach) to
  mniej więcej tyle, ile daje wielokrotne testowanie, a każde z nich da się wyjaśnić (np. przy Szekspirze
  Tora ma po prostu 19 wystąpień klucza zamiast oczekiwanych 8,5, więc ma więcej „losów”).
- **Księgi Prorockie** wypadły zwykle nieco gorzej od Tory: Tora ciaśniej w 11 z 14 haseł obecnych w obu
  tekstach (Rabina, Einsteina i „atomowego holokaustu” w Prorokach nie ma wcale). Zgadza się to
  z częstościami liter: w Prorokach jest więcej ו i י, a mniej ה i ט, więc wiele kluczy ma mniej
  wystąpień (Szekspir 3 zamiast 19, Arafat 2 722 zamiast 4 401), a procedura wybiera najlepsze z nich.
  To jeden tekst kontrolny, więc to tylko wskazówka — rzetelnym testem są tu potasowane Tory powyżej.
- **Moby Dick**: Drosnin w 1997 r.: *„Kiedy krytycy znajdą w Moby Dicku zaszyfrowaną wiadomość o
  zamachu na premiera, uwierzę im”*. McKay znalazł Indirę Gandhi, Trockiego, Martina Luthera Kinga,
  Kennedy'ego, Lincolna, Rabina, księżnę Dianę… Nasz kod potwierdza wszystkie jego pozycje litera po
  literze. Do tego „M DROSNIN” krzyżuje się ze zwykłym słowem **LIAR** (kłamca):

![Drosnin w Moby Dicku](results/img/moby_mdrosnin.png)

### 4. Zapowiedzi, które dziś można rozliczyć

| Zapowiedź Drosnina | Co się stało |
|---|---|
| „Atomowy holokaust” / wojna światowa w 2000 lub 2006 r. | nie było |
| Kometa uderzy w Ziemię w 2006, 2010 albo 2012 r. | nie uderzyła |
| Zabójstwo Arafata | zmarł w szpitalu w Paryżu w 2004 r. |

Te hasła są w Torze tak samo „zakodowane” jak trafione — co jest najlepszym dowodem, że metoda niczego
nie przewiduje.

### 5. Bonus: Latający Potwór Spaghetti

Słowa ספגטי (spaghetti), מפלצת (potwór), מעופפת (latająca), a nawet פסטפרי (pastafari, 1×) są w Torze
— tyle razy, ile przewiduje przypadek. Przy ścisłych regułach (okno ±10 wierszy wokół wersetu Pwt 4,35
lub wokół „spaghetti”, dowolna szerokość od 30 do 60 000) **nie ma ani jednego układu** — rzetelna
metoda nic nie znajduje. Ale wystarczy poluzować reguły do poziomu Drosnina (okno ±15 wierszy, szerokość
= przeskok/n dla n ≤ 200), żeby powstało 12 układów „spaghetti + potwór”, a najlepszy stawia obok nich
„jeden Bóg” i „Pan jest jeden” z Szema Israel (obrazek na górze). „Latającej” zabrakło — ale słowo „עף”
(leci) występuje w tym samym wycinku tablicy 3 552 razy.

## Tekst

[`data/torah_koren.txt`](data/torah_koren.txt) — Tora w wydaniu Koren (tym samym, którego używali
Rips, Witztum i Drosnin): **304 805 liter**, 79 977 słów, bez samogłosek i znaków kantylacji.
Pobrana z repozytorium [attacker-312231123/Kabbalah](https://github.com/attacker-312231123/Kabbalah)
(oryginał w kodowaniu Windows-1255, tu przekonwertowany do UTF-8). Liczba liter się zgadza,
podział na księgi też (Rdz 78 064, Wj 63 529, Kpł 44 790, Lb 63 530, Pwt 54 892), a najlepszy test
zgodności to sam Drosnin: **„יצחק רבין” jest dokładnie tam, gdzie mówi książka — przeskok 4772,
Pwt, a litera צ jest wspólna z „רוצח אשר ירצח” (Pwt 4,42).**

Teksty kontrolne:

- [`data/moby_dick_mckay.txt`](data/moby_dick_mckay.txt) — *Moby Dick* w wersji, na której Brendan McKay
  w 1997 r. odpowiedział na wyzwanie Drosnina ([strona McKaya](https://users.cecs.anu.edu.au/~bdm/dilugim/moby.html)).
- [`data/neviim_control.txt`](data/neviim_control.txt) — Joz, Sdz, 1–2 Sm, 1–2 Krl, Iz
  (Sefaria, *Tanach with Text Only*), przycięte do 304 805 liter: prawdziwy hebrajski tekst biblijny,
  którego nikt nie uważa za zaszyfrowany.
- 25 Tor z losowo przemieszanymi literami i 25 z przemieszanymi słowami.

## Jak uruchomić

Potrzebny Python 3.10+ z `numpy`, `scipy`, `matplotlib`.

```bash
python3 scripts/02_claims.py
```

```bash
python3 scripts/03_controls.py
```

```bash
python3 scripts/04_moby_dick.py
```

```bash
python3 scripts/05_spaghetti.py
```

Memy i strona:

```bash
python3 scripts/06_memes.py
```

```bash
python3 scripts/build_site.py
```

`build_site.py` składa statyczną stronę w [`docs/`](docs/) (galerie rewelacji, memów i Moby Dicka,
statystyki oraz wyszukiwarka ELS działająca w przeglądarce na pełnym tekście Tory). Publikacja:
w ustawieniach repozytorium na GitHubie *Settings → Pages → Build and deployment → Deploy from a branch*,
gałąź `master`, folder `/docs`. Lokalny podgląd:

```bash
python3 -m http.server 8765 --directory docs
```

Każdy skrypt zapisuje raport `results/0N_*.md` i obrazki w `results/img/`. Skrypt kontrolny
trwa kilka minut na 12 rdzeniach, pozostałe — sekundy do minuty.

## Kod

- [`biblecode/els.py`](biblecode/els.py) — wyszukiwanie ELS (wszystkie przeskoki, oba kierunki;
  kotwica na najrzadszej literze i kaskadowe filtrowanie w numpy), wyszukiwanie w wycinku tablicy,
  oczekiwana liczba trafień.
- [`biblecode/analysis.py`](biblecode/analysis.py) — procedura Drosnina: wybierz wystąpienie klucza,
  ułóż tablicę, znajdź najciaśniejsze ułożenie słów powiązanych.
- [`biblecode/claims.py`](biblecode/claims.py) — lista rewelacji z *Kodu Biblii* i *Kodu Biblii II*
  oraz listy kontrolne.
- [`biblecode/plot.py`](biblecode/plot.py) — macierze w stylu ilustracji z książki.

## Zastrzeżenia

- Pisownia hebrajska: Rabin jest zweryfikowany co do litery; pozostałe hasła to standardowa współczesna
  pisownia, którą Drosnin też stosował, ale nie zawsze wiem, którą wersję wybrał (np. כנדי vs. קנדי).
  To zresztą element problemu — każda dodatkowa pisownia to kolejny los na loterii.
- Słowa powiązane dobrałem *przed* uruchomieniem wyszukiwania i są stałe dla Tory i kontroli.
  Drosnin dobierał je, patrząc na tablicę — co tylko ułatwia „trafienia”.
- Ani Drosnin, ani tym bardziej ja nie mamy jednej obiektywnej miary „niesamowitości” obrazka.
  Używam pola najmniejszego prostokąta obejmującego klucz i słowo — prosto i tak samo dla wszystkich tekstów.
