# 2. Rewelacje Drosnina — odtworzenie w Torze (Koren, 304 805 liter)

Dla każdego słowa-klucza szukamy wszystkich ELS (dowolny przeskok, oba kierunki), spośród nich (do 200 o najmniejszym przeskoku) wybieramy ten, przy którym słowa powiązane leżą najciaśniej. Tablica ma szerokość = |przeskok klucza|; słowa powiązane szukamy z dowolnym przeskokiem w wycinku 41 kolumn × (klucz ± 12 wierszy). **Pole** = liczba liter w najmniejszym prostokącie obejmującym klucz i dane słowo.

| Rewelacja | Klucz | Trafień ELS w Torze | Oczekiwane w losowym tekście | Wybrany przeskok | Miejsce | Słowa powiązane (przeskok, pole) |
|---|---|---:|---:|---:|---|---|
| Zamach na Icchaka Rabina (1995) | יצחק רבין (Icchak Rabin) | 1 | 0,10 | 4772 | Księga Powtórzonego Prawa, 8% księgi | רוצח אשר ירצח = zabójca, który zabije (1, 88); עמיר = Amir (zabójca) (9543, 81); ~~תל אביב~~ = Tel Awiw (brak); ~~תשנו~~ = rok 5756 (1995/96) (brak) |
| Zamach na J.F. Kennedy'ego (1963) | כנדי (Kennedy) | 137 038 | 134 489 | -62 | Księga Wyjścia, 34% księgi | ימות = umrze (-64, 77); דלס = Dallas (-65, 48); ~~אוסולד~~ = Oswald (brak); נשיא = prezydent (-434, 22) |
| Zamach na Anwara Sadata (1981) | סדאת (Sadat) | 22 167 | 22 462 | 351 | Księga Wyjścia, 12% księgi | נרצח = zamordowany (-1, 75); ירה = strzelił (350, 24); מצרים = Egipt (1, 30) |
| Bill Clinton prezydentem | קלינטון (Clinton) | 4 | 2,22 | 33720 | Księga Rodzaju, 38% księgi | נשיא = prezydent (1, 35); ~~הבית הלבן~~ = Biały Dom (brak) |
| Afera Watergate | ניקסון (Nixon) | 48 | 38,28 | 6799 | Księga Wyjścia, 31% księgi | ~~ווטרגייט~~ = Watergate (brak); נשיא = prezydent (6800, 24); ~~התפטר~~ = podał się do dymisji (brak) |
| Kometa Shoemaker-Levy uderza w Jowisza (1994) | שומכר לוי (Shoemaker-Levy) | 12 | 9,57 | 8993 | Księga Kapłańska, 24% księgi | צדק = Jowisz (-17989, 224); ~~שביט~~ = kometa (brak); תשנד = rok 5754 (1994) (-17984, 198) |
| Zamach w Oklahoma City (1995) | אוקלהומה (Oklahoma) | 11 | 8,98 | 2384 | Księga Kapłańska, 93% księgi | טרור = terror (-7157, 323); בנין = budynek (2379, 189); תשנה = rok 5755 (1995) (2386, 128) |
| Wojna w Zatoce (1991) | סדאם (Saddam) | 30 868 | 31 397 | 206 | Księga Liczb, 27% księgi | חוסין = Husajn (-618, 104); ~~עיראק~~ = Irak (brak); ~~טילים~~ = rakiety (brak); תשנא = rok 5751 (1991) (-201, 112) |
| Hitler i Holokaust | היטלר (Hitler) | 6 290 | 5 508 | -31 | Księga Rodzaju, 13% księgi | נאצי = nazista (-1, 77); שואה = zagłada (62, 18); ~~גרמניה~~ = Niemcy (brak) |
| Szekspir | שקספיר (Szekspir) | 19 | 8,54 | -3949 | Księga Kapłańska, 49% księgi | המלט = Hamlet (11844, 180); מקבת = Makbet (-11848, 48); מחזה = sztuka (-23701, 418) |
| Edison i żarówka | אדיסון (Edison) | 117 | 110 | 5612 | Księga Wyjścia, 11% księgi | חשמל = elektryczność (-5610, 70); נורה = żarówka (-28057, 160); אור = światło (22448, 9) |
| Newton i grawitacja | ניוטון (Newton) | 264 | 245 | 5187 | Księga Wyjścia, 41% księgi | ~~כבידה~~ = grawitacja (brak); משיכה = przyciąganie (3, 84) |
| Einstein i względność | איינשטיין (Einstein) | 1 | 0,08 | -16498 | Księga Liczb, 86% księgi | ~~יחסות~~ = względność (brak); מדע = nauka (-49497, 63); ~~גאון~~ = geniusz (brak) |
| 11 września (Kod Biblii II) | בן לאדן (bin Laden) | 308 | 310 | -8425 | Księga Liczb, 87% księgi | מגדלים = wieże (1, 160); מטוס = samolot (33702, 160); ~~תאומים~~ = bliźniacze (brak); תשסא = rok 5761 (2001) (-25272, 130) |
| Atomowy holokaust / wojna światowa (2000 lub 2006) | שואה אטומית (atomowy holokaust) | 1 | 0,01 | -3133 | Księga Powtórzonego Prawa, 28% księgi | ~~ירושלים~~ = Jerozolima (brak); ~~אחרית הימים~~ = koniec dni (brak); ~~תשסו~~ = rok 5766 (2006) (brak); תשס = rok 5760 (2000) (-12530, 90); ~~מלחמת עולם~~ = wojna światowa (brak) |
| Kometa uderzy w Ziemię (2006 / 2010 / 2012) | שביט (kometa) | 48 856 | 52 021 | -30 | Księga Liczb, 96% księgi | ~~כדור הארץ~~ = kula ziemska (brak); תשסו = rok 5766 (2006) (139, 345); תשע = rok 5770 (2010) (-150, 11); תשעב = rok 5772 (2012) (-150, 16); יכה = uderzy (90, 20) |
| Zabójstwo Arafata (Kod Biblii II) | ערפאת (Arafat) | 4 401 | 4 201 | 606 | Księga Rodzaju, 11% księgi | נרצח = zamordowany (-1214, 153); יירצח = zostanie zamordowany (612, 225); ירה = strzelił (-608, 25) |

