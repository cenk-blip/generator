# Hacksaw Gaming — Kunst-Evidenz aus echten Bildern

Erhoben: 2026-08-14. Keine Videoaufnahmen vorhanden, daher ueber das Web.
Methode: offizielle Asset-PNGs vom Hacksaw-CDN (`www-live.hacksawgaming.com/casino_thumbnails/`)
plus Review-Screenshots. Alle Zahlen aus den Bilddateien gerechnet (PIL, Median-Cut-Quantisierung
10 Farben, Luma nach BT.601, Halbton-Pitch ueber Hochpass + Autokorrelation).

Marker:
- `[GEMESSEN]` = Zahl aus einer Bilddatei gerechnet, Datei und Bildausschnitt genannt.
- `[BEOBACHTET]` = im Bild sichtbar, aber nicht in eine Zahl gefasst.
- `[VERMUTET]` = Schluss, kein direkter Beleg.

## Warum die offiziellen CDN-Assets so viel wert sind

Hacksaw legt pro Spiel die Layer EINZELN ab, in Produktionsaufloesung, ohne Login:

    https://www-live.hacksawgaming.com/casino_thumbnails/<ID>_hero_<Name>.png    <- Hintergrundlayer
    https://www-live.hacksawgaming.com/casino_thumbnails/<ID>_logo_<Name>.png    <- Logo, freigestellt RGBA
    https://www-live.hacksawgaming.com/casino_thumbnails/<ID>_hero_..._Desktop.png <- Spielszene

Die ID steht im HTML von `hacksawgaming.com/games/<slug>`.
Gefundene IDs: Wanted Dead or a Wild 1067, Chaos Crew 1059, RIP City 1233, Beast Below 1279,
Le Bandit 1309, Cash Crew 1456.
Nicht mehr gelistet (302): Hand of Anubis, Dork Unit, Stormforged — fuer die musste ich
auf Review-Screenshots ausweichen, das ist unten pro Titel vermerkt.

Damit habe ich fuer mehrere Titel den Hintergrund SEPARAT vom Rest. Genau die Trennung,
die der Kunde in seinem Paket braucht.

---

## Vorab: was quer durch alle Titel gleich ist

Erst die Titel, dann die Synthese. Aber ein Punkt gehoert nach vorn, weil er die
Ausgangsthese korrigiert:

**Hacksaw zeichnet Hintergrund und Symbole meistens NICHT im gleichen Medium.**
Von den neun untersuchten Titeln tun das nur zwei: Le Bandit und Dork Unit. Die anderen
sieben stellen offen zwei verschiedene Medien nebeneinander — bei Wanted Dead or a Wild
einen getuschten, gerissenen Hintergrund gegen flache Vektor-Blechschilder, bei RIP City
eine gemalte Graustufenkulisse gegen Rubber-Hose-Zeichentrick, bei Chaos Crew ein Foto
gegen Siebdruck.

Zusammengehalten werden sie ueber drei Mechanismen, von denen jeder Titel **einen** waehlt:
1. **gemeinsame Textur** (Wanted Dead or a Wild: Halbtonraster auf beiden Layern),
2. **gemeinsame Signalfarbe, die dem Hintergrund fehlt** (Chaos Crew, Hand of Anubis, Cash Crew),
3. **globaler Farbstich ueber alles** (Beast Below, Stormforged).

Dazu, ohne Ausnahme, eine strenge **Helligkeits- oder Saettigungsordnung**: der Hintergrund
gibt einen Teil des Wertebereichs vollstaendig an die Symbole ab.

Das ist ein anderes Kohaerenz-Rezept als bei Nolimit/Bushido und fuer eine Prompt-Pipeline
deutlich leichter zu treffen: man muss nicht vier Assets im selben Duktus malen lassen.
Die Einzelheiten mit Zahlen stehen in der Synthese am Ende.

---

# 1. Wanted Dead or a Wild (ID 1067)

Quellen (alle geladen und angesehen):
- `1067_hero_MG_Background.png` 1955x1100 RGBA — reiner Hintergrundlayer, offiziell
- `1067_hero_DESKTOP.png` 2616x1600 RGBA — Spielszene im Laptop-Mockup
- `1067_logo_Logo.png` 771x327 RGBA — Logo freigestellt

## MEDIUM

Zwei Medien, sauber getrennt nach Layer:

**Hintergrund** — [BEOBACHTET] imitiert *Tusche und Gouache auf Papier, danach durchs
Zeitungsraster gejagt*. Der Mond ist eine Scheibe mit gerissenem Pinselrand, kein Kreis;
darin liegen sichtbare Pinselschlieren und ein grober Punktraster. Die Baeume sind
Silhouetten mit ausgefransten Aesten, wie mit trockenem Pinsel gezogen. Der Boden ist ein
gewischtes Band. Nichts daran ist Vektor.

**Symbole und Rahmen** — [BEOBACHTET] flacher, *gedruckter* Vektor: Western-Blechschild /
Etikett. Jedes Premiumsymbol sitzt auf einer rechteckigen Plakette mit doppelter
Zierumrandung. Die Lowpays sind gestapelte, abgegriffene Spielkarten mit Knickkanten und
Kratzern — gezeichnet, nicht fotografiert.

## LINIE

- Lowpay-Karten: duenne, geschlossene Kontur. [GEMESSEN] `1067_hero_DESKTOP.png`,
  Ausschnitt Q-Karte oben links: dunkelste Tonwerte des Ausschnitts min Y=16, aber die
  *dominante* Konturfarbe ist `#241916` bei **Y=27.9**, Saettigung 39 % — ein warmes
  Braunschwarz, kein neutrales Schwarz.
- Premium-Plaketten: mittelstarke Kontur, ebenfalls kein Schwarz. Cowboy-Plakette dominante
  Dunkelfarbe `#1C0C09` (Y=16.4, sat 68 %), Bueffelschaedel `#1C0E05` (Y=17.2, sat 82 %).
  [GEMESSEN] Beide sind stark gesaettigte Braunschwarztoene, nicht entsaettigtes Grau.
- **Das ist die wichtige Zahl:** Hacksaws Konturen liegen bei Y=16..28 — also *tiefer* als
  Pragmatics Y=38-Untergrenze — aber sie sind bei 39..82 % Saettigung **farbig**. Nicht
  "nie unter Y=38" ist die Regel, sondern "nie neutral". Ein Y=17 mit sat 82 % liest sich
  als tiefes Rotbraun, ein Y=17 mit sat 0 % liest sich als Loch im Bild.
- Der Hintergrund hat **keine** Konturen. Nur Silhouette gegen Flaeche.

## SCHATTIERUNG

Kein Cel-Shading, kein weicher Verlauf. Die Schattierung ist **Halbtonraster** — genau das,
was Zeitungsdruck macht, wenn er eine Tonstufe braucht.

[GEMESSEN] Punktabstand, Autokorrelation auf hochpassgefiltertem Ausschnitt:
- Symbol-Plaketten (Cowboy, Bueffelschaedel): **Pitch 4 px** horizontal und vertikal,
  bei einer Symbolkachel von ca. 140 px im 1807-px-Spielfeld. Entspricht ca. 2.9 % der
  Symbolbreite, also rund **4.3 px bei 1080p**.
- Kartenflaeche: Pitch 4 px vertikal (Autokorrelation 0.63 — sehr deutlich).
- Hintergrund `1067_hero_MG_Background.png`, Mittelton-Feld und Mondscheibe:
  **Pitch 7 px** bei 1955 px Bildbreite, also rund **7 px bei 1080p**.

Der Hintergrund ist also **groeber gerastert als die Symbole**, Faktor ~1.6. Das ist der
Trick: grobes Raster liest sich als "weit weg", feines Raster als "nah dran". Dieselbe
Textur, zwei Tiefenstufen.

Zusaetzlich, [BEOBACHTET]: im Logo laufen **vertikale Rillen** durch die Buchstabenflaechen.
[GEMESSEN] Autokorrelation im Goldband des Wortmarks: horizontaler Pitch 5 px. Also gefraeste
Linien, nicht Verlauf.

## PALETTE

**Hintergrund** `1067_hero_MG_Background.png`, ganzes Bild [GEMESSEN]:

| Hex | Anteil | Y | Saettigung |
|---|---|---|---|
| `#060201` | 15.3 % | 3.1 | 83 |
| `#100604` | 14.4 % | 8.8 | 75 |
| `#65150A` | 14.0 % | 43.7 | 90 |
| `#1F0906` | 13.6 % | 15.2 | 81 |
| `#4B1008` | 12.6 % | 32.7 | 89 |
| `#31140B` | 9.8 % | 27.6 | 78 |
| `#891A0D` | 7.4 % | 57.7 | 91 |
| `#C89536` | 7.0 % | 153.4 | 73 |
| `#AC692A` | 3.1 % | 117.9 | 76 |
| `#544027` | 2.9 % | 67.1 | 54 |

Luma-Verteilung Hintergrund [GEMESSEN]: min 0, p5=1.9, **Median 26.8**, p95=145.9, max 205.1.
Saettigung Median **88**.

Drei Zahlen, die man sich merken muss:
- **Median-Luma 27.** Der Hintergrund ist fast schwarz. Nicht "dunkel", sondern schwarz mit
  Farbe drin.
- **Saettigungs-Median 88.** Trotzdem knallfarbig. Das ist kein Graubild.
- **Max 205, nicht 255.** Der Mond, das hellste Element des ganzen Hintergrunds, kommt nie
  ans Weiss heran. Der Hintergrund gibt das Weiss an die Symbole ab.

**Symbole** [GEMESSEN], Luma-Median pro Ausschnitt: Q-Karte **200.2** (max 255), Whiskey-Plakette
113.0 (max 255), Bueffelschaedel 110.5, Cowboy 66.4.
Also: Lowpay-Karten sind fast siebenmal so hell wie der Hintergrund, Premiumplaketten
etwa viermal. Der Kontrast traegt die Lesbarkeit, nicht ein Leuchten.

Symbolfarben, jeweils die traegende Akzentfarbe [GEMESSEN]:
- Cowboy: Teal `#45B08A` / `#216955`, dazu gebranntes Orange `#A55624`, `#813A18`
- Bueffelschaedel: Cyan `#78E6DD` / `#4F9693`, Knochen `#D8D5B8`
- Whiskey: Zinnober `#DC5B30`, Etikettcreme `#CFC486`, Glas `#FDFBF9`
- Karten: Papier `#DDEAD5` / `#D5E2C9` — ein **gruenstichiges** Off-White, kein neutrales Weiss

Die Orangetoene der Symbole (`#A55624`, `#DC5B30`) sind direkte Verwandte der
Hintergrundfarben `#AC692A` und `#891A0D`. **Die Symbole holen ihre warme Seite aus dem
Hintergrund und setzen Teal/Cyan als einzige Fremdfarbe dagegen.** Genau ein Komplementaerpaar,
sonst nichts.

**Logo** `1067_logo_Logo.png` [GEMESSEN]: Wortmark "WANTED" Gold `#E7AF06` (Y=172, sat 97),
`#CA840C`, Glanzkante `#E3E16D` (Y=212). Unterzeile "DEAD OR A WILD" Gruen `#1B9B4D` (Y=108,
sat 83), `#1F623B`, Spitzlicht `#54C37F`. Traegerholz `#2C220C`, `#533A10`.
Das Gold des Logos und das `#C89536` der Mondscheibe sind praktisch dieselbe Farbe.
**Das Logo ist aus der Hintergrundpalette gebaut, plus ein Gruen, das im Hintergrund gar
nicht vorkommt.** Deshalb sticht es heraus, ohne fremd zu wirken.

## TEXTUR

Vier Texturen, alle sichtbar, [BEOBACHTET]:
1. **Halbtonpunkte** — auf Hintergrund (7 px) und Symbolen (4 px). Der gemeinsame Nenner.
2. **Papierkorn / Fleckigkeit** im Hintergrund: ungleichmaessige Rotflaechen, Wasserraender,
   Spritzer unten rechts.
3. **Kratzer und Knicke** auf den Spielkarten: feine helle Linien quer ueber die Kartenflaeche.
4. **Holzmaserung** auf dem Rahmen und der Logo-Planke: parallele Rillen laengs der Bretter.

Kein Bokeh, kein Glow, kein Lens-Flare, kein Chrom.

## LICHTMODELL

- **Eine Quelle im Hintergrund**: der Mond, links oben (bei ca. 15 % Breite / 15 % Hoehe).
  Er beleuchtet nichts — die Baeume davor sind reine Silhouetten, ohne Kantenlicht. Der Mond
  ist Bildelement, nicht Lichtquelle. [BEOBACHTET]
- **Symbole haben ihr eigenes Licht, von oben links**, hart: [BEOBACHTET] auf jeder Plakette
  liegt oben und links ein heller Rand, unten und rechts eine dunkle Kante. Keine weichen
  Uebergaenge, die Kante springt in einem Schritt.
- **Ein globaler Schraeglichtstreifen** liegt ueber dem ganzen Walzenfenster: eine
  Diagonale von oben links nach unten rechts, rechts unterhalb davon ist alles um einen
  festen Betrag dunkler. Das ist eine einzige Glasscheiben-Reflexion ueber allen fuenf
  Walzen, kein Effekt pro Symbol. [BEOBACHTET]
- **Kein Ambient Occlusion, kein Kontaktschatten** zwischen Symbol und Walzenboden. Die
  Symbole liegen auf, sie stehen nicht.

## Wie Rahmen, Hintergrund, Logo und Kaufkarte zueinander stehen

- **Rahmen**: verwitterte Holzbretter, dunkel. [GEMESSEN] linker Rahmenpfosten, dominante
  Toene `#1E1813` (Y=25.2), `#2A2515` (Y=36.7), `#372F1B` (Y=47.1) — Luma-Median 29.3.
  Der Rahmen liegt damit **auf demselben Helligkeitsniveau wie der Hintergrund** (Median 26.8)
  und verschwindet fast darin. Er begrenzt das Feld, er konkurriert nicht.
- **Walzenboden**: noch dunkler als der Rahmen, ein fast schwarzes Rot. Die Symbole stehen
  frei darauf.
- **Logo**: sitzt OBEN AUF dem Rahmen und ueberlappt ihn — die Buchstaben ragen ueber die
  obere Rahmenkante hinaus. [BEOBACHTET] Es sitzt nicht daneben und nicht darueber im
  Leerraum, sondern ist ins Rahmenholz eingeschlagen, inklusive Einschussloechern im
  Wortmark. Das Logo ist Teil des Rahmens, nicht ein daraufgelegtes Bild.
- **Kaufkarte**: in diesem offiziellen Hero nicht sichtbar; die untere UI-Leiste ist eine
  schlichte dunkle Bar mit weisser Grotesk und einem orangen Spin-Ring `#F5A623`-artig.
  [BEOBACHTET] Der einzige gesaettigte Orangeton der UI ist derselbe wie der der Symbole.
  Bonus-Buy nachtragen, sobald ein Screenshot mit offenem Kaufdialog vorliegt.

## Ergebnis in einem Satz

Wanted Dead or a Wild ist **Zeitungsdruck-Western**: getuschter, fast schwarzer Hintergrund
mit grobem Punktraster, darauf helle Vektor-Blechschilder mit feinerem Punktraster, Konturen
in warmem Braunschwarz statt Schwarz, eine einzige kalte Akzentfarbe (Teal) gegen eine
komplett warme Szene, und ein Logo, das aus derselben Palette wie der Hintergrund gebaut ist.

---

# 2. RIP City (ID 1233)

Quellen:
- `1233_hero_RipCity_Background_Base.png` **1920x1080** RGBA — reiner Hintergrundlayer, offiziell
- `1233_hero_RipCity_Devices_Desktop.png` 2616x1600 — Spielszene
- `1233_logo_LOGO.png` 290x346 RGBA — Logo freigestellt

Dieser Titel ist der Gegenbeweis zu jedem "Hacksaw-Stil". Er teilt mit Wanted Dead or a Wild
**kein einziges** Merkmal ausser der Bildschirmaufteilung.

## MEDIUM

**Hintergrund** — [BEOBACHTET] digital gemalte Graustufen-Konzeptmalerei. Eine
Hinterhofgasse: Feuerleiter, Muellcontainer, Ziegelmauern, Nebel im Fluchtpunkt. Weiche
Pinselkanten, keine Konturen, keine Rasterung, keine Flaechen. Reine Malerei, tonal.

