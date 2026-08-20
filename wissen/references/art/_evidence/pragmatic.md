# Pragmatic Play — Kunst-Evidenz

Quelle: `C:\Users\noski\Desktop\SLOT REF CORPUS\pragmatic-08-08\`
Aufnahmen 2194×1242, H.264, **VFR** (`r_frame_rate` 60/1 luegt; `avg_frame_rate` z.B. 450060/7811
= 57.6 fps bei Gates of Olympus). **Alle Standangaben sind PTS-Sekunden, keine Frame-Nummern.**
Frames gezogen mit `ffmpeg -ss <t> -i <datei> -frames:v 1` (Seek VOR `-i`).

Tags: **[GEMESSEN]** = aus Pixeln gerechnet. **[BEOBACHTET]** = am Bild abgelesen, nicht gerechnet.
**[VERMUTET]** = Schluss, nicht belegt.

Y = BT.601-Luma auf 0..255 Vollbereich. Sat = HSV-S (`(max-min)/max`).
`hf_std` = Standardabweichung nach Abzug eines 5×5-Boxblurs — das Mass fuer Korn/Textur.
Implementierung: `tools/hf.py` (dieselbe Funktion fuer alle Werte in diesem Dokument, auch fuer
den Nolimit-Vergleich am Ende).
Referenz fuer `hf_std`: **unter 1 = mathematisch glatt, 8–15 = gemalte Struktur/Detail.**

> **Wichtige Einschraenkung, nachtraeglich ergaenzt:** hohe `hf_std`-Werte bedeuten **nicht**
> automatisch Korn. Eine harte Kante — Symbolsilhouette, Logo-Kontur, Text — erzeugt dieselbe
> Hochfrequenz wie Rauschen. Werte ueber 20 sind deshalb nur dann als Korn zu lesen, wenn die
> Region **keine** Kante enthaelt. Der frueher hier stehende Merksatz ">20 = Korn" war zu grob
> und hat zu einer falschen Schlussfolgerung ueber Nolimit gefuehrt (siehe letzter Abschnitt).

---

## Der Kernbefund vorweg

*(Diese Fassung steht nach Auswertung aller sechs Titel. Zwei fruehere Formulierungen waren zu
weit gefasst und sind unten korrigiert — die Korrekturen sind im Text stehen gelassen, damit
nachvollziehbar bleibt, woran sie gescheitert sind.)*

Pragmatic unterscheidet sich von Nolimit **nicht durch einen Stil, sondern durch sechs technische
Entscheidungen.** Die Titel sehen voellig verschieden aus — Schliffstein, Gelee, Airbrush-Obst,
Anime, Kunststoff, Stein — aber diese sechs Punkte gelten in allen sechs Titeln.

1. **Kein Symbol hat eine gezeichnete Kontur.** Der Uebergang Feld → Symbol ist 1–3 px breit.
   Kein Strich, kein Plateau, keine Tusche. Was aus der Ferne wie eine Kontur aussieht (Sweet
   Bonanza), ist gemessen ein Kernschatten mit 30-px-Rampe — siehe den Kontur/Schattierung-Test
   in Abschnitt 3.
2. **Die Silhouette traegt stattdessen den Extremwert.** Auf dunklem Feld ist der aeusserste Rand
   des Symbols sein **hellster** Ton (Lichtkontur, Y 186–218). Auf hellem Feld sein **dunkelster**
   (Schattenkontur, Y 33). Ein Wert ersetzt die Linie — in beiden Richtungen.
3. **Der Farbton wird eingefroren, Saettigung und Wert laufen gegenlaeufig.** Ueber die ganze
   Modellierung eines Symbols wandert H um weniger als 25°: Sweet-Bonanza-Apfel 352.8→357.2°,
   Dog-House-"Q" 275→297°, Sugar-Rush-Baer 293→304°. Dabei geht S von ~0.1 im Glanzlicht auf
   0.7–1.0 im tiefsten Ton. **Der dunkelste Ton ist nie neutral und nie schwarz.**
4. **Es gibt in keinem der sechs Titel Korn.** Der glatteste gemessene Hintergrund hat
   `hf_std` 0.49 (Gates-Himmel), der glatteste Feldbereich **0.000** (Zeus vs Hades, Olymp-Modus —
   exakt eine Farbe ueber 40×40 px). Alles, was oben aussieht wie Textur, ist gemalter Inhalt.
   **Aber:** das ist *kein* Unterscheidungsmerkmal gegenueber Nolimit — mit derselben Metrik
   gemessen ist Nolimit im Median eher noch glatter. Siehe den Abschnitt "Pragmatic gegen Nolimit".
5. **Rahmen, Logo und Bonus-Buy-Karte sind aus **einem** Material gebaut, die Symbole aus dessen
   Familie.** Gates: Gold. Sugar Rush: Zuckerguss. Dog House: Holz. Zeus: Stein. Die Bonus-Buy-Karte
   gehoert dabei **immer zum Rahmen**, nie zu den Symbolen — in allen sechs Titeln.
6. **Das Walzenfeld ist nie schwarz und nie neutral, und es ist auf zwei Helligkeiten polarisiert.**
   Dunkle Felder liegen bei Y 27.8–43.6 mit S 0.60–1.00, helle bei Y 233–249. Nichts dazwischen,
   und **kein einziges neutrales Grau oder Schwarz**. Das ist der Punkt, an dem sich Pragmatic
   von Nolimit tatsaechlich messbar trennt (Mental: 37 % des Bretts unter Y=5). Siehe unten.

Und eine Ausnahme, die sechsmal bestaetigt ist:
**das Logo hat sehr wohl eine Kontur, und zwar eine mehrlagige** (weisse Keyline + schwarzer
Strich + farbiger Aussenschein). Nur das Logo. Grund [VERMUTET]: es muss auf fremdem Grund
bestehen, das Symbol nur auf dem eigenen.

---

## 1 — Gates of Olympus 1000

Dateien: `gates-of-olympus-1000_aufnahme_basegame.mov` (130.226 s),
`..._freispiele-scatter-trigger.mov`, Paytable-PNG `..._spielregeln_01_symbole-auszahlungen-scatter.png`
(1776×1038, RGBA).

### MEDIUM
**Gerenderter Schliffstein und poliertes Metall auf gemaltem Weichzeichner-Bild.** [BEOBACHTET]
Zwei Medien in einem Bild, sauber getrennt nach Ebene:
- **Symbole + Rahmen + Logo**: harte 3D-Anmutung — Facetten, Fasen, Spiegelglanz. Sieht nach
  gerendertem Schmuck aus, nicht nach Zeichnung.
- **Hintergrund + Charakter**: digital gemalt, weiche Airbrush-Verlaeufe, keine sichtbare
  Pinselspur. Zeus ist halb-realistisch modelliert (Muskeln, Stoff), nicht stilisiert.

Kein Papier, kein Korn, keine Tusche, keine sichtbare Handschrift. **[GEMESSEN]** Himmel
`hf_std=0.49` bei Y-Median 139 — das ist eine mathematisch glatte Flaeche.

### LINIE
**Keine.** [GEMESSEN, Paytable-PNG, Gold-Sechseck]

Horizontales Profil ueber die linke Silhouette, y=585:

| x | 818 | 819 | 820 | 821 | **822** | **823** | 824 | 825 | 826 | 827 |
|---|---|---|---|---|---|---|---|---|---|---|
| Y | 2 | 2 | 2 | 2 | **67** | **176** | 188 | 181 | 169 | 159 |
| hex | | | `#040204` | | `#584117` | `#E4AC3F` | `#EABE41` | `#E6B43E` | `#E0A439` | `#DA9635` |

Ein einziges Mischpixel (Y=67) zwischen Hintergrund Y=2 und vollem Material Y=176. Von oben
identisch: y=515–523 Y=8, y=524 Y=24, y=525 Y=108, y=526 **Y=219**.

Zwei Konsequenzen, beide wichtig fuer den Prompt:
- **Es gibt keinen dunklen Saum.** Wer "thick dark outline" prompted, bekommt kein Pragmatic-Symbol.
- **Der Wert steigt zur Kante hin an, nicht ab.** Die hellste Stelle des Umrisses liegt *auf* dem
  Umriss. Das ist eine polierte Fasenkante, die das Schluessellicht streift.

**Ersatz fuer die Outline:** ein **harter schwarzer Kontaktschatten** unter dem Symbol.
[GEMESSEN, `goo_55.png`] Vertikal bei x=436 unter der Goldbasis: Y = 55, 61, 63, 64, 59, 34,
**9, 0, 0, 0**, 36, 66 — ein 3–4 px hoher Streifen auf `#000000`. Bei x=460 (Symbolmitte) nur
bis Y=27, bei x=500 bis Y=17. Der Schatten ist also **nicht gleichmaessig**, sondern an den
Auflagepunkten am dunkelsten. Das setzt das Symbol auf die Buehne, ohne es zu umranden.

### SCHATTIERUNG
**Facettierte Ebenen mit weichem Verlauf *innerhalb* jeder Facette, harter Wertsprung *zwischen*
den Facetten.** [GEMESSEN]

Vertikaler Transekt durch den Sechseck-Edelstein (893,520)→(893,655), n=136:
`9 24 163 201 208 218 206 187 183 140 125 136 178 111 107 110 94 101 83 100 107 118 224 214 189 189 189 206 105 210 151 101 41 0`
- Y-Spanne **238**, `max|step|` **134**, `mean|step|` **12.19**, Stufen >12: **27**

Das ist weder Cel-Shading (das haette 2–3 Werte, nicht 27 Stufen) noch reiner Airbrush (der haette
`mean|step|` unter 3). Es ist ein **Polyeder**: die Kanten der Facetten sind harte Spruenge, die
Flaechen dazwischen laufen sanft. Der Tafelschliff in der Mitte traegt zusaetzlich eine
Stern-/Einschluss-Struktur.

Die hohen Symbole (Krone, Sanduhr, Ring, Kelch) sind dagegen **rundes poliertes Gold auf einer
farbigen Scheibe** — dort dominiert der Verlauf, mit einem scharfen Spiegel-Highlight.

### PALETTE
k-Means, Paytable-PNG, Gold-Sechseck, Box (822,515,145,140): [GEMESSEN]

| hex | Anteil | Y | H | S | V | Rolle |
|---|---|---|---|---|---|---|
| `#F7E865` | 17.3% | 221.6 | 54.0 | 0.59 | 0.97 | Glanzlicht |
| `#E7C146` | 21.5% | 190.0 | 45.9 | 0.70 | 0.90 | Hauptton Gold |
| `#C88E36` | 13.3% | 149.0 | 36.0 | 0.73 | 0.78 | Mittelton |
| `#AD5C25` | 12.9% | 110.0 | 24.6 | 0.79 | 0.68 | Schatten |
| `#7E5C24` | 3.9% | 95.8 | 37.1 | 0.71 | 0.49 | Tiefster Ton |
| `#050403` | 29.7% | 4.4 | — | — | 0.02 | Buehne (kein Symbolton) |

