# 3. Kontrole

## A. Ile razy słowo „powinno” wystąpić?

Dla słowa o literach o częstościach p₁…pₖ w tekście długości N liczba oczekiwanych ELS (wszystkie przeskoki, oba kierunki) to 2·Σ_d (N − (k−1)d)·p₁⋯pₖ. Jeżeli Tora zawiera ukryty kod, słowa „proroczych” powinny pojawiać się częściej niż losowo.

![obserwowane vs oczekiwane](img/observed_vs_expected.png)

| Słowo | Znaczenie | W Torze | Oczekiwane | Stosunek |
|---|---|---:|---:|---:|
| ירה | strzelił | 25 688 480 | 26 301 522 | 0,98 |
| אור | światło | 24 278 820 | 24 547 882 | 0,99 |
| יכה | uderzy | 16 427 740 | 17 366 986 | 0,95 |
| תשע | rok 5770 (2010) | 5 361 577 | 5 165 849 | 1,04 |
| מדע | nauka | 3 239 831 | 3 255 903 | 1,00 |
| ימות | umrze | 1 550 370 | 1 554 567 | 1,00 |
| שואה | zagłada | 1 254 488 | 1 296 073 | 0,97 |
| תשס | rok 5760 (2000) | 878 566 | 841 689 | 1,04 |
| נורה | żarówka | 761 007 | 786 375 | 0,97 |
| נשיא | prezydent | 676 282 | 674 335 | 1,00 |
| עמיר | Amir (zabójca) | 571 676 | 578 750 | 0,99 |
| לנין | Lenin | 481 096 | 486 909 | 0,99 |
| דלס | Dallas | 451 615 | 456 069 | 0,99 |
| תשנו | rok 5756 (1995/96) | 452 375 | 432 888 | 1,05 |
| תשנה | rok 5755 (1995) | 417 267 | 398 031 | 1,05 |
| תשנא | rok 5751 (1991) | 401 525 | 383 886 | 1,05 |
| בנין | budynek | 363 971 | 368 963 | 0,99 |
| חשמל | elektryczność | 228 066 | 217 684 | 1,05 |
| צדק | Jowisz | 212 603 | 214 570 | 0,99 |
| תשעב | rok 5772 (2012) | 193 793 | 184 675 | 1,05 |
| נאצי | nazista | 164 312 | 171 319 | 0,96 |
| כנדי | Kennedy | 137 038 | 134 487 | 1,02 |
| מקבת | Makbet | 127 243 | 123 996 | 1,03 |
| שופן | Chopin | 121 084 | 115 879 | 1,04 |
| תשנד | rok 5754 (1994) | 105 175 | 99 763 | 1,05 |
| המלט | Hamlet | 99 657 | 98 273 | 1,01 |
| גאון | geniusz | 85 637 | 88 250 | 0,97 |
| אובמה | Obama | 83 048 | 83 862 | 0,99 |
| טרור | terror | 61 854 | 64 878 | 0,95 |
| תשסו | rok 5766 (2006) | 62 297 | 56 172 | 1,11 |
| שביט | kometa | 48 855 | 52 020 | 0,94 |
| תשסא | rok 5761 (2001) | 55 495 | 49 813 | 1,11 |
| מחזה | sztuka | 44 686 | 39 907 | 1,12 |
| משיכה | przyciąganie | 33 797 | 36 570 | 0,92 |
| סדאם | Saddam | 30 868 | 31 396 | 0,98 |
| נרצח | zamordowany | 25 044 | 26 164 | 0,96 |
| גנדי | Gandhi | 24 144 | 23 699 | 1,02 |
| סדאת | Sadat | 22 167 | 22 462 | 0,99 |
| מדונה | Madonna | 19 077 | 18 835 | 1,01 |
| מרקס | Marks | 14 310 | 14 041 | 1,02 |
| מנדלה | Mandela | 13 608 | 13 315 | 1,02 |
| מצרים | Egipt | 12 028 | 12 583 | 0,96 |
| כבידה | grawitacja | 10 250 | 10 743 | 0,95 |
| מטוס | samolot | 9 888 | 9 083 | 1,09 |
| טילים | rakiety | 8 039 | 8 569 | 0,94 |
| עיראק | Irak | 6 965 | 7 211 | 0,97 |
| תאומים | bliźniacze | 6 590 | 6 816 | 0,97 |
| היטלר | Hitler | 6 290 | 5 508 | 1,14 |
| פרויד | Freud | 4 955 | 5 202 | 0,95 |
| אלביס | Elvis | 4 792 | 4 867 | 0,98 |
| יירצח | zostanie zamordowany | 4 313 | 4 531 | 0,95 |
| ערפאת | Arafat | 4 399 | 4 201 | 1,05 |
| תל אביב | Tel Awiw | 1 986 | 2 045 | 0,97 |
| יחסות | względność | 2 120 | 2 009 | 1,06 |
| צ'רצ'יל | Churchill | 1 591 | 1 708 | 0,93 |
| חוסין | Husajn | 1 673 | 1 581 | 1,06 |
| משה שרת | Mosze Szaret | 1 359 | 1 291 | 1,05 |
| דרווין | Darwin | 1 147 | 1 225 | 0,94 |
| פוטין | Putin | 1 148 | 1 040 | 1,10 |
| טראמפ | Trump | 960 | 942 | 1,02 |
| מוצרט | Mozart | 784 | 876 | 0,90 |
| קורונה | korona | 720 | 728 | 0,99 |
| התפטר | podał się do dymisji | 767 | 698 | 1,10 |
| גלילאו | Galileusz | 546 | 592 | 0,92 |
| ביטלס | Beatles | 334 | 325 | 1,03 |
| בן לאדן | bin Laden | 307 | 310 | 0,99 |
| ירושלים | Jerozolima | 280 | 294 | 0,95 |
| סטלין | Stalin | 312 | 280 | 1,11 |
| גרמניה | Niemcy | 259 | 278 | 0,93 |
| ניוטון | Newton | 264 | 245 | 1,08 |
| אוסולד | Oswald | 161 | 162 | 0,99 |
| מגדלים | wieże | 164 | 147 | 1,11 |
| בטהובן | Beethoven | 142 | 135 | 1,05 |
| אדיסון | Edison | 117 | 110 | 1,07 |
| פיקאצו | Pikachu | 63 | 53,91 | 1,17 |
| ניקסון | Nixon | 48 | 38,28 | 1,25 |
| לינקולן | Lincoln | 29 | 26,56 | 1,09 |
| פיקאסו | Picasso | 30 | 24,94 | 1,20 |
| אהוד ברק | Ehud Barak | 20 | 14,35 | 1,39 |
| לוי אשכול | Lewi Eszkol | 21 | 12,29 | 1,71 |
| שומכר לוי | Shoemaker-Levy | 12 | 9,57 | 1,25 |
| אוקלהומה | Oklahoma | 11 | 8,98 | 1,23 |
| שקספיר | Szekspir | 19 | 8,54 | 2,23 |
| לך ולנסה | Lech Wałęsa | 12 | 7,82 | 1,53 |
| הבית הלבן | Biały Dom | 5 | 6,46 | 0,77 |
| מארי קירי | Maria Curie | 4 | 5,85 | 0,68 |
| נפוליאון | Napoleon | 2 | 2,93 | 0,68 |
| רוזוולט | Roosevelt | 1 | 2,79 | 0,36 |
| קלינטון | Clinton | 4 | 2,22 | 1,80 |
| יאיר לפיד | Jair Lapid | 1 | 2,00 | 0,50 |
| גודזילה | Godzilla | 0 | 1,20 | 0,00 |
| אריאל שרון | Ariel Szaron | 0 | 0,56 | 0,00 |
| כדור הארץ | kula ziemska | 0 | 0,45 | 0,00 |
| קולומבוס | Kolumb | 0 | 0,39 | 0,00 |
| הארי פוטר | Harry Potter | 0 | 0,37 | 0,00 |
| טולסטוי | Tołstoj | 0 | 0,24 | 0,00 |
| מנחם בגין | Menachem Begin | 0 | 0,17 | 0,00 |
| יצחק שמיר | Icchak Szamir | 1 | 0,17 | 5,95 |
| מלחמת עולם | wojna światowa | 0 | 0,17 | 0,00 |
| יצחק רבין | Icchak Rabin | 1 | 0,10 | 10,09 |
| איינשטיין | Einstein | 1 | 0,08 | 13,02 |
| נפתלי בנט | Naftali Bennett | 0 | 0,06 | 0,00 |
| גולדה מאיר | Golda Meir | 0 | 0,05 | 0,00 |
| שמעון פרס | Szimon Peres | 0 | 0,05 | 0,00 |
| אחרית הימים | koniec dni | 0 | 0,05 | 0,00 |
| ברנדן מקיי | Brendan McKay | 0 | 0,02 | 0,00 |
| אילון מאסק | Elon Musk | 0 | 0,02 | 0,00 |
| ווטרגייט | Watergate | 0 | 0,02 | 0,00 |
| ביל גייטס | Bill Gates | 0 | 0,01 | 0,00 |
| שואה אטומית | atomowy holokaust | 1 | 0,01 | 87,76 |
| מרילין מונרו | Marilyn Monroe | 0 | 0,00 | 0,00 |
| אהוד אולמרט | Ehud Olmert | 0 | 0,00 | 0,00 |
| קופרניקוס | Kopernik | 0 | 0,00 | 0,00 |
| סטיב גובס | Steve Jobs | 0 | 0,00 | 0,00 |
| בנימין נתניהו | Binjamin Netanjahu | 0 | 0,00 | 0,00 |
| יוחנן פאולוס | Jan Paweł | 0 | 0,00 | 0,00 |
| דוד בן גוריון | Dawid Ben Gurion | 0 | 0,00 | 0,00 |
| רוצח אשר ירצח | zabójca, który zabije | 0 | 0,00 | 0,00 |
| מיכאל דרוסנין | Michael Drosnin | 0 | 0,00 | 0,00 |