**Symbole** — [BEOBACHTET] *Rubber-Hose-Cartoon*, also Fleischer-/Frueh-Disney-Zeichentrick
der 1930er: Wurstarme, Handschuhhaende, Kulleraugen mit Pupillenpunkt, Zunge raus. Dazu
Streetart-Graffiti fuer die Buchstaben. Zwei Vokabeln, ein Duktus.

Der Kontrast ist der ganze Witz des Spiels: **fotografisch-tonale Malerei als Buehne,
darauf reiner Zeichentrick**. Wie ein Cartoon-Charakter, der in einer Realfilmkulisse steht.

## LINIE

- **Dicke, geschlossene, PECHSCHWARZE Kontur.** [GEMESSEN] Wuerfelsymbol, Ausschnitt
  aus `1233_hero_RipCity_Devices_Desktop.png`: `#000000`, Y=0.0, macht **16.0 %** der
  Ausschnittflaeche aus. Nicht "fast schwarz" — exakt Null.
- Andere Symbole liegen minimal darueber: Banane `#171716` (Y=22.9), Katzenkopf `#1B1B1B`
  (Y=27.0), beide Saettigung <5 %.
- **Das widerlegt die Regel "Outline nie neutral schwarz" fuer diesen Fall.** Sie gilt,
  wenn die Szene farbig ist. Hier ist die Buehne selbst entsaettigt (Saettigungs-Median 2),
  also ist Schwarz keine Fremdfarbe, sondern die dunkelste Stufe derselben Skala.
  Die uebertragbare Regel lautet: **die Kontur muss in derselben Farbfamilie liegen wie die
  Szene** — bei einer warmen Szene warmes Braunschwarz, bei einer grauen Szene Schwarz.
- Lowpay-Buchstaben (10 J Q K A) sind **nur Kontur, ohne Fuellung**: hohle Graffiti-Typo,
  Linienstaerke etwa 8 % der Buchstabenhoehe, Innenflaeche = der Zellenhintergrund.
  [GEMESSEN] Fuellung `#535353` (Y=83) gegen Kontur `#151515`/`#111111` (Y=17..21),
  Zellenboden `#444444` (Y=68) — die Fuellung ist nur **15 Luma-Stufen** heller als der
  Zellenboden, die Kontur **51 Stufen** dunkler. Der Buchstabe lebt von der Kontur allein.
- Der Hintergrund hat null Konturen.

## SCHATTIERUNG

**Cel, zwei Stufen, harte Kante. Kein Verlauf, kein Raster.**
[GEMESSEN] Banane: Grundton `#F8FD2C` (Y=227.7), Schattenstufe 1 `#B2B335` (Y=164.3),
Schattenstufe 2 `#74751B` (Y=106.4). Also **72 %** und **47 %** der Grundhelligkeit.
Wuerfel: `#F6FE00` (Y=222.7) -> `#B0B200` (157.1) -> `#858700` (119.0) -> `#535400` (74.1).
Verhaeltnis 100 : 71 : 53 : 33.

Merkregel daraus: **jede Schattenstufe ist rund 70 % der vorigen.** Zwei Stufen fuer
einfache Formen, drei fuer die tragenden Symbole.

Dazu ein **harter Schlagschatten**: eine schwarze Kopie der Silhouette, nach unten-links
versetzt, ohne jede Weichzeichnung. [BEOBACHTET]

## PALETTE

**Hintergrund** `1233_hero_RipCity_Background_Base.png`, ganzes Bild [GEMESSEN]:

| Hex | Anteil | Y | Saettigung |
|---|---|---|---|
| `#1D1C1C` | 21.7 % | 28.3 | 3 |
| `#282727` | 16.1 % | 39.3 | 2 |
| `#716F6F` | 12.8 % | 111.6 | 2 |
| `#373636` | 12.2 % | 54.3 | 2 |
| `#5F5D5D` | 10.9 % | 93.6 | 2 |
| `#141313` | 9.3 % | 19.3 | 5 |
| `#4A4849` | 8.8 % | 72.7 | 3 |
| `#868484` | 5.5 % | 132.6 | 1 |
| `#F401D3` | 1.8 % | 97.6 | **100** |
| `#01F301` | 1.2 % | 143.1 | **100** |

Luma Hintergrund [GEMESSEN]: min 1.0, p5=20.9, **Median 50.3**, p95=126.6, **max 150.1**.
Saettigung **Median 2, p90 4**.

Die drei Zahlen, auf die es ankommt:
- **Saettigung 2.** Der Hintergrund ist praktisch Graustufe. 97 % der Flaeche traegt keine Farbe.
- **Max 150.1.** Der hellste Punkt des gesamten Hintergrunds erreicht nur 59 % Weiss.
  Der Hintergrund gibt die obere Haelfte des Helligkeitsbereichs komplett an die Symbole ab.
- **Genau 2 Farbflecken.** `#F401D3` und `#01F301`, beide bei 100 % Saettigung, zusammen
  3 % der Flaeche. Das sind die Graffiti-Tags "RO$$" und "MAXX".

**Symbole** [GEMESSEN]:
- Gelb `#F6FE00` (Y=222.7, sat 100) — Wuerfel, Kerzenschaedel, Herz, Logo
- Weiss `#FEFEFE` / `#FBFBFB` (Y=251..254, sat 0) — Katzenfell, Bananenfleisch
- Schwarz `#000000` — Kontur, Achterkugel, Schlagschatten
- Magenta `#F92BC5` (Y=122, sat 83) — Katzenzunge und -nase
- Blau (im Bild sichtbar am "FIB"-Symbol, [BEOBACHTET] Cyanblau)
- Gruen `#00FD00`-Familie — nur das WILD

**Vier Farben, plus Schwarz und Weiss. Mehr nicht.** Und keine davon kommt im Hintergrund
vor ausser als Graffiti.

**Logo** `1233_logo_LOGO.png` [GEMESSEN] — die saubersten Zahlen des ganzen Korpus:

| Hex | Anteil | was es ist |
|---|---|---|
| `#000000` | 47.9 % | Kontur + Schlagschatten |
| `#6C6C6C` | 29.4 % | Vorderflaeche des Steinkreuzes |
| `#242424` | 9.5 % | Seitenflaeche (Extrusion) |
| `#F6FE00` | 8.9 % | Schrift "R.I.P. CITY" |

**Vier Toene decken 95.7 % des Logos ab. Null Verlauf.**
Und `#F6FE00` im Logo ist **exakt dieselbe Hex** wie das Gelb der Wuerfelsymbole.
Das ist die Kohaerenz in einer Zahl: nicht "aehnliches Gelb", sondern dasselbe.

## TEXTUR

Fast keine. [BEOBACHTET]
- Hintergrund: Pinselstruktur, sonst nichts. Kein Korn, kein Raster, kein Rauschen.
- Symbole: absolut sauber, keine Textur ueberhaupt.
- Einzige Ausnahme: an einzelnen Symbolen laufen **Farbtropfen** nach unten (Banane,
  Schaedel, Herz) — das Graffiti-Zitat.

Das ist der Gegenpol zu Wanted Dead or a Wild, wo die Textur alles zusammenhaelt.
Hier haelt die **Palette** alles zusammen, weil sie so eng ist.

## LICHTMODELL

- **Hintergrund**: eine weiche Quelle hoch hinten im Fluchtpunkt, diffus (Nebel). Erzeugt
  eine Tiefenstaffelung von hell hinten nach dunkel vorn. Weiche Kanten. [BEOBACHTET]
- **Symbole**: eine harte Quelle oben links. Zwei Cel-Stufen, harter Schlagschatten nach
  unten links, kein Ambient. [BEOBACHTET]
- **Zwei voellig unabhaengige Lichtsysteme.** Die Symbole werfen keinen Schatten in die
  Szene, die Szene wirft kein Licht auf die Symbole. Sie beruehren sich nicht.
- **Derselbe globale Schraeglichtstreifen** wie bei Wanted Dead or a Wild: eine Diagonale
  ueber dem Walzenfeld von oben links nach unten rechts. Bei RIP City deutlich sichtbar als
  Helligkeitssprung quer ueber die Zellen. [BEOBACHTET]

## Wie Rahmen, Hintergrund, Logo und Kaufkarte zueinander stehen

- **Rahmen**: es gibt keinen. Statt eines Rahmens liegt ein **halbtransparenter grauer
  Scrim** ueber dem Hintergrund, mit sichtbaren Zellentrennlinien — ein Gitter, kein Rahmen.
  [GEMESSEN] Zellenboden `#444444` (Y=68) gegen Hintergrundmedian Y=50.3: der Scrim
  **hellt auf**, er verdunkelt nicht. Und er zieht die Zeichnung darunter fast vollstaendig
  flach — im Walzenfeld ist die Gasse nur noch als Schemen erkennbar.
- **Logo**: sitzt LINKS OBEN NEBEN dem Walzenfeld, nicht darueber. Es ist ein Objekt in der
  Szene (ein Grabkreuz an der Hauswand), kein Overlay. Es hat denselben schwarzen
  Schlagschatten wie die Symbole und gehoert damit zur Symbolwelt, nicht zur Hintergrundwelt.
- **Maskottchen**: zwei Cartoon-Figuren (Katze links, Maus rechts) stehen links und rechts
  neben dem Walzenfeld auf dem Boden der gemalten Gasse. Sie sind im Symbolmedium gezeichnet.
  **Das ist die Bruecke zwischen den beiden Medien** — Zeichentrickfiguren, die in der
  gemalten Kulisse stehen, machen den Medienbruch zur Absicht statt zum Fehler.
- **Kaufkarte**: im offiziellen Hero nicht sichtbar. Nachtragen.

## Ergebnis in einem Satz

RIP City ist **Zeichentrick auf Graustufenfoto**: eine gemalte Graustufen-Gasse mit
Saettigung 2 und Helligkeitsdeckel bei Y=150, darauf Rubber-Hose-Cartoons mit pechschwarzer
Kontur, zweistufigem Cel-Schatten und einer Palette aus genau vier Vollton-Farben, die im
Hintergrund nur als Graffiti auftauchen.

---

# 3. Chaos Crew (ID 1059)

Quellen:
- `1059_hero_1059_hero_background.png` **1920x1019** — reiner Hintergrundlayer, offiziell
- `1059_hero_1059_screen_thumbnail.png` 1555x897 — Spielszene **mit sichtbarer BUY-BONUS-Taste**
- `1059_logo_1059_logo_chaos_thumbnail.png` 588x209 RGBA — Logo freigestellt

Der einzige Titel im Korpus, bei dem der **Bonus-Buy-Knopf im offiziellen Bild sichtbar** ist.
Deshalb ist das der wichtigste Titel fuer das Paket-Problem des Kunden.

## MEDIUM

**Hintergrund** — [BEOBACHTET] ein *abgedunkeltes Foto* (oder eine sehr fotonahe Malerei)
einer besprayten Fabrikwand: Ziegel, vernagelte Fenster, Graffiti-Tags an der Wand, ein
Rolltor. Perspektivisch korrekt, mit Fototiefenschaerfe. Kein Zeichenduktus.

**Symbole** — [BEOBACHTET] *Siebdruck / Riso mit Passerfehler*. Jedes Symbol ist aus
zwei bis drei Farbplatten aufgebaut, die gegeneinander verschoben sind, sodass die untere
Platte an einer Seite als farbiger Saum hervorschaut. Dazu ungleichmaessige Farbdeckung,
sichtbare Rakelstreifen und ausgefranste Stencilkanten.

**Rahmen** — [BEOBACHTET] mit dem Pinsel gemaltes Rechteck in Neongruen, ungleichmaessige
Strichbreite, abgerissene Enden, Farbnasen. Als haette jemand den Spielbereich mit Sprayfarbe
auf die Wand gemalt.

## LINIE

- **Keine gezeichnete Kontur im klassischen Sinn.** Was wie eine Kontur wirkt, ist entweder
  die schwarze Grundplatte, aus der die Farbplatten ausgespart sind, oder der Stencilrand.
- [GEMESSEN] Schwarzanteil pro Symbolausschnitt: Gehirn `#070707` **46.3 %**, Schaedel
  `#040404` **32.4 %**, Motte `#070605` **41.8 %**. Ein Drittel bis knapp die Haelfte jedes
  Symbols ist praktisch Schwarz (Y=4..7).
- Damit ist das Symbol im Kern eine **schwarze Silhouette mit Farbaussparungen**, nicht eine
  Farbflaeche mit Rand.
- Die Kanten sind **ausgefranst**, nicht glatt: an jeder Farbkante sitzen einzelne Sprenkel
  und Aussetzer. [BEOBACHTET]

## SCHATTIERUNG

**Kein Verlauf und kein Cel-Schatten.** Volumen entsteht ausschliesslich ueber
**Plattenversatz** und **Rakelstreifen**.

[GEMESSEN] Schaedelsymbol, Ausschnitt 90x110 px: gelbe Platte Schwerpunkt bei (44.7, 22.6),
rosa Platte Schwerpunkt bei (38.0, 52.1). Die gelbe Platte ist nur dort sichtbar, wo sie
unter der rosa hervorschaut — als Sichel oben rechts. Der Versatz betraegt etwa
**4..5 px bei 90 px Symbolbreite, also rund 5 % der Symbolbreite, nach oben rechts.**

Innerhalb der rosa Flaeche laufen **vertikale Streifen** unterschiedlicher Deckung
(Rakelrichtung). [BEOBACHTET] Das ist die einzige Modellierung, die das Symbol hat.

## PALETTE

**Hintergrund** `1059_hero_1059_hero_background.png` [GEMESSEN]:

| Hex | Anteil | Y | Saettigung |
|---|---|---|---|
| `#1B1917` | 13.9 % | 25.4 | 15 |
| `#161413` | 12.5 % | 20.5 | 14 |
| `#231F1C` | 11.1 % | 31.9 | 20 |
| `#110F0F` | 10.9 % | 15.6 | 12 |
| `#2B2723` | 10.2 % | 39.7 | 19 |
| `#010101` | 10.0 % | 1.0 | 0 |
| `#35312B` | 9.9 % | 49.5 | 19 |
| `#433F37` | 8.1 % | 63.3 | 18 |
| `#0B0909` | 7.2 % | 9.6 | 18 |
| `#565045` | 6.4 % | 80.5 | 20 |

Luma [GEMESSEN]: min 0, p5=0.0, **Median 26.6**, p95=75.1, **max 99.6**.
Saettigung **Median 16, p90 29**.

**Der hellste Pixel des gesamten Hintergrunds liegt bei Y=99.6.** Das ist noch strenger als
bei RIP City (150). Der Hintergrund lebt komplett im unteren Drittel der Skala und ist
leicht warm-braun entsaettigt (sat 16..20).

**Walzenboden** [GEMESSEN]: `#0B0A09` (Y=10.2) und `#100F0D` (Y=15.1) — zusammen 65 % der
Zwischenflaeche. Also praktisch schwarz, noch dunkler als der Hintergrund.

**Symbolfarben** [GEMESSEN], alles Vollton, alles hoch gesaettigt:
- Magenta `#EF13F0` (Y=110, sat 92)
- Neongruen `#1BE514` (Y=144.8, sat 91)
- Cyan `#04DFFA` (Y=160.6, sat **98**)
- Gelb `#ECE70F` (Y=207.9, sat 94)
- Blau `#0505B0` (Y=24.5, sat 97)
- Rot `#DE1216` (Y=79.5, sat 92)
- Orange `#E1A12D` (Y=166.9, sat 80)
- Rosa `#E9A2D9` (Y=189.5, sat 30) — die einzige entsaettigte Symbolfarbe

Sieben bis acht Vollton-Neons gegen einen Hintergrund mit Deckel bei Y=100.
**Das ist die ganze Konstruktion: der Hintergrund gibt die Helligkeit ab, die Symbole
haben sie als Monopol.**

## Die Kohaerenz-Messung: Rahmen, Logo und Kaufknopf tragen dieselbe Farbe

Das ist die wichtigste Einzelmessung des ganzen Dokuments, weil sie genau die vier Assets
betrifft, die der Kunde in einem Zug prompten will.