**Der tiefste Symbolton ist `#7E5C24`, Y=96, S=0.71.** Nicht Schwarz, nicht neutral, nicht
entsaettigt — der Schatten bleibt im Farbton des Objekts und *gewinnt* sogar Saettigung
(S 0.59 im Licht → 0.79 im Schatten). Das bestaetigt Messung 5 des Briefings fuer Pragmatic.

> **Korrektur nach Titel 3.** Ich hatte hier zuerst geschrieben, der Symbolwert gehe nie unter
> Y≈95. Das ist **falsch** — der Sweet-Bonanza-Apfel geht auf `#6E0009`, Y=33. Die Tiefe des
> Schattens richtet sich nach dem Grund: dunkle Buehne (Gates) → flacher Schatten Y≈96,
> weisse Buehne (Sweet Bonanza) → tiefer Schatten Y≈33. **Konstant ist nicht der Wert, sondern
> die Saettigung:** der dunkelste Ton behaelt den Farbton des Objekts und hat S = 0.47…1.00.
> Siehe "Die Invariante" am Ende des Dokuments.

Gruener Edelstein, Box (405,515,140,155), `goo_55.png`:
`#26BD14` (22.5%, Y=125, S=0.89) Hauptgruen · `#BDE8B1` (7.2%, Y=213, S=0.24) Glanz ·
`#CDA937` (10.6%, Y=167) Goldfassung hell · `#875416` (10.3%, Y=92) Goldfassung Schatten ·
`#3B2033` (26.6%, Y=42) + `#433951` (17.2%, Y=63) Walzenfeld.

Walzenfeld ueber die Spalte x=400, y=120→1080: `#2C172C`, `#30192C`, `#321634`, `#3D243A`,
`#2E2140`, `#301634`, `#371C30`, `#331A2C`, `#2A121F`, `#28101D` — **Y 24–55, dunkles Violett,
nach unten leicht abdunkelnd.** Ein Vignetten-Verlauf, keine flache Flaeche.

### TEXTUR
**Nach Ebene gestaffelt, und das ist Absicht.** [GEMESSEN, `goo_3.png`]

| Region | Box | Y-Spanne | Sat-Median | `hf_std` |
|---|---|---|---|---|
| Himmel oben links | (240,60,180,120) | **50** | 0.395 | **0.49** |
| Wolken Mitte | (1300,120,220,140) | 207 | 0.419 | 7.78 |
| Tempel fern | (1290,440,240,150) | 249 | 0.396 | 13.06 |
| Zeus Torso/Ruestung | (1830,520,180,180) | 252 | 0.473 | 11.97 |
| Goldboden vorn | (1000,1120,300,90) | 190 | **0.989** | 9.03 |
| Rahmen Goldschiene | (300,560,60,300) | 246 | 0.469 | **15.55** |
| Logo | (700,40,420,200) | 250 | 0.553 | 14.62 |

Kein Wert liegt ueber 16. **Es gibt in diesem Spiel kein Korn.** Der Anstieg von 0.49 auf 15.55
ist reiner Detailgehalt (Ornamente, Facetten), nicht Materialrauschen. Zum Vergleich: Punk Rocker
lebt von Siebdruck-Korn, Bushido von Pinselstruktur — hier ist beides bei null.

Der Himmel mit `hf_std=0.49` **und** Y-Spanne 50 ist das eigentliche Werkzeug: die ferne Ebene ist
gleichzeitig glatt, kontrastarm und mittelgesaettigt. Das Symbol daneben hat Spanne 253 und S=0.70.

### LICHTMODELL
**Eine harte Schluesselquelle von oben, plus ein Fuelllicht, plus Eigenleuchten.** [GEMESSEN/BEOBACHTET]
- **Richtung:** von **oben**, leicht frontal. Am Sechseck ist die obere Kante bei y=526 sofort
  Y=219, die untere Basis faellt auf Y=41→0. Am gruenen Stein liegt das hellste Pixel `#FFFFE8`
  (Y=252) bei Offset (+97,+85) in der oberen Haelfte.
- **Haerte:** hart. Der Glanz springt in 1–2 px von Y=108 auf Y=219 — kein weicher Verlauf ins
  Highlight. Spiegelnd, nicht diffus.
- **Anzahl Quellen:** mindestens **drei**. (1) Schluessellicht oben. (2) Ein Aufheller, der die
  seitlichen Facetten anhebt (linke *und* rechte Flanke des Sechsecks sind hell, Y 176–188 bzw.
  Y 179–207 — eine einzelne Quelle koennte das nicht). (3) Szenen-Eigenlicht: die Saeulen brennen,
  der Boden glueht `#F6CE14` bei S=0.989.
- **Kontaktschatten:** hart, schwarz, direkt unter dem Objekt (siehe LINIE).

### ZUSAMMENHANG RAHMEN / HINTERGRUND / LOGO / BONUS-BUY [BEOBACHTET]
- **Rahmen:** ornamentierte Goldschiene mit derselben Fasen-Logik wie die Symbolfassungen —
  heller Grat aussen, warmer Tiefton innen. `hf_std=15.55`, Y-Spanne 246. Er ist **dasselbe
  Material wie die Symbolfassung**, nur groesser. Das ist die ganze Kohaerenz-Mechanik.
- **Hintergrund:** Himmel, Wolken, Tempel, Saeulen, Goldboden — alle gemalt, alle in das flache
  Band gedrueckt. Der Hintergrund konkurriert nie: er hat nirgends die Saettigung *und* den
  Kontrast der Symbole gleichzeitig. (Der Goldboden hat zwar S=0.989, aber Y-Median nur 99.)
- **Logo:** 3D-Goldlettern mit Fase, Tiefenzug und weissem Spiegelglanz (hellstes Pixel `#FFFFFF`),
  dazu "1000" in derselben Goldfamilie. Gleiche Palette wie Rahmen und Symbolfassungen.
- **Bonus-Buy:** Panel oben links, "FREE SPINS KAUFEN / $200,00". Es sitzt in einer **kleinen
  Version desselben Goldornaments** wie der Hauptrahmen, mit Steinakzent. Es ist kein Button im
  UI-Sinn, sondern ein **Kartuschen-Objekt aus der Rahmenfamilie**.
- **Charakter:** Zeus rechts, ausserhalb des Rahmens, halb ueberlappend — er steht auf der
  Buehne, nicht im Bild.

**Die Klammer:** Gold `#E7C146`/`#C88E36`/`#7E5C24` taucht in Rahmen, Logo, Bonus-Buy-Kartusche,
allen fuenf Edelsteinfassungen und allen vier hohen Symbolen auf. Vier Bauteile, eine Metall-Palette.

---

## 2 — Sugar Rush 1000

Dateien: `sugar-rush-1000_aufnahme_basegame.mov` (154.805 s, avg 1777600/30963 = 57.4 fps),
`..._freispiele-lang.mov`, `..._super-bonuskauf-freispiele-multiplikator-spots.mov`.
Gemessen bei **PTS 25.0 s** (`sr_25.png`).

**Wichtig: Sugar Rush kehrt den Grund um.** Gates spielt helle Symbole auf schwarzer Buehne,
Sugar Rush spielt **dunklere Symbole auf heller Buehne**. Genau deshalb ist der Titel der beste
Beleg dafuer, was bei Pragmatic wirklich konstant ist — siehe "Die Invariante" unten.

### MEDIUM
**Gegossenes, lichtdurchlaessiges Gelee (Gummibaerchen-Masse) und glasierter Zuckerguss.**
[BEOBACHTET] Die Symbole imitieren **Subsurface Scattering**: Licht laeuft durch den Koerper,
die duennen Stellen (Ohren, Arme, Beine) leuchten heller als die dicken. Kein Zeichenmedium —
ein **Materialrender**. Der Rahmen ist Zuckerguss mit Streuseln, der Hintergrund eine gemalte
Bonbonlandschaft.

### LINIE
**Wieder keine — aber die Trennung laeuft anders als bei Gates.** [GEMESSEN]

Linke Silhouette des lila Gummibaeren, y=1010:

| x | 436 | 437 | **438** | **439** | **440** | 441 | 442 | 443 |
|---|---|---|---|---|---|---|---|---|
| Y | 174 | 173 | **159** | **135** | **129** | 133 | 135 | 131 |
| hex | `#D98EDA` | `#CD7FCC` | `#B567B4` | `#B958C3` | `#BD5CC7` | `#C957D3` | `#C553CF` | |

Feld Y=174 → Koerper Y=130 in **3 px**, ohne Zwischenverdunkelung. Der Koerper ist **dunkler**
als das Feld, nicht heller. Kein Strich.

Die Trennung leistet stattdessen ein **weicher Schlagschatten nach rechts unten**.
Rechte Kante, y=1010, x=500→545:
`144 151 157 164 167 169 166 153 140 130 126 126 125 123 | 108 103 96 95 95 96 98 99 98 99 99 100 102 106 113 126 142 153 164 170 171 172 173`
- x=505 `#F376EE` Y=169 → **Randglanz im Koerper** (das Gelee leuchtet an der Kante auf)
- x=514–515 `#A741B4`/`#A23CAF` Y 108/103 → Terminator des Koerpers
- x=516–530 `#844787` … `#804E88` Y **95–100** → **Schlagschatten auf dem Feld, ca. 14 px breit**
- ab x=534 zurueck auf Feld Y=173

Schatten Y=96 gegen Feld Y=173 = **Faktor 0.55**, Farbton bleibt im Violett des Feldes.
Das ist ein **Multiply-Schatten bei rund 45 % Deckung, weich, versetzt nach rechts unten** —
also **Schluessellicht von links oben**. (Gates: Licht von oben; hier von links oben.)

### SCHATTIERUNG
**Weicher Volumenverlauf mit Randaufhellung, praktisch keine harten Kanten.** [GEMESSEN]
Transekt quer durch den Baeren (425,1010)→(560,1010): Y-Spanne **87**, `max|step|` **24**,
`mean|step|` **3.24**, Stufen >12: nur **9**.

Zum Vergleich Gates-Sechseck: `mean|step|` 12.19, 27 Stufen. Sugar Rush ist also **viermal
weicher** — kein Facettenkoerper, sondern eine **runde, aufgeblasene Form mit Airbrush-Verlauf**.
Jedes Koerperteil traegt zusaetzlich ein kleines, scharf begrenztes **Spiegel-Highlight**
(hellstes Pixel `#FAB5FF`, Y=210) — das ist der einzige harte Wert im Symbol.

### PALETTE
Lila Gummibaer, Box (432,935,88,118): [GEMESSEN]

| hex | Anteil | Y | H | S | Rolle |
|---|---|---|---|---|---|
| `#E896F2` | 13.1% | 185.2 | 293.4 | 0.38 | Randaufhellung / Durchlicht |
| `#E268E8` | 19.8% | 155.2 | 297.2 | 0.55 | Oberlicht |
| `#D04BE0` | 34.9% | 131.6 | 293.9 | 0.67 | Koerper |
| `#BA43C5` | 18.8% | 117.8 | 295.1 | 0.66 | Kernschatten |
| `#84498A` |  3.7% |  97.8 | 294.8 | 0.47 | Tiefster Ton |