Liczymy tylko prawdziwe ELS (|przeskok| ≥ 2) — zwykły tekst się nie liczy. Dla słów z oczekiwaną liczbą > 5 (n = 86) mediana stosunku obserwowane/oczekiwane = **1,01**. Dla rzadkich słów (oczekiwane < 1, n = 28) suma oczekiwanych = 3,02, znaleziono łącznie **4** (Einstein, Icchak Rabin, Icchak Szamir, atomowy holokaust); prawdopodobieństwo co najmniej tylu przy czystym przypadku (Poisson) = 0,36.

**Sławni ludzie, których Drosnin nie pokazywał:** z 38 nazwisk w Torze „zakodowanych” jest 26: Chopin (121084×), Maria Curie (4×), Lech Wałęsa (12×), Stalin (312×), Lenin (481096×), Gandhi (24144×), Mozart (784×), Beethoven (142×), Napoleon (2×), Darwin (1147×), Freud (4955×), Marks (14310×), Galileusz (546×), Elvis (4792×), Madonna (19077×), Picasso (30×), Churchill (1591×), Roosevelt (1×), Lincoln (29×), Mandela (13608×), Obama (83048×), Trump (960×), Putin (1148×), Pikachu (63×), Beatles (334×), korona (720×).

## B. „Żyjący premierzy”