| Asset | gemessene Hauptfarbe | Y | Saettigung |
|---|---|---|---|
| **Rahmen** (rechte gemalte Kante) | `#BBE923` | 196.7 | 85 |
| **Logo** (Sprayflaeche hinter der Schrift) | `#CCF20D` / `#B1F231` | 204.5 / 200.6 | 95 / 80 |
| **BUY-BONUS-Knopf** (Fuellung) | `#D2FB28` | 214.7 | 84 |

Drei verschiedene Assets, drei verschiedene Bilddateien, **dieselbe Farbe innerhalb von
18 Luma-Stufen und 11 Saettigungspunkten**. Und diese Farbe kommt im Hintergrund **gar nicht
vor** — dessen hellster Pixel liegt bei Y=99.6.

Das ist das Rezept in einer Zeile:
**Rahmen, Logo und Kaufkarte tragen EINE gemeinsame Signalfarbe, die dem Hintergrund fehlt.**
Die Symbole duerfen bunt sein; die Rahmung darf es nicht.

## Der BUY-BONUS-Knopf im Detail

[GEMESSEN] `chaos_buybtn.png`, Ausschnitt aus der Spielszene:
- Fuellung `#D2FB28` (Y=214.7, sat 84), **19.2 %** der Ausschnittflaeche
- Ring und Schrift `#120606` (Y=9.6) / `#020101` (Y=1.3), zusammen **43 %**
- Schattenstufen der Fuellung: `#AFCD21` (176.4), `#859D1A` (134.9), `#5D6E12` (94.4),
  `#37410B` (55.9) — das ist die Anti-Aliasing-Rampe der Ringkante, kein Verlauf

Aufbau [BEOBACHTET]: ein **flacher Kreis**, ein **konzentrischer schwarzer Ring** mit
etwa 6 % Durchmesser Strichstaerke, ein schmaler Spalt zwischen Ring und Fuellung, und
zweizeilig "BUY / BONUS" in schwarzer, fetter, leicht schraeg gestellter Grotesk.
**Kein Verlauf, kein Glanz, kein Rand-Highlight, keine Praegung, kein Glow.**
Der Knopf ist heller als jeder Hintergrundpixel und trotzdem der flachste Gegenstand im Bild.

## TEXTUR

- Hintergrund: Fotokorn und echte Wandtextur (Ziegelfuge, Putzabplatzung). [BEOBACHTET]
- Symbole: **Rakelstreifen** vertikal, **Sprenkel** an den Kanten, ungleichmaessige
  Farbdeckung innerhalb der Flaeche.
- Logo: dazu **Spraynebel** — feine Punktwolken ausserhalb der Hauptflaeche, die nach
  aussen ausduennen. [BEOBACHTET]
- Rahmen: Farbnasen, die von der gemalten Kante nach unten laufen.

Alle drei Texturen gehoeren zu **einem** Handwerk (Sprayen/Drucken auf Wand). Der Hintergrund
liefert die Wand, alles andere liefert die Farbe darauf. Das ist hier die Klammer.

## LICHTMODELL

- **Hintergrund**: diffuses Umgebungslicht von oben, stark abgedunkelt, plus eine
  Randabdunklung (Vignette) nach aussen. Keine gerichtete Quelle erkennbar. [BEOBACHTET]
- **Symbole**: **kein Licht.** Es gibt keine Lichtrichtung, keine Schattenseite, keine
  Glanzstelle. Die Symbole sind Druck auf einer Flaeche, kein Koerper im Raum. [BEOBACHTET]
- Kein Schlagschatten, kein Glow, kein Kontaktschatten.

Das ist der klarste Fall im Korpus: **die Symbole sind flach und die Buehne ist raeumlich.**
Sie kollidieren nicht, weil die Symbole sich gar nicht erst als Objekte ausgeben.

## Ergebnis in einem Satz

Chaos Crew ist **Siebdruck auf Fotowand**: ein auf Y=100 gedeckelter, entsaettigter
Fotohintergrund, darauf schwarze Silhouetten mit versetzten Vollton-Farbplatten und
Rakelstreifen, und Rahmen, Logo und Kaufknopf in **einer** gemeinsamen Signalfarbe
`#BBE923`..`#D2FB28`, die dem Hintergrund fehlt.

---

# 4. Le Bandit (ID 1309)

Quellen:
- `1309_hero_Background.jpg` 1280x720 — reiner Hintergrundlayer, offiziell
- `1309_logo_Logo.png` 800x224 RGBA — Logo freigestellt
- `le-bandit-slot-1.jpg`, `le-bandit-slot-2.jpg` (bigwinboard, 900x510) — Basisspiel und
  Freispiele, **beide mit sichtbarem BUY-BONUS-Knopf und Rahmen**

**Dieser Titel ist der naechste an dem, was der Kunde will.** "Nicht gezeichnet, aber
cartoon-maessig cool smooth matchend" beschreibt Le Bandit fast woertlich. Und es ist der
einzige Titel im Korpus, bei dem Hintergrund und Symbole **im selben Medium** stecken.

## MEDIUM

**Ein Medium fuer alles: franko-belgische Comic-Zeichnung (ligne claire).**
[BEOBACHTET] Tuschekontur gleichmaessiger Staerke, flaechige Fuellung, eine Schattenstufe.
Der Hintergrund — eine Pariser Hinterhofgasse mit Citroen Traction Avant, Muelltonnen,
Haeuserfronten — ist mit derselben Feder gezeichnet wie die Symbole. Backsteinfugen,
Fensterrahmen, Muellsackfalten: alles Kontur plus Flaeche.

Deshalb wirkt Le Bandit geschlossener als jeder andere Titel hier. Es ist **keine Collage
aus zwei Welten**, es ist eine Zeichnung.

## LINIE

- Durchgehende Tuschekontur, gleichmaessige Staerke, geschlossene Formen, an den Enden
  leicht verjuengt. [BEOBACHTET]
- **Die Konturfarbe folgt der Objektfarbe.** [GEMESSEN]:
  - Kaesestueck (warm gelb): Kontur `#0D0602`, Y=7.6, **Saettigung 85**
  - Buchstabe K (warm creme): Kontur `#070702`, Y=6.4, **Saettigung 71**
  - Mausefalle (kaltes Metall): Kontur `#030304`, Y=3.1, **Saettigung 25**
  - Bierkrug (Glas+Bier): Kontur `#050404`, Y=4.3, Saettigung 20
  Alle vier liegen bei Y=3..8, aber die Saettigung schwankt zwischen 20 und 85 je nach
  Objekt. **Das ist genau Regel 5, sauber belegt:** die Kontur geht so tief wie sie will,
  aber sie traegt den Farbton des Objekts. Bei Kaese ist sie ein sehr dunkles Braun, bei
  Stahl ein sehr dunkles Blaugrau.
- Der Hintergrund hat dieselbe Kontur, aber duenner und in einem helleren Ton, damit er
  zurücktritt. [BEOBACHTET]

## SCHATTIERUNG

Cel, mit mehr Stufen als RIP City, aber immer noch harte Kanten. Kein Verlauf.

[GEMESSEN] Kaesestueck, Stufenfolge nach Luma:
`#FDFAA5` 241.2 -> `#F7E55D` 218.9 -> `#F3D633` 204.1 -> `#D3A033` 162.8 ->
`#A37C17` 124.1 -> `#835C08` 94.1 -> `#573703` 58.6
Bezogen auf den Grundton `#F3D633` (204.1) sind das die Verhaeltnisse
118 % / 107 % / **100 %** / 80 % / 61 % / 46 % / 29 %.

Aufbau [BEOBACHTET]: **eine helle Deckflaeche, eine mittlere Seitenflaeche, dunkle
Loecher.** Also drei Ebenen plus die Lochschatten — nicht sieben Stufen freihaendig, sondern
drei Flaechen, die je eine eigene Tonstufe haben. Genau das laesst es "smooth" wirken,
ohne dass irgendwo ein Verlauf liegt.

Kein Schlagschatten unter den Symbolen. [BEOBACHTET]

## PALETTE

**Hintergrund** `1309_hero_Background.jpg` [GEMESSEN]:

| Hex | Anteil | Y | Saettigung |
|---|---|---|---|
| `#F3BE96` | 16.0 % | 201.3 | 38 |
| `#1A1B24` | 15.6 % | 27.7 | 28 |
| `#4D4C42` | 14.7 % | 75.2 | 14 |
| `#2B2C30` | 10.0 % | 44.2 | 10 |
| `#3D3D3A` | 9.8 % | 60.7 | 5 |
| `#BA9663` | 7.5 % | 154.9 | 47 |
| `#F1DFBE` | 7.4 % | 224.6 | 21 |
| `#E4AD7E` | 6.6 % | 184.1 | 45 |
| `#F5CDA8` | 6.6 % | 212.7 | 31 |
| `#7F775A` | 5.7 % | 118.1 | 29 |

Luma [GEMESSEN]: min 0, p5=27.1, **Median 95.0**, p95=222.9, max 254.7. Saettigung Median 27.

**Das ist eine Duotone-Konstruktion:** die hellen Toene sind alle warm
(`#F3BE96`, `#F5CDA8`, `#E4AD7E`, `#F1DFBE` — Rot > Gruen > Blau),
die dunklen Toene sind alle kalt (`#1A1B24`, `#2B2C30` — Blau > Rot).
Warmes Licht, kalter Schatten. Zwei Farbfamilien, mehr nicht.

**Tiefe wird ueber den Helligkeitswert gemacht, nicht ueber Unschaerfe** [GEMESSEN]:
- naher Gegenstand (das Auto rechts): Luma-Median **39.9**, min 0
- ferne Haeuser im Fluchtpunkt: Luma-Median **218.8**, **min 89.3**
Der Fernbereich hat also einen harten Boden bei Y=89 — dort wird nichts mehr dunkel.
Die Ferne ist um Faktor **5.5** heller als die Naehe. Das ist Luftperspektive, mit Zahlen.

**Symbole** [GEMESSEN]:
- Kaese `#F3D633` (Y=204, sat 79)
- Bier `#D58027` (143, 82) / `#994A0C` (91, 92), Schaum `#FAFAF9` (250, 0)
- Buchstaben `#DAE3A2` (217, 29) — ein olivstichiges Creme
- Mausefalle Stahl `#9DA0AA` (160, 8) / `#B9BCC3` (188, 5)
- **Walzenboden `#33312D`** (Y=49.1) — ein sehr dunkles warmes Grau

**Logo** `1309_logo_Logo.png`, nur deckende Pixel gerechnet [GEMESSEN]:

| Hex | Anteil | Y | Saettigung |
|---|---|---|---|
| `#EDDCB3` | **49.8 %** | 220.4 | 24 |
| `#010100` | **35.9 %** | 0.9 | 100 |
| `#9E9576` | 5.4 % | 148.2 | 25 |
| `#B7AB8A` | 1.9 % | 170.8 | 25 |
| `#38362B` | 1.9 % | 53.3 | 23 |

**Zwei Toene decken 85.7 % des Logos.** Alle uebrigen Eintraege liegen bei Saettigung 23..25,
also exakt derselbe Farbton wie `#EDDCB3` — das ist nur die Antialiasing-Rampe der Kanten,
kein Verlauf. Das Logo besteht aus Creme und Schwarz. Punkt.

## Das Logo wird pro Spielzustand umgefaerbt — eine Datei, mehrere Farben

[GEMESSEN] Dasselbe Logo im laufenden Spiel:
- Basisspiel (`le-bandit-slot-1.jpg`): Fuellung `#83E37B` (Y=186.4, sat 46) — Gruen
- Freispiele (`le-bandit-slot-2.jpg`): Fuellung Rot [BEOBACHTET]
- ausgeliefertes Asset (`1309_logo_Logo.png`): Fuellung `#EDDCB3` — Creme

Die Kontur bleibt in allen drei Faellen dieselbe (`#060C03`, Y=9.2 im Spiel).
**Hacksaw baut das Logo als zweifarbige Form und faerbt nur die Fuellflaeche um.**
Fuer die Pipeline des Kunden heisst das: das Logo braucht eine Fuellflaeche, die als eine
zusammenhaengende Flaeche generiert wird, und eine Kontur, die dabei unangetastet bleibt.
Ein Logo mit Verlauf, Glanz und Bevel laesst sich so nicht umfaerben.

## Der Rahmen

[GEMESSEN] linke Rahmenschiene: `#84745A` (Y=117.8), `#B29E79` (159.8), `#D3C0A4` (194.5),
`#FAEFD5` (239.3), dunkelste Kante `#100A02` (Y=10.9, **sat 88**).
Luma-Median **101.1**.

Wichtig im Vergleich: der Rahmen (Y=101) ist **doppelt so hell wie der Walzenboden** (Y=49)
und **etwa so hell wie der Hintergrund** (Median 95). Er ist ein Gegenstand aus Messing und
Holz, der in der Szene steht.
Form [BEOBACHTET]: eine schmale Leiste, oben und unten ein Querbalken, an den vier Ecken
gedrehte Jugendstil-Voluten. Duenn, ornamentiert, ohne Volumen — reine Kontur mit zwei
Tonstufen.

Gegenprobe zu Wanted Dead or a Wild: dort Rahmen Y=29 gegen Hintergrund Y=27 — der Rahmen
verschwindet im Hintergrund. Hier Rahmen Y=101 gegen Hintergrund Y=95 — auch gleich hell,
aber beide hell. **Die Regel ist nicht "Rahmen dunkel", sondern "Rahmen auf demselben
Helligkeitsniveau wie der Hintergrund".** Der Rahmen ist Kulisse, nicht Signal.

## Der BUY-BONUS-Knopf

[GEMESSEN] `le-bandit-slot-1.jpg`, unten links:
- Fuellung `#FDC839` (Y=199.5, **sat 77**), 34.2 % der Ausschnittflaeche
- Ring/Schrift `#281000` (Y=21.4, **sat 100**) — ein sehr dunkles, voll gesaettigtes Braun
- Stufen `#EFBF32` (189.3) / `#F6CE51` (203.7) / `#FADC71` (216.8) — Antialiasing, kein Verlauf

Aufbau identisch zu Chaos Crew: **flacher Kreis, dunkler Ring, zweizeilige fette Schrift,
kein Verlauf, kein Glanz.**
Die Fuellung `#FDC839` ist derselbe Gelbton wie der Kaese `#F3D633` und liegt bei Y=199.5 —
also **doppelt so hell wie der Walzenboden** und heller als der Rahmen.
Er ist der hellste gesaettigte Fleck im unteren Bildbereich.

## TEXTUR

Fast keine. [BEOBACHTET] Ein leichtes Papierrauschen liegt ueber dem Hintergrund, sonst
saubere Flaechen. Keine Halbtonpunkte, kein Korn, kein Schmutz.
Le Bandit ist der glatteste Titel des Korpus — und genau der, der am ehesten "smooth" trifft.

## LICHTMODELL

- **Eine Quelle, hoch und hinten** im Fluchtpunkt (Tageslicht am Ende der Gasse). Alle
  Gegenstaende sind gegen dieses Licht gestellt und laufen zum Betrachter hin dunkel aus.
  [BEOBACHTET]
- Bodenschatten sind **flache, harte Formen** ohne Weichzeichnung, in derselben kalten
  Dunkelfamilie `#2B2C30`.
- Symbole sind **von oben links** beleuchtet, hart, zwei bis drei Cel-Stufen. Das steht im
  Widerspruch zum Gegenlicht des Hintergrunds — faellt aber nicht auf, weil beide dieselbe
  Palette benutzen. [BEOBACHTET]
- **Keine Glanzlichter mit Farbe, kein Glow, kein Bloom.** Die einzigen Spitzlichter sind
  weisse Flaechen (Bierschaum, Autofensterreflex als drei parallele Streifen).

## Ergebnis in einem Satz

Le Bandit ist **Comic-Tusche durchgehend**: Hintergrund und Symbole in derselben ligne
claire, warme Lichtfarben gegen kalte Schattenfarben, Tiefe ueber einen Helligkeitssprung
von Y=40 vorn auf Y=219 hinten, ein Logo aus genau zwei Toenen, das pro Spielzustand
umgefaerbt wird, und ein flacher Goldknopf ohne einen einzigen Verlauf.

---

# 5. Cash Crew (ID 1456)

Quellen:
- `cash-crew-slot-1.jpg`, `cash-crew-slot-3.jpg` (bigwinboard, 900x505) — Basisspiel
  **mit sichtbarem BUY-BONUS-Knopf, Rahmen, Logo und Maskottchen**
