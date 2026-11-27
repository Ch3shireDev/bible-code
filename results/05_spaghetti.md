# 5. Bonus: Latający Potwór Spaghetti jest jedynym Bogiem

Hebrajski: **מפלצת הספגטי המעופפת** (Latający Potwór Spaghetti). Najpierw — czy te słowa w ogóle są „zakodowane” w Torze (ELS, |przeskok| ≥ 2):

| Słowo | Znaczenie | W Torze | Oczekiwane |
|---|---|---:|---:|
| ספגטי | spaghetti | 11 | 9,33 |
| מפלצת | potwór | 1623 | 1 633 |
| מעופפת | latająca | 105 | 82,70 |
| פסטפרי | pastafari | 1 | 1,01 |
| קציצות | klopsiki | 29 | 29,49 |
| פיראטים | piraci | 8 | 6,72 |
| אטריות | makaron | 331 | 354 |
| הספגטי | (to) spaghetti | 1 | 0,69 |
| פסטה אל | pasta [to] Bóg | 6 | 6,03 |
| מפלצת הספגטי | potwór spaghetti | 0 | 0,00 |

Cała fraza „מפלצת הספגטי המעופפת” jako jeden ELS — oczywiście nie (oczekiwane 5.8e-18). Ale Drosnin też nigdy nie znajdował całych zdań; znajdował słowa *blisko siebie*. Więc robimy dokładnie to samo.

Sprawdzamy wszystkie szerokości tablicy od 30 do 60 000 i dwa rodzaje kotwic: (1) werset Pwt 4,35 **יהוה הוא האלהים אין עוד מלבדו** — „Pan jest Bogiem, nie ma innego poza Nim”, (2) każde z ELS-ów „ספגטי”. W oknie ±10 wierszy / ±14 kolumn wokół kotwicy muszą się w całości zmieścić: ספגטי (spaghetti), מפלצת (potwór), מעופפת (latająca) oraz — przy kotwicy-spaghetti — jedno z haseł „jedynego Boga”: אין עוד מלבדו (nie ma innego poza Nim), יהוה הוא האלהים (Pan jest Bogiem), יהוה אחד (Pan jest jeden), אל אחד (jeden Bóg).

**Liczba układów (szerokość × kotwica) spełniających warunek: 0.**

## Etap 2: reguły Drosnina

Luzujemy jak Drosnin: klucz „ספגטי” (każde z jego 11 wystąpień) stoi pionowo w tablicy o szerokości = przeskok / n dla n = 1…200, a słowa powiązane szukamy z dowolnym przeskokiem w wycinku ±15 wierszy / ±25 kolumn. Hasła: מפלצת (potwór), מעופפת (latająca), יהוה אחד (Pan jest jeden), אל אחד (jeden Bóg), אין עוד מלבדו (nie ma innego poza Nim), הוא האלהים (On jest Bogiem), פסטה (pasta), קציצות (klopsiki).

Sprawdzonych układów: 62; z „potworem” obok spaghetti: **12**.

| ספגטי nr | n | Szerokość | Słowa obok (pole prostokąta) |
|---:|---:|---:|---|
| 9 | 8 | 5721 | מפלצת = potwór: 627; יהוה אחד = Pan jest jeden: 306; אל אחד = jeden Bóg: 777 |
| 9 | 24 | 1907 | מפלצת = potwór: 1843; יהוה אחד = Pan jest jeden: 900; אל אחד = jeden Bóg: 1080 |
| 10 | 129 | 387 | מפלצת = potwór: 8789; יהוה אחד = Pan jest jeden: 9306; אל אחד = jeden Bóg: 4136; פסטה = pasta: 8272 |
| 2 | 162 | 54 | מפלצת = potwór: 16225; מעופפת = latająca: 29946; יהוה אחד = Pan jest jeden: 20119; אל אחד = jeden Bóg: 3245; פסטה = pasta: 2596 |
| 9 | 4 | 11442 | מפלצת = potwór: 323; אל אחד = jeden Bóg: 399 |
| 9 | 12 | 3814 | מפלצת = potwór: 931; אל אחד = jeden Bóg: 1155 |
| 2 | 54 | 162 | מפלצת = potwór: 3927; אל אחד = jeden Bóg: 3038; פסטה = pasta: 868 |
| 4 | 44 | 431 | מפלצת = potwór: 1770; אל אחד = jeden Bóg: 3009 |
| 7 | 36 | 982 | מפלצת = potwór: 1160; אל אחד = jeden Bóg: 1885; פסטה = pasta: 5624 |
| 1 | 34 | 241 | מפלצת = potwór: 5617; אל אחד = jeden Bóg: 2466; פסטה = pasta: 4032 |
| 7 | 72 | 491 | מפלצת = potwór: 2312; אל אחד = jeden Bóg: 3757; פסטה = pasta: 11174 |
| 6 | 7 | 3283 | מפלצת = potwór: 533 |

![Latający Potwór Spaghetti](img/spaghetti.png)

Najlepszy układ: ספגטי nr 9 (przeskok 45768, początek: Księga Rodzaju, 93% księgi), szerokość 5721. Spaghetti, potwór, „Pan jest jeden” i „jeden Bóg” w jednym kadrze. „יהוה אחד” to tu zwykły tekst — końcówka *Szema Israel* (Pwt 6,4): „Słuchaj, Izraelu, Pan jest naszym Bogiem, Pan jest jeden”. „Latającej” (מעופפת) nie ma — ale Drosnin w takiej sytuacji po prostu brał inne słowo; np. dwuliterowe „עף” (leci) występuje w tym jednym wycinku tablicy ponad 3 tysiące razy.