Nazwiska wszystkich premierów Izraela + słowa „רוצח” (zabójca), „ירצח” (zabije), „נרצח” (zamordowany), „ימות” (umrze) — tą samą procedurą co dla Rabina. Zamordowany został tylko Rabin. Wynik = średni log₁₀ pola prostokąta (mniej = ciaśniej = „bardziej proroczo”).

| Miejsce | Nazwisko | Zamordowany? | Trafień ELS | Wynik | Pola prostokątów |
|---:|---|---|---:|---:|---|
| 1 | פרס (Szimon Peres) | nie | 254 955 | 1,96 | רוצח: 280, ירצח: 40, נרצח: 145, ימות: 42 |
| 2 | בגין (Menachem Begin) | nie | 52 591 | 1,99 | רוצח: 96, ירצח: 168, נרצח: 209, ימות: 28 |
| 3 | רבין (Icchak Rabin) | **tak** | 459 786 | 2,01 | רוצח: 60, ירצח: 150, נרצח: 84, ימות: 150 |
| 4 | נתניהו (Binjamin Netanjahu) | nie | 2 158 | 2,07 | רוצח: 160, ירצח: 288, נרצח: 24, ימות: 170 |
| 5 | שרון (Ariel Szaron) | nie | 423 370 | 2,11 | רוצח: 275, ירצח: 224, נרצח: 144, ימות: 32 |
| 6 | אשכול (Lewi Eszkol) | nie | 27 910 | 2,11 | רוצח: 156, ירצח: 208, נרצח: 250, ימות: 35 |
| 7 | לפיד (Jair Lapid) | nie | 85 034 | 2,35 | רוצח: 276, ירצח: 225, נרצח: 625, ימות: 63 |
| 8 | בנט (Naftali Bennett) | nie | 689 875 | 3,24 | רוצח: 28, ירצח: 52, נרצח: None, ימות: 64 |
| 9 | שמיר (Icchak Szamir) | nie | 792 285 | 3,30 | רוצח: 56, ירצח: 16, נרצח: None, ימות: 176 |
| 10 | אולמרט (Ehud Olmert) | nie | 336 | 3,39 | רוצח: 84, ירצח: 42, נרצח: None, ימות: 102 |
| 11 | מאיר (Golda Meir) | nie | 1 340 555 | 4,63 | רוצח: 16, ירצח: None, נרצח: None, ימות: 20 |
| 12 | ברק (Ehud Barak) | nie | 2 227 175 | 4,79 | רוצח: None, ירצח: None, נרצח: 28, ימות: 52 |
| 13 | שרת (Mosze Szaret) | nie | 8 106 681 | 6,29 | רוצח: None, ירצח: None, נרצח: None, ימות: 15 |
| 14 | בן גוריון (Dawid Ben Gurion) | nie | 0 | — | — |