- `1456_logo_Logo.png` 680x680 RGBA, `1456_hero_CashCrew_Devices_Desktop.png` 916x560
  (offiziell, aber kleiner als der Review-Screenshot)

Hinweis: die Review-Screenshots tragen ein Wasserzeichen quer ueber die Bildmitte. Alle
Ausschnitte oben sind so gelegt, dass sie es nicht schneiden.

## MEDIUM

**Kohlezeichnung / Graphit auf rauem Papier, comic-noir.** [BEOBACHTET]
Der Hintergrund — eine naechtliche Strassenkreuzung mit Hochhaeusern — ist mit breiten,
schmutzigen Kohlestrichen angelegt, mit sichtbaren Wischspuren und ungleichmaessiger
Deckung. Die Symbole sind im selben Duktus: die Buchstaben sind nicht gesetzt, sondern
als **behauene Steinbloecke gezeichnet**, mit Bruchkanten und Kratzern.

Die Maskottchen (zwei maskierte Gangster links und rechts) sind gezeichnet, nicht gerendert:
flache Anzuege, Kohleschattierung, harte Silhouette.

## LINIE

- **Keine explizite Kontur.** Formen entstehen aus Tonwertsprung, nicht aus einer Linie.
  [BEOBACHTET] Wo eine Kante wie eine Linie wirkt, ist es ein schmaler dunkler Streifen
  desselben Kohlematerials.
- Die dunkelsten Toene der Symbole [GEMESSEN]: Steinbuchstabe K `#030304` (Y=3.1, sat 25),
  lila Maske `#060408` (Y=5.1, sat 50), rotes Geld `#090907` (Y=8.8, sat 22).
  Alle nahe Null, alle leicht farbig.
- **Weisse Kontur als Ausnahme**: die Premiumsymbole haben stellenweise einen hellen
  Kreide-Rand (`#F7F0FB`, Y=243 an der Maske). Also Kontur in **Weiss statt Schwarz**, dort
  wo das Symbol gegen den dunklen Walzenkoerper abgesetzt werden muss. [BEOBACHTET]

## SCHATTIERUNG

**Getuschte/gewischte Kohleschattierung, keine Stufen.** Das ist der einzige Titel im Korpus
mit echtem, weichem Tonwertverlauf — aber er kommt vom Material, nicht von einem
Verlaufswerkzeug: die Stufen sind unregelmaessig und tragen Papierkorn. [BEOBACHTET]

## PALETTE

**Hintergrund** [GEMESSEN], links (Strasse und Maskottchen) / rechts:

| Hex | Anteil | Y | Sat |
|---|---|---|---|
| `#3D4141` | 16.3 % | 63.8 | 6 |
| `#131213` | 15.4 % | 18.4 | 5 |
| `#2C2F30` | 14.6 % | 46.2 | 8 |
| `#070505` | 12.5 % | 5.6 | 29 |
| `#221F21` | 11.0 % | 32.1 | 9 |
| `#4C504F` | 10.9 % | 78.7 | 5 |
| `#666765` | 7.8 % | 102.5 | 2 |
| `#A6A4A0` | 6.5 % | 164.1 | 4 |
| `#B3162B` | **3.2 %** | 71.3 | **88** |

Luma links: p5=4.2, **Median 49.2**, p95=163.9. Saettigung **Median 10**.
Rechts leicht kaelter: `#1F2329`, `#15181F` (Blau > Rot), Saettigung Median 17.

**Wieder eine Graustufenbuehne mit genau einem Farbfleck.** `#B3162B` bei Saettigung 88 auf
3.2 % der Flaeche — das ist die Krawatte des Gangsters und das Blut auf seiner Maske.

**Walzenkoerper** [GEMESSEN]: `#111316` (Y=18.7), `#1F1F21` (31.2), `#050707` (6.4) —
Luma-Median **28.3**. Ein fast schwarzer Steinblock. Deutlich dunkler als der Hintergrund
(49.2). Hier verdunkelt der Walzenbereich, anders als bei RIP City.

**Symbolfarben** [GEMESSEN] — vier Bandenfarben, sonst Grau:
- Rot `#C1102B` (Y=72, sat 92) / `#610F14` (40, 85)
- Lila `#7D6299` (112, 36) / `#BFB1D2` (185, 16) / `#DFD7E7` (219, 7)
- Gruen `#228F22` (98, 76) / `#0B4F0E` (51, 86) / `#5FBE61` (151, 50)
- Gelb (die dritte Maske, [BEOBACHTET])
- Lowpay-Buchstaben: rein grau, `#16171C` bis `#B3B6AA`, Saettigung 7..25

Die Premiums tragen also Farbe, die Lowpays nicht. **Das ist eine Rangordnung ueber
Saettigung statt ueber Groesse.**

## Der BUY-BONUS-Knopf — die klarste Zahl des Korpus

[GEMESSEN] `cash-crew-slot-1.jpg`, unten links, Ausschnitt 46x46 px:
- `#F70129` **24.6 %**, Y=79.1, **Saettigung 100**
- `#FC022E` 20.9 %, Y=81.8, Saettigung 99
- `#E40E35` 8.4 %, Saettigung 94
- Rand `#4C0001` / `#72030B`, Saettigung 100 / 97
- **Saettigung ueber den ganzen Ausschnitt: Median 99, p90 100.**

Der Knopf ist ein **reiner Vollton-Kreis in 100 % gesaettigtem Rot** und sitzt auf einer
schwarzen UI-Leiste (Y ca. 18..31). Kein Verlauf, kein Rand, keine Schrift ausser
"BUY BONUS" in kleiner weisser Grotesk.

Vergleich der drei gemessenen Kaufknoepfe:

| Titel | Fuellfarbe | Y | Saettigung | Umgebung Y |
|---|---|---|---|---|
| Chaos Crew | `#D2FB28` | 214.7 | 84 | ca. 10 (schwarze Leiste) |
| Le Bandit | `#FDC839` | 199.5 | 77 | ca. 49 (dunkles Holz) |
| Cash Crew | `#F70129` | 79.1 | **100** | ca. 25 (schwarze Leiste) |

**Die Helligkeit ist nicht konstant — die Saettigung ist es.** 77, 84, 100. Und in allen
drei Faellen ist der Knopf der **am staerksten gesaettigte Fleck der gesamten unteren
Bildhaelfte**. Er wird nicht durch Groesse oder Leuchten gefunden, sondern durch Chroma.

**Logo** [GEMESSEN], im Spiel: Schrift `#F6F4F4` (Y=244.6, sat 1) und `#646463`,
Akzent `#DB0F33` (Y=80.1, **sat 93**) und `#900F23` (55.9, 90), Grund `#050303` (3.6).
Das Rot des Logos (`#DB0F33`, sat 93) und das Rot des Kaufknopfs (`#F70129`, sat 100) sind
dieselbe Farbe. **Wieder: Logo und Kaufkarte teilen die Signalfarbe.**
Form [BEOBACHTET]: schablonierte Grotesk-Grossbuchstaben auf zwei schwarzen Klebestreifen,
dazwischen ein rot durchgestrichenes S ("CA$H"), Blutspritzer darueber.

## TEXTUR

- Papierkorn und Kohlestaub ueber dem ganzen Bild, gleichmaessig. [BEOBACHTET]
- Kratzer und Absplitterungen auf jedem Steinbuchstaben.
- Blutspritzer als eigenstaendige Textur auf Logo und Masken.
- Der Walzenkoerper hat Betonstruktur mit Rissen.

Hier haelt — wie bei Wanted Dead or a Wild — die **Textur** alles zusammen, nicht die Palette.

## LICHTMODELL

- **Zwei Quellen im Hintergrund**: Strassenlaternen hinter den Maskottchen, schwaches
  Gegenlicht, das die Figuren als Silhouetten stehen laesst. [BEOBACHTET]
- **Symbole von oben**, sehr schwach; die Steinbuchstaben haben oben eine helle und unten
  eine dunkle Kante, aber nur um wenige Tonstufen.
- **Der Walzenkoerper hat eine eigene Beleuchtung von oben**: die obere Blende ist hell
  (`#F3F0F3`, Y=241), der Koerper darunter fast schwarz. Ein harter Kontrast als
  Abschluss nach oben. [BEOBACHTET]
- Kein Glow, kein Bloom, keine farbigen Lichter.

## Ergebnis in einem Satz

Cash Crew ist **Kohlezeichnung mit einer Bandenfarbe**: eine graue, gekoernte Kohlestrasse
mit Saettigung 10, ein noch dunklerer Steinwalzenkoerper bei Y=28, Lowpays ganz ohne Farbe,
Premiums mit je einer Bandenfarbe, und ein Kaufknopf in 100 % gesaettigtem Rot, das genau
einmal sonst im Bild vorkommt: im Logo.

---

# 6. Hand of Anubis (2022)

Auf hacksawgaming.com nicht mehr gelistet (302 auf die Startseite). Quelle daher:
- `hand-of-anubis-slot-base-1.jpg`, `hand-of-anubis-slot-underworld.jpg` (bigwinboard, 900x544)
- Wasserzeichen quer ueber die Bildmitte; alle Ausschnitte liegen ausserhalb.

## MEDIUM

**Gerendertes / gemaltes Relief, nicht gezeichnet.** [BEOBACHTET]
Jedes Symbol ist eine **gefaste Steinplatte** mit echter Fase: obere Kante hell, untere
Kante dunkel, die Flaeche dazwischen mit Steinstruktur und Absplitterungen. Die Zeichen
sind **eingemeisselt**, nicht aufgemalt — man sieht die V-Nut mit Lichtkante an einer und
Schattenkante an der anderen Seite.

Die Premiums sind **poliertes Gold mit echtem Verlauf** und **facettierte Edelsteine**
mit Facettenkanten und einem harten Spitzlichtpunkt.

Die Maskottchen (zwei Anubis-Statuen links und rechts) sind gerenderte Figuren mit
Muskeldefinition und weichen Schlagschatten.

Das ist die einzige Handschrift im Korpus, die **kein Zeichenmedium imitiert**. Sie
imitiert **Material**: Stein, Gold, Glas.

## LINIE

**Keine.** Es gibt keine einzige Kontur im ganzen Bild. Alle Kanten sind Fasen, also
zwei aneinander stossende Tonwertflaechen. [BEOBACHTET]
[GEMESSEN] Steinkachel mit Buchstabe K, Ausschnitt 50x50: Saettigung **Median 0, p90 2**.
Zehn dominante Toene, alle exakt neutral: `#292929`, `#1F1F1F`, `#353535`, `#181818`,
`#494949`, `#656565`, `#F2F2F2`, `#959596`. **Reine Graustufen ohne jede Farbe.**

## SCHATTIERUNG

**Weicher Verlauf mit Spitzlicht.** Der Gegenpol zu allem anderen hier.
[GEMESSEN] Goldpyramide: `#EFD498` (Y=213.2) -> `#C79F62` (164.0) -> `#96713B` (117.9) ->
`#7C3E13` (75.6) — vier Stufen, aber ineinander verlaufend, nicht abgesetzt.
Edelstein Magenta: `#E883F0` (Y=173.6, sat 45) als Facettenlicht ueber `#9620A9` (82.9, sat 81).
Der Spitzlichtpunkt geht bis Weiss.

## PALETTE

**Hintergrund** [GEMESSEN], linke Seite (Nebel und Wand):

| Hex | Anteil | Y | Sat |
|---|---|---|---|
| `#141A1C` | 18.4 % | 24.4 | 29 |
| `#0C0F0F` | 14.9 % | 14.1 | 20 |
| `#252E2E` | 14.5 % | 43.3 | 20 |
| `#1E2727` | 12.4 % | 36.3 | 23 |
| `#181F20` | 11.0 % | 29.0 | 25 |
| `#111618` | 11.0 % | 20.7 | 29 |
| `#2C3535` | 9.8 % | 50.3 | 17 |

Luma: p5=9.0, **Median 26.6**, **p95 nur 50.8**, p99=86.0. Saettigung Median 24.
**95 % des Hintergrunds liegen unter Y=51.** Das ist der dunkelste Hintergrund des
gesamten Korpus. Die Farbe ist ein kaltes Blaugruen (Gruen und Blau ueber Rot).

Der Boden vorn ist dagegen **exakt neutral**: [GEMESSEN] Saettigung Median 0, p90 0,
Toene `#383838`, `#1D1D1D`, `#2B2B2B`, `#4A4A4A`. Also **farbiger Nebel hinten, neutraler
Stein vorn**.

**Symbolfarben** [GEMESSEN] — Stein grau, Gold warm, Steine als Signalfarben:
- Gold `#C79F62` (164, 51) / `#96713B` (118, 61) / `#EFD498` (213, 36) / `#F5C22C` (192, 82)
- Magenta-Edelstein `#9620A9` (83, 81) / `#E883F0` (174, 45)
- Bernstein-Edelstein (gelb), Rubin (rot), Tuerkis — [BEOBACHTET]
- Lowpay-Runen: Saettigung 0

**Kaufknopf und Logo** [GEMESSEN]:
- BUY-BONUS-Fuellung `#61FAFA`, Y=204.3, sat 61 — **40.0 %** des Ausschnitts
- Logo-Schriftfarbe `#5EF4F4`, Y=199.1, **sat 61** und `#86F6F5` (212.4, 46)

`#61FAFA` gegen `#5EF4F4`: **Differenz 3 Punkte im Rot, 6 im Gruen, 5 im Blau.
Dieselbe Saettigung auf den Punkt (61 zu 61).** Das ist nicht "aehnlich", das ist dieselbe
Farbe aus derselben Datei-Palette.

Und dieses Cyan kommt im Hintergrund **nicht vor** — dessen p95 liegt bei Y=50.8.
Wieder das Muster aus Chaos Crew: eine Signalfarbe fuer Logo und Kaufkarte, die der
Buehne fehlt.

## TEXTUR

Steinkorn und Absplitterungen auf jeder Kachel, Nebelschwaden im Hintergrund,
Kratzer im Gold. [BEOBACHTET] Kein Papier, kein Raster, kein Korn im Sinne eines Drucks —
alles Materialtextur.

## LICHTMODELL

- **Eine harte Quelle steil von oben.** Jede Kachelfase hat oben Licht und unten Schatten,
  ohne Ausnahme und mit gleichem Winkel ueber das ganze Feld. [BEOBACHTET]
- **Eine zweite, weiche Quelle von hinten** (der Nebel), die die Statuen als Silhouette
  gegen das Grau stellt.
- **Spiegelnde Spitzlichter** auf Gold und Edelsteinen — der einzige Titel im Korpus mit
  echter Spiegelung.
- Weiche Schlagschatten unter den Kacheln.

## Ergebnis in einem Satz

Hand of Anubis ist **Materialrender statt Zeichnung**: gefaste Graustein-Kacheln mit
Saettigung 0, ein Nebelhintergrund, dessen p95 bei Y=51 liegt, poliertes Gold und
facettierte Edelsteine mit echten Spitzlichtern, keine einzige Kontur im Bild, und ein
Cyan `#5EF4F4`, das genau zweimal auftaucht: im Logo und im Kaufknopf.

---

# 7. Dork Unit (2022)

Auf hacksawgaming.com nicht mehr gelistet. Quelle:
- `dork-unit-slot-base-1.jpg`, `dork-unit-slot-dork-spins.jpg` (bigwinboard, 900x508/515)

**Das ist der Titel, der dem entspricht, was der Kunde beschreibt.**
"Nicht gezeichnet, aber es sieht so cartoon-maessig cool smooth matchend aus" ist eine
Beschreibung von Dork Unit. Wer das Paket bauen will, baut es nach diesem Muster, nicht
nach Wanted Dead or a Wild.

## MEDIUM

**Glaenzendes Spielzeugplastik / Vinyl.** [BEOBACHTET]
Jedes Objekt ist eine weich abgerundete Form, wie aus Kunststoff gegossen: keine scharfe
Ecke im ganzen Bild, ueberall Rundungsradien. Die Oberflaeche ist glatt und glaenzend,
mit einem weichen Reflex oben.

Der Hintergrund ist ein **gemalter Buehnenvorhang** in Blau, mit weichen Faltenverlaeufen,
davor ein Baum, ein Haus und ein Maskottchen — alles im selben Plastik-Duktus.
**Hintergrund und Symbole sind hier im gleichen Medium**, wie bei Le Bandit.

