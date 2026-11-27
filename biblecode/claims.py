"""Rewelacje z "Kodu Biblii" (1997) i "Kodu Biblii II" (2002) Michaela Drosnina.

Pisownia hebrajska: tam, gdzie znamy ją z książki/krytyk (Rabin, 4772), jest dokładna;
pozostałe to standardowa współczesna pisownia, którą Drosnin również stosował.
`prediction=True` oznacza zapowiedź na przyszłość (z punktu widzenia książki) — te
możemy dziś rozliczyć.
"""
from dataclasses import dataclass


@dataclass
class Claim:
    id: str
    title: str
    key: str
    related: dict[str, str]          # hebrajski -> tłumaczenie
    key_pl: str
    prediction: bool = False
    outcome: str = ""


CLAIMS = [
    Claim("rabin", "Zamach na Icchaka Rabina (1995)", "יצחק רבין",
          {"רוצח אשר ירצח": "zabójca, który zabije", "עמיר": "Amir (zabójca)",
           "תל אביב": "Tel Awiw", "תשנו": "rok 5756 (1995/96)"}, "Icchak Rabin"),
    Claim("kennedy", "Zamach na J.F. Kennedy'ego (1963)", "כנדי",
          {"ימות": "umrze", "דלס": "Dallas", "אוסולד": "Oswald", "נשיא": "prezydent"}, "Kennedy"),
    Claim("sadat", "Zamach na Anwara Sadata (1981)", "סדאת",
          {"נרצח": "zamordowany", "ירה": "strzelił", "מצרים": "Egipt"}, "Sadat"),
    Claim("clinton", "Bill Clinton prezydentem", "קלינטון",
          {"נשיא": "prezydent", "הבית הלבן": "Biały Dom"}, "Clinton"),
    Claim("nixon", "Afera Watergate", "ניקסון",
          {"ווטרגייט": "Watergate", "נשיא": "prezydent", "התפטר": "podał się do dymisji"}, "Nixon"),
    Claim("sl9", "Kometa Shoemaker-Levy uderza w Jowisza (1994)", "שומכר לוי",
          {"צדק": "Jowisz", "שביט": "kometa", "תשנד": "rok 5754 (1994)"}, "Shoemaker-Levy"),
    Claim("oklahoma", "Zamach w Oklahoma City (1995)", "אוקלהומה",
          {"טרור": "terror", "בנין": "budynek", "תשנה": "rok 5755 (1995)"}, "Oklahoma"),
    Claim("gulf", "Wojna w Zatoce (1991)", "סדאם",
          {"חוסין": "Husajn", "עיראק": "Irak", "טילים": "rakiety", "תשנא": "rok 5751 (1991)"}, "Saddam"),
    Claim("hitler", "Hitler i Holokaust", "היטלר",
          {"נאצי": "nazista", "שואה": "zagłada", "גרמניה": "Niemcy"}, "Hitler"),
    Claim("shakespeare", "Szekspir", "שקספיר",
          {"המלט": "Hamlet", "מקבת": "Makbet", "מחזה": "sztuka"}, "Szekspir"),
    Claim("edison", "Edison i żarówka", "אדיסון",
          {"חשמל": "elektryczność", "נורה": "żarówka", "אור": "światło"}, "Edison"),
    Claim("newton", "Newton i grawitacja", "ניוטון",
          {"כבידה": "grawitacja", "משיכה": "przyciąganie"}, "Newton"),
    Claim("einstein", "Einstein i względność", "איינשטיין",
          {"יחסות": "względność", "מדע": "nauka", "גאון": "geniusz"}, "Einstein"),
    Claim("binladen", "11 września (Kod Biblii II)", "בן לאדן",
          {"מגדלים": "wieże", "מטוס": "samolot", "תאומים": "bliźniacze", "תשסא": "rok 5761 (2001)"}, "bin Laden"),
    # --- zapowiedzi, które dziś można rozliczyć
    Claim("atomic", "Atomowy holokaust / wojna światowa (2000 lub 2006)", "שואה אטומית",
          {"ירושלים": "Jerozolima", "אחרית הימים": "koniec dni", "תשסו": "rok 5766 (2006)",
           "תשס": "rok 5760 (2000)", "מלחמת עולם": "wojna światowa"}, "atomowy holokaust",
          prediction=True, outcome="Nie nastąpił ani w 2000, ani w 2006 r."),
    Claim("comet", "Kometa uderzy w Ziemię (2006 / 2010 / 2012)", "שביט",
          {"כדור הארץ": "kula ziemska", "תשסו": "rok 5766 (2006)", "תשע": "rok 5770 (2010)",
           "תשעב": "rok 5772 (2012)", "יכה": "uderzy"}, "kometa",
          prediction=True, outcome="Żadna kometa nie uderzyła w Ziemię."),
    Claim("arafat", "Zabójstwo Arafata (Kod Biblii II)", "ערפאת",
          {"נרצח": "zamordowany", "יירצח": "zostanie zamordowany", "ירה": "strzelił"}, "Arafat",
          prediction=True, outcome="Arafat zmarł w szpitalu w Paryżu w 2004 r.; nikt go nie zastrzelił."),
]