![najlepszy premier](img/pm_best.png)

Pełne imiona i nazwiska premierów (jak „יצחק רבין”): Icchak Rabin: 1× (oczek. 0,10); Dawid Ben Gurion: 0× (oczek. 0,00); Mosze Szaret: 1359× (oczek. 1 291); Lewi Eszkol: 21× (oczek. 12,29); Golda Meir: 0× (oczek. 0,05); Menachem Begin: 0× (oczek. 0,17); Icchak Szamir: 1× (oczek. 0,17); Szimon Peres: 0× (oczek. 0,05); Binjamin Netanjahu: 0× (oczek. 0,00); Ehud Barak: 20× (oczek. 14,35); Ariel Szaron: 0× (oczek. 0,56); Ehud Olmert: 0× (oczek. 0,00); Naftali Bennett: 0× (oczek. 0,06); Jair Lapid: 1× (oczek. 2,00). Suma oczekiwanych: 1 320, znaleziono: 1403. Szansa, że losowy tekst tej długości zawiera „יצחק רבין” jako ELS, to 1 − e^(−0,10) ≈ 9% — niewiele, ale Drosnin nie publikował haseł, których szukał bez skutku, i pokazywał tylko te, które wyszły (a gdyby Rabin nie wyszedł, szukałby samego „רבין” albo „ראש הממשלה”).

## C. Tora potasowana i Księgi Prorockie

