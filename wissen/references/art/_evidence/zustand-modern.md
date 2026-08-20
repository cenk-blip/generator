# Zustandsdesign — Hazakura Ways, Motor Ways, Graffiti Ways

Was ändert sich, wenn ein Spiel vom Basisspiel in die Freispiele geht — und was bleibt gleich,
damit man das Spiel noch wiedererkennt? Drei Ways-Titel aus drei Häusern, gemessen an eigenen
Aufnahmen, alle 2114 × 1178, alle variable Framerate. **Jede Zeitangabe ist ein PTS-Wert**, kein
Frameindex; Frames mit `ffmpeg -copyts -ss <t> -to <t> -i <datei> -fps_mode passthrough` gezogen
und über `showinfo` mit ihrem echten Zeitstempel verheiratet.

Jeder Zustandsvergleich benutzt **dieselbe Box in beiden Zuständen**, Koordinaten stehen dabei.
Kontrollmessung immer mitgeführt: zwei Frames desselben Zustands gegeneinander, damit man weiß,
wie groß der Codec-Rauschboden ist.

Tags: `[GEMESSEN]` aus Pixelwerten. `[BEOBACHTET]` am Frame gesehen. `[VERMUTET]` gefolgert.

Quellen:
`SLOT REF CORPUS\ways\Hazakura Ways relax gaming.mp4` (124,56 s),
`SLOT REF CORPUS\ways\motor ways paperclip part 2.mp4` (55,44 s),
`SLOT REF CORPUS\ways\graffiti ways.mov` (158,38 s).

---

## 0. Die Kernaussage in einem Absatz

**Alle drei Spiele tauschen im Freispiel den Hintergrund und legen eine Statusebene dazu. Alle
drei lassen Rahmen und Walzenfeld in Ruhe.** Bei Motor Ways und Graffiti Ways sind Rahmen und
Feld **pixelgleich** — die Abweichung liegt auf dem Rauschboden des Codecs. Bei Hazakura ist der
Rahmen derselbe Holzrahmen, nur um 8 % abgedunkelt, das Walzenpapier ist ebenfalls pixelgleich.

Das ist die Antwort auf die zentrale Frage: **es ändert sich genau eine Bildebene, der
Hintergrund, plus zwei bis drei Einblendungen. Der Wiedererkennungsanker ist der Rahmen samt
Walzenfeld, und der wird nicht angefasst.**

Der Kunde baut zurzeit einen Zustand und wundert sich, dass die Freispiele kein Ereignis sind.
Das Rezept aus diesen drei Aufnahmen ist nicht „mehr bauen", sondern: **ein zweites
Hintergrundbild, eine Zählertafel, ein Übergang von 3 bis 6 Sekunden.** Mehr braucht keiner der
drei.

---

## 1. Zustandskarte (Kontaktbögen, 1 Frame / 2 s)

### Hazakura Ways
| t (s) | Zustand |
|---|---|
| 0–8 | Infoseite Spezialsymbole |
| 16–46 | **BASISSPIEL** — Tag, Kirschblüte, blauer Himmel mit Fuji |
| 38 | Dialog „MEGA BET AKTIV" |
| 45–47 | **KAUFMENÜ** |
| 52,5–57,9 | **BONUS-INTRO** — Schriftrolle „10 FREE SPINS" |
| 58,1–114 | **FREISPIELE** — Nacht, brennende Laternen |
| 116–119 | **GEWINNPRÄSENTATION** — Schriftrolle „44.40" |
| 120–124 | zurück ins Basisspiel |

### Motor Ways part 2
| t (s) | Zustand |
|---|---|
| 0–3 | Intro-Featurekarten |
| 4–39,6 | **BASISSPIEL** — Werkstatt, warm, unaufgeräumt |
| 26–28 | **KAUFMENÜ** (3 Karten) + Bestätigungsdialog |
| 40,0–42,3 | **BONUS-INTRO** „ENGINE BONUS / 10 FREE SPINS" |
| 42,9–55 | **FREISPIELE** — heller Showroom, zwei Autos |

### Graffiti Ways
| t (s) | Zustand |
|---|---|
| 2–71,2 | **BASISSPIEL** — U-Bahn-Bahnsteig, Graffitiwand |
| 36 / 46 / 60 / 102 | **KAUFMENÜ** (6 Karten) |
| 72,7–74,0 | **BONUS-INTRO** — Tunnel, **türkis** getönt, „5 FREE SPINS" |
| 74,9–96 | **FREISPIELE** — Tunnel |
| 98–100 | **GEWINNPRÄSENTATION** „TOTAL WIN 17.00" |
| 116–119 | **BONUS-INTRO SUPER** — derselbe Tunnel, **orange** getönt, „6 FREE SPINS" |
| 122–148 | **FREISPIELE Super** — optisch identisch zu den normalen Freispielen |
| 150–155 | „TOTAL WIN 115.30" |

---

## 2. Hazakura Ways (Relax) — Tag wird Nacht, alles andere bleibt

### 2.1 Hintergrund: dasselbe Motiv, andere Tageszeit

Box `SKY = [1950, 40, 140, 140]`, oben rechts, in beiden Zuständen dieselbe Stelle.
Basis aus drei gesetzten Frames (t = 18,5 / 21,5 / 42,0), Freispiel aus drei Leerlauf-Frames
(t = 58,6 / 59,5 / 60,15). `[GEMESSEN]`

