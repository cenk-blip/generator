# Kohäsion — woran das Auge sieht, dass Rahmen, Hintergrund, Logo und Bonus-Buy-Karte zusammengehören

Die Frage ist nicht "welcher Stil", sondern: **was macht vier getrennt erzeugte Assets zu einem Satz?**
Antwort vorab: nicht der Stil, nicht das Motiv, nicht die Outline-Stärke. Es sind fünf messbare
Größen, die *innerhalb* eines Titels über alle vier Assets hinweg identisch sind, und deren
Verletzung sofort auffällt.

Notation: **[GEMESSEN]** = Zahl aus einem echten Frame, Messweg genannt. **[BEOBACHTET]** = im
Frame sichtbar, nicht in Zahlen gefasst. **[VERMUTET]** = Schluss daraus.

---

## 0. Kurzfassung — die Rangliste

| # | Signal | Hebel | Einem Bildmodell vorschreibbar? |
|---|---|---|---|
| 1 | **Ein Schattenton für die ganze Szene** (eine Farbe, alle vier Assets) | groß | **Ja**, als RGB-Wert |
| 2 | **Ein Lichtton** (alle Glanzlichter laufen in denselben Ton aus) | groß | **Ja**, als RGB-Wert |
| 3 | **Genau zwei Farbfamilien** mit fester Rollenverteilung Objekt / Feld | groß | **Ja**, als zwei Hue-Bänder |
| 4 | **Hue-Rotation beim Auf-/Abdunkeln** (+17° … +40° Richtung Gelb) | groß | **Ja**, als Drei-Stopp-Rampe pro Material |
| 5 | **Ein Kantenrezept**, Bandfolge identisch auf allen vier | groß | **Ja**, als Bandfolge (nicht als Breite in %) |
| 6a | Lichtrichtung / Schattenversatz | mittel | Ja, als Uhrzeit |
| 6b | **Glanzanteil** — wie viel reines Weiß der Titel überhaupt zulässt | mittel | Ja, als Prozentband |
| 7 | **Materialzitat** — ein Material aus dem Rahmen taucht auf der Karte wieder auf | mittel | Ja, als Substantiv |
| 8 | Große innere Wertespanne im Objekt, flaches Feld | mittel | Halb (siehe §10) |
| 9 | Hintergrund = gleiches Medium, entsättigt und wertekomprimiert | mittel | Ja, als Sättigungsfaktor |
| 10 | Typografie Logo ↔ Kartenwerte | Feinschliff | Ja |
| 11 | Korn/Textur über allem | Feinschliff | Ja, aber schlecht kontrollierbar |

Im zweiten Durchgang (§15–§17, achter Titel **Wild Storm**) kommen zwei Signale dazu, die im
Cartoon-Register des Auftrags den größten Hebel überhaupt haben:

| # | Signal | Hebel | Vorschreibbar? |
|---|---|---|---|
| 5b | **Rahmen nie konturiert** (8/8) **, Logo immer** (7/7 geprüft) | **groß** | **Ja**, als Satz |
| 5c | **Kontur nur auf der Symbolebene**, nicht auf Rahmen/Hintergrund/Karte | **groß** | **Ja**, als Verbot |
| 5d | Konturbreite trägt das Licht: unten 2–3× oben | mittel | Ja, als Bandbreitenpaar |

Und eine Regel, die *keine* Gleichheit ist, sondern eine bewusste Ungleichheit:
**das Logo darf rund zehnmal so viel reines Weiß tragen wie die Symbole** (§7b, in fünf Titeln
gemessen, in einem sechsten mit Faktor 7–270 bestätigt, §15f). Wer alle vier Assets gleich
glänzend baut, trifft die Konvention ebenfalls nicht.

**Der eine Satz:** Ein Bild-Satz wirkt "aus einer Hand", wenn alle Objekte denselben Schattenton,
denselben Lichtton und dieselbe Hue-Rampe dazwischen benutzen. Alles andere darf variieren.

**Der eine Satz fürs Cartoon-Register:** Kontur gehört den Symbolen und dem Logo. Rahmen und
Hintergrund bekommen nie eine — sie werden über Material und Wert getrennt (§15b, §15e).

---

## 1. Methode

Frames einzeln gezogen, schnelles Seeking (`-ss` vor `-i`). Die Aufnahmen sind VFR — es wurde
ausschließlich über Zeitstempel gearbeitet, nie über Frame-Nummern.

```
ffmpeg -v error -ss <t> -i "<datei>" -frames:v 1 -y <out>.png
```