**Alle fuenf Toene liegen bei H = 293–304°.** Der Farbton wandert ueber die ganze Modellierung um
weniger als 11°. Tiefster Ton Y=98 — genau wie bei Gates (Y=96) endet der Schatten um Y≈95–100.
**Kein Symbolton geht unter Y≈95.** Zweiter Titel, gleiche Grenze.

Walzenfeld: `#C2E3FC` (Y=220, S=0.23) und `#B6CFFC` (Y=205, S=0.28) — blasses Himmelblau
mit Verlauf nach Lavendel. Aussenhintergrund: `#E9B4EB` (Y=202, S=0.23), `#F4DCF4` (Y=230, S=0.10),
Akzente `#E631C4` (S=0.79), `#19698B` (S=0.82), `#5DADDD`.

### TEXTUR
[GEMESSEN] Walzenfeld `hf_std=7.07` · Aussenhintergrund rechts `hf_std=5.23` ·
Aussenhintergrund links `hf_std=12.04` (dort stehen Bonbon-Objekte) · Rahmen-Zuckerguss
`hf_std=9.52` · Bonus-Buy `hf_std=9.99` · **Logo `hf_std=21.52`**.

Wieder **kein Korn**. Der einzige Ausreisser ist das Logo, und der kommt allein von dessen
harten Konturen (siehe unten), nicht von Materialrauschen.

### LICHTMODELL
- **Richtung:** Schluessellicht **links oben** — belegt durch den Schlagschatten, der bei jedem
  Symbol nach **rechts unten** faellt (Gummibaer x=516–530; die orange Bonbonscheibe bei
  y=600 wirft ihren Schatten ueber x≈1166–1182, Y 118–130 gegen Feld Y≈150).
- **Haerte:** **zwei Haerten gleichzeitig.** Der Schlagschatten ist weich (Kantenrampe ueber
  ~6 px). Das Spiegel-Highlight auf dem Koerper ist hart und klein.
- **Anzahl Quellen:** **drei.** (1) Schluessel links oben. (2) Ein Gegenlicht/Durchlicht, das die
  duennen Partien von hinten aufhellt — das ist der Gelee-Effekt. (3) Diffuse Himmelsaufhellung
  von oben (die Oberseiten aller Symbole sind heller).
- **Kontaktschatten:** anders als bei Gates **nicht schwarz**, sondern ein entsaettigter
  Multiply-Ton im Farbton des Feldes.

### LOGO — hier liegt der Bruch [GEMESSEN]
**Das Logo hat als einziges Bauteil eine echte Kontur, und zwar eine dreifache.**

Vertikal durch die Oberkante des "R" von RUSH, x=1905:

| y | 170–175 | **176–177** | 178 | **179–181** | 182–183 | 184 ff. |
|---|---|---|---|---|---|---|
| Inhalt | violetter Aussenschein | **weisse Keyline** | Uebergang | **schwarze Kontur** | Uebergang | Buchstabenkoerper |
| Y | 69→144 | **241, 240** | 110 | **17, 8, 8** | 107, 174 | 207 → 248 |
| hex | `#8F69DB`→`#BCACDC` | `#FAEAFF`, `#F4EEF5` | `#726C73` | `#150F14`, `#0C060B` | `#C4A1B9` | `#F5B8E2`→`#FCCDE6` |

Also von aussen nach innen: **violetter Schein (5 px) → weisse Keyline (2 px) → schwarze Kontur
(3 px, Y=8) → Koerper mit Verlauf Rosa→Weiss.**

Der "Sugar"-Schriftzug ist gleich gebaut, nur ohne Schwarz: violetter Schein `#9269E0` →
weisse Keyline `#FFEDFF`/`#F9F9F9` (Y 244/249, 2 px) → **dunkler Innenrand** `#783321` (Y=69,
~5 px) → Koerper `#FD9355` (Y=171).

**Das ist die wichtigste Einzelbeobachtung des Titels:** Pragmatic zieht **keine Kontur um
Symbole, aber eine schwere mehrlagige Kontur um das Logo.** Grund [VERMUTET]: das Logo muss auf
fremdem Grund bestehen (Lobby-Kachel, Werbung), das Symbol nur auf dem eigenen, kontrollierten
Walzenfeld.

### ZUSAMMENHANG RAHMEN / HINTERGRUND / LOGO / BONUS-BUY [BEOBACHTET]
- **Rahmen:** die Walzen sitzen in einem **Automatengehaeuse aus Suessigkeiten** — Oberkante
  ist eine Zuckergussleiste mit bunten Streuseln (Y-Median 224, S 0.184: sehr hell, sehr blass),
  Seiten sind Zuckerstangen.
- **Bonus-Buy:** eine **abgerundete Bonbonplakette** — magenta Aussenschale mit Rundfase,
  eingelassenes dunkelrotes Innenfeld mit Innenschatten, cremefarbene 3D-Lettern mit hartem
  Schlagschatten, **oben dieselbe Zuckerguss-Glasur mit Streuseln wie der Rahmen**. Zwei Stufen
  gestapelt ("FREE SPINS KAUFEN $200,00" / "FREE SUPER SPINS KAUFEN $1.000,00").
- **Hintergrund:** Bonbonlandschaft, gemalt, in ein helles Band gedrueckt (S-Median 0.32–0.34
  gegen Symbol-S 0.61).
- **Die Klammer ist hier nicht Gold, sondern die Materialfamilie "essbar":** Gelee (Symbole),
  Zuckerguss (Rahmen), Bonbonschale (Bonus-Buy), Bonbons (Hintergrund). Dasselbe Prinzip wie
  bei Gates, anderes Material.
- **Merke:** die Bonus-Buy-Karte ist aus dem Material des **Rahmens** gebaut, nicht aus dem der
  Symbole. Das gilt bei Gates (Goldornament) genauso wie hier (Zuckerguss).

---

## 3 — Sweet Bonanza 1000

Dateien: `sweet-bonanza-1000_aufnahme_basegame.mov` (70.348 s, avg 2431800/42199 = 57.6 fps),
`..._bonuskauf-freispiele.mov`, `..._super-bonuskauf-sensational-win.mov`.
Gemessen bei **PTS 15.0 s** (`sb_15.png`).

Der Extremfall: **Walzenfeld fast weiss** (Y-Median 220, S 0.215), Symbole voll gesaettigt
(S-Median 0.843). Groesster Abstand der sechs Titel.

### MEDIUM
**Airbrush-Illustration von Obst und Hartbonbon.** [BEOBACHTET] Keine Facetten wie bei Gates,
kein Gelee wie bei Sugar Rush — ein **weich modellierter, gemalter Volumenkoerper** mit
lackiger Oberflaeche. Auf dem Apfel sitzen gemalte Wassertropfen. Das Medium ist am ehesten
klassische Werbe-Illustration (Packungsgrafik), digital ausgefuehrt.

### LINIE
**Hier gibt es einen dunklen Saum — aber es ist keine Kontur, sondern Schattierung.**
Das ist der wichtigste Test des ganzen Dokuments, weil man den Unterschied messen kann.

Linke Silhouette des Apfels, y=700: [GEMESSEN]
`110 105 87 69 | 41 38 37 37 41 42 43 44 46 49 57 59 63 66 65 66 69 72 75 76 77 79 82 84 84 85 88 88 88`
hex ab x=1534: `#730A0B` `#700708` `#7B0007` `#7B0007` `#850106` `#860207` `#8D0104` `#8E0205`
`#990003` `#9D0307` `#B1060B` `#B3080D` `#BB0910` `#BE0C13` … `#CA1019`

Rechte Silhouette, y=700: `#7C0109`(38) `#7A0007`(37) `#6E0009`(33) `#71020C`(36) `#821B1E`(58)
`#B85154`(112) `#F1DEDE`(227) `#FFF3F3`(249 = Feld)

**Der Unterschied Kontur/Schattierung, quantifiziert:**

| | Verlauf ins Objekt hinein |
|---|---|
| **Kontur** (Sugar-Rush-Logo, schwarzer Strich) | Y 8, 8 → **107 → 174 → 207**: flaches Plateau, dann **Sprung ueber 3 px** |
| **Schattierung** (Sweet-Bonanza-Apfel) | Y 37, 37 → 41 → 42 → 43 → 44 → 46 → 49 → 57 → … → 91: **monotone Rampe ueber ~30 px** |

Ein Strich hat ein Plateau und eine harte Ausstiegsstufe. Ein Schattensaum hat kein Plateau und
laeuft ueber die zehnfache Strecke aus. **Der Apfel hat keinen Strich.** Der dunkle Rand ist der
Kernschatten an der Silhouette — gemalt, nicht gezogen.

**Und er ist nicht schwarz:** `#6E0009` hat H=357°, **S=1.00**. Es ist das Rot des Apfels bei
maximaler Saettigung und minimalem Wert.

### SCHATTIERUNG
**Reiner Airbrush-Verlauf, weichster der sechs Titel.** [GEMESSEN]
Transekt quer durch den Apfel (1530,700)→(1700,700): Y-Spanne 216, aber `mean|step|` nur **3.43**,
Stufen >12: **9** (und die liegen alle an der Silhouette bzw. am Glanzlicht).

Aufbau von aussen nach innen: Kernschatten am Rand → breiter Mittelton → grosses weiches
Glanzlicht oben links → zweites, schmaleres Glanzlicht rechts (Aufheller) → gemalte Tropfen als
Detail-Akzent.

### PALETTE
Apfel, Box (1545,630,140,140): [GEMESSEN]

| hex | Anteil | Y | H | S | Rolle |
|---|---|---|---|---|---|
| `#FCEBED` | 13.2% | 240.4 | 352.8 | 0.07 | Glanzlicht |
| `#ED7A7F` | 11.7% | 156.8 | 357.2 | 0.49 | Uebergang |
| `#E41E2B` | 40.3% |  90.6 | 356.0 | 0.87 | Koerper |
| `#900910` | 24.3% |  50.2 | 356.9 | 0.94 | Kernschatten |
| `#6E0009` | (Rand) |  33   | 357.0 | 1.00 | Silhouettensaum |
| `#09AB09` |  7.2% | 104.0 | 120.0 | 0.95 | Blatt |

**H bleibt ueber die gesamte Modellierung zwischen 352.8° und 357.2°** — eine Spanne von 4.4°.
Die Saettigung laeuft dabei von 0.07 (Glanz) auf 1.00 (Saum). **Das ist das Rezept:
Farbton einfrieren, Saettigung und Wert gegenlaeufig fahren.**