| | Y (Mittel) | R | G | B | S | Hue |
|---|---|---|---|---|---|---|
| Basisspiel | 152,4 | 100,4 | 166,6 | 215,6 | 53,5 | 206° |
| Freispiel | 30,6 | 24,7 | 28,0 | 59,6 | 59,3 | 235° |
| Differenz | **−80 %** | | | | +5,8 | **+29°** |

Kontrolle Basis gegen Basis (t = 18,5 gegen 42,0): mittlerer Absolutabstand **0,26**, 97,6 % der
Pixel identisch. Basis gegen Freispiel: **123,42**, 0,0 % identisch. Das ist ein echter
Bildtausch, keine Umfärbung. `[GEMESSEN]`

Der Blauton bleibt Blau, wandert aber 29° Richtung Violett und wird gleichzeitig **gesättigter**
(53,5 → 59,3) während die Helligkeit um vier Fünftel fällt. Das ist die klassische Nachtformel:
dunkler und farbiger, nicht dunkler und grauer.

Der Kirschblütenbaum rechts, Box `BLOSSOM_R = [1900, 780, 180, 160]`:
Y 82,5 → 52,7 (**−36 %**). Er verliert also weniger Licht als der Himmel — er wird von den
Laternen aufgehellt. `[GEMESSEN]`

Die Steinlaternen sind **dasselbe Asset in beiden Zuständen**, Box
`LANTERN_R = [1850, 660, 160, 160]`: Y 126,9 → 111,8, Hue 221° → 221°. Sie leuchten im Basisspiel
schon blau, nur liest man das Glühen dort nicht, weil die Umgebung heller ist als die Laterne.
Im Freispiel ist die Laterne heller als alles um sie herum und wird dadurch zum Lichtpunkt.
`[GEMESSEN]` Merksatz: **ein Leuchtelement muss man nicht neu bauen, man muss ihm nur einen
dunklen Hintergrund geben.**

### 2.2 Rahmen: derselbe Holzrahmen, nachbelichtet

Box `FRAME_LEFT = [344, 420, 26, 240]`, ein Streifen mitten auf der linken Holzleiste:

| | Y | R | G | B | S | Hue |
|---|---|---|---|---|---|---|
| Basisspiel | 65,3 | 100,2 | 52,4 | 40,4 | 60,5 | 12° |
| Freispiel | 60,0 | 93,2 | 47,9 | 35,6 | 62,3 | 12° |
| Differenz | **−8 %** | | | | +1,8 | **0°** |

Mittlerer Absolutabstand Basis→Freispiel **9,65** gegen Kontrollwert **0,95**. Also messbar
verändert, aber nur als Belichtung: **gleicher Farbton, gleiche Sättigung, 8 % weniger Licht.**
`[GEMESSEN]`

Die untere Rahmenleiste, `FRAME_BOT = [900, 978, 300, 16]`, verliert mehr: Y 77,2 → 49,9
(**−35 %**), Hue 13° → 10°, Sättigung 56,1 → 66,9. Sie liegt näher am Boden und fängt im
Basisspiel Tageslicht ein, das nachts wegfällt. `[GEMESSEN]`

`[VERMUTET]` Der Rahmen ist ein einziges Asset, über das eine dunkle Multiply-Ebene mit einem
weichen Vertikalverlauf gelegt wird — unten stärker als in der Mitte. Kein zweites Rahmenbild.

### 2.3 Walzenfeld: unverändert, auf den Pixel

Papierfleck ohne Symbol, Box `PAPER_C5R3 = [1700, 742, 34, 34]` (untere rechte Zellenecke):

| | Y | R | G | B | S | Hue |
|---|---|---|---|---|---|---|
| Basis t=21,5 | 140,1 | 171,2 | 133,6 | 92,1 | 45,3 | 30° |
| Basis t=42,0 | 140,2 | 171,3 | 133,7 | 92,1 | 45,4 | 30° |
| Freispiel t=58,6 | 140,1 | 171,2 | 133,7 | 92,0 | 45,5 | 30° |
| Freispiel t=59,5 | 140,1 | 171,2 | 133,7 | 91,9 | 45,4 | 30° |

**Identisch.** `[GEMESSEN]` Das Reispapier der Walzen wird nicht angefasst.

Über die ganze Fläche, Box `FIELD = [390, 45, 1340, 905]`:
Basis Y 163,1 / S 45,9 / Hue 33° → Freispiel Y 160,9 / S 49,1 / Hue 30°. Die 3,2 Punkte mehr
Sättigung kommen von den Goldrahmen, die im Freispiel um Gewinnsymbole erscheinen, nicht vom
Feld. `[GEMESSEN]`

### 2.4 Symbolpalette: praktisch unverschoben

Über die gesamte Feldfläche gemessen (dieselbe Box `FIELD`) bewegt sich der Farbschwerpunkt der
gesättigten Pixel von 33° auf 30°, also **3° Richtung Rot** — unter der Wahrnehmungsschwelle.
Die Sättigung steigt um 3,2 Punkte. `[GEMESSEN]` Die Symbole sind dieselben Assets in
demselben Zustand.

### 2.5 Zusätzliche und entfernte Ebenen

Dazu `[BEOBACHTET]`, Positionen `[GEMESSEN]`:

1. **Zählertafel links**, Box `PANEL_L = [60, 420, 260, 300]` — rot-orangefarbene Holztafel mit
   „GESAMTGEWINN 39,60" und „VERBLEIBENDE DREHS 3". Basis dort: Kirschblüten, RGB (125,7 / 84,7 /
   123,7), Hue 298°, Detaildichte hf = 6,2. Freispiel: RGB (148,0 / 78,8 / 54,6), Hue 9°,
   hf = 12,2 — **doppelt so viel Hochfrequenz**, weil Text drauf steht.