## LINIE

**Keine Kontur. Ueberhaupt keine.**
[GEMESSEN] Scanline quer durch die pinke 10 bei y=140:
`... 33, 21, 48, 159, 183, 192, 187, ...`
Der Uebergang vom Walzenboden (Y≈21..37) auf die volle Symbolfarbe (Y≈190) laeuft ueber
**drei Pixel**. Es liegt kein dunkler Rand dazwischen. Das ist reines Antialiasing, keine
Kontur.

Die Form wird stattdessen ueber drei Dinge lesbar gemacht:
1. **Helligkeitsabstand** — Symbol Y≈190, Walzenboden Y≈48. Faktor 4.
2. **Farbabstand** — Symbol Magenta/Gelb/Gruen, Walzenboden Blau.
3. **Ein weicher Schlagschatten** unter der Form.

**Fuer den Kunden ist das die wichtigste Einzelbeobachtung des Dokuments.**
Der "smooth" Look kommt nicht von einer dicken Outline. Er kommt daher, dass die Outline
**fehlt** und der Kontrast die Arbeit macht.

## SCHATTIERUNG

**Weicher Verlauf plus abgesetzte Extrusionsflaeche.** Zwei Bauteile:

1. **Verlauf ueber die Vorderflaeche**, senkrecht, hell oben nach dunkel unten.
   [GEMESSEN] Pinke 10, Helligkeitsmaximum je Bildzeile ueber die Glyphenhoehe:
   y+7: 230.7 -> y+14: 188.2 -> y+22: 184.7 -> y+29: 180.8 -> y+36: 180.3
   Also von **231 auf 180**, ein Abfall von **22 %** ueber die Glyphenhoehe.
   Das ist ein **flacher** Verlauf. Nicht 100 auf 30 wie bei einem Cel-Schatten.
2. **Eine dunklere Extrusionsflaeche** unten und rechts an jeder Form, hart abgesetzt.
   Das ist die "Dicke" des Plastikteils. [BEOBACHTET]
3. **Ein weicher Glanzfleck** oben auf der Woelbung, weiss und ausgefranst,
   z. B. `#F9EC83` (Y=227.9) auf dem gelben J ueber der Grundfarbe `#FCD007` (198.2).

**Merkregel: flacher Verlauf auf der Flaeche (rund 20 % Abfall), harte Kante zur
Extrusionsflaeche, ein weicher Glanzfleck oben.** Das ist "smooth" in drei Schritten.

## PALETTE — der einzige Titel ohne entsaettigte Buehne

Das ist die grosse Abweichung. Bei allen anderen sechs Titeln ist der Hintergrund
entsaettigt und die Symbole tragen die Farbe. Hier ist **alles** gesaettigt.

[GEMESSEN] Saettigungs-Median pro Bildbereich:

| Bereich | Saettigung Median | Luma Median |
|---|---|---|
| Hintergrund links (Vorhang, Baum) | **88** | 55.8 |
| Hintergrund rechts (Vorhang, Haus) | **80** | 56.9 |
| Walzenboden | **88** | 49.2 |
| Rahmen (Goldschiene) | **95** | 125.4 |
| Symbol Kirschen | 88 | 49.1 |
| Symbol Zitrone | 84 | 86.0 |
| Lowpay pinke 10 | 81 | 42.1 |
| Lowpay gelbes J | 89 | 52.0 |
| Kaufknopf | 53 | 213.5 |

**Saettigung 80..95 quer durch alle Layer.** Die Ordnung entsteht hier nicht ueber
Saettigung, sondern ausschliesslich ueber **Helligkeit**:
Hintergrund und Walzenboden bei Y≈49..57, Symbolflaechen bei Y≈180..230,
Rahmen bei Y=190, Kaufknopf bei Y=214.

Hintergrund [GEMESSEN]: `#0E2058` (Y=33.0, sat 84), `#11307B` (47.3, 86),
`#0C4FA9` (69.2, 93), `#058BEC` (110.0, 98), `#073693` (50.5, 95), `#0B113D` (20.2, 82).
Eine reine **Blau-Leiter** von Marineblau nach Himmelblau, alles bei Saettigung 82..98.

Walzenboden [GEMESSEN]: `#0E3378` (Y=47.8, sat 88) auf **33.5 %** der Flaeche,
dazu `#113980`, `#0C397A`, `#0C2D6E`, `#11337F`, `#193C7C`, `#1D4485` — sieben Toene, alle
im Bereich Y=42..64, alle Saettigung 78..90. **Der Walzenboden ist ein einziges Blau in
sieben minimal verschiedenen Abstufungen** (die senkrechten Walzenstreifen).

Symbolfarben [GEMESSEN]:
- Pink `#FC87A8` (Y=173.7, sat 46), Kern `#EC063F` (81.3, 97)
- Gelb `#FCD007` (198.2, 97) / `#EFD808` (199.2, 97)
- Rot `#EE1E4C` (97.4, 87) / `#D71120` (77.9, 92)
- Gruen `#83AE2C` (146.3, 75) / `#91D10C` (167.4, 94) / `#63B534` (141.8, 71)
- Orange `#F9904A` (167.4, 70) / `#EE4E28` (121.5, 83)

## Rahmen, Logo, Kaufknopf

- **Rahmen** [GEMESSEN]: `#F5C608` (Y=190.4, **sat 97**) auf 26.8 % der Schiene, dazu
  `#EB900A` (155.9, 96) und `#CB5005` (108.2, 98). Eine **abgerundete Goldschiene** mit
  Verlauf von Hellgelb oben nach Orange unten.
  **Er ist das hellste und am staerksten gesaettigte Bauteil des Bildes.**
  Das ist der Gegensatz zu Wanted Dead or a Wild (Rahmen Y=29, verschwindet im Hintergrund)
  und Le Bandit (Rahmen Y=101, gleiche Helligkeit wie der Hintergrund).
  **Also: der Rahmen darf verschwinden oder leuchten — aber er muss sich entscheiden.**
  Ein Rahmen auf halbem Weg ist der Fehler.
- **Logo** [GEMESSEN]: `#FA6C9D` (Y=156.0, sat 57) und `#F44D8A` (133.9, 68) als Schrift,
  `#0EC8DF` (147.0, **sat 94**) als Cyan-Akzent, `#161556` (28.7) als Kontur/Schatten.
  Form [BEOBACHTET]: fette, gerundete, leicht schief gestellte Versalien mit Extrusion und
  Kontur — genau die Bauweise der Symbole, nur groesser.
- **Kaufknopf** [GEMESSEN]: `#79FEFE`, Y=214.2, sat 52, **45.7 %** des Ausschnitts.
  Flacher Kreis, kein Ring, kleine dunkle Schrift.
  Sein Cyan gehoert zum Cyan-Akzent des Logos (`#0EC8DF`, sat 94) — gleicher Farbton,
  hellere und weniger gesaettigte Variante.

## TEXTUR

**Keine.** Kein Korn, kein Raster, kein Papier, kein Schmutz, kein Rauschen. Restlos glatte
Flaechen mit Verlauf. [BEOBACHTET]

Das ist die zweite Haelfte von "smooth": **kein Verlauf ohne saubere Flaeche.**
Wer diesen Look will, darf keine Textur ins Prompt schreiben.

## LICHTMODELL

- **Eine weiche Quelle, steil von oben, leicht vorn.** Jede Form hat den Glanzfleck oben
  und die Extrusionsflaeche unten. Ueber das ganze Bild derselbe Winkel. [BEOBACHTET]
- **Weiche Schlagschatten** unter Symbolen, Baum, Haus und Maskottchen.
- **Ein weiches Buehnenlicht** von oben mitte im Hintergrund, das den Vorhang aufhellt und
  zu den Raendern abfallen laesst.
- Kein Glow, kein Bloom, keine farbigen Lichter, keine Reflexion.

## Ergebnis in einem Satz

Dork Unit ist **Spielzeugplastik unter Buehnenlicht**: keine einzige Kontur, Formen nur
ueber Helligkeitsabstand (Symbol Y≈190 gegen Walzenboden Y≈48) und weichen Schatten
lesbar, flacher 20-Prozent-Verlauf auf jeder Flaeche mit harter Extrusionskante darunter,
Saettigung 80..95 in **jedem** Layer, und null Textur.

---

# 8. Beast Below (ID 1279)

Quellen:
- `1279_hero_BeastBelow_Background_BonusGame_1.jpg` 1280x720 — Hintergrundlayer des
  Bonusspiels, offiziell
- `1279_hero_Device_Desktop.png` 841x482 — Spielszene, **klein**; die Symbolausschnitte
  liegen bei nur 50..60 px Kantenlaenge, deshalb sind Linie und Textur hier
  **nicht sicher beurteilbar**. Das steht unten so drin.
- `1279_logo_Logo.png` 376x292 RGBA

## MEDIUM

**Digitale Malerei, halbrealistisch.** [BEOBACHTET] Ein Kuestenausschnitt im Querschnitt:
ueber der Wasserlinie ein Kutter im Nebel zwischen Klippen, unter der Wasserlinie die
Tiefe mit Tang und Fischen. Die Symbole — Hai, Kugelfisch, Muraene, Anker, Laterne — sind
gemalt, mit weichen Uebergaengen und einzelnen harten Spitzlichtern auf Zahn und Metall.

Kein Vektor, kein Druck, kein Raster.

## LINIE

[VERMUTET, weil die Vorlage zu klein ist] An den Symbolkanten liegt ein dunkler Saum, der
eher eine gemalte Schattenkante als eine gezogene Kontur zu sein scheint. Bei 50 px
Symbolgroesse kann ich das nicht trennen. **Nicht als Kontur-Angabe verwenden.**

Beim Logo laesst es sich messen: [GEMESSEN] `1279_logo_Logo.png`, nur deckende Pixel,
`#010201` (Y=1.6) auf **30.6 %** der Flaeche. Das Logo hat also eine sehr breite, sehr
dunkle Kontur — knapp ein Drittel des Logos ist Rand und Schatten.

## SCHATTIERUNG

Gemalter Verlauf ohne Stufen, mit harten Spitzlichtern nur an Metall und Zahn. [BEOBACHTET]

## PALETTE — der Titel mit dem staerksten Farbstich

[GEMESSEN] `1279_hero_BeastBelow_Background_BonusGame_1.jpg`, ganzes Bild:

| Hex | Anteil | Y | Sat |
|---|---|---|---|
| `#1B6051` | 17.4 % | 73.7 | 72 |
| `#0E2017` | 15.2 % | 25.6 | 56 |
| `#0B1711` | 15.1 % | 18.7 | 52 |
| `#102B21` | 12.3 % | 33.8 | 63 |
| `#133A2E` | 11.2 % | 45.0 | 67 |
| `#09100B` | 11.1 % | 13.3 | 44 |
| `#174C3F` | 8.9 % | 58.7 | 70 |
| `#287C6E` | 6.2 % | 97.3 | 68 |
| `#38A99B` | 2.0 % | 133.6 | 67 |

Luma: p5=13.1, **Median 36.0**, p95=99.1. Saettigung **Median 65, p90 75**.

**Zehn dominante Farben, alle im selben Gruenblau.** Kein einziger Gegenton.
Unter der Wasserlinie wird es noch enger: [GEMESSEN] Luma p5=24.9, **Median 68.0**,
p95=83.3, **max 106.2**. Der gesamte Unterwasserbereich lebt in einem Band von
**80 Luma-Stufen**. Saettigung dort 70.

**Symbole** [GEMESSEN]: Hai Saettigung **Median 24**, Anker 26, Buchstabe K 23, Muraene 28.
Also: **die Symbole sind WENIGER gesaettigt als der Hintergrund** (65..71).

Das ist die Umkehrung von Chaos Crew, Cash Crew und Hand of Anubis, wo die Buehne grau war
und die Symbole die Farbe trugen. Hier traegt die Buehne die Farbe und die Symbole treten
farblich zurueck; sie werden allein ueber die **Helligkeit** lesbar (Buchstabe K
Luma-Median 151.0 gegen Wasser 68.0).

Was Beast Below dabei macht, ist ein **globaler Farbstich ueber alle Layer**: die Symbole
sind nicht in ihren eigenen Farben gemalt und dann eingesetzt, sondern in das Gruenblau des
Wassers hineingezogen. Der Hai ist `#3F535A`/`#60787B` — ein Blaugrau, kein Haigrau.
Selbst die rote Muraene misst `#65868B`, also **blaugruen**.

**Das ist der dritte Kohaerenz-Mechanismus im Korpus:**
1. Wanted Dead or a Wild / Cash Crew: gemeinsame **Textur**
2. Chaos Crew / Hand of Anubis: eine gemeinsame **Signalfarbe** fuer Rahmung
3. Beast Below: ein gemeinsamer **Farbstich ueber alles**

**Logo** [GEMESSEN], nur deckende Pixel:
`#010201` 30.6 % (Y=1.6), `#525C5A` 13.4 % (88.8, sat 11), `#71867B` 11.8 % (126.5, 16),
`#5FBCB0` 10.0 % (158.8, sat 49), `#33ECDA` 7.6 % (178.6, **sat 78**),
`#13C7AC` 5.8 % (142.1, **sat 90**), `#A8F7C4` 6.3 % (217.6, 32), `#D3CE5D` 4.9 % (194.6, 56).

Die Saettigung 78..90 des Logo-Cyans liegt **ueber** allem anderen im Bild (Hintergrund 65,
Symbole 24). Und der Farbton ist derselbe Gruenblau-Bereich. **Das Logo ist die gesaettigtste
Variante der einen Bildfarbe** — nicht eine Fremdfarbe wie bei Chaos Crew.

## TEXTUR

Schwebeteilchen und Luftblasen im Wasser, Nebelschwaden ueber der Wasserlinie, sonst glatte
Malerei. [BEOBACHTET]

## LICHTMODELL

- **Eine Quelle von oben durch die Wasseroberflaeche.** Lichtschaechte fallen senkrecht
  nach unten, die Helligkeit nimmt mit der Tiefe ab. [BEOBACHTET]
- Der Kutter oben hat eigene **Punktlichter** (Laternen), die als warme Flecken gegen das
  Gruenblau stehen — die einzigen warmen Punkte im Bild.
- Symbole von oben beleuchtet, weich, passend zum Wasserlicht. **Ein Lichtsystem fuer alles.**

## Rahmen, Logo, Kaufkarte

- **Rahmen**: es gibt keinen. Die Walzen werden durch **senkrechte Tangstraenge mit
  Luftblasen** getrennt, die als Trennlinien dienen. Der Spielbereich ist offen und geht
  ohne Kante in den Hintergrund ueber. [BEOBACHTET]
  Das funktioniert nur, weil die Symbole hell (Y 100..151) gegen dunkles Wasser (Y 68) stehen.
- **Logo**: sitzt links oben, ausserhalb des Walzenbereichs, auf dem Hintergrund. Es ist
  das einzige Element mit Kontur.
- **Kaufkarte**: im offiziellen Hero nicht sichtbar. Nachtragen.

## Ergebnis in einem Satz

Beast Below ist **eine gemalte Unterwasserszene mit globalem Farbstich**: alles, Symbole
eingeschlossen, liegt im selben Gruenblau, der Unterwasserbereich in einem Luma-Band von
nur 80 Stufen, die Symbole weniger gesaettigt (24) als das Wasser (70) und nur ueber
Helligkeit lesbar, kein Rahmen, und ein Logo, das die gesaettigtste Variante derselben
Farbe ist.

---

# 9. Stormforged (2022)

Auf hacksawgaming.com nicht mehr gelistet. Quelle:
- `sf_6971792.jpeg` u. a. (slotcatalog, 826x464, Wasserzeichen oben links)
- `stormforged-slot-feat-1.jpg` (bigwinboard, 436x252)

Auflösung begrenzt; Palette und Helligkeitsordnung sind messbar, Linienstaerke und Textur
sind es **nicht**. Steht unten so drin.

## MEDIUM

**Digitale Malerei, halbrealistisch, kalt.** [BEOBACHTET] Ein Winterschlachtfeld: ein
Eisbaer im Nebel links, Klippen rechts, Schneetreiben. Die Walzenflaeche ist eine
**geschnitzte Holz- und Steintafel** mit nordischem Knotenwerk an den Ecken und einer
Schneeauflage auf der Oberkante. Die Symbole sind gemalte **Metallmedaillons**: geritzte
Runen fuer die Lowpays, gemalte Tierkoepfe (Rabe, Widder, Eber) in Metallringen fuer die
Premiums.