Ausgewertete Frames (alle unter `C:\Users\noski\Desktop\SLOT REF CORPUS\`):

| Kürzel | Datei | t |
|---|---|---|
| SUG | `pragmatic-08-08\sugar rush 1000\sugar-rush-1000_aufnahme_basegame.mov` | 45 s |
| SUG-b | `…\sugar-rush-1000_aufnahme_super-bonuskauf-freispiele-multiplikator-spots.mov` | 6 s |
| GOO | `pragmatic-08-08\gates of olympus 1000\gates-of-olympus-1000_aufnahme_basegame.mov` | 70 s |
| ZEU | `pragmatic-08-08\zeus vs hades gods of war\zeus-vs-hades_aufnahme_olymp-basegame-lang.mov` | 40 s |
| DOG | `pragmatic-08-08\the dog house megaways 1000\…_aufnahme_intro-freispielwahl-basegame.mov` | 60 s |
| BUS | `ways\bushido no limit part 1.mov` | 20 s |
| MOT | `ways\motor ways paperclip part 2.mp4` | 20 s (Standbild mit Symbolen) |
| PNK | `ways\punk rocker no limit.mp4` | 8 s und 25 s (25 s = Bonus-Buy-Panel offen) |
| WS-264 | `pay lines\wild storm\wild storm .mov` | 30 s (zweiter Durchgang, §15) |
| WS-0 | `pay lines\wild storm\Bildschirmfoto 2026-07-17 um 02.22.06.png` | **verlustfrei**, kein Frame-Zug nötig |

Renderbreite 2114 px (Nolimit/Paperclip/Wild Storm) bzw. 2194 px (Pragmatic). Alle Pixelangaben
beziehen sich auf diese Auflösung. WS-0 liegt bei 2126 px.

Messwerkzeuge: eigene Python-Skripte (PIL + numpy), abgelegt unter
`references\art\_evidence\tools\` samt allen Box-Definitionen als JSON, damit jede Zahl in diesem
Dokument nachgerechnet werden kann (Aufruf: `python <skript>.py <spec>.json`, Arbeitsverzeichnis
muss die extrahierten Frames unter `frames/` enthalten) —
`probe.py` (Zeilen-/Spalten-Scan, Crop, Statistik), `sig.py` (Material-Signatur),
`darktone.py` (dunkelstes/hellstes Dezil eines Assets), `light.py` (Specular-Schwerpunkt, Korn),
`shadow.py` (Schlagschatten-Richtung), `sepa.py` (Symbolkörper vs. Feld).
Aus dem zweiten Durchgang zusätzlich: `outline.py` (Konturbreite und -farbe über viele
Scanlinien), `outline2.py` (Konturbreite **getrennt nach Seite** — die Messung aus §15c),
`montage.py` (Kontaktbogen zur Box-Kontrolle). Specs: `spec_ws*.json`, `spec_grain.json`.

Bildbelege unter `references\art\_evidence\img\`:
`wildstorm_keyline_map.png` (Maske Y < 15 über das ganze Bild — der Beleg für §15b),
`wildstorm_symbol_K_zoom.png`, `wildstorm_tomato_edge_zoom.png`.

**Acht Titel, fünf Medien:**

* **Sugar Rush 1000** (Pragmatic) — durchscheinendes Gelee/Bonbon, Hochglanz
* **Gates of Olympus 1000** (Pragmatic) — geschliffenes Gold, harte Fase
* **Zeus vs Hades** (Pragmatic) — Stein + glühendes Metall
* **The Dog House Megaways 1000** (Pragmatic) — Holz + Gel-Buchstaben
* **Bushido Ways** (Nolimit) — gemalt, Pinsel, atmosphärisch
* **Motor Ways** (Paperclip) — flacher Vektor, Die-Cut-Sticker
* **Punk Rocker** (Nolimit) — Siebdruck/Zine, Tuschelinie
* **Wild Storm** (§15, zweiter Durchgang) — **Cartoon-Casual: schwere neutrale Kontur *und*
  satte Verlaufsschattierung.** Das ist das Register, das der Auftrag beschreibt, und der
  einzige Titel, der auch verlustfrei vorliegt.

Der zweite Durchgang (§15–§17) beantwortet damit die offenen Punkte des ersten: Korn ist
über den Codec-Boden kalibriert (§16), das Kantenrezept des Cartoon-Registers ist beziffert
(§15c), und die Kontur-Invarianten über alle acht Titel stehen in §15e.

---

## 2. Signal 1 — EIN Schattenton für die ganze Szene

**Der größte Hebel. Wenn nur eine Sache stimmen darf, dann diese.**

Messweg: pro Asset das dunkelste Dezil aller Pixel nehmen und dessen Mittelwert bilden
(`darktone.py`, Schwelle = 10. Perzentil der Luma innerhalb der Asset-Box).

### The Dog House Megaways 1000 — der sauberste Fall

| Asset | Box (x,y,w×h) | dunkelstes Dezil RGB | Hue | Sättigung |
|---|---|---|---|---|
| Feld (Walzenfenster, Holz) | 1130,252,165×77 | `87, 29, 23` | 4° | 70 |
| Symbol Q (violett) | 417,439,110×110 | `82, 27, 24` | 4° | 71 |
| Symbol Knochen (creme) | 878,516,175×77 | `83, 28, 23` | 4° | 70 |
| **Rahmen**, Pfosten links | 247,270,44×90 | `67, 32, 13` | 9° | 84 |
| **Rahmen**, Querbalken oben | 600,225,500×25 | `111, 20, 15` | 12° | 89 |
| Logo | 680,33,768×215 | `74, 17, 23` | 9° | 88 |
| Bonus-Buy-Karte | 33,384,241×160 | `135, 23, 29` | 8° | 87 |
| Hintergrund Dach/Wand | 1953,33,230×160 | `141, 30, 28` | 7° | 82 |

**[GEMESSEN]** Acht Assets, Hue-Spanne **4°–12°**, also 8 Grad Streuung auf einem 360-Grad-Kreis.
Der Grünkanal liegt bei allen acht zwischen 17 und 32. Ein violettes Symbol, ein cremefarbener
Knochen, ein Holzrahmen, ein Logo und eine rote Kaufkarte haben **denselben Schatten**.

Wichtig: die Sättigung des Schattens liegt bei **70–89**, nicht bei 0. Der Schatten ist ein
kräftiges Rotbraun, kein Grau und schon gar kein Schwarz.

### Alle sieben Titel, Schattenton der Gesamtszene

Messweg: Box über das gesamte Spielfeld (Rahmen + Walzen + Symbole), dunkelstes Dezil.

| Titel | Schatten-RGB | Hue | Sättigung | Luma-Median | Lichtton (hellstes 3 %) | Hue |
|---|---|---|---|---|---|---|
| Sugar Rush | `126, 31, 91` | 287° | 79 | 72 | `251, 249, 250` | – (weiß) |
| Gates of Olympus | `36, 11, 22` | 323° | 63 | 23 | `245, 233, 125` | 55° |
| Zeus vs Hades | `19, 1, 26` | 263° | 100 | 11 | `245, 202, 68` | 46° |
| Dog House | `75, 20, 24` | 5° | 79 | 40 | `251, 239, 176` | 49° |
| Bushido | `23, 11, 12` | zweigipflig | 58 | 15 | `253, 238, 172` | 58° |
| Motor Ways | `24, 24, 26` | – | **0** | 30 | `254, 254, 254` | – |
| Punk Rocker | `11, 10, 10` | – | **0** | 12 | `248, 233, 180` | 32° |

**[GEMESSEN]** Fünf von sieben Titeln haben einen **farbigen** Schatten mit Sättigung 58–100.
Nur die zwei grafischen Medien (flacher Vektor, Siebdruck) benutzen ein neutrales Dunkel — und
zwar deshalb, weil ihr Medium selbst schwarze Druckfarbe ist.

**[GEMESSEN]** Vier von sieben Titeln haben ihren hellsten Ton nicht bei Weiß, sondern bei einem
**warmen Creme** bei Hue 46°–58° (`245–253, 202–239, 68–176`). Weiß taucht nur dort auf, wo das
Material selbst weiß ist (Sugar-Rush-Zuckerguss, Motor-Ways-Stanzrand).

**Konsequenz für unsere Prompts:** Der bisherige Fehler war nicht nur "Outline auf Y=16"
(bekanntes Finding #5). Der Fehler ist, überhaupt einen *neutralen* Dunkelwert zu erzeugen. Wenn
Rahmen, Logo und Karte je einen eigenen Dunkelton bekommen — der eine graubraun, der andere
blauschwarz — bricht die Kohäsion, auch wenn Motiv und Palette sonst passen.

### Der Schlagschatten ist eine dritte Farbe — und auch die ist eine einzige

Sugar Rush, `shadow.py`, fünf verschiedene Symbole auf demselben Walzenfeld:

| Symbol | Schatten-RGB | Schatten-Luma | Feld-Luma | Abfall | Richtung (Uhr) | Versatz (% der Objektgröße) |
|---|---|---|---|---|---|---|
| Bär rot | `65, 55, 79` | 62 | 159 | 97 | 3.6 | 23 % |
| Lolli pink | `58, 56, 78` | 60 | 159 | 99 | 3.6 | 45 % |
| Stern grün | `43, 62, 65` | 57 | 159 | 102 | 3.4 | 40 % |
| Herz orange | `93, 68, 91` | 79 | 159 | 80 | 4.0 | 33 % |
| Bär violett | `37, 39, 64` | 42 | 159 | 117 | 3.8 | 57 % |

**[GEMESSEN]** Der Schlagschatten ist bei allen fünf ein kaltes dunkles Violett-Navy
(`37–93, 39–68, 64–91`) — **nicht** die abgedunkelte Objektfarbe. Ein roter Bär wirft keinen roten
Schatten, ein grüner Stern keinen grünen. Alle fünf werfen denselben Schatten, in derselben
Richtung (3.4–4.0 Uhr), mit demselben Abfall (80–117 Luma unter dem lokalen Feld).

**[VERMUTET]** Genau das erzeugt beim Betrachter die Lesart "die stehen alle im selben Raum".

---

## 3. Signal 2 — EIN Lichtton

Messweg: hellstes Dezil pro Asset (`darktone.py`).

### Gates of Olympus, Gold in vier Assets

| Ort des Golds | Körper RGB | Hue | Schatten-Ende | Hue | Licht-Ende | Hue |
|---|---|---|---|---|---|---|
| **Rahmen**, Eckwinkel | `207, 158, 38` | 43° | `116, 58, 10` | 27° | `253, 251, 120` | 59° |
| **Symbol**, Kelch | `212, 180, 66` | 47° | `101, 62, 33` | 23° | `252, 246, 198` | 54° |
| **Bonus-Buy-Karte**, Schnörkelleiste | `211, 142, 49` | 34° | `140, 57, 3` | 24° | `252, 230, 135` | 49° |
| **Symbol**, Sechseck-Edelstein | `169, 73, 9` | 24° | `134, 43, 4` | 18° | `253, 238, 25` | 57° |
| **Logo**, Lettern | `196, 97, 22` | 52° | `34, 10, 37` | 272° * | `254, 246, 30` | 58° |

\* das Logo hat zusätzlich einen violetten Keyline-Rand, daher der Ausreißer im Schatten-Hue.

**[GEMESSEN]** Der Lichtton aller fünf Gold-Vorkommen liegt bei Hue **49°–59°**, Blau-Kanal
25–198, Rot- und Grün-Kanal immer über 230. Ein und dasselbe Metall, an fünf völlig
verschiedenen Objekten — Rahmen, zwei Symbole, Kaufkarte, Logo —, endet immer in demselben
kühlen Gelbcreme.

Dieselbe Prüfung über alle Assets von Gates of Olympus (auch die nicht-goldenen):
Lichtton-Hue = 36°, 37°, 49°, 50°, 53°, 55°, 62° — **eine Spanne von 26 Grad über sieben Assets**.
Einzige Ausnahme: der Himmel (336°), der eine eigene Lichtquelle ist.

Zeus vs Hades: 44°, 46°, 48°, 58° (Symbole, Kaufkarte, Gesamtszene). Ausnahmen: der Steinrahmen
läuft ins Kaltblaue aus (212°) und der Logokern ist reinweiß (276° bei S ≈ 0) — beides Material,
das per Definition kein warmes Eigenlicht hat.
Dog House: 48°, 49°, 52°, 54°, 56°.
Bushido: 48°, 58°.

**[GEMESSEN]** In jedem farbigen Titel liegt der Lichtton in einem Band von rund **±10°** um
Hue 50°. Das ist warmes Creme, nicht Weiß.

**[VERMUTET]** Deshalb wirkt ein Asset mit reinweißen Glanzlichtern in einer Creme-Szene sofort
"aufgeklebt": es benutzt eine Lichtquelle, die die anderen drei nicht haben.

---

## 4. Signal 3 — genau zwei Farbfamilien, feste Rollenverteilung

Messweg: Hue-Histogramm in 12 Klassen zu je 30°, gezählt werden nur Pixel mit Sättigung > 25 und
Helligkeit > 15 (`sig.py`). "Konz." = Anteil der zwei stärksten Klassen.

### Gates of Olympus

| Asset | stärkste Hue-Klassen | Konz. |
|---|---|---|
| Rahmen | 30°: 70.6 %, 0°: 29.4 % | **100 %** |
| Symbol Sechseck | 30°: 71.7 %, 0°: 28.3 % | **99.9 %** |
| Boden (Hintergrund) | 0°: 62.8 %, 30°: 37.2 % | **100 %** |
| Logo | 30°: 42.0 %, 0°: 28.2 % | 70.2 % |
| Walzenfeld | 300°: 77.7 %, 330°: 9.9 % | 87.6 % |
| Himmel | 270°: 38.6 %, 330°: 30.9 % | 69.5 % |
| Bonus-Buy-Karte | 270°: 24.6 %, 30°: 22.9 %, 0°: 20.1 % | 47.5 % |

**[GEMESSEN]** Zwei Familien, keine dritte: **Gold {0°, 30°}** für alles, was ein *Gegenstand*
ist, und **Violett {270°–330°}** für alles, was *Feld* ist. Die Bonus-Buy-Karte ist die einzige,
die beide mischt — und genau das ist ihre Aufgabe: sie ist ein Gegenstand (Goldschnörkel), der auf
dem Feld liegt (violetter Stein).

### Dieselbe Zählung in den anderen Titeln

| Titel | Familie A (Gegenstände) | Familie B (Feld/Raum) |
|---|---|---|
| Gates of Olympus | Gold 0°/30° | Violett 270°–330° |
| Zeus vs Hades | Rotgold 0°/30°/330° | Kaltblau 210° (Stein) + 240° (Feld) |
| Dog House | Holz/Orange 0°/30° — **auch das Feld** | nur außerhalb: Himmel 210°, Gras 90° |
| Bushido | warmes Holz 0°/30° | kaltes Indigo 210° |
| Sugar Rush | Bonbon 300°/330°/0° | Kalt 180°–240° (Rahmen + Feld) |
| Motor Ways | Autolack 150°–180° | **achromatisch, S = 0** |
| Punk Rocker | Plakatfarben 30°/60°/120° | Beton/Tusche, S ≈ 0–40 |

**[GEMESSEN]** Motor Ways ist der Extremfall und der klarste Beweis: der Rahmen (Aluminium)
misst Sättigungs-Median **0.0**, die Hintergrundwand **0.0**, das Walzenfeld **8.5**, die
Logo-Schale **2.3**. Die gesamte Architektur des Spiels ist ein reines Grau, und nur die
Symbole tragen Farbe (Auto-Türkis `72, 148, 160`, S = 26).

**[VERMUTET]** Die Rollenverteilung ist wichtiger als die Farbwahl. Wer Rahmen, Logo und Karte
je in einer eigenen Leitfarbe erzeugt, hat drei Familien statt zwei — und drei Familien lesen
sich immer als "drei Zulieferer".

---

## 5. Signal 4 — Hue-Rotation beim Auf- und Abdunkeln

Ein Material ist nicht *eine* Farbe, sondern eine **Drei-Stopp-Rampe**, und die Rampe dreht.

Messweg: Zeilen- und Spalten-Scan quer über eine Objektkante (`probe.py scan`).

### Dog House, Buchstabe "K", Spaltenscan bei x = 1700

| y | RGB | Luma | Zone |
|---|---|---|---|
| 741 | `253, 169, 65` | 182 | Körper |
| 747 | `255, 186, 75` | 194 | innerer Glanzstreifen |
| 752 | `165, 66, 34` | 92 | **Fasenband unten** |
| 760 | `161, 52, 14` | 80 | Fasenband, dunkelste Stelle |
| 768 | `102, 38, 32` | 57 | Feld (dunkles Holz) |

**[GEMESSEN]** Körper `253,169,65` Hue 33°, Fase `165,66,34` Hue 13°, innerer Randglanz
`255, 238, 109` Hue 53°. Rampe **13° → 33° → 53°**, also **+40° Drehung Richtung Gelb beim
Aufhellen**. Die Fase liegt bei **44–50 % der Körper-Luma** (80–92 gegen 182) und ist **kein
Schwarz** — sie ist derselbe Orangeton, um rund die Hälfte abgedunkelt und um 20° Richtung Rot
gedreht. Das Fasenband ist 13 px hoch bei einer Versalhöhe von rund 150 px.

### Gates of Olympus, Gold
Rampe **23° → 37° → 55°**, Spanne **32°** (Mittel der vier Gold-Vorkommen aus der §3-Tabelle:
Schatten 27/23/24/18, Körper 43/47/34/24, Licht 59/54/49/57).

### Sugar Rush, rotes Gelee-Bärchen, Zeilenscan bei y = 340

| x | RGB | Luma | Zone |
|---|---|---|---|
| 507 | `255, 121, 114` | 160 | Glanzseite |
| 512 | `225, 3, 20` | 71 | Kern |
| 525 | `106, 25, 44` | 51 | Kantensaum |
| 528 | `30, 37, 61` | 38 | **Schlagschatten** |
| 536 | `186, 211, 254` | 208 | Walzenfeld |

**[GEMESSEN]** Rampe **346° → 355° → 3°**, Spanne **17°** — wieder Richtung Gelb beim Aufhellen.
Der Kantensaum ist die abgedunkelte Objektfarbe (Hue 346°, S 76). Der Schlagschatten daneben ist
etwas völlig anderes (Hue 225°, kalt) — die beiden dürfen nicht verwechselt werden.

### Regel

**[GEMESSEN, drei Materialien in drei Titeln]** Beim Aufhellen dreht der Farbton um **+17° bis
+40° Richtung Gelb**; beim Abdunkeln um denselben Betrag Richtung Rot. Der Betrag ist innerhalb
eines Titels über alle vier Assets gleich.

**[VERMUTET]** Wenn ein Bildmodell für Rahmen und Logo dieselbe Basisfarbe, aber unterschiedliche
Rampen erzeugt (eine dreht, die andere ist nur ein Helligkeitsregler), sieht man das sofort als
Materialbruch, obwohl beide "dieselbe Farbe" haben.

---

## 6. Signal 5 — ein Kantenrezept für alle vier

Hier ist das verbreitetste Missverständnis. **"Dicke Outline" ist nicht die Kohäsions-Größe.**
Gemessen an sieben Titeln gibt es drei völlig verschiedene Kantenrezepte, und der Zusammenhalt
entsteht daraus, dass *ein* Rezept konsequent auf alle vier Assets angewandt wird.

### Rezept A — gar keine Keyline (Sugar Rush, Dog House, Gates of Olympus)

Dog House "K", Zeilenscan bei y = 680 (linke Kante):

| x | RGB | Luma | Zone |
|---|---|---|---|
| 1668 | `96, 32, 26` | 51 | Feld |
| 1674 | `72, 27, 20` | 40 | **1 px Kontaktschatten** |
| 1677 | `255, 213, 106` | 213 | Randglanz beginnt |
| 1683 | `255, 240, 103` | 229 | Randglanz-Spitze |
| 1693 | `248, 192, 59` | 194 | Körper |

**[GEMESSEN]** Keine dunkle Keyline. Zwischen Feld und Objekt liegt **genau ein Pixel** dunkler
Kontaktschatten (Luma 40, also 11 unter dem Feld). Danach springt es direkt auf einen **Randglanz
von rund 13 px Breite** (x 1676–1690), dessen Spitze mit Luma 229 **+35 über dem Körper** (194)
liegt. Die Trennung entsteht durch Wert (Objektkörper 194 gegen Feld 51 = **143 Luma Abstand**),
nicht durch eine Linie.

Sugar Rush: dasselbe. Die Gummibärchen und Lollis haben **keinerlei Keyline**; sie sind vom
Walzenfeld getrennt durch 119 Luma Abstand (§10) plus den Schlagschatten aus §2.

### Rezept B — Die-Cut-Stanzrand in Weiß (Motor Ways)

Zeilenscans quer über den weißen Rand:

| Objekt | Objektbreite (Kante bis Kante gescannt) | Randbreite | Rand-RGB | Anteil |
|---|---|---|---|---|
| Symbol "Q" grün | x 1322 → 1442 = **121 px** | **7–8 px** | `255, 255, 255` | 6.4 % |
| Symbol "A" rot | x 1335 → 1448 = **114 px** | **7–9 px** | `255, 255, 255` | 7.0 % |
| Logo-Lockup | x 145 → 491 = **346 px** | **8 px** | `230, 230, 230` | **2.3 %** |

**[GEMESSEN]** Das Logo ist knapp **dreimal so breit** wie ein Symbol und hat trotzdem **denselben
Rand von 8 px**. Die Randbreite ist absolut konstant — 0.38 % der Renderbreite —, der Anteil an
der Objektgröße schwankt dagegen um den Faktor 3 (2.3 % … 7.0 %).

**Das widerlegt die naive Formel "Outline = X % der Objektgröße".** Ein Stanzrand ist eine
physische Schnittbreite, keine Proportion.

### Rezept C — mehrbandiger Schalen-Stack (Sugar Rush, nur für Schrift)

Zeilenscan durch das "S" von "Sugar", y = 130, plus Spaltenscan x = 1930:

| Band | Breite | RGB | Luma |
|---|---|---|---|
| äußere dunkle Keyline | 6 px | `52, 35, 112` | 49 |
| violette Schale | 7–23 px | `148, 107, 228` | 133 |
| weißer Ring | 4–5 px | `255, 250, 248` | 251 |
| dunkler Objektkontur-Saum | 3 px | `122, 60, 40` | 76 |
| Körper (Verlauf) | – | `255, 150, 60` … | – |

**[GEMESSEN]** Die dunkelste Stelle des gesamten Stacks ist `52, 35, 112`, **Luma 49, Hue 254°** —
also ein dunkles Violett, kein Schwarz. Ausnahme: die Zeile "RUSH" hat zusätzlich eine
**Haarlinie** von 1–2 px bei `11, 3, 10` (Luma 6), gemessen im Zeilenscan y = 210 bei x = 1898.
Die liegt aber *unter* einem 3 px breiten weißen Ring (x 1894–1896, bis `254, 245, 255`) — sie
liest sich als Naht, nicht als Kontur.

**[GEMESSEN, Konsequenz für Finding #5]** Absolut Schwarz ist nicht generell verboten. Verboten
ist es als *tragende Kontur*. Als 1–2-px-Naht unter einem weißen Ring auf einer Schriftzeile ist
es Standard bei Pragmatic.

### Und jetzt das Entscheidende: dasselbe Rezept auf der Kaufkarte

Sugar Rush, Wortmarke **"Super"** auf der Bonus-Buy-Karte (Zoom + Spaltenscan x = 190):
äußere violette Keyline 4 px → weiß 2 px → dunkel 2 px → weiß 3 px → Körper mit
Regenbogenverlauf pro Buchstabe.

**[GEMESSEN]** Identische Bandfolge wie im Hauptlogo, bei rund halber Größe und rund halber
Bandbreite. Die Kaufkarte **zitiert die Logo-Konstruktion wörtlich**.

### Zusammenfassung Kantenrezepte

| Titel | Symbole | Rahmen | Logo | Bonus-Buy |
|---|---|---|---|---|
| Sugar Rush | keine Keyline | keine Keyline | Schalen-Stack | Schalen-Stack (verkleinert) |
| Dog House | keine Keyline | keine Keyline | farbige Keyline | farbige Keyline |
| Gates of Olympus | keine Keyline | keine Keyline | Keyline + Schatten | keine |
| Motor Ways | 7–8 px weiß | keine (Guss) | 8 px weiß | 8 px weiß |
| Punk Rocker | Tuschelinie | gerissenes Papier | Tuschelinie | Tuschelinie |

**[BEOBACHTET]** Muster: Symbole und Rahmen tragen bei Pragmatic **nie** eine Keyline. Logo und
Bonus-Buy tragen **immer** eine. Wer Symbole mit dicker Outline und ein Logo ohne baut, dreht die
Konvention genau um.

---

## 7. Signal 6 — Lichtrichtung und Glanzanteil

### 7a Lichtrichtung

Messweg: Schwerpunkt aller Pixel mit min(R,G,B) ≥ 200 innerhalb der Objekt-Box, ausgedrückt als
Uhrzeit (12 = oben, 3 = rechts). `light.py light`.

| Titel | Asset | Uhr | Asset | Uhr | Asset | Uhr | Asset | Uhr |
|---|---|---|---|---|---|---|---|---|
| **Dog House** | Symbol K | 11.3 | Symbol A | 10.7 | Logo | 11.1 | Rahmenpfosten | 11.9 |
| | Symbol Q | 10.4 | Symbol 10 | 9.7 | Bonus-Buy | 9.9 | | |
| **Zeus** | Symbol Kelch | 9.7 | Symbol K | 11.0 | Symbol Helm | 10.4 | Bonus-Buy | 11.9 |
| **Sugar Rush** | Lolli | 9.9 | Stern | 11.5 | Logo "1000" | 10.8 | Rahmenrohr | 11.6 |

**[GEMESSEN]** Innerhalb eines Titels streut die Lichtrichtung über alle vier Assets um
**maximal 2.2 Stunden** und liegt immer im Bereich **9.7 bis 11.9 Uhr** — also oben links.

Die Sugar-Rush-Gelee-Symbole (Bär, Herz) fallen mit 6.9–7.0 Uhr heraus. **[BEOBACHTET]** Grund:
durchscheinendes Material. Ihr hellster Fleck ist kein Glanzlicht, sondern das innere Leuchten
des Bauchs. Der Schlagschatten dieser Symbole zeigt trotzdem sauber auf 3.4–4.0 Uhr (§2), also
Licht von 9.4–10.0 Uhr. Die Lichtrichtung ist konsistent, nur die Messung am Glanzfleck ist es
bei durchscheinenden Objekten nicht.

### 7b Glanzanteil — wie viel reines Weiß ein Titel überhaupt zulässt

Messweg: Anteil der Pixel mit **min(R,G,B) ≥ 225** (echtes, unbuntes Glanzweiß), pro Asset,
`sig.py`.

| Titel | Feld | Rahmen | Symbol A | Symbol B | **Logo** | Bonus-Buy | Hintergrund |
|---|---|---|---|---|---|---|---|
| Bushido | 0.00 | 0.00 | 0.00 | 0.00 | **0.00** | 0.00 | 0.00 |
| Gates of Olympus | 0.00 | 0.00 | 0.06 | 0.07 | **1.97** | 0.00 | 3.54 |
| Zeus vs Hades | 0.00 | 0.00 | 0.00 | 0.00 | **7.46** | 0.08 | 0.00 |
| Dog House | 0.21 | 0.18 | 0.01 | 6.12 * | **0.65** | 0.00 | 1.09 |
| Sugar Rush | 2.37 | 14.70 | 0.54 | 2.19 | **8.19** | 3.46 | 2.63 |
| Motor Ways | 0.00 | 10.05 | – | – | **8.00** | – | 7.80 |

\* der cremefarbene Knochen ist selbst fast weiß, das ist Eigenfarbe, kein Glanz.

**[GEMESSEN]** Zwei Befunde:

1. Der Glanzanteil ist eine **Titelkonstante**. Bushido enthält in keinem einzigen Asset ein
   einziges reinweißes Pixel. Gates of Olympus und Zeus halten Feld, Rahmen, Symbole und Karte
   alle unter **0.1 %**. Sugar Rush und Motor Ways liegen durchgehend im Bereich 2–15 %.
   Ein Asset, das aus diesem Band ausbricht, wirkt aus einem anderen Spiel.
2. **Das Logo darf mehr Weiß als die Symbole — um etwa eine Größenordnung.** In allen fünf
   messbaren Titeln: Gates 1.97 gegen 0.06, Zeus 7.46 gegen 0.00, Dog House 0.65 gegen 0.01,
   Sugar Rush 8.19 gegen 0.54, Motor Ways 8.00 gegen 0.00. Das ist eine Konvention, keine
   Nachlässigkeit — das Logo ist das einzige Element, das ein eigenes Eigenlicht haben darf.

**[BEOBACHTET]** Form und Anzahl der Glanzlichter, aus den Zooms:
Sugar Rush = ein großer weicher Streifen plus ein bis zwei kleine harte Punkte pro Objekt, immer
oben links; Gates of Olympus = ein harter Kantenglanz entlang der oberen Fasenlinie, kein
Flächenglanz; Dog House = ein durchgehender 13-px-Randglanz auf der Lichtkontur plus ein
Flächenglanz auf der oberen Hälfte; Bushido = gar keiner, nur Pinsel-Wertänderung.
**Ausschlaggebend ist nicht die Zahl, sondern dass sie über die vier Assets dieselbe ist.**

---

## 8. Signal 7 — das Materialzitat

Das ist der Effekt, den der Kunde mit "wie aus einer Hand" meint, und er ist kein Farbwert,
sondern eine Wiederholung.

**[BEOBACHTET, mit Bildbeleg aus den gezogenen Frames]**

* **Sugar Rush**: Die Oberkante des Rahmens ist ein tropfender Zuckerguss mit Streuseln. Die
  Bonus-Buy-Karte hat **denselben tropfenden Zuckerguss mit Streuseln** als oberen und unteren
  Rand — nur in Gelb statt Weiß. Die Seitenränder der Karte sind Zuckerstangen-Streifen, die
  seitlichen Rahmenrohre sind verchromtes Bonbonrohr mit Goldringen. Ein Material, zwei
  Geometrien.
* **Gates of Olympus**: Die Rahmenecke ist eine flach facettierte Goldblitz-Geometrie. Die
  Bonus-Buy-Karte trägt oben eine **Goldschnörkel-Volute mit exakt derselben Fase und demselben
  Lichtton** (§3). Der Kelch als Symbol ist wieder dasselbe Gold. Drei Objekte, ein Metall.
* **Zeus vs Hades**: Der Rahmen ist grauer Stein mit Mäanderband. Das Logo sitzt auf einer
  **gerissenen Steinplatte derselben Materialfamilie**: Rahmen `68, 86, 109` (Hue 213°, S 38,
  Luma 84), Logoplatte `153, 137, 179` (Hue 264°, S 23, Luma 147) — **[GEMESSEN]** beides kühler,
  entsättigter Stein, aber die Platte liegt 63 Luma höher. Gleiches Material, nicht gleicher
  Farbwert. Die Kaufkarte hat Goldrahmen mit demselben Mäander-Eckornament.
* **Dog House**: Der Rahmen sind Holzbretter mit sichtbaren Metallschrauben. Das Logo sitzt auf
  einer **knochenförmigen Holzplanke mit zwei Schrauben desselben Typs**. Die Kaufkarte hat eine
  knochenförmige Spange oben.
* **Punk Rocker**: Die Bonus-Buy-Karten zeigen dieselben Siebdruck-Fragmente wie die Walzen —
  Union-Jack-Raster, gerissenes Plakatpapier, Schablonen-Ziffern.

**[VERMUTET]** Das Rezept ist immer dasselbe: **ein Material aus dem Rahmen wird zum Rand der
Bonus-Buy-Karte, und die Logo-Lettern werden auf der Karte in klein wiederverwendet.** Das sind
zwei konkrete, prompt-fähige Anweisungen — keine Stiladjektive.

---

## 9. Signal 8 — große Wertespanne im Objekt, flaches Feld

Messweg: `sepa.py` maskiert das Objekt (Farbabstand > 70 zum Feldmittel) und misst nur dessen
Pixel; Feldbox getrennt.

| Titel / Symbol | Feld-Luma | Objekt-Luma | Δ | **Wertespanne im Objekt** (p95−p05) |
|---|---|---|---|---|
| Sugar Rush, Bär | 212 | 93 | **−119** | 142 |
| Sugar Rush, Lolli | 183 | 147 | −36 | 116 |
| Sugar Rush, Stern | 222 | 155 | −67 | 128 |
| Gates, Sechseck | 46 | 165 | **+119** | 156 |
| Gates, Ring | 46 | 78 | +33 | 167 |
| Dog House, K | 53 | 159 | +106 | 170 |
| Dog House, A | 53 | 103 | +50 | 102 |
| Dog House, 10 | 53 | 51 | **−2** | 133 |
| Zeus, K | 47 | 50 | +3 | 163 |
| Zeus, Kelch | 47 | 30 | −16 | 179 |
| Bushido, K | 24 | 54 | +30 | **15** |
| Motor Ways, Q | 39 | 165 | +126 | 254 * |

\* Motor Ways ist hier kein Vergleichswert: die Maske erfasst den reinweißen Stanzrand (255) und
den fast schwarzen Innenschatten (1) mit. Die Spanne misst dort die Kantenkonstruktion, nicht die
Modellierung des Körpers.

**[GEMESSEN]** Der Median-Abstand zwischen Symbol und Feld ist **kein** verlässliches Signal: er
schwankt von −119 bis +126 und wechselt sogar innerhalb eines Titels das Vorzeichen (Dog House
K = +106, Dog House 10 = −2).

**[GEMESSEN]** Verlässlich ist die **innere Wertespanne** des Objekts: 102–179 Luma-Stufen bei
allen vier Pragmatic-Titeln, gegen ein Feld mit sehr kleiner eigener Spanne:

| Feld | Luma-Median | p05 → p95 | Spanne | Hochfrequenz |
|---|---|---|---|---|
| Sugar Rush (oben) | 184 | 179 → 189 | **10** | 3.5 |
| Sugar Rush (unten) | 213 | 194 → 228 | **34** | 4.2 |
| Bushido | 24 | 17 → 29 | **12** | 1.6 |
| Punk Rocker | 96 | 74 → 106 | **32** | 2.7 |
| Motor Ways | 39 | flach, S = 7 | ~5 | 0.8 |

**[GEMESSEN]** Bushido ist die Ausnahme, die die Regel bestätigt: dort haben *auch die Objekte*
nur 15 Luma-Stufen Spanne. Das ganze Bild ist flach. Kohärent ist es trotzdem — weil Objekt und
Feld dieselbe kleine Spanne haben.

**[VERMUTET]** Die Regel ist also relativ, nicht absolut: **das Objekt trägt eine Wertespanne,
das Feld trägt sie nicht — und das Verhältnis der beiden ist im ganzen Titel gleich.** Ein Objekt
mit voller Modellierung auf einem Feld, das ebenfalls voll durchmoduliert ist, sieht wie zwei
Vordergründe aus.

---

## 10. Signal 9 — Hintergrund: gleiches Medium, entsättigt und wertekomprimiert

Bekanntes Finding #2 (gleiches Medium) ist bestätigt und lässt sich jetzt beziffern.

| Titel | Hintergrund S | Symbol S | Faktor | Hintergrund Wertespanne | Symbol Wertespanne | Faktor |
|---|---|---|---|---|---|---|
| Gates of Olympus | 45 | 94 | **0.48** | 29 | 141 | **0.21** |
| Sugar Rush | 35 | 89 | **0.39** | 89 | 130 | 0.68 |
| Motor Ways (Wand) | **0** | 26 | 0 | 90 | 254 | 0.35 |
| Dog House (Himmel) | 69 | 69 | 1.0 | 156 | 126 | 1.24 |

**[GEMESSEN]** In drei von vier Fällen liegt der Hintergrund bei **35–48 % der Symbolsättigung**
und bei **21–68 % der Symbol-Wertespanne**.

Dog House fällt heraus, weil dort der eigentliche Hintergrund (Himmel, Gras, Nachbarhaus)
außerhalb des Rahmens liegt und das *Innere* des Rahmens dunkles Holz ist. Dort übernimmt die
Rolle des entsättigten Mittelgrunds das Walzenfeld selbst (S 68 bei Luma 53 gegen Symbol-Spitzen
bei Luma 217).

**[GEMESSEN]** Gates of Olympus, Himmel: Luma-Standardabweichung **10.1**, Hochfrequenzenergie
**1.83** — der Himmel ist praktisch strukturlos. Symbol Sechseck: Standardabweichung 46.5,
Hochfrequenz 18.24. **Faktor 10 im Detailgehalt.**

---

## 11. Signal 10 — Typografie und Korn

**[BEOBACHTET]** Logo-Lettern und Kartenwert-Symbole sind in jedem Titel derselben Schriftfamilie
entnommen bzw. mit derselben Konstruktion gebaut:

* Dog House: Logo-Lettern und die Symbole 10/J/Q/K/A gehören derselben Familie fetter gerundeter
  Groteskbuchstaben an, mit demselben Gel-Verlauf und demselben inneren Randglanz auf der
  Lichtseite. Unterschied: das Logo trägt zusätzlich eine farbige Keyline, die Symbole nicht.
* Sugar Rush: Logo "Sugar" und die Wortmarke "Super" auf der Kaufkarte sind identisch konstruiert
  (§6), inklusive Regenbogen-Verlauf pro Buchstabe.
* Zeus: Logo-Lettern haben denselben Steinmeißel-Charakter wie die Symbole K/Q/A, die als
  gemeißelte, glühende Lettern gebaut sind.
* Motor Ways: Logo, Symbol-Buchstaben und die "x1"-Multiplikatoren teilen sich denselben
  Stanzrand von 7–8 px (§6).

**Korn/Textur — [BEOBACHTET], nicht sauber messbar.** Punk Rocker legt ein Papier-/Druckkorn über
das gesamte Bild, Bushido eine Pinseltextur, Motor Ways gar nichts. Eine belastbare Zahl konnte
ich hier **nicht** gewinnen: die Aufnahmen sind H.264-komprimiert, und der Kompressionsrauschanteil
liegt in derselben Größenordnung wie ein feines Korn. Jede Zahl, die ich hier nennen würde, wäre
zum Teil Codec-Rauschen. Deshalb bleibt es bei der qualitativen Aussage — mit dem klaren
Zusatz: **das Korn liegt über *allem* oder über *nichts*.** Ein Rahmen mit Korn und ein Logo ohne
ist der auffälligste denkbare Bruch.

---

## 12. Der Gegenbeweis: die gemessene Signatur eines Fremdkörpers

Der Korpus liefert ein perfektes Negativbeispiel. In `punk rocker no limit.mp4 @ 25 s` liegt das
Bonus-Buy-Panel offen. Zwei der Elemente darin sind spielbezogene Kunst, zwei sind
Plattform-UI von Nolimit. Gemessen:

| Element | S-Median | dunkelstes Dezil | dessen S | hellstes Dezil | Hue-Konzentration |
|---|---|---|---|---|---|
| Symbol (Siebdruck-Punk) | 42 | `39, 45, 32` | **28** | `207, 219, 133` | 67 % |
| Bonus-Buy-Karte "aNARchy" | 1 | `10, 9, 17` | 96 * | `250, 251, 251` | 44 % |
| Logo (Emaille-Button) | 40 | `28, 22, 23` | **26** | `251, 253, 252` | 87 % |
| Hintergrund (Betonwand) | 40 | `7, 3, 2` | 79 * | `245, 226, 95` | 93 % |
| **UI-Pille "Nolimit Bonus"** | **86** | `157, 28, 57` | **84** | `254, 254, 254` | **99.3 %** |
| **UI-Schließen-Kreuz** | 0 | `0, 0, 0` | 0 | `255, 255, 255` | – |

\* bei fast schwarzen Werten ist der HSV-Sättigungswert numerisch instabil; entscheidend ist,
dass der Betrag klein ist (max−min der Kanäle: Symbol 13, Logo 6, UI-Pille 129).
Der niedrige S-Median der "aNARchy"-Karte (1) kommt daher, dass die Box zum größten Teil die
weiße Trägerplatte erfasst; die gedruckte Grafik darauf sitzt in der Mitte.

**[GEMESSEN]** Die UI-Pille bricht dreifach aus:

1. **Sättigung 86** gegen 1–42 bei allen Weltelementen — Faktor 2 bis 80.
2. **99.3 % ihrer farbigen Pixel liegen in einer einzigen 30°-Klasse (330°)**, die in keinem
   anderen Asset des Titels vorkommt.
3. Ihr dunkelster Ton ist ein gesättigtes Magenta (`157, 28, 57`, Kanalspreizung 129), während
   der Titel sonst durchgehend ein **neutrales** Dunkel benutzt (Kanalspreizung 6–13).

**[VERMUTET]** Das sind genau die drei Zahlen, an denen unser eigenes Ergebnis bisher scheitert,
wenn wir vier Assets einzeln generieren: jedes bekommt seine eigene Spitzensättigung, seine eigene
Leitfarbe und seinen eigenen Dunkelton. Drei Fremdkörper nebeneinander.

---

## 13. Was man einem Bildmodell vorschreiben kann — und was nicht

Bekanntes Finding #6: Proportionsanweisungen scheitern. Das gilt weiter. Die neue Trennlinie
läuft aber woanders: **Farb- und Wertevorgaben werden befolgt, geometrische nicht.**

> **Achtung, Statusgrenze:** Alles unter §13 ist **[VERMUTET]**. Die Messungen in §2–§12 stammen
> aus echten Frames; die daraus abgeleiteten Prompt-Formulierungen sind **noch nicht gegen
> nano_banana_pro getestet**. Der nächste Schritt ist, jede Zeile der folgenden Tabelle einzeln
> zu generieren und mit `darktone.py`/`sig.py` nachzumessen, ob das Modell die Vorgabe trifft.

### Vermutlich steuerbar (im Prompt konkret hinschreiben, dann nachmessen)

| Größe | Formulierung | Beleg |
|---|---|---|
| Schattenton | "every shadow in every element resolves to RGB 75,20,24" | §2 |
| Lichtton | "every highlight resolves to RGB 251,239,176, never pure white" | §3 |
| Zwei Hue-Familien | "objects in warm gold 15°–45°, field and depth in violet 270°–330°, no third hue" | §4 |
| Hue-Rampe | "each material darkens toward red and lightens toward yellow, rotating ~35° across the ramp" | §5 |
| Schwarz-Boden | "no pixel darker than RGB 55,20,20 anywhere" | §2 |
| Kantenrezept | "no dark keyline on objects; a 1 px contact shadow, then a bright rim on the upper-left contour" | §6 |
| Stanzrand | "die-cut white border of constant width on every free-floating element" | §6 |
| Lichtrichtung | "single light source from 10 o'clock, every drop shadow points to 4 o'clock" | §7 |
| Materialzitat | "the card border is made of the same dripping icing with sprinkles as the top of the reel frame" | §8 |
| Hintergrundrolle | "the background is the same painted world at half the saturation and a fifth of the value range" | §10 |
| Glanzlicht-Form | "one large soft highlight and one small hard dot per object, both upper-left" | §7b, BEOBACHTET |
| Glanzanteil | "less than 0.1 % of the pixels may be pure white; the logo may go to 2 %" | §7b |

### Funktioniert nicht (hinterher rechnen oder nachbearbeiten)

* **Outline-Breite als Prozentsatz.** Belegt in §6: die reale Praxis ist bei Motor Ways absolut
  konstant (7–8 px), bei Sugar Rush proportional. Kein Modell trifft eine Prozentangabe.
* **Kantenradius und Fasenbreite in px.** Nicht steuerbar, muss über das Materialwort transportiert
  werden ("hard chisel bevel" vs. "soft rounded gel").
* **Exakte Luma-Zahlen für einzelne Flächen.** Das Modell trifft Farbfamilien, nicht Zahlenwerte.
  Deshalb: Hue-Bänder und Verhältnisse vorgeben, absolute Luma hinterher per Kurve angleichen.
* **Objektgrößen, Rasterabstände, Symbolproportionen.** Wie gehabt: Geometrie hinterher rechnen.

### Der Trick, der alle Farbgrößen auf einmal löst

**[VERMUTET, aus §2 + §3 + §4]** Statt vier Prompts mit vier Farbbeschreibungen: **einen
Farbvertrag** definieren und in alle vier Prompts wörtlich identisch einkopieren —

```
COLOUR CONTRACT (identical in all four assets):
  shadow tone   RGB 75,20,24    (every shadow, every cast shadow, every dark edge)
  light tone    RGB 251,239,176 (every highlight, every rim, every glint)
  object hues   15°–45° only
  field hues    270°–330° only
  ramp          shadow 13° -> body 33° -> highlight 53°
  black floor   nothing below RGB 55,20,20
  white ceiling nothing above RGB 253,245,198 except designated gloss
```

Damit sind Signal 1 bis 4 abgedeckt — die vier größten Hebel — und die bleiben stabil, auch wenn
Motiv und Komposition pro Asset frei variieren.

---

## 14. Was das für unser bekanntes Material bedeutet

* **Bekanntes Finding #1** (es gibt keinen "Hacksaw-Stil") wird bestätigt und präzisiert:
  Sieben Titel, vier Medien, aber alle sieben befolgen dieselben fünf Kohäsionsregeln. Die Regeln
  sind medienunabhängig, der Stil ist die freie Variable.
* **Bekanntes Finding #2** (gleiches Medium für Hintergrund/Rahmen/Symbole) ist bestätigt und in
  §10 mit Faktoren beziffert: der Hintergrund ist dasselbe Medium bei 35–48 % Sättigung und
  21–68 % Wertespanne.
* **Bekanntes Finding #3** (dicke Outline UND satte Verlaufsschattierung) muss korrigiert werden.
  **[GEMESSEN, §6]** Bei Pragmatic tragen Symbole und Rahmen *gar keine* Outline. Was sie tragen,
  ist ein 1-px-Kontaktschatten, ein 13-px-Randglanz auf der Lichtseite und ein 13-px-Fasenband auf
  der Schattenseite. Die Outline gehört Logo und Bonus-Buy-Karte. "Dicke Outline für alles" ist
  falsch, "Verlaufsschattierung für alles" ist richtig.
  **Nachtrag aus §15:** Im Cartoon-Register (Wild Storm) *tragen* die Symbole eine schwere
  Kontur — aber der Rahmen weiterhin nicht, und der Hintergrund erst recht nicht (§15b).
  "Dicke Outline für alles" bleibt damit in **acht von acht** Titeln falsch; richtig ist
  "dicke Outline für die Symbolebene, nie für Rahmen und Hintergrund".
* **Bekanntes Finding #4** (Stil über Referenzbild, im Prompt Material und Aufbau) wird bestätigt
  und ergänzt: der Prompt sollte zusätzlich einen **Farbvertrag** enthalten (§13), denn genau die
  Farbgrößen sind das, was ein Referenzbild allein nicht zuverlässig überträgt, wenn vier
  getrennte Generierungen laufen.
* **Bekanntes Finding #5** (Outline nie neutrales Schwarz, Pragmatic nie unter Y=38) gilt nur
  für das Pragmatic-Register. **[GEMESSEN, §2]** dort hat in fünf von sieben Titeln der dunkelste
  Ton der Szene eine Sättigung von 58–100. Gemessene Ausnahme ist eine 1–2-px-Naht bei Luma 6
  unter einem weißen Ring auf Schriftzeilen (§6).
  **Achtung — im zweiten Durchgang widerlegt für das Cartoon-Register:** Wild Storms
  Symbolkonturen liegen bei **Y 1.5–2.3 und sind neutral** (§15d). Beide Register sind in sich
  konsistent und schließen einander aus. Der Auftrag zielt auf das Cartoon-Register; dort ist
  Finding #5 ausgesetzt und wird durch den Edge-Vertrag in §17 ersetzt.
* **Bekanntes Finding #6** (Proportionen scheitern) wird bestätigt und in §13 in eine
  brauchbare Trennlinie überführt: Farbe/Wert ja, Geometrie nein.

---

## 15. Zweiter Durchgang — Wild Storm, der Titel, der dem Auftrag am nächsten kommt

Im Korpus liegt unter `pay lines\wild storm\` ein Titel, den der erste Durchgang nicht
ausgewertet hat. Er ist der wichtigste im ganzen Satz, aus zwei Gründen:

1. Er ist stilistisch **genau das, was der Kunde beschreibt** — dicke Kontur *und* satte
   Verlaufsschattierung, Holz/Seil/Farbe, Cartoon-Bauernhof. "Nicht gezeichnet, aber cartoon-mäßig
   cool smooth matchend."
2. Es gibt ihn **verlustfrei**: sieben PNG-Screenshots (`Bildschirmfoto … .png`, bis 2126×1192)
   *und* H.264-Aufnahmen derselben Szene. Das ist das einzige Kalibrierpaar im Korpus und löst
   die Korn-Frage aus §11.

| Kürzel | Datei | Art |
|---|---|---|
| WS-264 | `pay lines\wild storm\wild storm .mov` @ 30 s | H.264, 2114×1178, 27.8 Mbit/s |
| WS-0 | `pay lines\wild storm\Bildschirmfoto 2026-07-17 um 02.22.06.png` | **verlustfrei**, 2126×1192 |

WS-264 @ 30 s enthält alle vier Assets in einem Bild: Rahmen (rote Scheune mit Steinpfosten und
Dach), Logo ("WILD STORM"), Bonus-Buy (Seil-Oval "BONUS" unten links), Hintergrund (Hof, Heu,
Zaun, Himmel) plus Symbole.

### 15a Zwei Dunkelwerte, nicht einer — eine Korrektur an der Messmethode aus §2

**[GEMESSEN]** In konturierter Grafik misst "dunkelstes Dezil" (§2) **die Kontur, nicht den
Schatten**. Beides muss getrennt werden. Maske: Kontur = alle Pixel mit Y < 15, Schattenton =
dunkelstes Dezil der *übrigen* Pixel.

| Asset | Kontur RGB | Y | Neutralität (max−min) | Konturanteil | **Schattenton RGB** | Hue | S | Y |
|---|---|---|---|---|---|---|---|---|
| Rahmen, rote Wand | – | – | – | **0.0 %** | `62, 21, 22` | 358° | 66 | 35 |
| Rahmen, Steinpfosten | – | – | – | **0.0 %** | `48, 24, 17` | 15° | 65 | 31 |
| Walzenfeld | `3, 0, 1` | 1.5 | 2.8 | 3.9 % | `69, 28, 21` | 10° | 70 | 40 |
| Bonus-Buy "BONUS" | – | – | – | **0.0 %** | `34, 25, 15` | 30° | 55 | 28 |
| Symbol Tomate | `4, 0, 1` | 1.9 | 3.9 | 4.6 % | `67, 28, 21` | 10° | 70 | 40 |
| Symbol Mais | `4, 1, 0` | 2.1 | 4.2 | 3.4 % | `65, 27, 19` | 10° | 70 | 39 |
| Symbol Gießkanne | `2, 0, 2` | 1.5 | 2.0 | 6.8 % | `46, 26, 25` | 14° | 67 | 34 |
| Symbol K | `3, 0, 0` | 1.6 | 3.4 | 11.5 % | `46, 16, 20` | 345° | 65 | 27 |
| Hintergrund Gras | – | – | – | **0.0 %** | `66, 23, 23` | 5° | 66 | 37 |
| Gesamtszene | `3, 0, 1` | 1.6 | 3.1 | 3.6 % | `45, 21, 18` | 14° | 65 | 30 |

**[GEMESSEN]** Der Schattenton läuft über zehn Assets in einem Band von **Hue 345°–15°** (also
30 Grad über die Null), **S 55–70**, **Y 27–40**. Rahmen, Symbole, Kaufkarte, Feld, Hintergrund und
Gesamtszene teilen ihn. Das ist Signal 1 aus §2, bestätigt an einem achten Titel und an einem
Medium, das im ersten Durchgang gar nicht vorkam.

**[GEMESSEN]** Ausnahme mit System: Logo `13, 23, 68` (Hue 229°, S 82) und Dachblech
`24, 27, 67` (Hue 224°, S 90). Das sind genau die beiden Objekte der *kalten* Farbfamilie.

**Daraus die präzisere Fassung von Signal 1:** nicht "ein Schattenton pro Szene", sondern
**ein Schattenton pro Farbfamilie, und es gibt nur ein oder zwei Familien**. Dog House (§2) hat
eine Familie und damit einen Ton über acht Assets; Wild Storm hat zwei und damit zwei Töne. Was in
keinem Titel vorkommt, ist ein eigener Dunkelton pro Asset — und das ist der Fehler, den vier
getrennte Generierungen produzieren.

### 15b Die Kontur ist ein Werkzeug der Symbolebene — und sonst nirgends

**[GEMESSEN]** Maske Y < 15 über das gesamte Bild WS-264 @ 30 s: **3.30 % aller Pixel**.
Verteilung über acht waagerechte Bänder (Zeilen von oben):

| Zeilen | 0–147 | 147–294 | 294–441 | 441–588 | 588–735 | 735–882 | 882–1029 | 1029–1176 |
|---|---|---|---|---|---|---|---|---|
| Konturanteil | 0.11 % | 1.34 % | 2.64 % | 2.56 % | 4.06 % | 1.68 % | 4.60 % | 9.48 % |

Die Maske als Bild angesehen (`ws_keyline_map.png`) zeigt es eindeutig: Nahschwarz existiert
**ausschließlich** auf den Walzensymbolen, an der Unterkante des Logos und auf der
Plattform-UI (Spin-Knopf, Icons). Es existiert **nicht** auf der Scheune, nicht auf dem Dach,
nicht auf den Pfosten, nicht am Himmel, nicht am Heu, nicht am Zaun, nicht am Gras und
**nicht auf der Bonus-Buy-Karte** (dort gemessene 0.0 %).

**[GEMESSEN]** Der dunkelste Ton im gesamten Hintergrund liegt bei Y 29 (Zaun), Y 102 (Heu),
Y 174 (Gras) — gegen Y 1.5–2.1 in den Symbolkonturen. Zwischen Vordergrundkontur und dunkelstem
Hintergrundton liegt ein Faktor von 14 bis 100.

**[VERMUTET]** Die Kontur markiert die Ebene, die sich in Bewegung auf Walzengröße lesen muss.
Alles andere steht still und wird über Wert und Farbe getrennt. Wer "dicke Cartoon-Outline" auf
alle vier Assets prompted — der naheliegendste Fehler bei genau diesem Briefing — baut einen
Rahmen und einen Hintergrund, die es in keinem der acht Titel gibt.

### 15c Die Kontur ist asymmetrisch — sie schwillt zur Schattenseite

Das ist der Teil von "smooth", den man am ehesten übersieht.
Messweg: pro Scanlinie die dunkle Bandbreite an der Eintritts- und Austrittskante des Objekts
(`outline2.py`), getrennt nach Seite.

| Symbol | oben | unten | links | rechts | unten / oben |
|---|---|---|---|---|---|
| Tomate | 4 px | **10 px** | 4 px | 5 px | 2.5 |
| Mais | 3 px | **6 px** | 3 px | 2.5 px | 2.0 |
| Gießkanne | 3 px | **9 px** | 3 px | 4 px | 3.0 |
| K | 11 px | 13 px | 3 px | 4 px | 1.2 * |

\* das K ist ein Buchstabe mit Binnenform; die Oberkante erfasst zusätzlich die Farbtropfen.
Für die drei geschlossenen Silhouetten gilt der Wert sauber.

**[GEMESSEN]** Die Kontur ist an der Unterkante **2.0- bis 3.0-mal so breit** wie an der
Oberkante, links und rechts liegt sie dazwischen (2.5–5 px). Die Lichtrichtung aus §7 (oben
links) ist also nicht nur in den Glanzlichtern kodiert, sondern **in der Konturbreite selbst**.

**[GEMESSEN]** Die Konturfarbe ändert sich dabei nicht: RGB `2–4, 0–1, 0–2` auf allen vier
Seiten aller vier Symbole, Neutralität (max−min) 2.0–8.3.

### 15d Und damit die Korrektur an bekanntem Finding #5

Bekanntes Finding #5 lautete: *Outline in einem tiefen Ton der Objektfarbe, nie neutrales
Schwarz; Pragmatic nie unter Y=38.*

**[GEMESSEN]** Für Wild Storm ist das falsch. Die Symbolkonturen liegen bei **Y 1.5–2.3** und
sind **neutral** (Kanalspreizung 2.0–6.6). Absolutes Schwarz, flächig, als tragende Kontur.

Die Regel ist also nicht "nie schwarz", sondern **medienabhängig**, und die beiden Register
schließen sich aus:

| Register | Symbole/Rahmen | Kontur | Trennung entsteht durch |
|---|---|---|---|
| Pragmatic-Gel/Gold (Sugar Rush, Dog House, Gates, Zeus) | keine Keyline | dunkelster Ton Y ≥ 38, **farbig**, S 58–100 | Wertabstand + 1 px Kontaktschatten + Randglanz |
| Cartoon-Casual (**Wild Storm**) | schwere Keyline nur auf Symbolen | Y 1.5–2.3, **neutral** | Kontur + Wertabstand |

Wer beides mischt — schwarze Kontur *und* Pragmatic-Farbschatten — trifft keins von beiden.
Der Kunde will ausweislich seiner Wortwahl das **untere** Register. Für dieses Register ist
Finding #5 ausgesetzt; der farbige Schattenton (§15a) gilt aber weiter, er sitzt nur *neben*
der Kontur statt an ihrer Stelle.

### 15e Die zwei Kontur-Invarianten: der Rahmen trägt nie eine Kantenbehandlung, das Logo immer

| Titel | Symbole | **Rahmen** | **Logo** | Bonus-Buy |
|---|---|---|---|---|
| Sugar Rush | keine | **keine** | **Schalen-Stack** | Schalen-Stack |
| Dog House | keine | **keine** | **farbige Keyline** | farbige Keyline |
| Gates of Olympus | keine | **keine** | **Keyline + Schatten** | keine |
| Zeus vs Hades | keine | **keine** | **Steinplatte + Keyline** | Goldrahmen |
| Motor Ways | 7–8 px weiß | **keine (Guss)** | **8 px weiß** | 8 px weiß |
| Punk Rocker | Tuschelinie | **keine (gerissenes Papier)** | **Tuschelinie** | Tuschelinie |
| Bushido | keine (in Holz geschnitten) | **keine (Holzbalken)** | *nicht im Korpus* | "Bonus" auf Symbol |
| **Wild Storm** | **Nahschwarz 3–13 px** | **keine** | **Nahschwarz + blaue Keyline** | keine (Seilrand) |

**[GEMESSEN/BEOBACHTET]** Zwei Invarianten, die jedes Register überstehen:

1. **Der Rahmen trägt in keinem einzigen Titel eine Kontur.** Er wird immer über Material und
   Wert getrennt. **Acht von acht.**
2. **Das Logo trägt in jedem geprüften Titel eine** — auch dann, wenn die Symbole keine haben
   (Pragmatic), und auch dann, wenn sie eine haben (Wild Storm, Motor Ways). **Sieben von
   sieben geprüften.**
   *Einschränkung:* Bushido zeigt in **keinem** Frame des Korpus sein Spiel-Logo — die
   Beschriftung oben rechts ist Plattform-UI, nicht Spielkunst. Für Bushido ist die
   Logo-Regel deshalb **nicht geprüft**, nicht etwa bestätigt.

Welches der beiden übrigen Assets — Symbole, Kaufkarte — mitmacht, ist Titelentscheidung.
Das ist die brauchbarste Einzelregel des ganzen Dokuments, weil sie ohne Zahlen auskommt und
sich direkt in vier Prompts übersetzen lässt.

### 15f Glanzanteil und Materialzitat, am achten Titel bestätigt

**[GEMESSEN]** Anteil Pixel mit min(R,G,B) ≥ 225:

| | Rahmen (Wand/Pfosten) | Symbole | Hintergrund | **Logo** |
|---|---|---|---|---|
| WS-264 @ 30 s | 0.00 % | 0.00 / 0.07 / 0.81 / 2.83 % | 0.00 % | **19.12 %** |
| WS-0 verlustfrei | Karten 2.00 / 2.13 / 2.02 % | – | 0.00 % | **43.44 %** |

Die Regel aus §7b — *das Logo darf rund eine Größenordnung mehr reines Weiß tragen als alles
andere* — hält an einem achten Titel und wird hier noch deutlicher: Faktor 7 bis 270.

**[GEMESSEN/BEOBACHTET] Materialzitat (§8):** Das Bonus-Buy-Oval ist von einem geflochtenen
**Seil** eingefasst. Dasselbe Seil liegt als Lasche um die Zaunpfosten im Hintergrund und als
Schnürung um die drei Karten des Startbildschirms WS-0. Hue-Messung: Kaufkarte 30° zu 69.7 %,
Zaun (verlustfrei) 0°/30° zu 100 %. Ein Material, drei Ebenen — Vordergrund-UI, Rahmenwelt,
Hintergrund.

### 15g Zwei Lichttöne, nach Material getrennt

**[GEMESSEN]** Hellstes 3 % pro Asset in WS-264:

| warm | | kalt | |
|---|---|---|---|
| Heu | `250, 253, 142` H 62° | Logo | `245, 247, 253` H 233° |
| Gras | `246, 248, 127` H 60° | Gießkanne | `244, 249, 252` H 197° |
| Mais | `249, 243, 148` H 56° | Dach | `216, 225, 232` H 194° |

Das ist keine Verletzung von §3, sondern dessen Materialversion: **echtes weißes Glanzlicht
gibt es nur auf Metall und Gel** (Gießkanne 2.83 %, Logo 19.12 %, Dach 1.45 % Glanzanteil), auf
organischem Material (Tomate, Mais, Holz, Heu) liegt der Glanzanteil bei **0.00–0.81 %** und
der hellste Ton ist warmes Creme bei Hue 56°–62° — dieselbe Bande wie in §3 (46°–58°).

**Die Regel:** nicht "ein Lichtton", sondern **ein Lichtton pro Material, und Weiß ist dem
Metall und dem Logo vorbehalten**.

### 15h Typografie Logo ↔ Kartenwerte — beobachtet, nicht beziffert

**[BEOBACHTET]** Wild Storm bestätigt §11 der Form nach und widerspricht ihm dem Material nach:
Logo-Lettern ("WILD STORM") und Kartenwert-Symbole (K, J, A) teilen dieselbe Skelettform —
schwere, breite Versalien mit stark gerundeten Ecken und geschlossenen Binnenformen —, sind
aber in **verschiedenen Materialien** ausgeführt: das Logo in Eis/Gel mit Verlauf und
weißem Glanz, die Symbole in verwitterten Holzplanken mit Farbtropfen.

**Die Kohäsion läuft hier also über die Buchstabenform, nicht über das Material.** Das ist die
Umkehrung von Dog House (§11), wo Logo und Symbole *dasselbe* Gel-Material teilen.

**[NICHT GEMESSEN]** Ein Zahlenwert für das Verhältnis Strichstärke zu Versalhöhe ist mir hier
nicht gelungen: die Symbolgrafiken füllen ihre Zelle vollständig aus, sodass sich die
Glyphenkontur nicht ohne Handmaskierung von Farbtropfen und Plankenüberstand trennen lässt.
Die Zahlen, die eine automatische Messung liefert, messen die Zellgröße, nicht die Letter.
Sie stehen deshalb bewusst nicht in diesem Dokument.

---

## 16. Korn — jetzt gemessen, mit kalibriertem Codec-Boden

§11 musste die Korn-Frage offenlassen, weil Codec-Rauschen und feines Korn nicht zu trennen waren.
Das Kalibrierpaar Wild Storm löst das.

**[GEMESSEN]** Alle Aufnahmen des Korpus stammen aus derselben Aufnahmestrecke:

| Quelle | Auflösung | Bitrate |
|---|---|---|
| wild storm .mov | 2114×1178 | 27.8 Mbit/s |
| punk rocker no limit.mp4 | 2114×1178 | 28.4 Mbit/s |
| bushido no limit part 1.mov | 2114×1178 | 28.5 Mbit/s |
| motor ways paperclip part 2.mp4 | 2114×1178 | 27.6 Mbit/s |
| gates of olympus basegame.mov | 2194×1242 | 31.0 Mbit/s |

Damit ist ein an Wild Storm gemessener Codec-Boden auf die anderen Titel übertragbar.

Messweg: Standardabweichung des Laplace-Operators (`light.py grain`, Spalte `hp_std`) in einer
möglichst ebenen, gemalten Fläche; `Ystd` daneben zeigt, wie eben die Fläche wirklich ist.

| Fläche | Quelle | hp_std | Ystd |
|---|---|---|---|
| Gras, ebene Lackfläche | **WS-0 verlustfrei** | **0.29** | 4.16 |
| Heu | WS-0 verlustfrei | 1.19 | 23.84 |
| Himmel | WS-264 H.264 | **1.75** | 6.82 |
| Heu | WS-264 H.264 | 2.00 | 35.51 |

**[GEMESSEN]** Dieselbe Kunst, dieselbe Szene: verlustfrei **0.29**, durch H.264 bei 27.8 Mbit/s
**1.75–2.00**. **Der Codec-Boden liegt bei hp_std ≈ 1.8 ± 0.2.** Alles darunter ist ebene Farbe,
alles deutlich darüber ist echte Struktur.

Damit die anderen Titel, jeweils in ihrer ebensten Fläche:

| Titel | Fläche | hp_std | gegen Boden 1.8 | Deutung |
|---|---|---|---|---|
| Bushido | Walzenfeld | 2.31 | ×1.3 | **kein Pixelkorn** |
| Bushido | Hintergrund | 2.42 | ×1.3 | **kein Pixelkorn** |
| Gates of Olympus | Himmel | 2.11 | ×1.2 | **kein Pixelkorn** |
| Punk Rocker | Symbolinneres | 2.91 | ×1.6 | grenzwertig |
| **Punk Rocker** | **Walzenfeld** | **5.88** | **×3.3** | **echtes Korn** |

**[GEMESSEN]** Punk Rockers Walzenfeld trägt bei einer Gesamtstreuung von nur Ystd 9.6 eine
Hochpassenergie von 5.88 — das **Dreifache des Codec-Bodens**. Das ist gedrucktes Korn, kein
Kompressionsartefakt. Bushidos Pinselstruktur dagegen liegt auf Pixelebene **am Boden**: seine
Textur sitzt auf einer gröberen Skala (sichtbar an `hp2_std` nach 2×-Downsampling: 3.27 gegen
Ystd 3.63), nicht im Einzelpixel.

**[VERMUTET, nicht belegt]** Ob das Korn bei Punk Rocker wirklich über *allen* vier Assets
gleichmäßig liegt, kann ich weiterhin nicht sagen: Feld 5.88, Symbolinneres 2.91, Logo 16.81,
Hintergrund 22.74 — aber die beiden hohen Werte stammen aus Boxen, die Struktur enthalten
(Siebdruckraster, Betonwand), nicht aus ebenen Flächen. Für eine saubere Aussage bräuchte es
ebene Teilflächen *innerhalb* jedes der vier Assets, und die hat Punk Rocker kaum.
Die qualitative Aussage aus §11 bleibt daher stehen: **Korn liegt über allem oder über nichts** —
belegt ist jetzt aber, dass es bei Punk Rocker überhaupt existiert und bei Bushido und Gates
nicht.

---

## 17. Was sich an der Rangliste ändert

* **Signal 1** (§2) wird präzisiert: *ein Schattenton pro Farbfamilie*, nicht pro Szene, und es
  gibt nur ein bis zwei Familien (§15a). Hebel unverändert groß.
* **Signal 2** (§3) wird präzisiert: *ein Lichtton pro Material*; reines Weiß ist Metall, Gel und
  dem Logo vorbehalten (§15g).
* **Signal 5** (§6, Kantenrezept) bekommt ein viertes Rezept — die schwere neutrale Kontur — und
  zwei Invarianten: **Rahmen nie konturiert** (acht von acht) **, Logo immer** (sieben von
  sieben geprüften; Bushido zeigt sein Logo im Korpus nicht) — §15e. Diese beiden Sätze sind
  der billigste große Hebel im ganzen Dokument.
* **Neu, mittlerer Hebel:** *Konturbreite als Lichtträger* — unten 2–3× oben (§15c).
* **Neu, mittlerer Hebel:** *Kontur nur auf der Symbolebene* — Rahmen, Hintergrund und Kaufkarte
  bleiben konturfrei (§15b).
* **Signal 11** (Korn) ist von "nicht messbar" auf "gemessen" gehoben (§16).

### Ergänzung zum Farbvertrag aus §13, für das Cartoon-Register

```
COLOUR CONTRACT (identical in all four assets):
  shadow tone    RGB 65,27,20   (hue 10 deg, sat 70) — every shaded plane, every cast shadow
  cool-family    RGB 24,27,67   — only for sky-lit metal and the logo
  light tone     warm cream hue 56-62 deg on wood/organic; pure white ONLY on metal and logo
  white budget   frame 0%, background 0%, symbols under 3%, logo may reach 20%
  black floor    background and frame never below Y 29

EDGE CONTRACT:
  symbols        solid near-black keyline RGB 3,0,1 — 3 px on the upper contour,
                 swelling to 8-10 px on the lower contour
  frame          NO keyline, ever — separated by material and value only
  background     NO keyline, ever — nothing darker than Y 29
  logo           keyline always — near-black outer plus one coloured inner band
  buy card       no keyline; bounded by a physical material borrowed from the frame
```

**[VERMUTET]** Der Edge-Vertrag ist der Teil, den vier getrennte Generierungen am
zuverlässigsten zerlegen, weil ein Bildmodell "cartoon" per Default auf *jedes* Objekt eine
Kontur legt — auch auf Rahmen und Hintergrund, wo in acht von acht Titeln keine ist.

---

## 18. Offene Punkte

* **Kantenradius und Fasenbreite** sind weiterhin nur an einem Objekt sauber gemessen (Dog House
  K: Fasenband 13 px bei rund 150 px Versalhöhe = 8.7 %). Für Wild Storm ist die Konturbreite
  jetzt beziffert (§15c), die Fase darunter nicht.
* **Korn über alle vier Assets eines Titels** bleibt unbelegt (§16); es fehlen ebene Teilflächen
  innerhalb jedes Assets bei Punk Rocker.
* **Bonus-Buy-Karten**: die `spielregeln_03`-Seiten des Pragmatic-Satzes zeigen entgegen der
  Dateinamen **nur Fließtext**, keine Kaufkarten-Grafik — als Bildbeleg unbrauchbar. Für Motor
  Ways und Bushido fehlt die Karte weiterhin.
* **Der Vergleich mit unserem eigenen Build** fehlt weiterhin. Alle Messgrößen aus §2–§6 und
  §15a–§15c lassen sich unverändert auf unsere generierten Assets anwenden. Der konkrete
  nächste Test: Konturmaske Y < 15 über unser eigenes Vierer-Set legen (§15b). Erscheint sie auf
  Rahmen oder Hintergrund, ist der Satz schon dort auseinander.
* **Gegen nano_banana_pro getestet ist nichts davon** (Statusgrenze aus §13 gilt unverändert für
  §17).