Ta sama procedura (najlepsze z ≤200 wystąpień klucza, słowa powiązane w wycinku macierzy) na 25 tekstach z przemieszanymi **literami** Tory, 25 z przemieszanymi **słowami** Tory oraz na **Księgach Prorockich** (Joz–Iz, prawdziwy hebrajski tekst biblijny tej samej długości, który nikt nie uważa za zaszyfrowany — odpowiednik „Wojny i pokoju” McKaya). Wynik = średni log₁₀ pola (mniej = lepiej). p = (1 + liczba kontroli z wynikiem ≤ Tora) / (1 + liczba kontroli, w których klucz w ogóle wystąpił).

| Rewelacja | Tora | Litery: klucz jest / lepsze | p (litery) | Słowa: klucz jest / lepsze | p (słowa) | Prorocy |
|---|---:|---:|---:|---:|---:|---:|
| Zamach na Icchaka Rabina (1995) | 4,96 | 3/25 / 0 | (za mało) | 2/25 / 1 | (za mało) | brak klucza |
| Zamach na J.F. Kennedy'ego (1963) | 3,23 | 25/25 / 22 | 0,88 | 25/25 / 23 | 0,92 | 3,25 |
| Zamach na Anwara Sadata (1981) | 1,58 | 25/25 / 0 | 0,04 | 25/25 / 7 | 0,31 | 1,65 |
| Bill Clinton prezydentem | 4,77 | 19/25 / 0 | 0,05 | 25/25 / 1 | 0,08 | 5,06 |
| Afera Watergate | 5,79 | 25/25 / 6 | 0,27 | 25/25 / 10 | 0,42 | 5,85 |
| Kometa Shoemaker-Levy uderza w Jowisza (1994) | 4,22 | 25/25 / 17 | 0,69 | 25/25 / 21 | 0,85 | 4,04 ✔ |
| Zamach w Oklahoma City (1995) | 2,30 | 25/25 / 15 | 0,62 | 25/25 / 4 | 0,19 | 4,22 |
| Wojna w Zatoce (1991) | 5,02 | 25/25 / 20 | 0,81 | 25/25 / 23 | 0,92 | 3,99 ✔ |
| Hitler i Holokaust | 3,71 | 25/25 / 9 | 0,38 | 25/25 / 10 | 0,42 | 3,79 |
| Szekspir | 2,19 | 25/25 / 0 | 0,04 | 25/25 / 1 | 0,08 | 6,17 |
| Edison i żarówka | 1,67 | 25/25 / 20 | 0,81 | 25/25 / 22 | 0,88 | 1,63 ✔ |
| Newton i grawitacja | 4,96 | 25/25 / 22 | 0,88 | 25/25 / 25 | 1,00 | 5,01 |
| Einstein i względność | 5,93 | 2/25 / 1 | (za mało) | 1/25 / 0 | (za mało) | brak klucza |
| 11 września (Kod Biblii II) | 3,63 | 25/25 / 0 | 0,04 | 25/25 / 0 | 0,04 | 5,06 |
| Atomowy holokaust / wojna światowa (2000 lub 2006) | 6,79 | 0/25 / 0 | (za mało) | 1/25 / 1 | (za mało) | brak klucza |
| Kometa uderzy w Ziemię (2006 / 2010 / 2012) | 2,82 | 25/25 / 7 | 0,31 | 25/25 / 2 | 0,12 | 2,93 |
| Zabójstwo Arafata (Kod Biblii II) | 1,98 | 25/25 / 2 | 0,12 | 25/25 / 9 | 0,38 | 3,79 |

- **przemieszane litery:** 14 rewelacji z wystarczającą liczbą kontroli; p < 0,05 w 3 (przypadkiem oczekiwalibyśmy ~0,70); łączne p (Fisher) = 0,07.
- **przemieszane słowa:** 14 rewelacji z wystarczającą liczbą kontroli; p < 0,05 w 1 (przypadkiem oczekiwalibyśmy ~0,70); łączne p (Fisher) = 0,24.
- **Księgi Prorockie** dały układ co najmniej tak ciasny jak Tora w 3 z 17 rewelacji (✔ w tabeli).
