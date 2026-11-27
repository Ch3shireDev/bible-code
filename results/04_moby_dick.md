# 4. Moby Dick przepowiada zamachy

Tekst: wersja Moby Dicka użyta przez McKaya w 1997 r. (924 956 liter A–Z). Drosnin w Newsweeku: *„Kiedy krytycy znajdą w Moby Dicku zaszyfrowaną wiadomość o zamachu na premiera, uwierzę im”*. Pozycje kluczy pochodzą z tabeli McKaya; nasz kod sprawdza je litera po literze, a słowa powiązane dobiera ta sama procedura co dla Tory (szerokość tablicy = przeskok / n).

| Klucz | Kto | Zweryfikowano | Wszystkich ELS klucza w Moby Dicku | Oczekiwane | Szerokość | Słowa powiązane (przeskok, pole) |
|---|---|---|---:|---:|---:|---|
| IGANDHI | Indira Gandhi, premier Indii, zastrzelona 1984 | ✅ | 218 | 222 | 102857 | ~~SHOT~~; ~~KILLED~~; DIE (3, 70); ~~BODYGUARD~~ |
| MOAWAD | René Moawad, prezydent Libanu, zabity bombą 1989 | ✅ | 1899 | 1 917 | 90073 | ~~BOMB~~; ~~KILLED~~; DIE (-90070, 42); ~~LEBANON~~ |
| TROTSKY | Lew Trocki, zabity czekanem w Meksyku 1940 | ✅ | 42 | 49,31 | 20365 | ~~MEXICO~~; AXE (-1, 60); ~~KILLED~~; DIE (40730, 26) |
| MLKING | Martin Luther King, zastrzelony 1968 | ✅ | 169 | 167 | 26026 | SHOT (-10, 465); KILLED (1, 36); ~~MEMPHIS~~; DIE (-26026, 30) |
| DOLLFUSS | Engelbert Dollfuss, kanclerz Austrii, zastrzelony 1934 | ✅ | 3 | 2,04 | 19000 | SHOT (-4, 208); ~~KILLED~~; ~~NAZI~~; DIE (19001, 42) |
| SSIRHAN | Sirhan Sirhan, zabójca Roberta Kennedy'ego | ✅ | 927 | 910 | 127000 | ~~KENNEDY~~; SHOT (127003, 80); GUN (381001, 112); ~~KILLED~~ |
| KENNEDY | John F. Kennedy, zastrzelony w Dallas 1963 | ✅ | 58 | 62,30 | 6899 | SHOT (13802, 196); HEAD (-62090, 140); ~~DALLAS~~; ~~OSWALD~~; DIE (13799, 52) |
| LINCOLN | Abraham Lincoln, zastrzelony 1865 | ✅ | 160 | 164 | 1450 | SHOT (-2898, 180); KILLED (1, 60); ~~BOOTH~~; DEAD (2, 143) |
| RABIN | Icchak Rabin, zastrzelony 1995 | ✅ | 80129 | 80 587 | 52 | AMIR (60, 310); SHOT (-44, 112); ~~KILLED~~; ISRAEL (105, 444); DEAD (5, 76) |
| LADYDIANA | Księżna Diana, zginęła w wypadku 1997 | ✅ | 1 | 0,36 | 18655 | DODI (-111930, 253); ~~PARIS~~; CAR (-1, 51); DIE (-18654, 51); CRASH (-74623, 260) |
| MDROSNIN | Michael Drosnin, autor „Kodu Biblii” | ✅ | 10 | 10,68 | 25936 | LIAR (1, 32); ~~HOAX~~; FOOL (25929, 220); ~~BOOK~~; CODE (155619, 400) |

## Macierze

### Indira Gandhi, premier Indii, zastrzelona 1984

![IGANDHI](img/moby_igandhi.png)

### René Moawad, prezydent Libanu, zabity bombą 1989

![MOAWAD](img/moby_moawad.png)

### Lew Trocki, zabity czekanem w Meksyku 1940

![TROTSKY](img/moby_trotsky.png)

### Martin Luther King, zastrzelony 1968

![MLKING](img/moby_mlking.png)

### Engelbert Dollfuss, kanclerz Austrii, zastrzelony 1934

![DOLLFUSS](img/moby_dollfuss.png)

### Sirhan Sirhan, zabójca Roberta Kennedy'ego

![SSIRHAN](img/moby_ssirhan.png)

### John F. Kennedy, zastrzelony w Dallas 1963

![KENNEDY](img/moby_kennedy.png)

### Abraham Lincoln, zastrzelony 1865

![LINCOLN](img/moby_lincoln.png)

### Icchak Rabin, zastrzelony 1995

![RABIN](img/moby_rabin.png)

### Księżna Diana, zginęła w wypadku 1997

![LADYDIANA](img/moby_ladydiana.png)

### Michael Drosnin, autor „Kodu Biblii”

![MDROSNIN](img/moby_mdrosnin.png)