## Macierze

### Zamach na Icchaka Rabina (1995)


![rabin](img/claim_rabin.png)

### Zamach na J.F. Kennedy'ego (1963)


![kennedy](img/claim_kennedy.png)

### Zamach na Anwara Sadata (1981)


![sadat](img/claim_sadat.png)

### Bill Clinton prezydentem


![clinton](img/claim_clinton.png)

### Afera Watergate


![nixon](img/claim_nixon.png)

### Kometa Shoemaker-Levy uderza w Jowisza (1994)


![sl9](img/claim_sl9.png)

### Zamach w Oklahoma City (1995)


![oklahoma](img/claim_oklahoma.png)

### Wojna w Zatoce (1991)


![gulf](img/claim_gulf.png)

### Hitler i Holokaust


![hitler](img/claim_hitler.png)

### Szekspir


![shakespeare](img/claim_shakespeare.png)

### Edison i żarówka


![edison](img/claim_edison.png)

### Newton i grawitacja


![newton](img/claim_newton.png)

### Einstein i względność


![einstein](img/claim_einstein.png)

### 11 września (Kod Biblii II)


![binladen](img/claim_binladen.png)

### Atomowy holokaust / wojna światowa (2000 lub 2006)
 **Zapowiedź: Nie nastąpił ani w 2000, ani w 2006 r.**

![atomic](img/claim_atomic.png)

### Kometa uderzy w Ziemię (2006 / 2010 / 2012)
 **Zapowiedź: Żadna kometa nie uderzyła w Ziemię.**

![comet](img/claim_comet.png)

### Zabójstwo Arafata (Kod Biblii II)
 **Zapowiedź: Arafat zmarł w szpitalu w Paryżu w 2004 r.; nikt go nie zastrzelił.**

![arafat](img/claim_arafat.png)