Nah an Hand of Anubis in der Absicht (Material statt Zeichnung), aber gemalt statt
gerendert.

## LINIE

[VERMUTET] Vermutlich keine gezogene Kontur, sondern gemalte Kanten mit Metallreflexen.
Bei 55..60 px Symbolgroesse nicht verifizierbar. **Nicht als Kontur-Angabe verwenden.**

## SCHATTIERUNG

Gemalter Verlauf mit metallischem Spitzlicht an den Medaillonrahmen. [BEOBACHTET]

## PALETTE — der einzige Titel mit hellem Hintergrund

Das ist die auffaelligste Zahl: bei Stormforged ist die **Buehne heller als das Spielfeld.**

[GEMESSEN]:

| Bereich | Luma Median | Saettigung Median |
|---|---|---|
| Hintergrund links (Schneefeld, Eisbaer) | **141.8** | 13 |
| Hintergrund rechts (Klippen) | 60.8 | 32 |
| Rahmen / Holzpfosten | 30.3 | 18 |
| Lowpay J (Runenmedaillon) | 28.0 | 15 |
| Premium gekreuzte Schwerter | 36.1 | 11 |
| Premium Rabe | 49.9 | 32 |
| Premium Widder | 26.7 | 20 |

Hintergrund links [GEMESSEN]: `#BBBCB9` (Y=187.4, sat 2), `#A5A9AA` (167.9, 3),
`#D0D4CF` (210.2, 2), `#EEEFE5` (237.6, 4), dazu die kalten Schattentoene `#263A4B`
(54.0, sat 49), `#3D505F` (76.0, 36), `#566673` (98.7, 25).

**Der Schnee ist praktisch neutral (Saettigung 2..4), die Schatten darin sind blau
(Saettigung 25..49).** Warm/kalt genau umgekehrt zu Le Bandit: hier ist das Licht neutral
und der Schatten farbig.

**Symbolfarben** — sehr gedaempft, mit je einem gesaettigten Kern:
- Rabe: Flaeche `#36384D`/`#434A66` (sat 30..34), Kern `#780DB3` (Y=63.9, **sat 93**)
  und `#3B0A65` (35.0, 90)
- Widder: Flaeche `#796242`/`#59482F` (sat 45..47), Kern `#170C03` (14.3, **sat 87**)
- Schwerter: Saettigung **Median 11** — praktisch Stahl ohne Farbe

Also: **entsaettigte Symbolflaeche mit einem winzigen, voll gesaettigten Farbkern.**
Das ist wieder eine andere Ordnung als bei allen anderen.

**Logo** [GEMESSEN]: `#D5E9F0` (Y=227.8, sat 11), `#A7C2CD` (187.2, 19),
`#8297A4` (146.2, 21), `#667E8D` (120.5, 28), Kontur `#090D10` (12.1, sat 44).
Eisig blauweisses Metall, **Saettigung nur 11..28**. Der Luma-Median des Logos ist 103.6,
p95 = 232.0.

**Kaufknopf** [GEMESSEN]: `#35C4EE` (Y=158.0, **sat 78**) und `#3597B3` (124.9, 70),
ein kleiner Kreis unten links auf dem Schnee.

**Hier bricht das Muster teilweise**: Logo (sat 11..28) und Kaufknopf (sat 70..78) teilen
**den Farbton** — beide liegen im Cyan/Eisblau —, aber **nicht die Saettigung**. Der Knopf
ist die grelle Variante, das Logo die matte. Ehrlicherweise: von den sechs Titeln, bei denen
ich beides messen konnte, ist das der einzige, bei dem Logo und Kaufknopf nicht denselben
Chroma-Wert haben.

Der Grund ist wahrscheinlich [VERMUTET] der helle Hintergrund: auf Schnee bei Y=142
braucht ein Knopf viel Chroma, um noch als Signal zu gelten, waehrend er auf einer
schwarzen UI-Leiste schon mit weniger auffaellt.

## TEXTUR

[BEOBACHTET] Schneeflocken im Bild, Holzmaserung und Rost auf der Tafel, Kratzer im Metall
der Medaillons. Feiner als die anderen Titel, kein Korn ueber dem Gesamtbild.

## LICHTMODELL

- **Ein flaches, diffuses Tageslicht** ohne erkennbare Richtung — Schneelicht. Die Figuren
  im Hintergrund haben kaum Schlagschatten. [BEOBACHTET]
- **Die Walzentafel hat ihr eigenes, viel dunkleres Licht**: sie ist ein Objekt im
  Schatten, mit Spitzlicht nur an der Schneekante oben und an den Metallringen.
- **Der Kontrast Tafel/Hintergrund traegt die ganze Lesbarkeit**: Tafel Y=30 gegen
  Schneefeld Y=142, also Faktor **4.7**. Genauso stark wie bei Dork Unit, nur andersherum.

## Rahmen, Logo, Kaufkarte

- **Rahmen**: geschnitzte Holztafel mit Knotenwerk-Ecken und Schneeauflage,
  Luma-Median 30.3 — **fuenfmal dunkler als der linke Hintergrund**. Anders als bei allen
  anderen Titeln ist der Rahmen hier das **dunkelste** Element und deshalb sofort sichtbar.
- **Logo**: sitzt oben auf der Tafel und ueberlappt deren Oberkante, wie bei Wanted Dead
  or a Wild. Es gehoert zum Rahmen, nicht zum Hintergrund.
- **Kaufknopf**: unten links auf dem Hintergrund, ausserhalb der Tafel, klein und rund.

## Ergebnis in einem Satz

Stormforged ist **gemaltes Metall vor hellem Schnee**: der einzige Titel, bei dem die Buehne
hell (Y=142, Saettigung 2..4) und das Spielfeld dunkel (Y=30) ist, mit entsaettigten
Symbolflaechen, die je einen winzigen voll gesaettigten Farbkern haben, neutralem Licht und
blauem Schatten.

---
---

# SYNTHESE — was aus neun Titeln folgt

## Es gibt keinen Hacksaw-Stil. Es gibt neun.

Neun imitierte Medien in einem einzigen Studio:

| Titel | imitiertes Medium |
|---|---|
| Wanted Dead or a Wild | Zeitungsdruck: Tusche + Halbtonraster |
| RIP City | Rubber-Hose-Zeichentrick auf gemalter Graustufenkulisse |
| Chaos Crew | Siebdruck mit Passerfehler auf Fotowand |
| Le Bandit | franko-belgische Comic-Tusche, durchgehend |
| Cash Crew | Kohle/Graphit auf rauem Papier |
| Hand of Anubis | gerendertes Material: Stein, Gold, Glas |
| Dork Unit | glaenzendes Spielzeugplastik |
| Beast Below | halbrealistische digitale Malerei, unter Wasser |
| Stormforged | halbrealistische digitale Malerei, Winter |

Nach "dem Hacksaw-Look" zu fragen ist genauso sinnlos wie nach "dem Nolimit-Look".
**Was uebertragbar ist, sind nicht die Stile, sondern die Regeln, nach denen die vier
Assets eines Titels zueinander gestellt werden.** Die folgen jetzt, mit Zahlen.

---

## Regel 1 — Die Buehne gibt einen Teil des Wertebereichs vollstaendig ab

Kein einziger der neun Hintergruende nutzt den vollen Helligkeitsbereich. Jeder verzichtet
auf ein Ende, und die Symbole bekommen es allein.

[GEMESSEN], Hintergrundlayer:

| Titel | Luma Median | Luma p95 | Luma max | Saettigung Median |
|---|---|---|---|---|
| Hand of Anubis | 26.6 | **50.8** | 86 (p99) | 24 |
| Chaos Crew | 26.6 | 75.1 | **99.6** | 16 |
| Wanted Dead or a Wild | 26.8 | 145.9 | 205.1 | 88 |
| Beast Below (unter Wasser) | 68.0 | 83.3 | **106.2** | 70 |
| Beast Below (ganzes Bild) | 36.0 | 99.1 | 254.4 | 65 |
| Cash Crew | 49.2 | 163.9 | 255 | **10** |
| RIP City | 50.3 | 126.6 | **150.1** | **2** |
| Dork Unit | 55.8 | 143.0 | 219.0 | 88 |
| Le Bandit | 95.0 | 222.9 | 254.7 | 27 |
| Stormforged (Schneeseite) | 141.8 | 233.1 | 255 | 13 |

Zwei Wege, die beide funktionieren:
- **Deckel auf die Helligkeit** (Chaos Crew max 99.6, Beast Below unter Wasser max 106.2,
  RIP City max 150.1, Hand of Anubis p95 50.8). Die Symbole besitzen dann die obere Haelfte.
- **Deckel auf die Saettigung** (RIP City 2, Cash Crew 10, Stormforged 13, Chaos Crew 16,
  Hand of Anubis 24). Die Symbole besitzen dann die Farbe.

**Fuer den Prompt heisst das: der Hintergrund braucht eine ausdrueckliche Obergrenze.**
Nicht "dunkler Hintergrund", sondern "nichts in diesem Bild wird heller als ein mittleres
Grau" bzw. "das gesamte Bild ist bis auf einen Akzent farblos".

Die Ausnahme bestaetigt die Regel: **Dork Unit** hat Saettigung 88 im Hintergrund UND 81..89
in den Symbolen. Dort traegt allein die Helligkeit (Y≈48 Boden gegen Y≈190 Symbol, Faktor 4).
Wer auf die Saettigungsordnung verzichtet, muss die Helligkeitsordnung umso haerter fahren.

## Regel 2 — Der Hintergrund ist in der Mitte heller und leerer als am Rand

[GEMESSEN] auf den vier offiziellen Hintergrundlayern. "Mitte" = das Rechteck 33..70 %
Breite, 8..92 % Hoehe, also dort, wo spaeter die Walzen stehen. "Detail" = mittlere
Abweichung vom 4-px-Weichzeichner, also wie viel Zeichnung dort liegt.

| Titel | Detail Mitte | Detail Rand | Verhaeltnis | mittlere Luma Mitte | mittlere Luma Rand |
|---|---|---|---|---|---|
| RIP City | 1.00 | 2.51 | **0.40** | 92.2 | 49.0 |
| Wanted Dead or a Wild | 3.78 | 5.09 | **0.74** | 40.8 | 35.7 |
| Le Bandit | 8.47 | 10.19 | **0.83** | 155.2 | 103.0 |
| Chaos Crew | 6.79 | 3.22 | 2.11 | 44.9 | 25.1 |

Zwei Ergebnisse:
1. **Drei von vier haben weniger Zeichnung in der Mitte** (0.40, 0.74, 0.83). Chaos Crew ist
   die Ausnahme und darf es sein, weil dort eine **deckend schwarze Walzenplatte** die Mitte
   vollstaendig verdeckt — der Hintergrund ist dort nie zu sehen.
2. **Alle vier sind in der Mitte heller als am Rand** (Faktor 1.14 / 1.15 / 1.51 / 1.79).
   Das ist kein Vignettenfilter, das ist Bildaufbau: Nebel, Lichtschacht, Mondschein oder
   Fluchtpunkt liegen mittig und die Ecken laufen dunkel aus.

**Fuer den Prompt: der Hintergrund braucht eine helle, leere Mitte und dunkle,
detailreiche Raender.** Alles Erzaehlerische — Baeume, Muelltonnen, Statuen, Maskottchen —
gehoert links und rechts. Wenn das Bildmodell die Mitte vollstellt, ist das Asset kaputt,
egal wie schoen es fuer sich aussieht.

## Regel 3 — Der Rahmen entscheidet sich: verschwinden oder leuchten

[GEMESSEN], Luma des Rahmens geteilt durch Luma-Median des Hintergrunds:

| Titel | Rahmen Y | Hintergrund Y | Verhaeltnis |
|---|---|---|---|
| Stormforged (Holztafel) | 30.3 | 141.8 | **0.21** |
| Cash Crew (Steinblock) | 28.3 | 49.2 | **0.58** |
| Le Bandit (Messingleiste) | 101.1 | 95.0 | **1.06** |
| Wanted Dead or a Wild (Holzbretter) | 29.3 | 26.8 | **1.09** |
| Dork Unit (Goldschiene) | 190.4 | 55.8 | **2.25** |
| Chaos Crew (Sprayrechteck) | 196.7 | 26.6 | **7.40** |

Die gemessenen Werte sind 0.21, 0.58, 1.06, 1.09, 2.25, 7.40.
**Zwischen 1.1 und 2.2 liegt nichts, und zwischen 0.6 und 1.0 auch nicht.**
Entweder der Rahmen hat genau die Helligkeit des Hintergrunds und ist Kulisse, oder er
weicht um mindestens Faktor 2 ab und ist Signal. Der Mittelweg — ein Rahmen, der etwas
heller ist als der Hintergrund — kommt bei Hacksaw nicht vor.
[VERMUTET] weil er weder rahmt noch verschwindet, sondern nur Aufmerksamkeit frisst.

RIP City und Beast Below haben **gar keinen Rahmen**, sondern nur ein Gitter bzw. senkrechte
Tangstraenge. Auch das ist eine gueltige Loesung, wenn die Symbole hell genug gegen den
Boden stehen.

## Regel 4 — Logo und Kaufkarte teilen eine Signalfarbe, die der Buehne fehlt

Das ist die Regel, die den Paket-Ansatz des Kunden traegt.

[GEMESSEN], je Titel:

| Titel | Logo-Akzent | Sat | Kaufknopf | Sat | Farbton gleich? | Saettigung gleich? |
|---|---|---|---|---|---|---|
| Hand of Anubis | `#5EF4F4` | 61 | `#61FAFA` | **61** | ja | **ja, exakt** |
| Chaos Crew | `#CCF20D` | 95 | `#D2FB28` | 84 | ja | ja (11 Punkte) |
| Cash Crew | `#DB0F33` | 93 | `#F70129` | 100 | ja | ja (7 Punkte) |
| Dork Unit | `#0EC8DF` | 94 | `#79FEFE` | 52 | ja | nein |
| Stormforged | `#A7C2CD` | 19 | `#35C4EE` | 78 | ja | nein |
| Le Bandit | Fuellung `#EDDCB3` | 24 | `#FDC839` | 77 | Familie warm-gelb | nein |

**Sechs von sechs teilen den Farbton. Drei von sechs teilen ihn auf den Punkt.**
Und bei Chaos Crew kommt derselbe Ton ein drittes Mal vor — im Rahmen (`#BBE923`, sat 85).

Bei Chaos Crew, Hand of Anubis und Cash Crew ist diese Farbe im Hintergrund **nicht
vorhanden**: Chaos-Hintergrund max Y=99.6 gegen Knopf Y=214.7; Anubis-Hintergrund p95 Y=50.8
gegen Knopf Y=204.3; Cash-Hintergrund Saettigung Median 10 gegen Knopf Saettigung 100.

**Merksatz: eine Farbe, die sonst nirgends im Bild vorkommt, gehoert Logo und Kaufkarte
gemeinsam.**

## Regel 5 — Der Kaufknopf ist der flachste Gegenstand im Bild

Alle sechs gemessenen Kaufknoepfe haben denselben Aufbau [GEMESSEN + BEOBACHTET]:
- **flacher Kreis** in einer Volltonfarbe (Fuellanteil 19..46 % des Ausschnitts)
- **ein dunkler Ring** oder gar keiner
- **zweizeilige fette Grotesk** in Schwarz oder Weiss
- **kein Verlauf, kein Glanz, kein Bevel, kein Glow, keine Praegung, kein Rahmen**

Was schwankt, ist die Helligkeit (Y=79 bei Cash Crew bis Y=215 bei Dork Unit).
Was traegt, ist die **Saettigung**: 52, 61, 77, 78, 84, 100.
In jedem einzelnen Fall ist der Knopf der **am staerksten gesaettigte Fleck der unteren
Bildhaelfte**.

Der Knopf wird nicht durch Groesse, Leuchten oder Ornament gefunden, sondern durch Chroma.

## Regel 6 — Konturfarbe: nicht "nie schwarz", sondern "nie fremd"