Walzenfeld: `#FDD2CE` (Y=222, S=0.18), `#F8F2D3` (Y=240, S=0.15), `#F4C7B3` (Y=210, S=0.27).
Aussenhintergrund: `#17C5FD` (S=0.91), `#3CDCFC` (S=0.76), `#189BF9` (S=0.90), `#DA6A4F` (S=0.64),
`#F6C7D9` (S=0.19).

### TEXTUR
[GEMESSEN] Walzenfeld `hf_std=4.01` · Hintergrund rechts aussen `3.78` · Bonus-Buy `13.77` ·
Logo `17.51` · Rahmenleiste `19.84`. **Kein Korn.**

**Der eigentliche Fund: das Walzenfeld ist ein durchscheinender Schleier ueber demselben
Hintergrund, nicht eine eigene Flaeche.** [GEMESSEN]

| Region | `hf_std` | Y-Median | S-Median |
|---|---|---|---|
| Bonbonlandschaft **ausserhalb** des Bretts (120,560,200,160) | **7.43** | 200 | — |
| Dieselbe Landschaft **innerhalb** des Bretts (860,480,200,160) | **2.42** | 224 | — |
| Bonbons aussen rechts (2000,300,170,170) | **6.40** | 194 | — |
| Himmelband innerhalb des Bretts (1150,300,170,170) | **2.33** | 206 | — |

Innen ist die Struktur um **Faktor 3 glatter** und gleichzeitig heller. Ein Gang quer ueber die
linke Brettkante bei y=300 zeigt es direkt: aussen `#ED6235` S=0.78, `#FFE713` S=0.93 →
innen `#D3EFFB` S=0.16, `#D2E9F9` S=0.16, `#C1EFFE` S=0.24.

**Pragmatic malt also keinen zweiten Hintergrund fuer das Brett. Es legt einen milchigen,
weichgezeichneten Schleier ueber den vorhandenen.** Das erzeugt automatisch genau dort
Kontrast- und Saettigungsreserve, wo die Symbole gelesen werden muessen.

### LICHTMODELL
- **Richtung:** Schluessellicht **links oben** (grosses Glanzlicht auf der oberen linken
  Apfelwange), plus ein deutlicher **Aufheller von rechts** (zweites Glanzlicht `#F1DEDE` bei
  x≈1674, direkt am rechten Rand).
- **Haerte:** weich. Das Hauptglanzlicht laeuft ueber ~40 px aus (`mean|step|` 3.43).
- **Anzahl Quellen:** **zwei plus Umgebungslicht.** Der Kernschatten liegt unten und aussen,
  nirgends faellt der Koerper ins Unlesbare.
- **Kontaktschatten:** vorhanden, weich, direkt unter dem Symbol.

### ZUSAMMENHANG RAHMEN / HINTERGRUND / LOGO / BONUS-BUY [BEOBACHTET]
- **Rahmen:** eine schmale, rot-weiss **gestreifte Zuckerstangen-Leiste** als Umrandung des
  Bretts, oben mit Zuckerguss und Streuseln. `hf_std=19.84` — der hoechste Wert im Bild, und
  zwar allein durch die Streifung, nicht durch Korn.
- **Hintergrund:** Bonbonlandschaft mit Eistueten, Lutschern, Zuckerwattewolken; aussen scharf und
  gesaettigt, innen geschleiert (siehe TEXTUR).
- **Logo:** "SWEET" bunt pro Buchstabe, "BONANZA" gelb-orange, "1000" gold — mit derselben
  mehrlagigen Kontur wie Sugar Rush (S-Median **0.956**, dunkelstes Pixel `#070D30` Y=15).
  Wieder gilt: **Kontur ja am Logo, nein am Symbol.**