2. **Sticky-Symbol-Laterne darüber**, Box `BLD_L = [60, 120, 180, 180]` — im Basisspiel eine
   Holzjalousie am Gebäude (S = 45,3), im Freispiel ein goldener Kasten mit dem gezogenen Symbol
   (S = 79,3, **+34 Punkte Sättigung** bei praktisch gleicher Helligkeit, 85,1 → 88,0).
   Die zusätzliche Ebene fällt also nicht durch Helligkeit auf, sondern durch Farbigkeit.
3. **Multiplikator-Schriftrolle unter dem Feld** — cremefarbenes Band mit „16x" und den
   Symbolmünzen.
4. **Entfernt: beide Seitenschilder.** Box `KAUF_PLAQUE = [90, 880, 240, 130]` („KAUFEN-FEATURE"):
   Y 116,3 / hf 13,1 → Y 70,1 / hf 5,0. Box `MEGABET_PLAQUE = [1820, 900, 200, 140]`:
   Y 87,1 / hf 16,9 → Y 31,9 / hf 3,2. Beide verschwinden, übrig bleibt dunkler Hintergrund.
   `[GEMESSEN]` Logisch: im Freispiel kann man weder kaufen noch den Einsatz ändern.

### 2.6 Der Übergang, in Millisekunden über PTS

Fenster t = 48,015 bis 62,998, 825 Quellframes einzeln vermessen. `[GEMESSEN]`

| von → bis | Dauer | was passiert |
|---|---|---|
| 51,96 → 52,28 | 320 ms | Brett dunkelt für die Scatter-Landung ab (`FIELD_Y` 160 → 39 → 160) |
| 52,482 | — | letzter voller Basis-Frame (`SKY_Y` 151,5, Blau−Rot **+114,9**) |
| 52,498 → 52,665 | **183 ms** | Szene blendet auf dunkles Braun (`SKY_Y` → 35,7, Blau−Rot **−22,6**) |
| 52,60 → 52,70 | **100 ms** | Schriftrolle rollt aus der Mitte horizontal auf |
| 52,70 → 57,85 | 5,15 s | Rolle steht, Symbol wird gezogen — **klickgesteuert**, keine Designdauer |
| 57,85 → 58,098 | **248 ms** | Rolle blendet aus, Nachtszene + Zählertafel blenden ein |
| ab 58,098 | — | `SKY_Y` 29,6 stabil, `FIELD_Y` 160,0, spielbereit |

Die Zählertafel links erscheint zwischen 57,965 und 58,032, also **innerhalb von 67 ms** — sie
poppt, sie fadet nicht. `[GEMESSEN]`

Reine Maschinenzeit ohne die Wartephase: **183 + 100 + 248 ≈ 530 ms.** Der Rest ist Spielerhand.

### 2.7 Kaufmenü

`[BEOBACHTET]` bei t = 45,5. **Eine einzige Option.** Die Tafel ist als Tempeltor gebaut:
blaues Ziegeldach, orange-brauner Holzkorpus, Kopfzeile „KAUFEN-FEATURE", darunter ein
Umschalter „MEGA BET", dann ein Preisfeld mit Minus/Plus — links **3,00** („EINSATZ PRO DREH"),
rechts **240,00** („GESAMTEINSATZ") —, ein Knopf „KAUFEN", darunter eine kleine Schriftrolle mit
dem Regeltext. Verhältnis **80× Einsatz**.

Der Hintergrund dahinter wird abgedunkelt, aber nicht weggeblurrt: das Walzenfeld bleibt
erkennbar. Die Tafel ist aus **denselben Bauteilen wie das Spiel** — Dachziegel, Holz, roter
Mäanderrand, Schriftrolle. Kein Fremdkörper-Dialog.

Zweiter, billigerer Weg ins Feature: der „MEGA BET"-Schalter rechts unten am Brett, der den
Einsatz erhöht und die Trefferchance auf das Feature anhebt.

---

## 3. Motor Ways part 2 (Paperclip) — Werkstatt wird Showroom, Rahmen unberührt

### 3.1 Hintergrund: Bildtausch mit umgedrehtem Licht

Drei Boxen, jeweils dieselbe Stelle in beiden Zuständen. Basis aus t = 12 / 14 / 22 / 34,
Freispiel aus t = 44 / 50 / 53. `[GEMESSEN]`

**`BG_TOPRIGHT = [1700, 90, 340, 240]`** (Wand oben rechts)

| | Y | R | G | B | S | farbige Pixel |
|---|---|---|---|---|---|---|
| Basisspiel | 108,2 | 110,2 | 108,2 | 103,4 | 17,7 | 34,1 % |
| Freispiel | 194,2 | 195,0 | 193,8 | 194,3 | **1,0** | **0,5 %** |
| Differenz | **+80 %** | | | | −16,7 | −33,6 pp |

Der Hintergrund wird nicht nur heller, er wird **farblos**: Sättigung 17,7 → 1,0, der Anteil
überhaupt farbiger Pixel fällt von 34 % auf 0,5 %. Eine neutralgraue Wand.

**`BG_LEFT = [30, 470, 330, 300]`** (Werkbank ↔ türkises Auto)

| | Y | R | G | B | S | Hue |
|---|---|---|---|---|---|---|
| Basisspiel | 51,4 | 63,1 | 48,1 | 37,9 | 39,2 | **23°** |
| Freispiel | 130,8 | 110,1 | 138,8 | 143,6 | 25,0 | **188°** |
| Differenz | **+154 %** | | | | −14,2 | **+165°** |

165° Hue-Sprung ist fast der Gegenpunkt auf dem Farbkreis: warmes Braun wird kaltes Türkis.

**`BG_MIDRIGHT = [1620, 700, 380, 250]`** (gelbes Auto ↔ rotes Auto)
Y 128,9 → 133,7, also **+4 %** — hier passiert fast nichts. Beide Zustände haben an dieser
Stelle ein Auto in etwa gleicher Helligkeit. `[GEMESSEN]`

`[VERMUTET]` Die Komposition ist bewusst deckungsgleich gehalten: links ein Objekt, rechts ein
Objekt, Wand dazwischen. Getauscht wird das Motiv, nicht das Layout.

Mittlerer Absolutabstand Basis→Freispiel: `BG_TOPRIGHT` **102,58**, `BG_LEFT` **84,28**, jeweils
0,0 % identische Pixel. Kontrolle Basis gegen Basis: **0,71**, 90,6 % identisch. `[GEMESSEN]`

### 3.2 Rahmen: pixelgleich

Box `FRAME_TOP = [620, 80, 700, 30]`, die obere Aluminiumschiene der Frästeil-Platte:

| | Y | R | G | B | S |
|---|---|---|---|---|---|
| Basisspiel | 147,2 | 147,2 | 147,2 | 147,2 | 0,0 |
| Freispiel | 147,2 | 147,2 | 147,2 | 147,2 | 0,0 |

Mittlerer Absolutabstand Basis→Freispiel **0,56**, 88,2 % der Pixel identisch.
Kontrolle Basis gegen Basis: **0,53**, 89,3 % identisch. **Der Unterschied liegt exakt auf dem
Rauschboden — der Rahmen wird nicht angefasst.** `[GEMESSEN]`

Auch das Logo bleibt: Box `LOGO = [140, 240, 330, 170]`, Detaildichte hf 14,62 → 14,53,
Hue 216° → 212°. Der scheinbare Helligkeitsanstieg (107,6 → 117,5) kommt vom Hintergrund, der
durch die Lücken des Schriftzugs scheint. `[GEMESSEN]`

### 3.3 Walzenfeld: pixelgleich

Box `CELL_CORNER_TL = [630, 145, 45, 45]`, Zelleninneres ohne Symbol:

| | R | G | B | S |
|---|---|---|---|---|
| Basis t = 12 | 39,0 | 39,0 | 39,0 | 0,0 |
| Freispiel t = 44 | 39,0 | 39,0 | 39,0 | 0,0 |

Box `CELL_GAP_V = [830, 300, 14, 300]`, die Trennleiste zwischen zwei Walzen:
Basis RGB (102,5 / 102,4 / 103,5) → Freispiel RGB (102,5 / 102,4 / 103,5). `[GEMESSEN]`

**Die Zellfarbe ist in beiden Zuständen exakt RGB 39/39/39.** Kein Level Unterschied. Das ist
die härteste Version der Regel: Motor Ways ändert im Freispiel **ausschließlich das
Hintergrundbild und die Bedienleiste.**

Die Feldfläche insgesamt (`FIELD = [620, 150, 860, 850]`) steigt von Y 79–93 auf Y 89–101. Das
sind nicht die Zellen, das ist der weiße Showroom, der durch die Lücken zwischen den Zellen
durchscheint. `[GEMESSEN]`

### 3.4 Zusätzliche Ebenen

`[BEOBACHTET]`

1. **Multiplikator-Chips**: rechts unten in jeder Zelle steht im Basisspiel durchgehend „×1".
   Im Freispiel stehen dort ×1, ×2, ×3 gemischt — der Zähler wächst pro Gewinnposition und
   bleibt für den ganzen Bonus stehen. Das ist die einzige Änderung **innerhalb** des Felds, und
   sie ist Text, kein Artwork.
2. **Statusfeld statt Spinknopf**: der große Drehknopf rechts in der Leiste verschwindet und
   wird durch zwei gestapelte Kästchen ersetzt, „GESAMTGEWINN $0.60" (cyan) und „FREISPIELE 9".
   Mittlerer Absolutabstand in der linken UI-Box **47,94**, 0 % identisch. `[GEMESSEN]`

Keine Partikel, keine Vignette, keine Figuren. Passt zur Paperclip-Linie „Wirkung durch
Weglassen" aus `paperclip-motorways.md`.

### 3.5 Der Übergang

Fenster t = 35,0 bis 46,998, 685 Quellframes. `[GEMESSEN]`

| von → bis | Dauer | was passiert |
|---|---|---|
| 36,865 / 37,548 / 39,665 | je ~150 ms | Vorab: kurze Aufblitzer beim Landen der FS-Symbole |
| 39,648 | — | letzter voller Basis-Frame (`BG_TOPRIGHT_Y` 108,5) |
| 39,665 → 40,015 | **350 ms** | Abblende auf Dunkel (`BG_TOPRIGHT_Y` 108,5 → 45,4, −58 %) |
| 40,015 → 42,265 | 2,25 s | Karte „ENGINE BONUS / 10 FREE SPINS" steht — **klickgesteuert** |
| 42,282 → 42,932 | **650 ms** | Aufblende in den Showroom (`BG_TOPRIGHT_Y` 45,4 → 193,6, `S` 18,7 → 1,1) |

Reine Maschinenzeit: **350 + 650 = 1,0 s.** Auffällig: die **Aufblende ist fast doppelt so lang
wie die Abblende** (650 gegen 350 ms). Man nimmt schnell weg und gibt langsam wieder her — das
ist das, was den Wechsel als Ankunft lesen lässt.

Die Karte selbst nennt drei Zeilen Regel: „WINNING A POSITION INCREMENTS ITS MULTIPLIER /
MULTIPLIERS ARE PERSISTENT FOR THE BONUS / PRESS TO CONTINUE". `[BEOBACHTET]`

### 3.6 Kaufmenü — drei Karten, zwei Knopffarben

`[BEOBACHTET]` bei t = 26,5. Der Hintergrund wird stark weichgezeichnet **und** abgedunkelt
(`BG_TOPRIGHT_Y` 108,2 → 54,4, hf 7,94 → 4,42 — halbe Detaildichte). `[GEMESSEN]`

| Karte | Volatilität | Preis | ×Einsatz | Knopf |
|---|---|---|---|---|
| EXTRA CHANCE | 4 von 5 Blitzen | $3,00 | 3× | **ACTIVATE**, bernstein |
| ENGINE BONUS | 4 von 5 | $100,00 | 100× | **BUY**, cyan |
| NITRO BONUS | 5 von 5 | $300,00 | 300× | **BUY**, cyan |

Aufbau jeder Karte, von oben nach unten: **Vorschaubild der Mechanik** (die FS-Symbole; eine
Multiplikatorreihe ×10 ×10 ×10 ×10; eine Reihe ×? ×? ×? ×?), **Name**, **Blitzskala**,
**Preis groß**, **Knopf**. Die Karten sind weiße Milchglasplatten mit weichem Schatten,
großzügig verrundet — dieselbe Oberflächensprache wie die Symbole.

**Die Knopffarbe trennt zwei Kaufarten:** bernstein = ein Modifikator, der auf normale Drehs
gelegt wird; cyan = direkter Sprung ins Feature. Das ist eine Farbcodierung, kein Dekor.

Bestätigung ist ein zweiter Schritt: eine schmale Karte mit Titel, drei Zeilen Erklärung,
Preis und „CONFIRM". `[BEOBACHTET]` bei t = 28,5.

---

## 4. Graffiti Ways — anderer Ort, gleiches Licht; zwei Bonusstufen, ein Bonus-Artwork

### 4.1 Hintergrund: Bildtausch fast ohne Helligkeitsänderung

Basis aus t = 14 / 20 / 30, Freispiel aus t = 78 / 86 / 92. `[GEMESSEN]`

| Box | | Y | S | Hue |
|---|---|---|---|---|
| `BG_LEFT = [60,200,380,600]` | Basis | 69,4 | 58,9 | 272° |
| | Freispiel | 70,7 | 52,0 | 252° |
| | | **+2 %** | −6,9 | **−20°** |
| `BG_RIGHT = [1700,200,380,600]` | Basis | 80,2 | 60,1 | 222° |
| | Freispiel | 88,6 | 47,5 | 241° |
| | | **+10 %** | −12,6 | **+19°** |
| `BG_TOPRIGHT = [1740,120,320,220]` | Basis | 65,8 | 62,9 | 238° |
| | Freispiel | 81,2 | 56,0 | 227° |
| | | **+24 %** | −6,9 | −11° |

Mittlerer Absolutabstand: 45,97 / 56,19 / 61,02, jeweils **0,0 % identische Pixel**. Kontrolle
Basis gegen Basis: 0,61 / 0,73 / 0,68, 94–95 % identisch. `[GEMESSEN]`

**Also ein vollständiger Bildtausch — bei praktisch gleicher Helligkeit und um höchstens 20°
verschobenem Farbton.** Das ist die dritte Variante: Hazakura ändert das Licht (−80 %), Motor
Ways ändert das Licht andersherum (+80 % und entsättigt), Graffiti Ways ändert nur den **Ort**.
Bahnsteig wird Tunnel, das violett-blaue Kunstlicht bleibt.

Die Sättigung fällt in allen drei Boxen um 7 bis 13 Punkte, die Detaildichte bleibt bei
hf ≈ 1,6–1,7. Der Tunnel ist eine Perspektivflucht mit Säulen, der Bahnsteig eine flache Wand —
gleiche Malweise, gleiche Unschärfe, andere Tiefe. `[BEOBACHTET]`

### 4.2 Rahmen und Feld: pixelgleich

Der Rahmen ist eine U-Bahn-Wagenfront mit Graffiti-Schriftzug auf dem Dach, zwei roten Lampen
und grauen Scheinwerferringen unten.

| Box | Basis → Freispiel | Kontrolle Basis→Basis |
|---|---|---|
| `FRAME_TAG = [620, 90, 700, 60]` | meanabs **0,84**, 88,5 % identisch | 0,80, 89,3 % |
| `FRAME_RAIL = [540, 400, 60, 400]` | meanabs **0,54**, 94,2 % identisch | 0,52, 94,6 % |
| `FRAME_CARBODY = [560, 980, 1000, 60]` | meanabs **1,21**, 84,4 % identisch | 0,61, 94,0 % |

**Rahmen unangetastet.** `[GEMESSEN]` Absolutwerte zur Kontrolle, `FRAME_TAG`:
Basis Y 110,5 / RGB (110,4 / 111,2 / 106,9) → Freispiel Y 110,5 / RGB (110,4 / 111,2 / 106,9).
`FRAME_RAIL`: beide Y 59,5 / RGB (79,3 / 41,1 / 102,3) / Hue 258°.

Das Feld (`FIELD = [660, 200, 800, 780]`): Basis Y 70,2 / S 65,3 / Hue 241°, Freispiel
Y 71,2 / S 63,2 / Hue 249°. Innerhalb der Streuung, die schon zwischen zwei Basis-Frames
auftritt. Unverändert. `[GEMESSEN]`

### 4.3 Der stärkste Befund: zwei Bonusstufen, ein Freispiel-Artwork

Graffiti Ways hat **BONUS** (5 Freispiele, $100) und **SUPER BONUS** (6 Freispiele, $500).
Vergleich der Freispiele beider Stufen, dieselben Boxen, t = 86 gegen t = 140:

| Box | meanabs | identisch |
|---|---|---|
| `FRAME_TAG` | 0,82 | 88,6 % |
| `FRAME_RAIL` | 0,53 | 94,4 % |
| `FRAME_CARBODY` | 0,63 | 93,5 % |
| `BG_LEFT` | 0,63 | 94,7 % |
| `BG_RIGHT` | 0,65 | 94,3 % |
| `BG_TOPRIGHT` | 0,61 | 94,6 % |

**Alle sechs Werte liegen auf dem Kontrollniveau (0,52–0,80).** Die Super-Freispiele benutzen
denselben Hintergrund, denselben Rahmen, dasselbe Feld wie die normalen Freispiele. `[GEMESSEN]`

Der Unterschied zwischen den Stufen wird **ausschließlich im Intro erzählt** — und zwar über
den Farbton:

| Intro | Box `BG_LEFT` Y | Hue | Box `BG_RIGHT` Hue | Box `FRAME_TAG` Hue |
|---|---|---|---|---|
| BONUS (t = 72,5) | 69,7 | **205°** türkis | 204° | 208° |
| SUPER BONUS (t = 117,0) | 74,3 | **28°** orange | 29° | 27° |
| Differenz | +7 % | **177°** | 175° | 179° |

**177° auseinander — praktisch exakt komplementär — bei fast gleicher Helligkeit (69,7 gegen
74,3).** `[GEMESSEN]` Dasselbe Tunnelbild, einmal kalt getönt, einmal warm. Dazu die
Symbolgruppe: drei Bonus-Figuren bei BONUS, fünf plus ein Diamantring bei SUPER BONUS.
`[BEOBACHTET]`

**Das ist die billigste brauchbare Zweitstufe, die man bauen kann:** ein Tönungsfilter, eine
Zeile Text, ein Symbol mehr. Für den Kunden direkt übertragbar.

### 4.4 Der Übergang: Blitzsalve statt Blende

Fenster t = 68,0 bis 79,998, 685 Quellframes. `[GEMESSEN]`

| von → bis | Dauer | was passiert |
|---|---|---|
| 71,215 | — | letzter voller Basis-Frame (`BG_LEFT_Y` 68,7, Blau−Rot +31,1) |
| 71,232 → 72,148 | **916 ms** | **Farbstroboskop.** Blau−Rot springt frameweise zwischen **+37 und −81**, Helligkeit zwischen 56 und 115. Rund 15 Umschläge in knapp einer Sekunde. |
| 72,248 → 72,682 | **434 ms** | Einblende auf das türkis getönte Tunnelbild, Rahmen verschwindet dahinter (`FRAME_TAG_Y` 110,6 → 50,3) |
| 72,682 → 73,982 | 1,30 s | Intro-Karte steht — **klickgesteuert** |
| 73,982 → 74,332 | **350 ms** | Abblende fast auf Schwarz (`BG_LEFT_Y` 79,4 → 38,9) |
| 74,332 → 74,882 | **550 ms** | Aufblende in die Freispiele, `FRAME_TAG_Y` zurück auf **110,6** — exakt der Basiswert |

Reine Maschinenzeit: **916 + 434 + 350 + 550 ≈ 2,25 s.** Deutlich mehr als bei den anderen
beiden, und die Sekunde Stroboskop ist der Grund. Graffiti Ways verkauft das Ereignis über
**Frequenz**, nicht über Kontrast: Es wird nicht dunkler, es flackert.

Auch hier: Abblende 350 ms, Aufblende 550 ms — dasselbe Verhältnis wie bei Motor Ways.

### 4.5 Gewinnpräsentation: abdunkeln

„TOTAL WIN 17.00" bei t = 99. Dieselben Boxen wie oben: `BG_LEFT` Y 70,7 → **38,1** (−46 %),
`FRAME_TAG` Y 110,5 → **24,0** (−78 %), `FIELD` Y 71,2 → 48,9. `[GEMESSEN]`

Der Rahmen wird also **stärker abgedunkelt als der Hintergrund** — er sinkt auf ein Fünftel,
der Hintergrund nur auf die Hälfte. Die Zahl steht als einziges helles Element im Bild.
Dieselbe Logik wie bei Motor Ways in `paperclip-motorways.md` §8: Aufmerksamkeit durch
Lichtentzug, nicht durch Zusatz.

Zwischenstufe für kleinere Gewinne: ein grünes Schrägband „NICE WIN 26.00" quer über das Feld,
ohne Abdunkeln. `[BEOBACHTET]` bei t = 132.

### 4.6 Kaufmenü — sechs Karten, zwei Knopffarben

`[BEOBACHTET]` bei t = 36,5. Kopfzeile „FEATURES" in Cyan, Schließkreuz rechts, **eine Reihe mit
sechs gleich großen Karten**, darunter mittig ein Einsatzsteller mit Guthaben.

| # | Karte | Blitze | Preis | ×Einsatz | Knopf |
|---|---|---|---|---|---|
| 1 | EXTRA CHANCE | 4 von 5 | $3,00 | 3× | **AKTIVIEREN**, blau |
| 2 | GRAFFITI SPIN | 5 von 5 | $100,00 | 100× | **AKTIVIEREN**, blau |
| 3 | MAX MODE | 5 von 5 | $1.000,00 | 1000× | **AKTIVIEREN**, blau |
| 4 | BONUS | 5 von 5 | $100,00 | 100× | **KAUFEN**, grün |
| 5 | SUPER BONUS | 5 von 5 | $500,00 | 500× | **KAUFEN**, grün |
| 6 | RANDOM BONUS („HIDDEN") | 5 von 5 | $500,00 | 500× | **KAUFEN**, grün |

Karteninhalt von oben: **Vorschaubild** (ein Screenshot-artiger Ausschnitt der Mechanik — „5×"
auf grünem Grund, „2X-10X" als Aufkleber, ein U-Bahn-Wagen, die Bonus-Figurengruppe, die Gruppe
mit Diamantring, ein Fragezeichen-Panel), **Name**, **Blitzskala**, **Preis**, **Knopf**.

**Blau = aktivieren, Grün = kaufen.** Dieselbe Zweiteilung wie bei Motor Ways, andere Farben.
Die Karte mit der niedrigsten Volatilität (EXTRA CHANCE, 4 von 5) ist auch die einzige mit
unvollständiger Blitzskala — der fünfte Blitz ist ausgegraut. `[BEOBACHTET]`

Hintergrund dahinter: abgedunkelt und weichgezeichnet, aber das Spielfeld bleibt lesbar
(`BG_TOPRIGHT` Y 65,8 → 40,6, hf 1,70 → 1,64). `[GEMESSEN]`

---

## 5. Die drei nebeneinander

### 5.1 Was sich ändert, in Zahlen

| | Hazakura | Motor Ways | Graffiti Ways |
|---|---|---|---|
| Hintergrund, Luma | **−80 %** (152 → 31) | **+80 %** (108 → 194) | **+2 bis +24 %** |
| Hintergrund, Hue | +29° | **+165°** (23 → 188) | −20° bis +19° |
| Hintergrund, Sättigung | +6 (53 → 59) | **−17 (18 → 1)** | −7 bis −13 |
| Hintergrund, meanabs | 123,4 | 84–103 | 46–61 |
| Rahmen | −8 % Luma, Hue **0°** | **pixelgleich** (0,56 vs 0,53) | **pixelgleich** (0,54 vs 0,52) |
| Walzenfeld | **pixelgleich** (171,2/133,7/92,0) | **pixelgleich** (39/39/39) | unverändert |
| Symbolpalette | Hue −3°, S +3 | unverändert | unverändert |
| Zusatzebenen | 3 dazu, 2 weg | 1 dazu, Spinknopf weg | 1 dazu, Kaufknopf weg |
| Übergang, Maschinenzeit | ~530 ms | ~1000 ms | ~2250 ms |
| Abblende / Aufblende | 183 / 248 ms | **350 / 650 ms** | **350 / 550 ms** |

### 5.2 Drei Wege, dasselbe Ziel

Jeder der drei tauscht den Hintergrund, aber jeder verschiebt eine **andere Achse**:

- **Hazakura verschiebt das Licht nach unten.** Tag zu Nacht, −80 % Helligkeit. Dieselbe
  Szenerie, andere Uhrzeit. Kosten: ein zweites Hintergrundbild derselben Kulisse.
- **Motor Ways verschiebt das Licht nach oben und die Farbe heraus.** Dunkle warme Werkstatt zu
  hellem neutralem Showroom. +80 % Helligkeit, Sättigung fällt auf 1. Kosten: ein zweites,
  völlig anderes Hintergrundbild.
- **Graffiti Ways verschiebt den Ort, nicht das Licht.** Bahnsteig zu Tunnel, gleiche
  Helligkeit, gleiche Farbstimmung, andere Tiefenwirkung. Kosten: ein zweites Hintergrundbild —
  und dafür kein zweites Set für die zweite Bonusstufe.

`[VERMUTET]` Der Grund, warum keiner Rahmen oder Feld anfasst: das sind die beiden Elemente, die
in jedem Screenshot, jedem Werbebild und jeder Lobby-Kachel zu sehen sind. Wer sie ändert,
ändert die Identität des Spiels. Wer nur den Hintergrund ändert, bekommt ein Ereignis, ohne
dafür zu bezahlen.

### 5.3 Kaufmenüs nebeneinander

| | Hazakura | Motor Ways | Graffiti Ways |
|---|---|---|---|
| Optionen | **1** | **3** | **6** |
| Preisstaffel (×Einsatz) | 80× | 3× / 100× / 300× | 3× / 100× / 1000× / 100× / 500× / 500× |
| Spreizung | — | 100× | **333×** |
| Volatilitätsanzeige | nein | 4–5 Blitze | 4–5 Blitze |
| Vorschaubild pro Option | nein | ja | ja |
| Zwei Knopffarben | nein | bernstein / cyan | blau / grün |
| Bestätigungsschritt | nein | ja | ja |
| Hintergrund im Menü | abgedunkelt | abgedunkelt **+ unscharf** | abgedunkelt + unscharf |
| Menü im Spielstil gebaut | **ja**, Tempeltor | nein, neutrale Milchglaskarten | nein, dunkle Slab-Karten |

Muster, das in beiden Mehroptionen-Menüs auftaucht `[GEMESSEN]` an den Preisen:

1. **Immer ein Billigeinstieg bei 3× Einsatz** — bei beiden exakt $3,00. Der ist kein Bonuskauf,
   sondern ein Chancen-Modifikator für normale Drehs.
2. **Der erste echte Bonuskauf liegt bei 100×.** Bei beiden.
3. Darüber Stufen bei 300× / 500× / 1000×.
4. **Die Knopffarbe trennt Modifikator von Bonuskauf**, nicht die Position in der Reihe. Bei
   Graffiti stehen die drei blauen links, die drei grünen rechts — aber die Farbe ist das
   Signal, die Reihenfolge folgt ihr nur.
5. **Zwei Optionen dürfen denselben Preis haben** (Graffiti: SUPER BONUS und RANDOM BONUS je
   $500). Unterschieden werden sie über das Vorschaubild, nicht über den Preis.

Kartenaufbau, bei beiden identisch, fünf Zeilen: **Bild → Name → Volatilitätsblitze → Preis →
Knopf.** Das Bild ist keine Illustration, es ist ein Ausschnitt der Mechanik, den man im Spiel
wiedersieht.

---

## 6. Rezept, falls wir das nachbauen wollen

1. **Zwei Hintergrundbilder, sonst nichts am Artwork.** Rahmen und Walzenfeld werden für den
   zweiten Zustand nicht neu erzeugt. Wenn ein Bildmodell sie mitrendert, zurückschneiden und
   das Original wieder drüberlegen.
2. **Eine Achse verschieben, nicht drei.** Entweder Licht runter (Hazakura), oder Licht hoch und
   entsättigen (Motor Ways), oder Ort wechseln bei gleichem Licht (Graffiti). Die Zahlen für
   „spürbar" liegen bei ±80 % Luma oder ~165° Hue oder einem vollständigen Motivtausch bei
   gleicher Helligkeit. Alles darunter merkt niemand.
3. **Rahmen, falls überhaupt, nur nachbelichten.** Hazakura ändert am Holz nur die Helligkeit
   (−8 %) und lässt Hue und Sättigung stehen. Eine dunkle Multiply-Ebene mit Vertikalverlauf,
   fertig. Niemals umfärben.
4. **Eine Zählertafel dazu, die Steuerelemente weg.** Kauf-Knopf und Einsatz-Schalter
   verschwinden im Freispiel bei allen dreien. Die Tafel darf farbiger sein als ihre Umgebung
   (Hazakura: +34 Sättigungspunkte bei gleicher Helligkeit) — das ist billiger und lesbarer als
   heller.
5. **Übergang: schnell wegnehmen, langsam zurückgeben.** Abblende 180–350 ms, Aufblende
   250–650 ms, Aufblende in beiden Mehrschritt-Fällen **1,6 bis 1,9 mal so lang** wie die
   Abblende. Dazwischen eine Karte, die auf Klick wartet — keiner der drei erzwingt eine Dauer.
6. **Zweite Bonusstufe kostet einen Tönungsfilter.** Graffiti Ways beweist, dass zwei
   Bonusstufen mit einem einzigen Freispiel-Artwork auskommen, wenn das Intro einmal bei Hue
   205° und einmal bei Hue 28° getönt wird — 177° auseinander, gleiche Helligkeit.
7. **Kaufmenü: drei bis sechs Karten, Staffel 3× / 100× / 300–1000×, zwei Knopffarben.**
   Fünf Zeilen pro Karte: Bild, Name, Blitze, Preis, Knopf. Der Billigeinstieg bei 3× ist ein
   Modifikator, kein Bonus — die Knopffarbe muss das sagen.
8. **Menü darf im Spielstil gebaut sein (Hazakura) oder neutral (Paperclip, Graffiti).** Beides
   trägt. Was nicht trägt: halb im Stil, halb neutral.

---

## 7. GAPS

- **Symbolpalette nur aggregiert gemessen.** Es fehlt der Vergleich desselben Symbols an
  derselben Position in beiden Zuständen. Dafür bräuchte man eine Symbolerkennung oder gezielt
  gesuchte Frames, in denen dasselbe Symbol an derselben Zelle liegt.
- **Kein Ton.** Alle Aussagen zum Übergang sind rein visuell. Wie viel von der
  Ereignis-Wirkung am Audio hängt, ist offen.
- **Hazakura: Gewinnpräsentation nur beschrieben.** Die Schriftrolle mit „44.40" (t = 117,5) ist
  nicht mit Boxen gegen den Freispiel-Zustand vermessen worden.
- **Motor Ways: nur ein Freispiel-Durchlauf.** Ob der Showroom-Hintergrund bei jedem Bonus
  derselbe ist oder rotiert, ist nicht geprüft. Teil 1 der Aufnahme liegt daneben und ist für
  Zustände noch nicht durchgesehen.
- **Graffiti Ways: MAX MODE und GRAFFITI SPIN nicht gesehen.** Beide sind im Kaufmenü als
  Aktivieren-Optionen gelistet; in der Aufnahme wird nur EXTRA CHANCE und die beiden
  Bonuskäufe ausgelöst. Ob MAX MODE einen eigenen Zustand hat, ist offen — bei $1.000 Preis
  `[VERMUTET]` ja.
- **Übergänge nur je einmal beobachtet.** Die Millisekundenwerte sind Einzelmessungen, keine
  Mittelwerte über mehrere Auslösungen.
- **Keine Messung der Bonus-Trefferanimation im Feld** (Hazakura dunkelt das Brett bei der
  Scatter-Landung 320 ms auf `FIELD_Y` 39 ab). Das ist eine eigene Kategorie und gehört
  eigentlich zu Anticipation, nicht zu Zustandsdesign.