Unsere bisherige Regel lautete: Outline in einem tiefen Ton der Objektfarbe, nie neutrales
Schwarz, Pragmatic nie unter Y=38. Der Hacksaw-Korpus praezisiert das.

[GEMESSEN], dunkelster dominanter Ton je Symbol:

| Titel / Symbol | Hex | Y | Saettigung |
|---|---|---|---|
| RIP City, Wuerfel | `#000000` | **0.0** | **0** |
| Le Bandit, Mausefalle (Stahl) | `#030304` | 3.1 | 25 |
| Chaos Crew, Schaedel | `#040404` | 4.0 | 0 |
| Le Bandit, Bierkrug | `#050404` | 4.3 | 20 |
| Chaos Crew, Gehirn | `#070707` | 7.0 | 0 |
| Le Bandit, Kaese | `#0D0602` | 7.6 | **85** |
| Le Bandit, Buchstabe K | `#070702` | 6.4 | **71** |
| Wanted Dead or a Wild, Cowboy | `#1C0C09` | 16.4 | 68 |
| Wanted Dead or a Wild, Karte | `#241916` | 27.9 | 39 |
| Hand of Anubis, Steinkachel | `#060606` | 6.0 | **0** |

Y=38 ist keine Untergrenze — Hacksaw geht regelmaessig auf Y=0..8.
Die Saettigung schwankt zwischen 0 und 85, **und zwar nach der Szene**:

- **Szene farbig** (Le Bandit, Wanted Dead or a Wild): Kontur farbig, Saettigung 39..85,
  Farbton folgt dem Objekt. Le Bandit belegt das exemplarisch: derselbe Zeichner gibt dem
  Kaese eine Kontur mit Saettigung 85 und der Stahlfalle eine mit Saettigung 25.
- **Szene entsaettigt** (RIP City sat 2, Chaos Crew sat 16, Hand of Anubis sat 0):
  Kontur neutral schwarz, Saettigung 0. Dort waere eine farbige Kontur der Fremdkoerper.

**Neue Formulierung: die Kontur traegt den Farbton der Szene, nicht den der Palette
irgendeines Vorbilds. Wenn die Szene keine Farbe hat, hat die Kontur auch keine.**

## Regel 7 — "Nicht gezeichnet, aber smooth" ist ein messbarer Aufbau

Der Kunde will das, was Dork Unit macht. Zerlegt in Zahlen:

1. **Keine Kontur.** [GEMESSEN] Der Uebergang vom Boden (Y≈21..37) auf die volle
   Symbolfarbe (Y≈190) laeuft ueber **drei Pixel**, ohne dunklen Rand dazwischen.
2. **Flacher Verlauf ueber die Flaeche.** [GEMESSEN] Y=231 oben nach Y=180 unten ueber die
   Glyphenhoehe — ein Abfall von **22 %**, nicht 60 %.
3. **Eine harte Extrusionskante** unten und rechts, in einem deutlich dunkleren Ton.
   Der einzige harte Sprung in der Form.
4. **Ein weicher Glanzfleck** oben, z. B. `#F9EC83` (Y=228) ueber `#FCD007` (Y=198) —
   also nur **15 % ueber** dem Grundton, kein Weisspunkt.
5. **Ein weicher Schlagschatten** darunter.
6. **Null Textur.** Kein Korn, kein Raster, kein Rauschen, kein Papier.
7. **Helligkeitsabstand Symbol zu Boden mindestens Faktor 4** (190 gegen 48).
8. **Alle Ecken gerundet.** Keine spitze Ecke im ganzen Bild.

Punkt 6 ist der, der in Prompts am haeufigsten kaputtgeht. "Smooth" und "Textur" schliessen
sich aus. Wer Korn oder Grunge dazuschreibt, bekommt Wanted Dead or a Wild statt Dork Unit.

Und Punkt 2 ist der, der die Diskussion "flat vs. gradient" aufloest: **es ist ein Verlauf,
aber ein flacher.** 22 % Abfall ueber die Form. Weder Volltonflaeche noch Airbrush.

## Regel 8 — Kohaerenz kommt aus genau einem von drei Mechanismen, nicht aus allen dreien

Die Ausgangsthese lautete: Hintergrund, Rahmen und Symbole sind im gleichen Medium
gezeichnet. Fuer Hacksaw stimmt das nur bei **zwei von neun** Titeln (Le Bandit, Dork Unit).
Die anderen sieben kombinieren offen verschiedene Medien und halten sie anders zusammen:

**A. Gemeinsame Textur** — Wanted Dead or a Wild, Cash Crew.
Verschiedene Medien, aber dieselbe Rasterung/Koernung ueber allem.
[GEMESSEN] Wanted Dead or a Wild: Halbtonpitch **7 px** im Hintergrund, **4 px** auf den
Symbolen. Nicht identisch, sondern **grob hinten, fein vorn** — Faktor 1.6. Dieselbe
Textur in zwei Tiefenstufen.

**B. Gemeinsame Signalfarbe, dem Hintergrund entzogen** — Chaos Crew, Hand of Anubis,
Cash Crew, RIP City.
Der Hintergrund ist entsaettigt oder gedeckelt, und Rahmen/Logo/Kaufkarte tragen eine Farbe,
die dort nicht vorkommt. Bei RIP City taucht sie im Hintergrund genau zweimal als Graffiti
auf — 3 % der Flaeche, `#F401D3` und `#01F301` bei Saettigung 100. Ein Zitat, kein Anteil.

**C. Globaler Farbstich ueber alle Layer** — Beast Below, Stormforged.
Alles, Symbole eingeschlossen, wird in einen Farbton gezogen. [GEMESSEN] Beast Below:
Hintergrund Saettigung 65..71, Symbole Saettigung 23..30 — die Symbole sind **entsaettigte
Varianten derselben Farbe**. Die rote Muraene misst `#65868B`, also blaugruen.

**Alle drei funktionieren. Keiner verlangt dasselbe Medium.**
Fuer eine Prompt-Pipeline ist das die gute Nachricht: man muss nicht vier Assets im selben
Duktus generieren lassen. Man muss ihnen einen dieser drei Mechanismen aufzwingen.

## Regel 9 — Symbole und Hintergrund duerfen zwei verschiedene Lichter haben

[BEOBACHTET] bei RIP City, Le Bandit, Wanted Dead or a Wild und Chaos Crew:
Der Hintergrund hat sein eigenes Licht (Mond, Fluchtpunkt, Nebel), die Symbole haben ein
zweites, hartes Licht von oben links. Sie werfen keine Schatten in die Szene und die Szene
wirft kein Licht auf sie.

Nur Hand of Anubis, Dork Unit und Beast Below fahren **ein** Lichtsystem fuer alles.

Der Widerspruch faellt nicht auf, solange die Palette geteilt wird. **Licht muss also
nicht gematcht werden, Farbe schon.** Das entlastet die Generierung erheblich.

Nicht verhandelbar ist dagegen: **innerhalb der Symbolmenge dieselbe Lichtrichtung.**
In allen neun Titeln haben alle Symbole eines Spiels dieselbe Lichtrichtung, ohne Ausnahme.

## Regel 10 — Der globale Schraeglichtstreifen

[BEOBACHTET] bei Wanted Dead or a Wild und RIP City deutlich, bei Chaos Crew angedeutet:
ueber dem gesamten Walzenfenster liegt **eine** Diagonale von oben links nach unten rechts;
unterhalb davon ist alles um einen festen Betrag dunkler.

Das ist eine **einzige Glasscheiben-Reflexion ueber allen Walzen**, kein Effekt pro Symbol.
Sie kostet nichts, wird zur Laufzeit als eine Ebene darübergelegt, und sie ist der billigste
Weg, aus einer Sammlung einzelner Symbole ein Fenster zu machen.

**Fuer die Pipeline des Kunden**: das gehoert nicht ins Bildmodell. Das ist eine
halbtransparente Ebene im Renderer, ueber allen Symbolen und unter der UI.

---

## Was das fuer das Vier-Asset-Paket heisst

Die Reihenfolge, in der die vier Assets voneinander abhaengen, ergibt sich aus den Messungen:

1. **Zuerst den Hintergrund.** Er legt fest, welchen Teil des Wertebereichs er abgibt
   (Regel 1) und wo die Mitte leer bleibt (Regel 2). Alles andere richtet sich danach.
2. **Dann die Signalfarbe waehlen** — eine Farbe, die im Hintergrund nicht vorkommt
   (Regel 4). Sie gehoert Logo und Kaufkarte gemeinsam.
3. **Dann den Rahmen**, und zwar mit einer Entscheidung: Helligkeit des Hintergrunds
   (Faktor 1.0, dann Kulisse) oder mindestens Faktor 2 davon entfernt (dann Signal, dann
   in der Signalfarbe). Nichts dazwischen (Regel 3).
4. **Logo und Kaufkarte zuletzt**, beide in der Signalfarbe, die Kaufkarte flach und ohne
   jeden Effekt (Regel 5).

Und quer durch alle vier: **ein** Kohaerenz-Mechanismus, bewusst gewaehlt (Regel 8) —
gemeinsame Textur, gemeinsame Signalfarbe oder gemeinsamer Farbstich. Nicht alle drei
gleichzeitig und nicht keiner.

---

## Was ich NICHT belegen konnte

- **Bonus-Buy-Karte** (die grosse Kaufkarte mit Preisen und Feature-Auswahl, nicht der
  runde Knopf) ist auf keinem der beschafften Bilder zu sehen. Alle sechs Messungen oben
  betreffen den **runden Einstiegsknopf** in der UI-Leiste. Fuer die eigentliche Karte
  brauche ich einen Screenshot mit geoeffnetem Kaufdialog.
- **Beast Below und Stormforged**: Linienstaerke, Konturfarbe und Textur sind bei 50..60 px
  Symbolgroesse nicht sicher beurteilbar. Die Palette- und Helligkeitszahlen dort sind
  belastbar, die Linien-Angaben sind als [VERMUTET] markiert.
- **Wanted Dead or a Wild, RIP City, Beast Below**: kein Kaufknopf im offiziellen
  Bildmaterial.
- **Halbtonpitch** habe ich nur bei Wanted Dead or a Wild gemessen (7 px Hintergrund,
  4 px Symbol). Bei Cash Crew ist das Korn sichtbar, aber die Review-Aufloesung reicht
  nicht fuer eine Autokorrelation.

## Wie man die Belege nachprueft

Die Rohdateien liegen im Scratchpad dieser Sitzung. Neu ziehen geht so:

    # Spielseite holen, ID und Assetnamen auslesen
    curl -sL -A "Mozilla/5.0" https://www.hacksawgaming.com/games/<slug> \
      | grep -oE 'casino_thumbnails/[^"]+'

    # Asset laden
    curl -sL -A "Mozilla/5.0" \
      https://www-live.hacksawgaming.com/casino_thumbnails/<datei>

Ausgemessen wurde mit Pillow: Median-Cut-Quantisierung auf 10 Farben mit 8 k-Means-Schritten,
Luma nach BT.601 (0.299R + 0.587G + 0.114B), Saettigung als (max-min)/max in Prozent,
Halbton-Pitch ueber Gauss-Hochpass (sigma 3) und Autokorrelation entlang Zeilen und Spalten,
Detaildichte als mittlerer Betrag der Abweichung vom 4-px-Gaussfilter.
Bei Logos mit Alphakanal wurden nur Pixel mit Alpha > 200 gerechnet — sonst zaehlt der
transparente Rand als weisse Farbflaeche mit.

---
---

# NACHTRAG (zweiter Belegdurchgang, gleicher Tag)

Der erste Durchgang oben arbeitete mit Marketing-Thumbnails vom CDN und mit
Review-Screenshots. Dieser Nachtrag arbeitet mit dem **Produktions-Assetbaum der
laufenden Spiele** und mit dem **DOM der laufenden Bedienoberflaeche**. Das ist die
bessere Quelle, und an zwei Stellen korrigiert sie den ersten Durchgang.

## Wie ich drankomme

Der Launcher laeuft ohne Login:

    https://static-live.hacksawgaming.com/launcher/static-launcher.html?gameid=<ID>&channel=desktop&language=en&partner=bigwinboard&mode=demo&token=123

`partner=bigwinboard` ist wichtig — mit `partner=demo` wirft der Launcher nach ein paar
Sekunden auf die Partnerseite zurueck, und man misst versehentlich fremdes CSS. Das ist
mir einmal passiert; die betroffenen Zahlen habe ich verworfen und neu erhoben.

Im laufenden Spiel liegt der komplette Assetbaum offen:

    https://static-live.hacksawgaming.com/<ID>/<version>/assets/desc.json      <- Manifest, alle Dateien
    https://static-live.hacksawgaming.com/<ID>/<version>/assets/default/common/image/...
    https://static-live.hacksawgaming.com/<ID>/<version>/gameinfoassets/<symbol>.png

Die Version steht in den Ressourcen-Eintraegen: `performance.getEntriesByType('resource')`.
Fuer Wanted Dead or a Wild ist das `1067/1.73.0`. Das Manifest listet dort **607 Dateien,
209 davon Bilder**.

**Das ist der Unterschied zum ersten Durchgang: die Symbole liegen EINZELN und freigestellt
vor** (`gameinfoassets/high_1.png` bis `low_5.png`, 120x120 RGBA). Konturbreite und
Konturfarbe lassen sich damit direkt messen statt aus einem Screenshot zu schaetzen.

---

## KORREKTUR 1 — Die Bonus-Buy-Karte ist ueberhaupt kein Bild-Asset

Im ersten Durchgang stand unter "Was ich NICHT belegen konnte": die eigentliche Kaufkarte
sei auf keinem Bild zu sehen. Ich habe sie jetzt im laufenden Spiel geoeffnet
(Wanted Dead or a Wild, `gameid=1067`, Klick auf den runden BUY-BONUS-Knopf).

**Befund: die Karte wird nicht gerendert, sie ist HTML.** Ein Auslesen des WebGL-Puffers an
den Kartenkoordinaten liefert die Farben des Hintergrundbildes, nicht die der Karte — die
Karte liegt als DOM-Ebene **ueber** dem Spiel-Canvas. `[GEMESSEN]`

Damit sind die Werte nicht geschaetzt, sondern exakt aus `getComputedStyle` ablesbar:

| Element | CSS-Klasse | Wert |
|---|---|---|
| Karte | `FeatureBuyGridCard__inner` | `background: rgb(255,255,255)` = `#FFFFFF`, `border-radius: 5px`, **kein** Rahmen |
| Kartenschatten | `FeatureBuyGridCard` | `rgba(0,0,0,.35) 0 14px 15px`, dazu `rgba(0,0,0,.52) 0 10px 10px` |
| Kaufbalken | `FeatureBuyGridCard__button` | `background: rgb(71,176,75)` = `#47B04B`, Schrift `#FFF`, 24 px, Gewicht 700, `border-radius: 0 0 5px 5px` |
| Kartentitel | `FeatureBuyGridCard__title` | 16 px, Gewicht 700, `#000000` |
| Preis | `FeatureBuyGridCard__description--value` | 22 px, Gewicht 700, `#000000` |
| Volatilitaet | `FeatureBuyGridCard__description--volatil` | 11 px, Gewicht 400, `#000000` |
| Schrift, alles | — | `HacksawUI, sans-serif` |

Die Klassennamen (`FeatureBuyGridCard`, `BonusBuyItem`, `FeatureBuyItem`) sind
**generisch, nicht spielbezogen**. Das ist eine Plattformkomponente.

**Das einzige thematisierte Teil der ganzen Karte ist das Emblem darin** — und das ist ein
ganz normales Spiel-Asset aus demselben Ordner wie die Symbole:

    gameinfoassets/feature_buy_freespins_train.png    (99 px breit dargestellt)
    gameinfoassets/feature_buy_freespins_duel.png    (109 px)
    gameinfoassets/feature_buy_freespins_dead.png    (138 px)

**Fuer den Kunden ist das die wichtigste Einzelaussage dieses Dokuments.**
Er will die Bonus-Buy-Karte mitgenerieren lassen. Hacksaw generiert sie nicht. Hacksaw baut
eine weisse Systemkarte einmal und stellt pro Spiel **ein Emblem** hinein. Das Vier-Asset-Paket
ist in Wahrheit ein Drei-Asset-Paket plus ein kleines Emblem:

    Rahmen + Logo + Hintergrund + Emblem  ->  Emblem wird in die fertige weisse Karte gesetzt