- **Bonus-Buy:** zwei gestapelte Kartuschen ("KAUFEN FREE SPINS $200,00" / "KAUFEN SUPER FREE
  SPINS $1.000,00") plus ein Ante-Bet-Feld darunter. Gerundete Plaketten mit Aussenfase,
  eingelassenem Feld und 3D-Lettern — `hf_std=13.77`, S-Median 0.689. Sie gehoeren zur
  **Rahmen-/Gehaeusefamilie**, nicht zur Symbolfamilie. Dritter Titel, dieselbe Regel.

---

## 4 — Starlight Princess 1000

Dateien: `starlight-princess-1000_aufnahme_basegame.mov` (298 MB),
`..._bonuskauf-freispiele.mov`. Gemessen bei **PTS 25.0 s** (`sp_25.png`, Brett weitgehend leer —
ideal fuers Feld) und **PTS 60.0 s** (`sp_60.png`, Brett voll — ideal fuer Symbole).

Der Schwestertitel zu Gates of Olympus: **identische Symbol-Architektur (Stein in Goldfassung),
komplett anderer Anstrich.** Er ist der Beweis, dass Pragmatic ein *Skelett* wiederverwendet,
keinen Stil.

### MEDIUM
**Anime.** [BEOBACHTET] Und zwar konsequent: die Prinzessin rechts ist Manga-Figur
(grosse Augen, Cel-nahe Hautpartien, wehende Haarstraehnen), nicht halbrealistisch wie Zeus.
Die Symbole bleiben dagegen **gerenderter Schliffstein in poliertem Gold** — dasselbe Medium wie
bei Gates. Der Hintergrund ist gemalter Wolkenhimmel.

Damit fuehrt Starlight Princess **drei Medien** gleichzeitig: Anime (Figur), Render (Symbole/Rahmen),
Malerei (Himmel). Sie kollidieren nicht, weil sie **nach Ebene getrennt** sind — genau wie bei Gates.

### LINIE
**Keine.** [GEMESSEN] Linke Silhouette des blauen Steins, y=965:

| x | 402 | 403 | **404** | **405** | 406 | 407 | … | 414 | 415 | 416 | 417 | 418 | 419 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Y | 30 | 27 | **39** | **61** | 99 | 133 | | 78 | 68 | 99 | 173 | 211 | 218 |
| hex | `#092342` | `#06203F` | `#3E2400` | `#543A14` | `#B05000` | `#D47414` | | `#A13400` | `#952800` | `#A54D2B` | `#EF9775` | `#F4E32C` | `#FBEA33` |

Feld Y=30 → Material in **2 px**, ohne Verdunkelung davor. Innerhalb der Fassung: Aussenlippe
hell (`#D47414`, Y=133) → Kehle dunkel (`#952800`, Y=68) → Kronflaeche sehr hell
(`#FBEA33`, Y=218). Ein **Rundwulst mit Randlicht**, kein Strich.

### Der Fund dieses Titels: die Goldfassung ist ein Kontrastwerkzeug
Der blaue Stein sitzt auf einem **blauen** Feld. Stein `#0937CD` (H=226, S=0.95, Y=59),
Feld `#004291` (H=213, S=1.00, Y=55). **Farbton 13° auseinander, Helligkeit 4 Punkte, Saettigung
gleich** — der Stein waere fuer sich genommen unlesbar.

Lesbar wird er allein durch den Goldring: `#E1910D` (H=37.5, S=0.94, Y=154) und `#ECD730`
(H=53.5, S=0.80, Y=202). Gegen das Feld sind das **176° Farbtonabstand (exakt komplementaer)
und +100 bis +147 Luma**. [GEMESSEN]

**Deshalb steckt bei Pragmatic jedes Symbol in Gold.** Nicht als Schmuck, sondern damit die
Symbolfarbe frei waehlbar bleibt: der Ring liefert die Trennung, der Stein nur noch die Identitaet.
Das ist der wichtigste uebertragbare Trick des ganzen Studios.

### SCHATTIERUNG
**Facettiert wie Gates.** [GEMESSEN] Transekt (400,965)→(560,965): Y-Spanne 193,
`mean|step|` **9.30**, Stufen >12: **35**. Gleiche Familie wie Gates (12.19 / 27), weit weg von
Sugar Rush (3.24 / 9) und Sweet Bonanza (3.43 / 9).

Im Stein zusaetzlich eine **Sternenfeld-Textur**: feine weisse Punkte im Inneren, thematisch
passend, technisch ein Detail-Layer ueber der Facettierung.

### PALETTE
Blauer Stein mit Fassung, Box (405,900,150,150). **S-Median des ganzen Symbols = 0.983.**
Der gesaettigtste Titel der sechs. [GEMESSEN]

| hex | Anteil | Y | H | S | Rolle |
|---|---|---|---|---|---|
| `#B8D8F0` | 6.7% | 209.1 | 206.1 | 0.24 | Glanzlicht Stein |
| `#10A4EA` | 19.8% | 127.9 | 199.1 | 0.93 | Stein hell |
| `#0937CD` | 23.8% |  58.6 | 225.9 | 0.95 | Stein Koerper |
| `#042B50` | 26.6% |  35.9 | 209.1 | 0.95 | Stein Tiefe |
| `#ECD730` | 7.5% | 202.4 |  53.5 | 0.80 | Gold Glanz |
| `#E1910D` | 9.6% | 154.0 |  37.5 | 0.94 | Gold Koerper |
| `#76491A` | 6.1% |  81.1 |  30.6 | 0.78 | Gold Schatten |

Auch hier: dunkelster Steinton `#042B50` mit **S=0.95** — voll gesaettigt, nicht abgedunkelt
ins Neutrale.

**Walzenfeld** — reines Blau, voll gesaettigt, mathematisch glatt: [GEMESSEN, `sp_25.png`]
- k-Means: `#004291` (33.3%), `#003B89` (25.7%), `#002F78` (18.6%), `#012864` (21.2%) —
  **alle S = 0.99–1.00, H = 213–217°**
- Vertikal x=1300: Y 57 → 55 → 55 → 54 → 50 → 48 → 37 → 30 → 29 → 29 (nach unten dunkler)
- Horizontal y=600: Y 38 → 43 → 45 → 45 → 45 → 47 → 43 → 37 → 34 → 24 (Mitte hell, Raender dunkel)
- Sauberes Feld (1600,700,150,150): **Y-Spanne nur 11**, `hf_std` **0.34**

Ein **radialer Vignettenverlauf in einer einzigen vollgesaettigten Farbe.** Kein Muster, kein
Rauschen, keine zweite Farbe.

### TEXTUR
[GEMESSEN] Feld `hf_std=0.34` · Wolken links `13.26` · Wolken rechts `9.22` ·
Bonus-Buy `11.70` · Figur `14.65` · **Rahmen-Filigran `18.37`** · **Logo `22.17`**.
Kein Korn, wie ueberall bei Pragmatic. Die Spanne 0.34 → 22.17 ist reine Detaildichte-Staffelung.

### LICHTMODELL
- **Richtung:** von **oben**, leicht frontal — wie Gates, nicht wie Sugar Rush. Die Kronflaechen
  der Fassung oben sind Y=218, die Unterseite faellt in den Kontaktschatten (dunkelstes Pixel
  `#000513`, Y=5, am unteren Symbolrand bei Offset (+63,+130)).
- **Haerte:** hart am Stein (Facettenkanten), weich am Charakter.
- **Anzahl Quellen:** **drei.** Schluessel oben; ein kaltes Gegenlicht, das die Steinflanken
  blau aufhellt; und Eigenleuchten (die Sternpartikel, der Glow um die Figur).
- **Kontaktschatten:** dunkel und hart, wie bei Gates (`#000513`, Y=5).

### ZUSAMMENHANG RAHMEN / HINTERGRUND / LOGO / BONUS-BUY [BEOBACHTET]
- **Rahmen:** Gold-Filigran im Rokoko-Zuschnitt, mit Voluten und Perlstab. **S-Median 1.000**,
  Y-Median 80, `hf_std` 18.37 — dasselbe Metall wie die Symbolfassungen, nur reicher ornamentiert.
  Gleiche Konstruktion wie bei Gates: **Rahmen = Symbolfassung im Grossformat.**
- **Hintergrund:** Wolkenhimmel. Links violett-rosa (`#713C8F`, `#8E42B1`, `#3F2373`,
  S 0.58–0.70, Y 52–101), unten rechts hell und entsaettigt (`#C59B8F`, S 0.27, Y-Median 180).
  Der Himmel traegt einen Tag-Nacht-Verlauf von unten hell nach oben dunkel.
- **Logo:** "Starlight" in Blau-Rosa-Verlauf, "Princess" rosa, "1000" gold, dazu Kroenchen und
  Fluegel. S-Median 0.878, `hf_std` 22.17 — wieder der hoechste Texturwert im Bild, wieder wegen
  der mehrlagigen Kontur. **Symbol ohne Kontur, Logo mit.** Vierter Titel, dieselbe Trennung.
- **Bonus-Buy:** "FREE SPINS KAUFEN / $200" als **violette Plakette mit Goldrahmen** direkt
  ueber dem Ante-Bet-Feld. Der Goldrahmen der Plakette ist derselbe wie der Brettrahmen —
  wieder **Bonus-Buy aus dem Material des Rahmens**, nicht aus dem der Symbole.
- **Charakter:** Prinzessin rechts aussen, halb ueber den Rahmen ragend, mit Eigenglow.
  Gleiche Buehnen-Logik wie Zeus bei Gates.

---

## 5 — The Dog House Megaways 1000

Dateien: `..._aufnahme_intro-freispielwahl-basegame.mov`, `..._freispiele-lang.mov` (953 MB),
`..._spezialwette-bonus-freispiele-cutscene.mov`.
Gemessen bei **PTS 40.0 s** (`dh_40.png`, Basisspiel/Tag) und **PTS 90.0 s** (`dh_90.png`,
Freispiele/Nacht).

Der Titel ohne Edelsteine: die niedrigen Symbole sind **Spielkartenbuchstaben als aufgeblasene
Kunststoffkoerper**, die hohen sind **gemalte Möpse**.

### MEDIUM
**Glaenzender Spritzguss-Kunststoff (Buchstaben) und gemalte Cartoon-Tiere (Möpse),
in einem Bauwerk aus Holz.** [BEOBACHTET]
Kein Gold in diesem Titel — die Klammer ist hier **Holz + Bonbonplastik**. Der Rahmen ist keine
Ornamentleiste, sondern ein **echtes Objekt: eine Hundehuette** mit Dach, Pfosten, Nieten und
Rankpflanzen. Die Walzen sitzen buchstaeblich in einem Gebaeude.

### LINIE
**Keine — und hier laesst sich das Ersatzprinzip am saubersten zeigen.** [GEMESSEN]

Linke Silhouette des "Q", y=830 (`dh_90.png`):

| x | 586–590 | 591 | 592 | **593** | 594 | 595 | 596 | … |
|---|---|---|---|---|---|---|---|---|
| Y | 45–46 | 110 | 174 | **207** | 188 | 166 | 167 | → 213 (Koerperband) |
| hex | `#4A205A` | `#855B95` | `#D68DF0` | **`#FAB1FF`** | `#EE97FF` | `#D881EA` | `#E179FD` | |

Vom Feld (Y=46) auf den **Spitzenwert Y=207 in 3 px**, danach faellt es nach innen auf Y=166 ab
und steigt erst weiter innen wieder zum breiten Reflexband.

**Das ist eine Lichtkontur.** Ein 2–3 px schmaler Spiegelsaum, der der Silhouette folgt und
exakt die Rolle uebernimmt, die bei Nolimit die Tuschelinie hat. Gleiche Funktion (Trennung
vom Grund), umgekehrtes Vorzeichen (hell statt dunkel).

Derselbe Saum ist bei Gates messbar (Y 176 → **188** → 181 → 169 → 159) und bei Sugar Rush
(Y 169 an der Kante → 126 nach innen). **Vier Titel, dasselbe Bauteil.**

### SCHATTIERUNG
**Weich, wie Sugar Rush — nicht facettiert wie Gates.** [GEMESSEN]
Transekt (580,830)→(790,830): Y-Spanne 177, `mean|step|` **3.94**, Stufen >12: **19**
(die meisten davon an den Innenkanten des Buchstabenlochs).

Aufbau: Lichtkontur am Rand → grosses weiches Volumen → ein **breites horizontales Reflexband**
quer ueber die Mitte (wie auf einer Kunststoffoberflaeche) → das Buchstabenloch mit kraeftigem
Innenschatten (`#471654`, Y=44). Zusaetzlich **eingepraegte Pfotenabdruecke** als
Oberflaechenrelief — sichtbar als leichte Wertaufhellung, kein eigener Umriss.

### PALETTE
"Q", Box (600,745,175,185), `dh_90.png`: [GEMESSEN]

| hex | Anteil | Y | H | S | Rolle |
|---|---|---|---|---|---|
| `#FAB1FF` | (Rand) | 207 | 296 | 0.30 | Lichtkontur |
| `#F1A6FC` | 6.2% | 198.1 | 292.7 | 0.34 | Reflexband |
| `#DE73FD` | 32.3% | 162.9 | 286.5 | 0.54 | Koerper hell |
| `#D95AFD` | 24.7% | 146.7 | 286.6 | 0.64 | Koerper |
| `#AE3FFB` | 20.1% | 117.6 | 275.3 | 0.75 | Koerper Schatten |
| `#471654` |  8.7% |  43.9 | 287.1 | 0.73 | Innenloch |

H bleibt zwischen 275° und 297° — wieder eine Spanne unter 25°, wieder Saettigung gegenlaeufig
zum Wert (0.30 im Licht → 0.75 im Schatten).

Mops, Box (1400,300,150,150): `#F5D2A0` (Y=215, S=0.35), `#DB9C68` (Y=169, S=0.52),
`#A16A49` (Y=119, S=0.55), `#724025` (Y=76, S=0.68), `#3B200E` (Y=38, S=0.75), Halsband
`#B4190F` (S=0.92). **Alle Fellwerte liegen bei H = 20.9–35.3°** — ein einziger Farbton ueber
die ganze Modellierung, wieder mit steigender Saettigung im Schatten.

**Walzenfeld — zwei Modi, gleicher Wert:** [GEMESSEN, flachste 40×40-Kachel gesucht]
- Basisspiel (Tag): `#591E1A` / `#62221C`, Y **47–52**, std 0.91
- Freispiele (Nacht): `#481555`, Y **43.5**, std 0.73

Der Farbton springt von Braun (H≈4°) auf Violett (H≈288°), **die Helligkeit bleibt bei Y≈45**.
Das Feld wird umgefaerbt, nicht umgebaut — die Symbole muessen in beiden Modi gleich gut lesen.

### TEXTUR
[GEMESSEN, `dh_90.png`] Feld std **0.73** · Nachthimmel `hf_std=6.16` · Rahmen Holzpfosten `6.73` ·
Nachbarhaus/Garten `8.96` · Logo `11.63` · **Bonus-Buy-Karte `19.47`**.
Kein Korn. Die Holzmaserung des Rahmens ist gemalt (6.73), nicht als Rauschen aufgelegt.

### LICHTMODELL
- **Richtung:** **oben links.** Die Lichtkontur des "Q" sitzt links; die Möpse tragen einen
  warmen Randlichtsaum auf der linken Silhouette.
- **Haerte:** zwei Haerten — harte, schmale Spiegelkontur (2–3 px) auf weichem Volumenverlauf.
- **Anzahl Quellen:** **drei.** Schluessel oben links; ein warmes Randlicht, das die Symbole
  gegen das dunkle Feld absetzt; im Nachtmodus zusaetzlich **praktisches Szenenlicht** —
  die Laterne rechts, die Lichterkette am Dach, die leuchtenden Fenster. Diese Lichter sind
  gemalt, nicht gerechnet.
- **Kontaktschatten:** vorhanden, weich, unter jedem Symbol auf dem Holz-/Violettfeld.

### ZUSAMMENHANG RAHMEN / HINTERGRUND / LOGO / BONUS-BUY [BEOBACHTET]
- **Rahmen:** die Hundehuette selbst — rotes Schindeldach, senkrechte Holzpfosten mit
  Nietenkoepfen, berankt mit Bluetenzweigen. `hf_std` 6.73, Y-Median 51. **Der Rahmen ist ein
  Gegenstand aus der Erzaehlung, kein Zierrahmen.** Das ist der Unterschied zu Gates/Starlight,
  wo der Rahmen eine abstrakte Goldleiste ist.
- **Hintergrund:** Vorstadtgarten mit Nachbarhaus, Zaun, Gehweg, Laterne. Tag- und Nachtfassung.
  Nachthimmel Y-Median 60, Garten Y-Median 87 — **beide dunkler als das Walzenfeld ist hell**,
  sodass die Huette als beleuchtete Buehne vor dunklerer Umgebung steht.
- **Logo:** "The DOG HOU$E" auf einem **Holzschild**, das an den Dachbalken genagelt ist —
  mit sichtbaren Naegeln. Buchstaben mit mehrlagiger Kontur (S-Median 0.740, dunkelstes Pixel
  `#040001`, Y=1). Fuenfter Titel, wieder: **Kontur am Logo, keine am Symbol.**
- **Bonus-Buy:** "FEATURE KAUFEN / OPTIONEN" bzw. "SPEZIAL-EINSAETZE" als **rote und blaue
  Emailleschilder mit Knochen-Anhaenger**, die links an der Huettenwand haengen. S-Median 0.957,
  `hf_std` 19.47. Auch hier: **das Bonus-Buy-Bauteil gehoert zur Welt des Rahmens** (Schild am
  Gebaeude), nicht zur Symbolfamilie. Fuenfter Titel, dieselbe Regel.

---

## 6 — Zeus vs Hades: Gods of War

Dateien: acht Aufnahmen, u.a. `..._intro-volatilitaetswahl-olymp-basegame.mov` (40.357 s),
`..._olymp-freispiele.mov` (68.702 s), `..._hades-basegame.mov`, `..._moduswechsel-olymp-hades.mov`.
Gemessen bei **PTS 60.0 s** von `olymp-freispiele` (`zh_olfs.png`, Olymp-Modus) und
**PTS 30.0 s** von `olymp-basegame-lang` (`zh_ol_30.png`, Hades-Modus).

Der Titel mit **zwei kompletten Anstrichen im selben Spiel**. Damit ist er der beste Beleg dafuer,
welche Bauteile Pragmatic beim Moduswechsel anfasst — und welche nicht.

### MEDIUM
**Gemeisselter Stein und emailliertes Metall, auf gemaltem Himmel.** [BEOBACHTET]
Der Rahmen ist ein **Steinportal mit griechischem Maeander-Fries**, kein Gold. Die Symbole sind
**gefaste Buchstaben aus Metall/Stein mit Goldkante**, die hohen Symbole (Helm, Kelch, Phoenix,
Pegasus, Zeus, Hades) sind gemalt. Der Hintergrund ist Wolkenmalerei (Olymp) bzw.
Lava-Landschaft (Hades).

### LINIE
**Keine gezeichnete — dafuer die deutlichste Lichtkontur der sechs Titel.** [BEOBACHTET/GEMESSEN]
Jeder Buchstabe traegt eine **2–3 px schmale, leuchtend goldene Linie, die die komplette Kontur
nachzieht** — auf der Aussensilhouette *und* um das Innenloch. Sie ist ein **Fasengrat**, kein Strich:
sie folgt dem Licht, wird an der Unterseite dunkler und laeuft nicht gleichmaessig durch.

Rechte Aussenkante des "A", y=442: Y steigt 41 → 50 → 64 → 87 → 123 → 160 → 175 → 182 → **186**
(Goldgrat) und faellt dann nach innen auf 111 (Buchstabenflaeche) ab. Zum Feld hin laeuft sie
ueber ~9 px in `#101A56` (Y=30) aus — das ist der Aussenschein, nicht eine Kante.

Dazu ein **schwarzer Schlagschatten** nach rechts unten (`#0F1719`, Y=21; dunkelstes Pixel
`#070000`, Y=2) und ein **magentafarbener Eigenschein** hinter dem Symbol
(`#E828D0` Y=117 S=0.83, `#970970` Y=63 S=0.94).

### SCHATTIERUNG
**Fase plus Verlauf.** [GEMESSEN] Transekt (1015,400)→(1180,400): Y-Spanne 175,
`mean|step|` **4.65**, Stufen >12: **18**. Zwischen den weichen Titeln (Sugar Rush 3.24,
Sweet Bonanza 3.43) und den facettierten (Gates 12.19, Starlight 9.30) — passend zu einem
Koerper mit wenigen, klaren Fasenflaechen statt vieler Facetten.

### PALETTE
"A" mit Schein, Box (1020,340,150,160), Olymp-Modus: [GEMESSEN]

| hex | Anteil | Y | H | S | Rolle |
|---|---|---|---|---|---|
| `#171A4F` | 40.4% |  31.6 | 236.7 | 0.71 | Feld |
| `#AE5C20` | 15.2% | 109.4 |  25.4 | 0.82 | Buchstabenflaeche |
| `#E828D0` |  5.0% | 116.5 | 307.2 | 0.83 | Eigenschein hell |
| `#970970` |  8.4% |  63.1 | 316.6 | 0.94 | Eigenschein |
| `#4C1947` | 12.9% |  45.6 | 304.9 | 0.66 | Schein aussen |
| `#0F1719` | 12.7% |  20.7 | 190.8 | 0.41 | Schlagschatten |

**Walzenfeld — vollkommen flach.** [GEMESSEN, flachste 40×40-Kachel]
- Olymp: `#101A58`, Y **30.1**, **std = 0.00**
- Hades: `#330A63`, Y **32.4**, **std = 0.00**

Beim Olymp-Feld ist das woertlich zu nehmen: **std = 0.000, exakt eine Farbe ueber 40×40 px.**
Beim Hades-Feld ergibt die Nachmessung **std = 0.011** — praktisch, aber nicht mathematisch
flach. Kein Verlauf, keine Vignette, kein Rauschen. Gates und Starlight haben eine leichte
Vignette, dieser Titel praktisch keine.

> **Praezisierung nach Nachmessung.** Hier stand zuerst "exakt eine Farbe" fuer *beide* Modi.
> Fuer Hades stimmt das nicht ganz (0.011). Der einzige exakt flache Wert des ganzen Korpus
> ist das Zeus-Olymp-Feld.

### Was der Moduswechsel anfasst — und was nicht [GEMESSEN]

| Bauteil | Olymp | Hades | geaendert? |
|---|---|---|---|
| **Walzenfeld** | `#101A58` H=232 Y=30 | `#330A63` H=268 Y=32 | Farbton ja (+36°), **Helligkeit nein** |
| **Steinrahmen** | `#7DA4C7` `#5181B6` `#305C90` `#07215F`, **H 208–230**, S 0.38–0.93 | `#4F6178` `#3A4A60` `#61768F` `#2A394C`, **H 213–214**, S 0.32–0.52 | **Farbton nein**, nur Saettigung runter |
| **Hintergrund** | Wolken `#F2B55C` `#D97A4C` `#B65145` `#823544`, S 0.46–0.65, `hf_std` **1.14 / 1.30** | Lava `#D40359` `#9A0833` `#600921`, **S 0.91–0.99**, `hf_std` 15.80 / 5.40 | **komplett getauscht** |
| **Symbole** | dieselben | dieselben | nein |
| **Logo** | dasselbe | dasselbe | nein |

**Der Rahmen haelt seinen Farbton bei H≈213° durch beide Modi; nur die Saettigung faellt von
0.93 auf 0.52.** Getauscht wird der Hintergrund, umgefaerbt wird das Feld — und zwar bei
**gleichbleibender Helligkeit (Y 30 → 32)**, damit die Symbole in beiden Modi identisch lesen.
Das ist dieselbe Mechanik wie bei Dog House (Y 47 → 43.5 bei Farbtonsprung Braun → Violett).

### TEXTUR
[GEMESSEN] Olymp-Wolken `hf_std` **1.14** und **1.30** — nach Gates (0.49) die glattesten
Hintergruende des Korpus. Hades-Lava 15.80 / 5.40 (Inhalt, kein Korn). Steinrahmen 13.47 (Olymp)
bzw. 10.39 (Hades) — die Maeander-Gravur, gemalt. Logo 17.58. Bonus-Buy **20.31**.
**Kein Korn, sechster Titel in Folge.**

### LICHTMODELL
- **Richtung:** **oben links** — der Goldgrat sitzt oben und links, der Schlagschatten faellt
  nach rechts unten.
- **Haerte:** hart. Der Goldgrat ist 2–3 px, der Schlagschatten hat eine klare Kante.
- **Anzahl Quellen:** **drei bis vier.** Schluessel oben links; der Eigenschein hinter jedem
  Symbol (magenta im Olymp, orange im Hades); im Hades-Modus zusaetzlich **Lavalicht von unten**,
  das die Steinsaeulen von unten anleuchtet — der einzige Titel des Korpus mit Unterlicht.
- **Kontaktschatten:** schwarz und hart (`#070000`, Y=2).

### ZUSAMMENHANG RAHMEN / HINTERGRUND / LOGO / BONUS-BUY [BEOBACHTET]
- **Rahmen:** Steinportal mit umlaufendem Maeander-Fries, Eckrosetten und einem Schlussstein
  oben (Blitz-Emblem im Olymp, Hades-Helm im Hades). Wieder gilt: **das Material des Rahmens
  ist auch das Material der Symbolfassungen** — hier Stein und Metall statt Gold.
- **Hintergrund:** Olymp = Sonnenuntergangswolken, sehr glatt, mittlere Saettigung.
  Hades = Lavahoehle mit Stufen, Ketten, gluehenden Spalten, voll gesaettigt.
- **Logo:** "ZEUS" in blauem Eis-Verlauf, "HADES" in Feuer-Orange, "GODS OF WAR" auf einer
  Steintafel mit Blitz — beides mit mehrlagiger Kontur (S-Median 0.627, dunkelstes Pixel
  `#090000` Y=3). **Sechster Titel, sechste Bestaetigung: Logo mit Kontur, Symbol ohne.**
- **Bonus-Buy:** "FREE SPINS KAUFEN" als **Steintafel mit Goldrahmen** oben links, darunter das
  Volatilitaets-Banner ("VOLATILITAET WAEHLEN — HOCH / SEHR HOCH", Olympus- und Hades-Emblem)
  als **haengende Stoffstandarte**. S-Median 0.952 bzw. 1.000, `hf_std` 20.31 / 15.82.
  Beide gehoeren zur **Architektur des Rahmens**, nicht zur Symbolfamilie. Sechster Titel,
  dieselbe Regel.

---

## Die Invariante — was ueber alle sechs Titel konstant ist

### Feld gegen Symbol, gemessen

Feldwert = flachste 40×40-Kachel im Brett (automatisch gesucht, nicht per Auge gewaehlt).
Symbolwert = Median ueber die Symbolbox. [GEMESSEN]

| Titel | Feld hex | Feld Y | Feld S | Feld std | Symbol Y | Symbol S | ΔY |
|---|---|---|---|---|---|---|---|
| Gates of Olympus | `#2E1224` | 28.1 | 0.62 | 0.34 | 178.0 | 0.71 | **+150** |
| Starlight Princess | `#002452` | 30.5 | 1.00 | 0.59 | 84.1 | 0.98 | +54 |
| Zeus vs Hades (Olymp) | `#101A58` | 30.1 | 0.82 | **0.00** | — | 0.77 | — |
| Zeus vs Hades (Hades) | `#330A63` | 32.4 | 0.90 | **0.01** | — | 0.91 | — |
| Dog House (Freispiele) | `#491555` | 43.5 | 0.75 | 0.73 | 148.4 | 0.64 | +105 |
| Dog House (Basisspiel) | `#591E1A` | 47.2 | 0.71 | 0.91 | — | — | — |
| Sugar Rush | `#D9EDFF` | 233.1 | 0.15 | 0.43 | 136.5 | 0.61 | −97 |
| Sweet Bonanza | `#FEF6FD` | 249.2 | 0.03 | **0.16** | 91.4 | 0.90 | **−158** |

*Die Spalte "Feld std" haengt vom Suchraster ab (Kachelgroesse, Schrittweite, Suchbereich):
eine Nachmessung mit 20-px-Schritt ergab Gates 0.56, Starlight 0.41, Sweet Bonanza 0.16,
Zeus-Hades 0.01, Zeus-Olymp 0.000. Die belastbare Aussage ist nicht der Einzelwert, sondern
dass **alle sechs Titel unter 1.0 liegen** — Feldflaechen sind bei Pragmatic ausnahmslos glatt.
Farbe, Y und S der Kachel sind dagegen rasterunabhaengig reproduzierbar.*

**Zwei Lager, kein Mittelweg:**
- **Dunkles Feld: Y = 28…47.** Fuenf von sechs Titeln. Die Spanne ueber vier voellig
  verschiedene Spiele betraegt 19 Luma-Punkte.
- **Helles Feld: Y = 233…249.** Zwei Titel.

Es gibt **kein Spiel mit einem mittelhellen Feld** (Y 80–200). Das Feld ist entweder fast schwarz
oder fast weiss. So bleibt in einer Richtung die volle Kontrastreserve fuer die Symbole frei.

### Die Silhouetten-Regel, gemessen

| Titel | Feld Y | Wert am aeussersten Symbolrand | Δ | Richtung |
|---|---|---|---|---|
| Gates of Olympus | 2 | **188** (`#EABE41`) | +186 | hell |
| Starlight Princess | 30 | **218** (`#FBEA33`) | +188 | hell |
| Dog House | 46 | **207** (`#FAB1FF`) | +161 | hell |
| Zeus vs Hades | 30 | **186** (Goldgrat) | +156 | hell |
| Sugar Rush | 173 | **169** Rand / **96** Schlagschatten | −77 | dunkel (ueber Schatten) |
| Sweet Bonanza | 249 | **33** (`#6E0009`) | −216 | dunkel |

> **Auf dunklem Grund liegt der hellste Wert des Symbols auf seinem Umriss.
> Auf hellem Grund der dunkelste. Der Abstand zum Feld betraegt 150–220 Luma.**

Das ist die Regel, die die Outline ersetzt. Sie ist der Grund, warum Pragmatic-Assets
"geschnitten" wirken, ohne gezeichnet zu sein.

### Die Rolle des Metallrings

Wenn Symbolfarbe und Feldfarbe kollidieren, loest Pragmatic das **nicht** ueber die Symbolfarbe,
sondern ueber einen **umlaufenden Metallring**. Beleg Starlight Princess: [GEMESSEN]
- Stein `#0937CD` H=226 S=0.95 Y=59 gegen Feld `#004291` H=213 S=1.00 Y=55
  → 13° Farbton, 4 Luma, 0.05 Saettigung Unterschied. **Unlesbar.**
- Goldring `#E1910D` H=37.5 S=0.94 Y=154 gegen dasselbe Feld
  → **176° Farbton (komplementaer), +99 Luma. Sofort lesbar.**

Deshalb steckt bei Gates und Starlight *jedes* Symbol in Gold, bei Zeus in Metall/Stein.
Der Ring uebernimmt die Trennung, die Fuellfarbe traegt nur noch die Identitaet — und darf
deshalb frei gewaehlt werden. **Das ist der wichtigste uebertragbare Kniff des Studios.**

### Kontur oder Schattierung — der Test

Beide sehen aus wie ein dunkler Saum. Sie sind messbar verschieden: [GEMESSEN]

| | Profil von der Kante nach innen | Diagnose |
|---|---|---|
| Sugar-Rush-**Logo** | 8, 8 → 107 → 174 → 207 | flaches Plateau, Ausstieg in **3 px** → **Kontur** |
| Sweet-Bonanza-**Apfel** | 37, 37, 41, 42, 43, 44, 46, 49, 57, 59, 63, 66, … 91 | kein Plateau, Rampe ueber **~30 px** → **Schattierung** |

Faustregel: **Plateau + Sprung = Strich. Monotone Rampe ueber mehr als 20 px = Licht.**
Beim Nachbauen ist das der Unterschied zwischen "sieht nach Pragmatic aus" und "sieht nach
Malbuch aus".

### Schattierungshaerte — die Titel sortieren sich in zwei Gruppen

Mittlere Schrittgroesse und Zahl der Stufen ueber 12 Luma entlang eines Transekts durch den
Symbolkoerper: [GEMESSEN]

| Titel | mittlerer Schritt | Stufen >12 | Koerpertyp |
|---|---|---|---|
| Gates of Olympus | **12.19** | 27 | facettierter Schliffstein |
| Starlight Princess | **9.30** | 35 | facettierter Schliffstein |
| Zeus vs Hades | 4.65 | 18 | gefaster Block |
| Dog House | 3.94 | 19 | aufgeblasener Kunststoff |
| Sweet Bonanza | 3.43 | 9 | Airbrush-Volumen |
| Sugar Rush | **3.24** | 9 | Gelee-Volumen |

Zwei Bauarten: **Polyeder** (harte Wertspruenge an Facettenkanten, weiche Flaechen dazwischen)
und **Rundkoerper** (durchgehend weicher Verlauf, ein hartes Glanzlicht obendrauf).
Ein Prompt muss sich fuer eine der beiden entscheiden — die Mischung gibt es bei Pragmatic nicht.

### Textur — die vollstaendige Tabelle

`hf_std` = Reststreuung nach 5×5-Boxblur. [GEMESSEN]

| Ebene | Spanne ueber alle sechs Titel |
|---|---|
| Walzenfeld (flachste Kachel) | **0.00 – 0.91** |
| Ferner Hintergrund | **0.49 – 1.30** (Gates-Himmel, Zeus-Olymp-Wolken) |
| Naher Hintergrund / Objekte | 3.78 – 13.26 |
| Charakter | 11.97 – 14.65 |
| Rahmen | 6.73 – 18.37 |
| Bonus-Buy-Karte | 9.99 – 20.31 |
| **Logo** | **11.63 – 22.17** (in fuenf von sechs Titeln der hoechste Wert im Bild) |

**Kein einziger Wert ueber 23** — allerdings gilt das fuer *diese von Hand gewaehlten Regionen*.
Ueber ein blindes Kachelraster gelegt erreichen auch Pragmatic-Bilder Spitzen um 37–43, und
zwar ueberall dort, wo eine Kachel auf einer harten Symbolkante sitzt. Das ist Kantenenergie,
kein Material.

> **Korrektur.** Hier stand zuerst der Zusatz, Punk Rocker lebe von Siebdruck-Korn und Bushido
> von Pinselstruktur. Mit derselben Metrik nachgemessen stimmt das **nicht**: Nolimits Mediane
> liegen bei 2.96–7.43, Pragmatics bei 4.52–10.48 — Nolimit ist eher glatter. Korn trennt die
> beiden Studios nicht. Siehe den Abschnitt "Pragmatic gegen Nolimit".

Richtig bleibt: bei Pragmatic ist **jede** Flaeche rechnerisch sauber, und der Anstieg von 0.00
auf 22 innerhalb der Ebenen-Staffelung ist **Detaildichte, nicht Material**.

Die Staffelung selbst ist das Werkzeug: **fern = glatt und kontrastarm, nah = detailliert und
kontrastreich.** Bei Gates liegt der Himmel bei Y-Spanne 50 und `hf_std` 0.49, das Symbol daneben
bei Y-Spanne 253 und S 0.70.

### Wie das Brett vom Hintergrund getrennt wird

Zwei Verfahren, beide gemessen:

1. **Milchiger Schleier ueber demselben Bild** (Sweet Bonanza). Dieselbe Landschaft aussen
   `hf_std` 7.43 / Y 200 → innen `hf_std` 2.42 / Y 224. Faktor 3 glatter und heller.
   Quer ueber die Brettkante bei y=300: aussen `#ED6235` S=0.78 → innen `#D3EFFB` S=0.16.
2. **Eigene Volltonflaeche** (Gates, Starlight, Dog House, Zeus). Ein dunkler Ton mit leichter
   Vignette (Gates Y 24–55, Starlight Y 24–57) oder voellig flach (Zeus, std 0.00).

Wer ein Vier-Teile-Paket promptet, muss sich fuer eines der beiden entscheiden — sie vertragen
sich nicht.

### Modusumschaltung: was angefasst wird

Zwei Titel wechseln im laufenden Spiel den Anstrich. Beide machen dasselbe: [GEMESSEN]

| | Feld-Farbton | Feld-Helligkeit | Rahmen | Hintergrund | Symbole |
|---|---|---|---|---|---|
| Dog House Tag→Nacht | H 4° → 288° | **Y 47 → 43.5** | gleich | getauscht | gleich |
| Zeus Olymp→Hades | H 232° → 268° | **Y 30 → 32** | Farbton gleich (H≈213°), S 0.93 → 0.52 | getauscht | gleich |

**Die Helligkeit des Feldes bleibt stehen, der Farbton dreht.** So lesen dieselben Symbol-PNGs
in beiden Modi gleich gut, ohne dass ein zweiter Satz gezeichnet werden muss.

---

## Pragmatic gegen Nolimit — mit identischer Metrik nachgemessen

*(Dieser Abschnitt ist nachtraeglich entstanden, weil der Auftrag ausdruecklich nach dem
technischen Unterschied zu Nolimit fragt. Alle Werte hier stammen aus **einem** Skript
(`tools/hf.py`), das auf beide Korpora gleich angewandt wurde. Das ist wichtig: `nolimit-b.md`
misst Hochfrequenz als `|Pixel − Gauss(1.6)|`, dieses Dokument als Reststreuung nach 5×5-Boxblur.
Die beiden Zahlen sind **nicht** vergleichbar, und der frueher hier stehende Vergleich war
deshalb ungedeckt.)*

### Korrektur: Korn trennt die beiden Studios NICHT

`hf_std` ueber ein Raster aus 40×40-Kacheln, ganzes Bild, keine Handauswahl der Regionen:
[GEMESSEN]

| Gruppe | min | p10 | Median | p90 | max |
|---|---|---|---|---|---|
| Pragmatic Gates | 0.00 | 0.67 | **9.85** | 20.58 | 42.79 |
| Pragmatic Starlight | 0.00 | 0.49 | **10.48** | 20.98 | 38.55 |
| Pragmatic Sugar Rush | 0.12 | 2.26 | 6.69 | 15.53 | 42.87 |
| Pragmatic Dog House | 0.32 | 1.06 | 5.81 | 14.24 | 43.02 |
| Pragmatic Zeus vs Hades | 0.00 | 0.83 | 5.65 | 17.91 | 39.73 |
| Pragmatic Sweet Bonanza | 0.00 | 0.66 | 4.52 | 14.39 | 37.19 |
| Nolimit Punk Rocker | 0.02 | 1.32 | **7.43** | 19.19 | 52.42 |
| Nolimit Mental | 0.34 | 1.14 | 7.12 | 18.06 | 48.51 |
| Nolimit Tombstone | 0.00 | 0.31 | 3.53 | 12.25 | 59.04 |
| Nolimit True Grit | 0.00 | 0.86 | 3.18 | 11.82 | 46.99 |
| Nolimit Bushido | 0.19 | 0.65 | **2.96** | 10.23 | 49.62 |
| Paperclip Motor Ways | 0.00 | 0.24 | 2.04 | 18.28 | 51.94 |

**Die Verteilungen ueberlappen vollstaendig.** Pragmatics Median liegt bei 4.5–10.5,
Nolimits bei 3.0–7.4 — Nolimit ist im Median sogar **glatter**, nicht koerniger. Und die
Maxima sind bei Nolimit durchweg **hoeher** (47–59 gegen 37–43), weil harte Striche und
Textkanten mehr Hochfrequenz erzeugen als jedes Korn.

> **Damit ist die frueher hier vertretene These widerlegt.** "Pragmatic ist glatt, Nolimit ist
> koernig" laesst sich mit dieser Metrik nicht halten. Auch `nolimit-b.md` sagt an mehreren
> Stellen ausdruecklich "kein globales Korn", "kein Filmkorn", "Bushidos Hintergrund praktisch
> rauschfrei". Der Unterschied liegt woanders.
>
> Die Aussage **"Pragmatic hat kein Korn"** bleibt fuer sich genommen richtig. Falsch war nur
> der Umkehrschluss, Nolimit habe welches.

### Was die beiden wirklich trennt — drei gemessene Punkte

#### 1. Pragmatics Feld ist nie schwarz und nie neutral

Flachste 40×40-Kachel im Brettbereich, automatisch gesucht: [GEMESSEN]

| Studio | Titel | Feld | Y | S |
|---|---|---|---|---|
| Pragmatic | Gates of Olympus | `#2C1122` | 27.8 | 0.60 |
| Pragmatic | Starlight Princess | `#002349` | 29.4 | **1.00** |
| Pragmatic | Zeus (Olymp) | `#101A58` | 30.1 | 0.82 |
| Pragmatic | Zeus (Hades) | `#330A62` | 32.4 | 0.90 |
| Pragmatic | Dog House | `#481555` | 43.6 | 0.75 |
| Nolimit | Bushido | `#140603` | **10.1** | 0.81 |
| Nolimit | True Grit | `#0F0A0E` | **12.2** | 0.32 |
| Nolimit | Tombstone | `#000000` | **0.0** | **0.00** |
| Nolimit | Mental | `#000000` | **0.3** | — |

**Pragmatic: fuenf von fuenf dunklen Feldern liegen bei Y 27.8–43.6 und S 0.60–1.00.
Kein einziges geht ins Schwarze, keines ins Neutrale.**
Nolimit hat absolutes Schwarz im Repertoire und benutzt es als Flaeche.

Gegenprobe ueber die Flaeche statt ueber eine Kachel — Anteil der Pixel unter Y=5 im
Brettbereich: [GEMESSEN]

| Mental | True Grit | Zeus (Hades) | Tombstone | Punk Rocker | Gates | Starlight | Dog House |
|---|---|---|---|---|---|---|---|
| **37.13 %** | **7.65 %** | 1.91 % | 1.30 % | 0.92 % | 0.25 % | 0.24 % | 0.04 % |

Mental besteht zu ueber einem Drittel aus absolutem Schwarz. Kein Pragmatic-Titel kommt
ueber 2 %. Das ist derselbe Befund wie Messung 5 des Briefings (Outline nie unter Y=38) —
nur eine Ebene hoeher: **Pragmatic verbietet neutrales Schwarz nicht nur an der Kontur,
sondern auf der ganzen Flaeche.**

*Hinweis zur Sauberkeit: bei Tombstone und Mental steht in der Kachel-Tabelle rechnerisch
ein S-Wert, der bei Y≈0 numerisch bedeutungslos ist (S ist bei RGB≈0 nicht definiert).
Deshalb steht dort "—" bzw. 0.00.*

#### 2. Pragmatic polarisiert das Feld, Nolimit nicht

Pragmatic kennt nur zwei Feldhelligkeiten, Y≈30 oder Y≈240, nichts dazwischen (siehe
"Die Invariante"). Bushido stellt seine Symbole auf eine **Holztafel bei Y≈90** — genau in
dem Mittelband, das Pragmatic in keinem der sechs Titel benutzt. [GEMESSEN, `bushido_35.png`,
Zeile y=545: Holz Y = 96.9, 93.9, 90.5, 88.5]

Nolimit kann sich das leisten, weil es die Trennung mit einem Strich loest. Pragmatic hat
keinen Strich und braucht deshalb die Kontrastreserve, die nur ein polarisiertes Feld liefert.
**Die beiden Entscheidungen bedingen einander** — man kann nicht die eine uebernehmen und
die andere weglassen.

#### 3. Die Silhouette kippt die Richtung

Dasselbe Profil, beide Studios, von aussen nach innen: [GEMESSEN]

**Pragmatic, Gates of Olympus** (`goo_pay.png`, y=585) — Feld → Symbol:

| x | 819–821 | **822** | **823** | 824 | 825 | 826 | 827 |
|---|---|---|---|---|---|---|---|
| Y | 2.8 | **67.1** | **176.3** | **188.9** | 181.5 | 169.7 | 159.3 |

Feld Y=2.8 → in 2 px auf Y=188.9, **dann faellt es nach innen ab**. Der hoechste Wert des
ganzen Symbols liegt auf seinem Umriss.

**Nolimit, Bushido** (`bushido_35.png`, y=545) — Holztafel → goldenes "A":

| x | 736–739 | 740 | 741 | 742 | 743 | 744 | **745** | 746 | 747 | 752 |
|---|---|---|---|---|---|---|---|---|---|---|
| Y | 96.9→88.5 | 80.5 | 73.5 | 65.3 | 59.3 | 53.4 | **48.4** | 79.8 | 144.8 | 179.4 |
| hex | `#89574A` | | | | | | **`#46291E`** | | | `#E8AE45` |

Feld Y≈90 → **ueber 6 px hinunter auf Y=48.4** → dann hinauf ins Gold Y=179.4.
Der niedrigste Wert liegt auf dem Umriss.

> **Beide Studios legen den Extremwert auf die Silhouette. Pragmatic legt den Hoechstwert
> dorthin, Nolimit den Tiefstwert.** Gleiche Funktion, umgekehrtes Vorzeichen.

Und ein Punkt, in dem sie sich **einig** sind: Bushidos dunkler Saum ist `#46291E` —
H=16.5°, **S=0.57**. Ein warmes Braun, kein neutrales Schwarz. Genau wie Pragmatics tiefste
Toene. **Messung 5 des Briefings gilt fuer beide Studios**; sie unterscheiden sich in der
Richtung des Saums, nicht in seiner Farbigkeit.

### Die Kurzfassung

| | Pragmatic | Nolimit |
|---|---|---|
| Feldhelligkeit | polarisiert: Y≈30 **oder** Y≈240 | frei, inkl. Mittelband (Bushido Y≈90) |
| Feld neutral/schwarz? | **nie** (Y≥27.8, S≥0.60) | ja, als Flaeche (Mental 37 % unter Y=5) |
| Trennung Symbol/Grund | Extremwert auf der Silhouette, **hell** auf dunklem Grund | Strich bzw. Extremwert, **dunkel** |
| Korn | keins | **auch keins** — trennt nicht |
| Tiefster Objektton | farbig, S 0.47–1.00 | farbig, S≈0.57 (Bushido) — **gleich** |

---

## Konsequenzen fuer das Vier-Teile-Paket (Rahmen + Logo + Bonus-Buy + Hintergrund)

Direkt aus den Messungen, ohne Zusatzannahmen:

1. **Ein Material fuer Rahmen, Bonus-Buy und Logo festlegen, bevor irgendetwas generiert wird.**
   Gold, Zuckerguss, Holz, Stein — die Wahl entscheidet alle drei Teile gleichzeitig. Die
   Bonus-Buy-Karte ist in allen sechs Titeln **eine kleine Ausfuehrung des Rahmenmaterials**,
   nie ein Symbol-Objekt.
2. **Feldhelligkeit zuerst festlegen: Y≈30 oder Y≈240.** Nichts dazwischen. Alles Weitere
   (Lichtkontur oder Schattenkontur) haengt daran. **Und das dunkle Feld muss farbig sein:**
   Y nicht unter 28, S nicht unter 0.60 — also `#2C1122`, `#101A58`, `#481555`, niemals
   `#000000` oder ein neutrales Grau. Das ist der einzige Punkt, an dem sich Pragmatic
   messbar von Nolimit trennt; wer hier Schwarz einsetzt, landet optisch bei Nolimit.
3. **Keine Outline am Symbol prompten.** Stattdessen: "polierte Fasenkante, die das Licht faengt"
   bei dunklem Feld; "gesaettigter Kernschatten an der Silhouette" bei hellem Feld.
4. **Am Logo dagegen ausdruecklich Kontur verlangen:** weisse Keyline 2 px, dunkler Strich
   darunter, farbiger Aussenschein.
5. **Nie "flat solid fills" und nie "no gradients".** Die Titel haben 9–35 Wertstufen pro Symbol.
   Aber auch nie "grainy", "textured", "painterly brush" — `hf_std` bleibt ueberall unter 23.
6. **Schatten in der Objektfarbe, nicht in Schwarz.** Belegt an sechs Symbolen: S im tiefsten Ton
   0.47…1.00, H-Wanderung unter 25°.
7. **Wenn Symbolfarbe und Feldfarbe nah beieinander liegen: Metallring um das Symbol**, nicht
   Farbe aendern.

---

## Was NICHT gemessen wurde

- Animation, Timing, Sequenzen — Auftrag war Standbildmaterial.
- Die Alpha-Kanaele der Original-Assets. Alle Werte stammen aus dem **komprimierten
  H.264-Bildschirmvideo**; Farbwerte koennen um wenige Einheiten von den Quell-PNGs abweichen.
  Die Paytable-PNGs (Gates, verlustfrei) stimmen mit den Videowerten ueberein, daher gilt der
  Fehler als klein — er ist aber nicht null.
- Fruit Party, Gold Portals, Sky Bounty, Vampy Party liegen im selben Ordner und wurden
  **nicht** ausgewertet (nicht im Auftrag).
- Der Nolimit-Vergleich stuetzt sich auf je 2–3 Standbilder pro Titel, nicht auf den ganzen
  Korpus. Die Feld-Aussage (nie schwarz, nie neutral) ist dadurch fuer Pragmatic gut belegt
  (5 Titel, 5 Treffer); die Nolimit-Seite ist **stichprobenhaft** — Mental und True Grit
  benutzen Schwarz als Flaeche, Punk Rocker und Bushido nicht. "Nolimit benutzt Schwarz"
  heisst also: es steht im Repertoire, nicht: es steht in jedem Titel.
- Die Silhouetten-Gegenprobe wurde auf Nolimit-Seite an **einem** Symbol gemessen
  (Bushido, goldenes "A"). Fuer Pragmatic liegen sechs vor. Die Richtungsumkehr ist damit
  fuer Pragmatic belegt und fuer Nolimit **plausibel gemacht**, nicht bewiesen —
  `nolimit-a.md` stuetzt sie mit weiteren Profilen (True Grit 3 px, Konturkern Y=32.9).
- Der Olymp-**Basisspiel**-Modus von Zeus vs Hades: die Datei mit diesem Namen zeigt bei
  PTS 30 s den Hades-Anstrich. Die Olymp-Werte stammen aus `..._olymp-freispiele.mov` @ 60 s.
- Sugar Rush und Sweet Bonanza haben **keine** Charakterfigur neben dem Brett; die uebrigen vier
  haben eine. Ob das System oder Zufall ist, laesst sich an sechs Titeln nicht entscheiden.