# Kontrola "żywych premierów": te same słowa o zabójstwie wokół premierów Izraela,
# których NIKT nie zamordował. Jeśli wyglądają równie dobrze, metoda nic nie mówi.
PM_CONTROL_TERMS = {"רוצח": "zabójca", "ירצח": "zabije", "נרצח": "zamordowany", "ימות": "umrze"}
PRIME_MINISTERS = {
    "יצחק רבין": ("Icchak Rabin", True),
    "דוד בן גוריון": ("Dawid Ben Gurion", False),
    "משה שרת": ("Mosze Szaret", False),
    "לוי אשכול": ("Lewi Eszkol", False),
    "גולדה מאיר": ("Golda Meir", False),
    "מנחם בגין": ("Menachem Begin", False),
    "יצחק שמיר": ("Icchak Szamir", False),
    "שמעון פרס": ("Szimon Peres", False),
    "בנימין נתניהו": ("Binjamin Netanjahu", False),
    "אהוד ברק": ("Ehud Barak", False),
    "אריאל שרון": ("Ariel Szaron", False),
    "אהוד אולמרט": ("Ehud Olmert", False),
    "נפתלי בנט": ("Naftali Bennett", False),
    "יאיר לפיד": ("Jair Lapid", False),
}

# Test "szukania gdziekolwiek": nazwiska sławnych ludzi, których Drosnin NIE pokazał.
FAMOUS = {
    "מיכאל דרוסנין": "Michael Drosnin", "ברנדן מקיי": "Brendan McKay",
    "קופרניקוס": "Kopernik", "שופן": "Chopin", "מארי קירי": "Maria Curie",
    "לך ולנסה": "Lech Wałęsa", "יוחנן פאולוס": "Jan Paweł", "סטלין": "Stalin",
    "לנין": "Lenin", "גנדי": "Gandhi", "מוצרט": "Mozart", "בטהובן": "Beethoven",
    "נפוליאון": "Napoleon", "קולומבוס": "Kolumb", "דרווין": "Darwin",
    "פרויד": "Freud", "מרקס": "Marks", "גלילאו": "Galileusz", "אלביס": "Elvis",
    "מדונה": "Madonna", "פיקאסו": "Picasso", "טולסטוי": "Tołstoj",
    "צ'רצ'יל": "Churchill", "רוזוולט": "Roosevelt", "לינקולן": "Lincoln",
    "מנדלה": "Mandela", "אובמה": "Obama", "טראמפ": "Trump", "פוטין": "Putin",
    "ביל גייטס": "Bill Gates", "סטיב גובס": "Steve Jobs", "אילון מאסק": "Elon Musk",
    "הארי פוטר": "Harry Potter", "פיקאצו": "Pikachu", "גודזילה": "Godzilla",
    "ביטלס": "Beatles", "מרילין מונרו": "Marilyn Monroe", "קורונה": "korona",
}