Wer die ganze Karte generieren laesst, generiert Text, Preise und einen Knopf mit —
also genau die Teile, die ein Bildmodell nicht zuverlaessig hinbekommt und die ohnehin
zur Laufzeit aus Zahlen kommen muessen.

---

## KORREKTUR 2 — Der Farbunterschied der Kaufknoepfe ist KEINE Themenfarbe

Zuerst sah es so aus, als faerbe jedes Spiel seinen Kaufbalken selbst ein: bei Wanted Dead
or a Wild `#47B04B` gruen, bei Le Bandit `#FF5E00` orange. Das war ein Fehlschluss, und die
Tokenliste widerlegt ihn.

Es gibt **zwei verschiedene Kartensorten** mit je einer festen Systemfarbe:

| Token | Wert | Y | Saettigung | wofuer |
|---|---|---|---|---|
| `--hg-fb-bonus-btn-bg` | `#47B04B` | 133.1 | 59.7 | Bonus-Buy (Freispielkauf) |
| `--hg-fb-feature-btn-bg` | `#FF5E00` | 131.4 | 100.0 | Feature-Buy |

Beide Werte sind in **beiden** Spielen identisch vorhanden `[GEMESSEN]`. Ich hatte bei
Wanted die Bonus-Karte offen und bei Le Bandit die Feature-Karte — daher der scheinbare
Unterschied.

Bemerkenswert und wahrscheinlich kein Zufall: **beide Knopffarben haben praktisch dieselbe
Helligkeit, Y=133.1 gegen Y=131.4, bei Saettigung 59.7 gegen 100.** Der Knopf wird ueber
Chroma unterschieden, nicht ueber Helligkeit — dieselbe Regel wie Regel 5 oben, hier aber
im Bediensystem festverdrahtet.

---

## Das Bedien-Farbsystem, vollstaendig und in Hex

Aus dem Stylesheet der laufenden Spiele, Regel `:root body`, 90 bis 96 Tokens.
Jede Messung liest `document.title` und `gameid` **im selben Aufruf** mit aus, damit die
Zuordnung sicher ist. Das ist kein Zierrat, siehe die Warnung unten. `[GEMESSEN]`

| Token | 1067 Wanted | 1309 Le Bandit | 1059 Chaos Crew | 1140 Harvest Wilds |
|---|---|---|---|---|
| `--hg-bg-accent` | `#699773` | `#FFC637` | `#D2FC28` | `#F2AA08` |
| `--hg-bg-primary` | `#0D0D0D` | `#0D0D0D` | `#0D0D0D` | `#0D0D0D` |
| `--hg-bg-tertiary` | `#2B2B2D` | `#2B2B2D` | `#2B2B2D` | `#2B2B2D` |
| `--hg-text-primary` | `#FAFAFA` | `#FAFAFA` | `#FAFAFA` | `#FAFAFA` |
| `--hg-dialog-title-txt-color` | `#FFC529` | `#FFC529` | `#FFC529` | `#FFC529` |
| `--hg-fb-bonus-btn-bg` | `#47B04B` | `#47B04B` | `#47B04B` | `#47B04B` |
| `--hg-fb-feature-btn-bg` | `#FF5E00` | `#FF5E00` | `#FF5E00` | `#FF5E00` |
| `--hg-fb-bonus-grid-card-bg` | `#FFF` | `#FFF` | `#FFF` | `#FFF` |
| `--hg-menu-color` | `#FFC529` | `#FFC529` | `#FFC529` | `#FFC529` |
| `--hg-border-radius-base` | `5px` | `5px` | `5px` | `5px` |
| `--hg-typography-font-family` | `HacksawUI` | `HacksawUI` | `HacksawUI` | `HacksawUI` |

Zusaetzlich in 1067 und 1309 geprueft und dort ebenfalls identisch:
`--hg-bg-feature-buy` `#FF5E00`, `--hg-fb-bonus-grid-card-color` `#000`,
`--hg-menu-button-bg` `#FFC529`.

**Ueber vier Titel hinweg ist genau ein Token spielabhaengig: `--hg-bg-accent`.**

Eine schoene Gegenprobe: Durchgang 1 hatte Chaos Crews Kaufknopf aus einem Screenshot
zu `#D2FB28` gemessen. Der echte Token ist `#D2FC28` — eine Stufe Abweichung in einem
Kanal, also JPEG-Rauschen. Die Bildmessungen aus Durchgang 1 waren richtig.

Und dieser eine ist die Farbe, die im ersten Durchgang als "Signalfarbe von Logo und
Kaufkarte" aufgefallen war. Bei Wanted ist `--hg-bg-accent` = `#699773` — exakt das
Salbeigruen des runden Knopfes und die Farbe der Dialogkopfzeile `BONUS BUY`.
Bei Le Bandit ist es `#FFC637`, das Gold des runden Knopfes.

Regel 4 aus der Synthese wird damit praeziser: **die gemeinsame Signalfarbe von Logo,
rundem Knopf und Dialogkopf ist bei Hacksaw buchstaeblich eine einzige Variable.**
Ein Wert, an drei Stellen eingesetzt. Nicht "aufeinander abgestimmt", sondern identisch.

Die Systemfarben der Bedienung, zum Nachbauen:

    Grundflaeche    #0D0D0D   Y=13.0    sat=0
    Panel           #2B2B2D   Y=43.2    sat=4.4
    Text            #FAFAFA   Y=250.0   sat=0
    Kartenflaeche   #FFFFFF   Y=255.0   sat=0
    Kartentext      #000000   Y=0.0     sat=0
    Radius          5 px
    Schrift         HacksawUI, sans-serif

Alles neutral, Saettigung 0 bis 4.4. Die einzigen Farben im Bediensystem sind der
Spielakzent und die zwei festen Knopffarben.

---

## Die Koernung ist eine eigene Datei

`assets/default/common/image/noise64.png` `[GEMESSEN]`

    Groesse       64 x 64, Palettenbild
    Y Mittel      152.4
    Y Streuung    62.9
    Y Bereich     16 .. 255
    Saettigung    0.0  (exakt neutralgrau)
    Y-Stufen      18

Ein 64-px-Kachelrauschen, neutral grau, das zur Laufzeit ueber die Szene gelegt wird.
**Das Korn ist bei Hacksaw kein Merkmal der gemalten Bilder, sondern eine Ebene darueber.**

Fuer die Pipeline des Kunden ist das dieselbe Lehre wie beim Schraeglichtstreifen
(Regel 10): so ein Effekt gehoert nicht in den Prompt. Eine 64x64-Rauschkachel, neutral
grau, getilet und mit niedriger Deckkraft ueberblendet, ist billiger und ueber alle vier
Assets garantiert identisch — und genau das macht sie zum Kohaerenzmittel. Ein Bildmodell
kann Korn nicht ueber vier getrennte Generierungen hinweg gleich halten.

---

## Das Walzenfeld, gemessen statt beschrieben

`assets/default/common/image/reel_bg.png`, 1007x1052 RGBA `[GEMESSEN]`
(nur Pixel mit Alpha > 200 gerechnet; das Bild ist ein Palettenbild mit Transparenz —
wer es ohne `convert('RGBA')` einliest, misst Palettenindizes und bekommt Unsinn. Genau
das ist mir zuerst passiert und lieferte ein scheinbar reinschwarzes Feld.)

    Y Median      13.9
    Y p95         37.4
    Saettigung    94  (Median)
    dominant      #250502  42.2 %   Y=14.2   sat=95
                  #0E0601  16.1 %   Y=7.8    sat=93
                  #5A7947  15.1 %   Y=106.0  sat=41   <- die Salbeigruen-Zierleiste
                  #1D0201   9.1 %   Y=10.0   sat=97

Dagegen der echte Spielhintergrund `image/bg_main.jpg`, 1400x788 `[GEMESSEN]`:

    Y Median      27.8      p95 160.7   max 241.4   Saettigung Median 87

**Das Walzenfeld ist genau halb so hell wie der Hintergrund (13.9 gegen 27.8)** und dabei
noch staerker gesaettigt (94 gegen 87). Es ist nicht "dunkles Holz", es ist ein sehr
dunkles, sehr rotes Braun.

Damit ist die Aussage aus `hacksaw-live.md` — das dunkle Walzenfeld koppelt den
Hintergrund von den Symbolen ab — in Zahlen belegt. Und nebenbei bestaetigt sich, dass die
Marketing-Hintergruende aus dem ersten Durchgang brauchbar waren: das offizielle
`1067_hero_MG_Background.png` misst Y-Median 26.8 / p95 145.9 / sat 88, das echte
In-Game-`bg_main.jpg` misst 27.8 / 160.7 / 87. Dieselbe Zeichnung.

---

## Konturen, jetzt an freigestellten Symbolen gemessen

Sechzehn Einzeldateien aus `gameinfoassets/`, je 120x120 RGBA, Alpha > 200.
Kontur = zusammenhaengender Lauf ab der Silhouette nach innen, dessen Luma unter 45 %
der Koerper-Luma liegt. `[GEMESSEN]`

| Symbol | Motivgroesse | Kontur px | % der Breite | Konturfarbe | Y | Saettigung |
|---|---|---|---|---|---|---|
| high_1 Bueffelschaedel | 118x93 | 2.0 | 1.7 | `#2A160C` | 26.7 | 70 |
| high_2 Cowboyhut | 111x101 | 1.0 | 0.9 | `#350908` | 21.8 | 84 |
| high_3 Geldsack | 102x101 | 1.0 | 1.0 | `#240D0D` | 20.2 | 64 |
| high_4 Whiskyflasche | 102x107 | 1.0 | 1.0 | `#341512` | 30.3 | 65 |
| high_5 Revolvertrommel | 102x102 | 1.0 | 1.0 | `#281408` | 24.5 | 80 |
| wild Sheriffstern | 119x110 | 1.0 | 0.8 | `#290C09` | 20.3 | 77 |
| duel | 119x109 | 1.0 | 0.8 | `#370C08` | 24.1 | 86 |
| low_1 bis low_5, Karten | 86x113 | 1.0 | 1.2 | `#423A23` bis `#5C5233` (oliv) | 57.9 .. 81.7 | 45 .. 48 |

Drei Ergebnisse:

1. **Die Kontur ist duenn: 1 px auf 120 px, also rund 1 % der Symbolbreite.**
   Nur der Bueffelschaedel hat 2 px. Das ist deutlich duenner als die "dicke Outline",
   die in Casual-Game-Rezepten meist gefordert wird. Auf einer 140-px-Kachel im
   1080p-Spielfeld sind das **1 bis 1.5 px**.
2. **Premiumsymbole: Y=20..30 bei Saettigung 64..86.** Warme Braunschwarztoene, kein
   neutrales Schwarz. Bestaetigt Regel 6 mit besserem Material.
3. **Und der eigentliche Beleg fuer Regel 6:** dieselben Zeichner geben den Spielkarten
   desselben Spiels eine Kontur bei **Y=58..82, Saettigung 45..48** — ein helles Oliv.
   Die Karte ist cremefarbenes Papier, also ist ihre Kontur ein dunkles Creme, kein
   Braunschwarz. **Die Kontur folgt dem Objekt, nicht dem Spiel.**
   Der Helligkeitsabstand zwischen Premium-Kontur (Y rund 24) und Lowpay-Kontur (Y rund 68)
   ist Faktor 2.8 — innerhalb eines einzigen Symbolsatzes.

## Verlauf innerhalb einer Flaeche

An glatten, ungestoerten Koerpern gemessen (Mittelstreifen, nur opake Pixel) `[GEMESSEN]`:

    Geldsack-Koerper       Y 177.7 oben -> 155.9 unten     Abfall 12.3 %
    Whiskyflasche Glas     Y 107.5 oben ->  95.7 unten     Abfall 10.9 %
    Spielkarte Flaeche     Y 217   oben -> 216   unten     Abfall  0.6 .. 1.1 %

Die Spielkarten sind **flach** — sie sind bedrucktes Papier und bekommen keinen Verlauf.
Die plastischen Gegenstaende bekommen **rund 11 bis 12 %** Abfall ueber die Form.

Das passt zur Dork-Unit-Messung aus dem ersten Durchgang (22 %) und schaerft Regel 7:
**der Verlauf liegt bei 10..22 % ueber die Form, nicht bei 50 %.**
Und er wird nach Materialart vergeben, nicht global: flaches Material flach, rundes
Material leicht verlaufend, im selben Bild.

Nicht verwendbar waren meine ersten Werte fuer die Premiums als Ganzes (teils negativ,
bis -54 %). Ursache: der Messstreifen lief ueber das Motiv **und** die darunterliegende
Plakette, also ueber zwei Gegenstaende. Das war kein [VERMUTET], das war schlicht falsch
gemessen; die Zahlen oben stammen aus Streifen innerhalb *eines* Gegenstands.

---

## Was dieser Nachtrag am Vier-Asset-Paket aendert

1. **Die Kaufkarte faellt aus dem Generierungspaket heraus.** Sie ist eine weisse
   HTML-Karte mit `border-radius: 5px`, Systemschrift, schwarzem Text und festem Knopf
   (`#47B04B` Bonus / `#FF5E00` Feature). Generiert wird davon nur das Emblem.
2. **Die Signalfarbe ist eine Variable, kein Gefuehl.** Ein Hex-Wert, der an Logo,
   rundem Knopf und Dialogkopf identisch eingesetzt wird. Er gehoert als Zahl in den
   Prompt, nicht als Adjektiv.
3. **Korn gehoert in den Renderer, nicht in den Prompt.** 64x64 neutralgrau, getilet.
4. **Konturbreite rund 1 % der Symbolbreite**, Farbe aus dem Objekt, nicht aus der Palette.
5. **Verlauf 10..22 % ueber die Form**, und nur bei plastischem Material.

## Was auch nach diesem Durchgang offen ist

- Der Assetbaum wurde nur fuer **1067** vollstaendig ausgewertet. Fuer die anderen Titel
  habe ich die Tokens, aber nicht die Einzelsymbole.
- `--hg-bg-accent` ist an **vier** Titeln als spielabhaengig belegt (1067, 1309, 1059, 1140),
  alle anderen Bedien-Tokens an denselben vier als konstant. Das reicht fuer die Aussage
  "genau eine Variable", ist aber kein Beweis ueber den ganzen Katalog.
- Cash Crew (1456) und RIP City (1233) liessen sich ueber den Launcher **nicht** oeffnen,
  siehe Warnung unten. Fuer diese beiden gelten weiter nur die Bildmessungen aus Durchgang 1.

## Warnung zur Methode: der Launcher tauscht unbekannte IDs stillschweigend aus

Beim Aufruf mit `gameid=1233` (RIP City) lieferte der Launcher **Harvest Wilds, `gameid=1140`**,
ohne Fehlermeldung. Die Seite laedt, sieht richtig aus und zeigt ein vollstaendiges Hacksaw-Spiel
— nur eben ein anderes.

Wer den Spielnamen nicht im selben Aufruf mitliest, schreibt fremde Zahlen unter den falschen
Titel. Mir ist genau das einmal passiert: ein Tokensatz, den ich zuerst Le Bandit zugeordnet
hatte, stammte in Wahrheit von Harvest Wilds. Die Werte in der Tabelle oben sind alle
nachtraeglich mit `document.title` **und** `gameid` neu erhoben.

Dazu kommt: mit `partner=demo` springt der Launcher nach einigen Sekunden auf die Partnerseite
und man misst dann deren CSS. Beide Fehler sehen im Ergebnis voellig plausibel aus, weil man
ja Zahlen bekommt. Deshalb: **Identitaet immer im selben Aufruf mitmessen wie den Wert.**
- Ob das Emblem in der Kaufkarte immer aus `gameinfoassets/` kommt, ist an zwei Titeln
  gesehen (Wanted: `feature_buy_freespins_*`; Le Bandit: `mod_bonus`, `rainbow`,
  `luck_of_the_bandit`, `all_is_gold_that_glitters`), nicht an neun.
- Der Halbtonpitch wurde im ersten Durchgang an Screenshot-Ausschnitten gemessen
  (7 px Hintergrund, 4 px Symbol). An den freigestellten 120-px-Symbolen ist das Raster
  zu fein fuer eine saubere Autokorrelation; die Zahlen aus Durchgang 1 bleiben stehen,
  sind aber nicht mit besserem Material nachgeprueft.
