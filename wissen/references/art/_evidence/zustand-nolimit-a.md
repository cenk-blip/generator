# Zustandsdesign — Nolimit City, Teil A

Titel: **Mental**, **San Quentin xWays (Teil 2)**, **Punk Rocker**.

Frage, die dieses Dokument beantwortet: *Wie viel aendert sich beim Sprung vom Basisspiel in die
Freispiele, und was bleibt gleich, damit man das Spiel noch wiedererkennt?*

Quellen (alle 2114x1178, ReplayKit-Aufnahmen, **variable Framerate** — Bilddauern wechseln
zwischen 16.7 ms und 33.3 ms im selben Clip. Alle Zeiten sind PTS in Sekunden, nie Framenummern):
- `C:\Users\noski\Desktop\SLOT REF CORPUS\ways\mental no limit part 2.mp4` (160.30 s)
- `C:\Users\noski\Desktop\SLOT REF CORPUS\ways\san quentin part 2.mp4` (71.16 s)
- `C:\Users\noski\Desktop\SLOT REF CORPUS\ways\punk rocker no limit.mp4` (141.25 s)

Kennzeichnung: **[GEMESSEN]** aus Pixeln gerechnet, Boxkoordinaten dabei. **[BEOBACHTET]** im
Frame sichtbar, nicht gerechnet. **[VERMUTET]** Schluss, nicht belegt.

Alle Boxen sind `[x, y, Breite, Hoehe]` in Originalpixeln 2114x1178 und in **beiden** Zustaenden
identisch. Y = Luma 0..255 (BT.601), S = HSV-Saettigung 0..100, H = Farbwinkel in Grad.
Werkzeuge: `_evidence\tools\probe.py`, dazu `ffmpeg -copyts -ss <t> -i <datei> -vf showinfo`
fuer Einzelbilder mit echtem PTS und `crop,signalstats,metadata=print` fuer Bild-fuer-Bild-Kurven.

---

## 0. Kurzfassung — die drei Hebel

Alle drei Spiele beantworten die Frage *"wie fuehlt sich der Wechsel wie ein Ereignis an"*
verschieden, aber sie ruehren **denselben Kern nicht an**.

| | Mental | San Quentin | Punk Rocker |
|---|---|---|---|
| Hebel | **Kontrast** | **Farbtemperatur** | **Schleier** |
| Hintergrundbild | anderes Gemaelde (r = 0.19 / −0.19) | anderes Gemaelde (r = −0.01 / −0.05) | **dasselbe** Gemaelde (r = 0.958) |
| Luma Umgebung | −87 bis −90 % | −10 % oben, −58 % unten | −55 bis −72 % |
| Hue Umgebung | 26° → 19° (−7°) | **228° → 47°** (blau → rot) | 27° → 30° (+3°) |
| Saettigung Umgebung | Blaukanal auf 0 gedrueckt | +76 % | −49 bis −51 % |
| Walzenfeld Luma | **+9 %** | −47 % | +11 % |
| Rahmen | unveraendert (Y = 0 in beiden) | **unveraendert, r = 0.998** | unveraendert |
| Kopfleiste ueber dem Feld | Text-Asset bleibt | — | **komplett getauscht** |
| Uebergang | **harter Schnitt** ≤33 ms + Cutscene | Kreuzblende **617 ms** | Abdunkeln in **120 ms** + Overlay |

Der gemeinsame Nenner: **das Walzenfeld selbst — Rahmen, Zellenraster, Symbolzeichnung,
Symbolpalette — bleibt in allen drei Spielen unangetastet.** Der Zustandswechsel passiert im
Ring *um* das Feld herum und in der Leiste *ueber* dem Feld.

---

## 1. Mental

### 1.1 Gefundene Zustaende

| Zustand | PTS-Fenster (Teil 2) | Beleg |
|---|---|---|
| Basisspiel | 0.00 – 27.865 | `m2_2.0.png`, `m2_25.0.png` |
| Kaufmenue `Nolimit Bonus` | ~15 – 18 | `m2_16.0.png` (vier Optionskarten + Preise) |
| Bonus-Intro A, Vollbild-Cutscene | 27.898 – 29.60 | `m2_28.5.png` |
| Bonus-Intro B, Pergamentkarte + FORTFAHREN | 29.83 – 32.948 | `m2_30.5.png` |
| Freispiele | 33.45 – ~125.4 und weiter | `m2_35.0.png`, `m2_44.0.png`, `m2_100.0.png` |
| Gewinnpraesentation (Patientenakte) | ab 125.41, mehrfach | `m2_128.5.png`, `m2_136.5.png` |

### 1.2 Feldgeometrie [GEMESSEN]

Spaltenprofil ueber `m2_25.0.png` und `m2_44.0.png`, y = 200..1100 gemittelt:
- Reinschwarzer Rand (Y = 0.0 exakt) bei x = 446..456 und x = 1648..1656, y = 148..156 und
  y = 1136..1148 — **in beiden Zustaenden identisch**.
- Feldinneres: **x 458..1646, y 158..1136**, also 1188 x 978 px. Fuenf Walzen, 237.6 px breit.
  Zeilenzahl pro Walze variiert (3 bis 6, xWays), in beiden Zustaenden.

Mental hat **keinen ornamentalen Rahmen**. Der "Rahmen" ist eine harte schwarze Ausblutung von
8–10 px. Das ist die Nullreferenz: was gar nicht existiert, kann sich auch nicht aendern.

### 1.3 Basisspiel (25.015 s) gegen Freispiele (44.015 s), gleiche Boxen [GEMESSEN]

| Box | Basis Y | Frei Y | Delta | Basis RGB | Frei RGB |
|---|---|---|---|---|---|
| `BG_L_wall [80,300,300,500]` | 69.5 | **7.1** | −89.8 % | 105.0 / 60.1 / 24.6 | 15.4 / 4.2 / **0.0** |
| `BG_R_wall [1720,300,300,500]` | 55.0 | **7.3** | −86.7 % | 78.0 / 49.6 / 22.4 | 15.3 / 4.7 / **0.1** |
| `BG_lamp [880,10,360,120]` | 145.6 | 41.2 | −71.7 % | 189.7 / 142.9 / 44.0 | 70.2 / 33.5 / 4.6 |
| `BG_floor_L [60,950,340,200]` | 53.9 | 23.3 | −56.8 % | 85.3 / 46.5 / 9.1 | 33.2 / 22.4 / 2.0 |
| `FIELD_all [458,158,1188,978]` | 100.3 | **108.9** | **+8.6 %** | 143.0 / 90.6 / 38.7 | 153.3 / 97.9 / 49.0 |
| `FIELD_topstrip [660,160,600,170]` | 80.4 | 81.9 | +1.9 % | 126.0 / 69.1 / 19.0 | 125.4 / 69.9 / 29.8 |
| `FRAME_left [444,300,12,700]` | Median **0.0** | Median **0.0** | 0 | — | — |

**Hintergrund.** Anderes Bild, nicht dasselbe Bild abgedunkelt. Strukturkorrelation der
Luma-Kanaele in derselben Box: `BG_L` **r = 0.191**, `BG_R` **r = −0.185**. Zum Vergleich zwei
Basisframes gegeneinander: r = 0.999.
Sichtbar [BEOBACHTET]: Basis = Heizungskeller-Korridor, gefliestes Mauerwerk mit sichtbarem
Fugenraster, Rohre, Deckenbalken, vergitterte Fensterfelder links und rechts, Deckenlampe mit
warmem Kegel. Freispiele = ein anderer Raum, unscharf: ein Tisch, Glasflaschen auf einer Ablage
links, eine an einem Kabel haengende Lampe rechts, Fliesenraster, alles in tiefem Rotorange.

**Blaukanal.** Basis `BG_L`: B-Maximum 110, 84.7 % aller Pixel haben B > 8.
Freispiele: B-Maximum **4**, **0.0 %** der Pixel haben B > 8. Der Blaukanal wird im
Freispielhintergrund praktisch auf null gefahren. Kanalverhaeltnis R:G:B geht von
1 : 0.57 : 0.23 auf 1 : 0.27 : **0.00**.

**Schaerfe.** Mittlerer Betrag des Luma-Gradienten in `BG_L`: 2.71 → 0.12. Auf die eigene
Helligkeit normiert (grad / Y): 0.039 → 0.016. Der Freispielhintergrund traegt also nicht nur
weniger Licht, er traegt auch **relativ halb so viel Detailkontrast** — er ist defokussiert.

**Deckenlampe als Anker.** Box `BG_lamp` korreliert mit **r = 0.833** zwischen den Zustaenden.
Die Lampe sitzt an derselben Stelle, in derselben Form; sie ist nur dunkler und bekommt einen
roten Halo-Ring [BEOBACHTET]. Sie ist das einzige Hintergrundobjekt, das ueberlebt.

**Walzenfeld.** Fast unveraendert: Y 100.3 → 108.9, Medianhue 28.2° → 27.1°
(**Δ 1.1°**), Saettigung 75.2 → 70.3. Das ist der Kern der Sache.

**Kontrastverhaeltnis Feld zu Umgebung** [GEMESSEN, abgeleitet]:

| | Basis | Freispiele | Faktor |
|---|---|---|---|
| Feld : linke Wand | 100.3 / 69.5 = **1.44 : 1** | 108.9 / 7.1 = **15.3 : 1** | 10.6 x |
| Feld : rechte Wand | 100.3 / 55.0 = **1.82 : 1** | 108.9 / 7.3 = **14.9 : 1** | 8.2 x |

Das ist Mentals ganze Zustandsidee in einer Zahl: **das Feld bleibt gleich hell, der Raum geht
aus.** Aus einem knapp 1.6 : 1 Verhaeltnis wird 15 : 1. Der Blick hat in den Freispielen
nirgendwo mehr hin ausser auf die Walzen.

### 1.4 Zusaetzliche Ebenen [BEOBACHTET / GEMESSEN]

- **Freispielzaehler**, neu: weisser abgerundeter Rechteckrahmen ohne Fuellung, Ziffer weiss.
  Gemessene Bounding-Box `x 1917..2077, y 825..959`, also **160 x 134 px**.
- **Roter Halo-Ring** um die Deckenlampe.
- **Sammelboxen unter Walze 2 und 4** bleiben, sie sind **kein** Freispiel-Element: dieselben
  Rahmen an derselben Stelle, Basis liest `1/4` und `1/6`, bei 44.0 s `2/4` und `2/6`, bei
  100.0 s `4/4` und `6/6`. Der Fortschritt wird ueber den Zustandswechsel hinweg getragen.
- **Kopfzeile** `Ways 144` (Basis) / `Ways 384` (Freispiele) und das `xWays xSplit xNudge`-Logo:
  gleiches Asset, gleiche Position, nur andere Ziffern.

### 1.5 Der Uebergang, Millisekunden ueber PTS [GEMESSEN]

Bild-fuer-Bild-Kurve, `crop=300:500:80:300` (linke Wand) und `crop=1188:978:458:158` (Feld):

| PTS | Ereignis | Messwert |
|---|---|---|
| 27.8650 | letzter Basisframe | Wand Y = 74.78 |
| **27.8983** | **harter Schnitt in die Cutscene**, ein Bild, ≤ 33.3 ms | Wand Y = **22.14** (−70.4 %), U 107.75 → 124.73, V 148.99 → 141.91 |
| 27.898 → 28.248 | Cutscene-Illustration blendet sich auf, **350 ms** | Feld-Y 24.99 → 53.17, danach flach |
| 28.25 → 29.58 | Cutscene steht still, **1.33 s** | Feld-Y 53.17 konstant |
| 29.58 → 29.83 | **Auflösung auf die Pergamentkarte, 250 ms** | Box `[560,120,300,250]` Y 56.64 → 29.07 |
| 29.83 → 32.948 | Karte `11 / Mental Freespins` + Knopf `FORTFAHREN` steht, spielergesteuert | hier 3.12 s |
| 32.9817 | Klick, ein Bild Abdunkeln | Feld-Y 55.45 → 53.42, Wand 22.12 → 17.04 |
| 32.982 → 33.448 | **Kreuzblende auf das Freispielfeld, 467 ms**, glatte Rampe +2 bis +4 Y pro Bild | Feld-Y 53.42 → 112.14, Wand 17.04 → 22.57 |

**Gesamt vom Schnitt bis zum stabilen Freispielfeld: 5.58 s**, davon 3.12 s Wartezeit auf den
Spieler. Der maschinelle Anteil ist **2.46 s**: 350 ms Aufblenden, 1.33 s Standbild, 250 ms
Auflösung, 467 ms Kreuzblende, plus ein Einzelbildschnitt am Anfang.

Bemerkenswert: **der Eintritt ist ein Schnitt, der Austritt eine Blende.** Der Schnitt setzt den
Bruch, die Blende naeht ihn wieder zu.

Bildinhalt der Cutscene [BEOBACHTET]: Vollbild-Illustration einer Gummizelle, ein kahler Patient
mit Lederriemen auf einen Stuhl geschnallt, ein Tisch mit Fesseln und einem blutigen Skalpell,
`MENTAL FREESPINS` in schwarzer, tropfender Handschrift an die Wand gemalt, blutige Handabdruecke
links und rechts, eine Neonroehre oben. Alles in Rot mit gelbem Schluessellicht auf Gesicht und
Zwangsjacke. Der HUD-Balken unten (GESAMTKOSTEN / EINSATZ / GUTHABEN) bleibt sichtbar.

### 1.6 Randnotiz zum Kaufmenue (`m2_16.0.png`) [GEMESSEN]

Gehoert eigentlich in den Kaufmenue-Teil, ist aber hier belegt und zu praezise zum Wegwerfen.
Vier Karten in einem 2x2-Raster hinter einem dunklen Schleier, Kopfzeile `Nolimit Bonus` als
pinkfarbene Pille mit gelbem Blitz, Schliessen-X oben rechts. Jede Karte zeigt **das
Ausloesemuster in Scattersymbolen** statt einer Beschreibung, darunter die Spanne der Freispiele,
darunter der Preis mit Kirschsymbol:

| Karte | Freispiele | Preis |
|---|---|---|
| `Autopsy Freespins` | 8–11 | **80** |
| `Lobotomy Freespins` | 9–13 | **230** |
| `Mental Freespins` | 10–15 | **1 000** |
| Zufallskarte, `50 % / 40 % / 10 %` | — | **232** |

**Die Zufallskarte ist exakt der wahrscheinlichkeitsgewichtete Mittelwert der drei festen
Optionen**: 0.50 x 80 + 0.40 x 230 + 0.10 x 1000 = 40 + 92 + 100 = **232**. Kein Aufschlag,
kein Abschlag. Preisspanne der Leiter insgesamt 80 bis 1 000, also Faktor **12.5**.

### 1.7 Gewinnpraesentation [GEMESSEN / BEOBACHTET]

Kurve `crop=1188:978:458:158`, Fenster 124–134 s:
- 125.378 → 125.412: **schwarzer Blitz**, Feld-Y 38.91 → 25.28 → 22.41, zwei Bilder, **~66 ms**.
- 125.412 → 125.528: **Karte klappt auf, ~150 ms**, Feld-Y 22.41 → 65.67 → 90.98 → 100.82.
- Danach haelt die Karte; im Feldmittel pulst es alle **~4.0 s** (Peaks 125.5, 129.5, 133.5).
  [VERMUTET] das sind die Stufen des hochzaehlenden Betrages.

Gestaltung [BEOBACHTET]: eine gerissene Pergamentakte, Schreibmaschinen-Kopfzeile
`Tragic state / Patient: 4 / Age: 19` bzw. `Last chance for improvement / Patient: 3 / Age: 45`
bzw. `Before the noise / Patient: 5 / Age: 27` — also **pro Auftritt ein anderer Patiententext**.
Der Betrag steht in einer lava-texturierten Versalienschrift mit schwarzer Kontur. Links im
Anschnitt eine blasse Skelettzeichnung, darueber ein duenner dunkler Fadenkreuzring. Der
Freispielzaehler bleibt rechts sichtbar, die Karte laeuft also **waehrend** der Freispiele.

---

## 2. San Quentin xWays

Die Aufnahme laeuft rueckwaerts durch die Zustaende: 0 – 65.4 s Freispiele, 65.5 – 67.5 s
Abschlussbild, ab 67.6 s Basisspiel. Das liefert den Uebergang in der Richtung Freispiele →
Basis; er ist ein Kreuzblende und in der Gegenrichtung [VERMUTET] gespiegelt.

### 2.1 Gefundene Zustaende

| Zustand | PTS-Fenster | Beleg |
|---|---|---|
| Freispiele | 0 – 65.42 | `sq_8.0.png`, `sq_32.0.png`, `sq_44.0.png` |
| Gewinnpraesentation | ~59.5 – 62.4 | `sq_60.5.png` |
| Freispiel-Abschluss (Summenbild) | 65.53 – 67.50 | `sqx_66.5.png` |
| Basisspiel | 67.64 – 71.16 | `sq_68.5.png`, `sq_70.5.png` |

### 2.2 Feldgeometrie [GEMESSEN]

- Heller Rahmenbalken: links x 548..554, rechts x 1544..1550, oben y 68..76, unten y 1086..1092.
- Feldinneres **x 556..1542, y 78..1086**, also 986 x 1008 px, fuenf Walzen.

### 2.3 Basisspiel (68.515 s) gegen Freispiele (32.000 s), gleiche Boxen [GEMESSEN]

| Box | Basis Y | Frei Y | Delta | Basis RGB | Frei RGB | Basis H | Frei H |
|---|---|---|---|---|---|---|---|
| `BG_topL [40,20,460,300]` | 110.7 | 98.2 | **−11.3 %** | 108.7 / 109.7 / **120.7** | **127.4** / 88.9 / 68.8 | 228.0° | **46.8°** |
| `BG_topR [1660,20,440,340]` | 120.7 | 109.0 | −9.7 % | 116.1 / 119.7 / **137.4** | **129.1** / 100.0 / 102.1 | 228.0° | 211.2° |
| `BG_midL [40,700,460,200]` | 103.5 | 43.3 | **−58.2 %** | 107.7 / 101.5 / 102.6 | 61.5 / 35.1 / 38.0 | | |
| `BG_botL [30,900,460,260]` | 102.0 | 43.3 | **−57.5 %** | 106.9 / 101.8 / 89.7 | 50.9 / 42.1 / 29.4 | | |
| `FRAME_top [600,66,900,14]` | 67.7 | 66.5 | **−1.8 %** | 54.2 / 70.5 / 88.6 | 56.6 / 68.0 / 84.8 | 215.1° | 213.3° |
| `FRAME_left [544,300,12,600]` | 83.0 | 82.9 | **−0.1 %** | 63.6 / 87.3 / 111.3 | 76.1 / 82.4 / 103.9 | 210.7° | 207.3° |
| `FIELD_all [558,80,984,1004]` | 81.9 | 43.8 | −46.5 % | 105.1 / 72.8 / 67.8 | 55.6 / 40.2 / 30.9 | | |

Saettigung `BG_topL`: **25.6 → 45.0**, also **+76 %**. `BG_topR`: 21.0 → 32.1, +53 %.

**Hintergrund.** Wieder ein anderes Gemaelde, hier noch eindeutiger: Korrelation `BG_topL`
**r = −0.009**, `BG_topR` **r = −0.047**. Basis [BEOBACHTET]: Gefaengnis von aussen bei
bedecktem Tageslicht — blaugraue Wolken, Wachturm, Stacheldrahtzaun, ein Mast mit vier
Ueberwachungskameras links und rechts, Schild `NO TRESPASSING`. Freispiele [BEOBACHTET]: der
Basketballplatz im Inneren bei Nacht, Ziegelwand mit eingeritzten Strichlisten und einem
Totenkopf-Graffito, ein rot durchleuchteter Stahltuerrahmen hinter dem Feld, Basketballkorb
rechts, `AUTHORIZED PERSONNEL ONLY` an der Wand.

**Das ist eine Temperaturumkehr, keine Abdunklung.** Die obere Bildhaelfte verliert nur ein
Zehntel ihrer Helligkeit, dreht aber von B-dominant (108.7 / 109.7 / **120.7**, Verhaeltnis
1 : 1.01 : 1.11) auf R-dominant (**127.4** / 88.9 / 68.8, Verhaeltnis 1 : 0.70 : 0.54). Der
Farbwinkel geht von 228° auf 47° Median, im saettigungsgewichteten Mittel von 232° auf 2.5°.

**Die untere Bildhaelfte verliert dagegen 58 %.** Der Grund ist eine **neue Ebene**: schwarze
Silhouetten von Haeftlingen im Vordergrund, links und rechts, mit erhobenen Armen und Handys
[BEOBACHTET]. Sie sind fast reines Schwarz (Y-p05 = 0.0 in beiden unteren Boxen) und ziehen den
Mittelwert nach unten, ohne dass das Gemaelde dahinter dunkler waere.

**Rahmen.** Das staerkste Ergebnis dieses Titels: der Stahlrahmen mit den Nietplatten ist
**pixelgleich**. Korrelation `FRAME_top` **r = 0.998**, `FRAME_left` **r = 0.985**,
Helligkeitsunterschied 1.8 % und 0.1 %, Farbwinkel 215° gegen 213°. Waehrend hinter ihm der
ganze Raum ausgetauscht und von Blau auf Rot gedreht wird, ruehrt Nolimit den Rahmen nicht an.

**Walzenfeld.** −46.5 % Luma. San Quentin geht hier den umgekehrten Weg zu Mental: das
Feld:Umgebung-Verhaeltnis faellt von 81.9 / 110.7 = **0.74 : 1** auf 43.8 / 98.2 = **0.45 : 1**.
Das Feld wird also *relativ dunkler*. Die Aufmerksamkeit kommt hier nicht ueber Kontrast,
sondern ueber Farbe und ueber die neue Silhouettenebene.

### 2.4 Layoutverschiebung [GEMESSEN]

Die gelbe Informationsspalte links (`GEWINNE BIS ZU 150 000 X` plus die xWays-Wegeplatte) ist
in beiden Zustaenden **exakt 440 px hoch** (Gelbmaske R>150, G>110, B<90):
- Basis: y **290..730**
- Freispiele: y **90..530**

Dasselbe Assetpaket, **um genau 200 px nach oben verschoben**. [VERMUTET] weil im Basisspiel
darunter der Kaufknopf `LOCKDOWN SPINS` und das Menue Platz brauchen, in den Freispielen nicht.
Die Plattenbeschriftung wechselt mit dem Zustand (`4000 Gewinnwege` gegen `2016 Gewinnwege`),
das Plattenmaterial — kratziges gelbes Emailleblech mit schwarzer Kontur — bleibt.

### 2.5 Zusaetzliche Ebenen

- Silhouettenpublikum unten links und unten rechts (neu in den Freispielen).
- Roter Tuerschein hinter dem Feld (neu).
- Freispielzaehler: `x 1917..2077, y 801..935`, **160 x 134 px** — dieselbe Komponente wie bei
  Mental, nur 24 px hoeher gesetzt.
- Die `JUMPING WILD OFFICER`-Abzeichensaeule rechts neben dem Feld ist in **beiden** Zustaenden
  da [BEOBACHTET], grau und ungefuellt.

### 2.6 Der Uebergang, Millisekunden ueber PTS [GEMESSEN]

Kurve `crop=460:300:40:20`, Fenster 62–71 s:

| PTS | Ereignis | Messwert |
|---|---|---|
| 65.4150 → 65.5317 | **Abdunkeln auf das Abschlussbild, 117 ms** | Y 70.31 → 39.90 (−43 %) |
| 65.53 → 67.498 | Abschlussbild steht, spielergesteuert (`FORTFAHREN`) | hier 1.97 s |
| **67.4983 → 68.1150** | **Kreuzblende zurueck ins Basisspiel, 617 ms** | Y 43.36 → 109.84; U 125.69 → **134.71**, V 129.63 → **126.01** |

Bei 67.55 s sind **beide Gemaelde gleichzeitig sichtbar** — Ziegelwand und Himmel mit
Kameramast liegen uebereinander. Das ist eine echte Auflösung, kein Schnitt. Der U/V-Verlauf
zeigt den Temperaturwechsel direkt: U steigt ueber 128 und V faellt unter 128, das heisst das
Bild dreht waehrend der Blende von Rot nach Blau.

Abschlussbild [BEOBACHTET]: ein schwarzer Schleier ueber dem Feldrechteck,
`GESAMTGEWINN 144.60` in Gelb, `GESPIELTE SPINS: 9`, darunter eine Reihe der eingesammelten
Symbolabzeichen, dann `FORTFAHREN` in einem duennen weissen Rahmen. Die Umgebung bleibt sichtbar
und gedimmt.

### 2.7 Gewinnpraesentation [BEOBACHTET]

Ein illustriertes Plakat, das **nur das Feldrechteck** ueberdeckt, nicht den ganzen Bildschirm:
Titel `SHOW ME THE MONEY` in orange-gruener Erpresserbrief-Typografie auf gekippten Papierstreifen,
darunter eine gezeichnete Figur, die Geldscheine wirft, gruener Hintergrund mit fliegenden Noten.
Der Betrag laeuft in Gelb unterhalb des Plakats hoch. Die Umgebung bleibt unveraendert.

---

## 3. Punk Rocker

### 3.1 Gefundene Zustaende

| Zustand | PTS-Fenster | Beleg |
|---|---|---|
| Vorschaltbild (Feature-Karussell, **kein** Kaufmenue) | 0 – ~5 | `pr_0.5.png` — Seite 1 von 3, drei Goldrahmen `RIOT` / `aNARchy Free Spins` / `CIVIL WAR Free Spins`, darunter `Gewinnen Sie über 15 000x einsatz`, Seitenpunkte und `FORTFAHREN` |
| Basisspiel | ~6 – 28.965 | `pr_10.0.png`, `pr_16.0.png`, `pr_20.0.png` |
| Bestaetigungsdialog | 23.415 – 24.765 | roter Modaldialog, `AKTIVIEREN` |
| Anspannung / Abdunklung | 28.965 – 38.9 | Hintergrund faellt schrittweise |
| Bonus-Intro (Overlay) | ~38.9 – 42.9 | `pr_40.5.png` |
| Freispiele | ~43 – 141 | `pr_56.0.png`, `pr_88.0.png` |
| Gewinnpraesentation | ~95 – 98, ~127 – 130 | `pr_96.5.png`, `pr_128.5.png` |

### 3.2 Feldgeometrie [GEMESSEN]

- Kopfleiste **y 138..232**, Symbolbereich **y 246..1134**, Feld **x 482..1618**, sechs Walzen.
- Die Kopfleiste ist in beiden Zustaenden **dasselbe Rechteck 1120 x 92 px bei (490, 140)**.

### 3.3 Basisspiel (16.000 s / 10.000 s) gegen Freispiele (88.013 s), gleiche Boxen [GEMESSEN]

| Box | Basis Y | Frei Y | Faktor | Basis S | Frei S | Basis H | Frei H |
|---|---|---|---|---|---|---|---|
| `BG_wall_L [60,350,340,600]` | 115.6 | 44.4 | **x 0.38** | 29.1 | 14.9 | 26.8° | 30.0° |
| `BG_phonebox [1880,350,220,650]` | 114.6 | 51.5 | x 0.45 | 51.4 | 27.0 | 9.1° | 7.5° |
| `BG_sign_R [1690,60,300,200]` | 126.0 | 37.4 | **x 0.30** | 35.3 | 20.9 | 26.7° | 22.5° |
| `BG_ceiling [700,20,500,100]` | 83.6 | 23.5 | x 0.28 | 23.5 | 13.8 | 25.2° | 30.0° |
| `BG_logo [60,40,380,290]` | 112.1 | 94.2 | **x 0.84** | 42.7 | 39.9 | 23.7° | 25.0° |
| `BANNER [490,140,1120,92]` | 104.7 | 88.6 | — | 60.6 | 38.1 | **120.0°** | getauscht |
| `FIELD_all [484,246,1130,888]` | 89.4 (bei 10.0 s) | 99.3 | x 1.11 | 47.4 | 54.9 | | |

**Dasselbe Gemaelde.** Korrelation `BG_sign_R` **r = 0.958**, `BG_ceiling` **r = 0.958**.
Sichtaddition [BEOBACHTET]: rote Telefonzelle, gelbes `ANARCHY IS O.K`-Warnschild, `OBEY ROAD
NW8`-Strassenschild, angelehnte Gitarre, `LONDON TRANSPORT`-Aushang — alles an derselben Stelle,
in derselben Zeichnung, nur gedaempft. Kein Element verschwindet, kein Element kommt dazu.

**Die Rezeptur der Daempfung** [GEMESSEN]: Luma x 0.28 bis 0.45, Saettigung x 0.51 bis 0.59,
**Farbwinkel innerhalb von 3.2° gehalten** (groesste Abweichung Decke 25.2° → 30.0°, Wand
26.8° → 30.0°). Die Daempfung ist nicht gleichmaessig: die Deckenzone verliert 72 %, die untere
Telefonzelle nur 55 %. [VERMUTET] eine Vignette, die zu den Raendern und nach oben hin
zunimmt, zusaetzlich zur flaechigen Entsaettigung.

**Der Logolayer ist ausgenommen.** Das `No Punk Rocker Limit!`-Emblem oben links behaelt
**84 % seiner Helligkeit und 93 % seiner Saettigung**, waehrend die Wand direkt dahinter auf
38 % faellt. Es liegt also **ueber** dem Daempfungsschleier. Dasselbe gilt fuer die gelbe
Lautsprechertaste unten links und den weissen Titelchip oben rechts [BEOBACHTET].

**Kontrastverhaeltnis Feld zu Umgebung**: Basis 89.4 / 115.5 = **0.77 : 1**, Freispiele
99.3 / 44.4 = **2.24 : 1**. Faktor **2.9 x**. Punk Rocker liegt damit zwischen Mental (10 x)
und San Quentin (0.6 x, also gegenlaeufig).

### 3.4 Die Kopfleiste — der eigentliche Zustandswechsel [GEMESSEN / BEOBACHTET]

Dasselbe 1120 x 92 px grosse Rechteck bei (490, 140) traegt in beiden Zustaenden voellig
verschiedene Inhalte:

- **Basis**: flacher gruener LED-Punktraster-Balken, RGB 52.1 / 143.3 / 43.9, **H = 120.0°**
  (reines Gruen), weisse Kursivschrift `243 Win ways`, am rechten Ende das gelb-schwarze
  xWays-Logo.
- **Freispiele**: eine **fahrende U-Bahn**. Magenta-schwarze Wagen mit Fensterreihen und den
  Kuerzeln `RCK` / `PNK`, danach ein gruenes Graffiti-Feld mit dem xWays-Logo und den
  gesammelten Multiplikatoren (`X5 X2`, spaeter `X3 X2`), in der Mitte die Restspiele als
  graue Kursivschrift (`7 spins übrig`).

Der Zug faehrt tatsaechlich ein [GEMESSEN, Bildfolge 48.4 – 50.2 s]: bei 48.4 s steht die
Zugnase am linken Rand des Streifens, bei 50.2 s fuellt der Zug den Streifen. Die U/V-Werte der
Box springen dabei von U 98.3 / V 95.7 (gruen) auf U 134.4 / V 147.0 (magenta).

Vor der Zugeinfahrt, 43 – 47 s, traegt derselbe Streifen die Feature-Plaketten der Runde
(`X25`, `+1`, xWays, ein goldener Totenkopf, `6x6`) [BEOBACHTET].

### 3.5 Zusaetzliche Ebenen in den Freispielen [BEOBACHTET]

- **Multiplikatorschilder** am Skull-Wild: gelbes Banderolenschild mit `x2` / `x3` / `x5`,
  flankiert von zwei gelben Blitzen, dazu ein farbiger Glut-Schein um das Symbol (rot bei den
  Multiplikator-Wilds, blau beim einfachen Wild).
- Freispielzaehler `x 1917..2077, y 831..959`, **160 x 128 px** — wieder dieselbe Komponente.
- Schwarze Ausblutung an den Feldkanten, im Basisspiel schwaecher.

### 3.6 Der Uebergang, Millisekunden ueber PTS [GEMESSEN]

Kurve `crop=300:200:1690:60` (Warnschild rechts oben), Fenster 18–42 s:

| PTS | Ereignis | Messwert |
|---|---|---|
| 18.0 – 23.4 | Basisspiel ruhig | Y = 123 – 127 |
| 23.4150 | Modalscrim ein, **ein Bild** | Y 123 → 56.85 |
| 24.7650 | Modalscrim aus | Y → 121.56 |
| **28.9650 → 29.0817** | **Abdunkeln beginnt, 117 ms auf 57 %** | Y 124.89 → 76.72 → 70.54 |
| 29.08 → 38.72 | langsames Weiterdunkeln ueber **9.6 s** | Y 70.5 → 59.1 (36.4 s) → 42.2 (38.7 s) |
| 38.9317 ff. | **rote Fackeln pulsen**, Periode **~533 ms** | Peaks bei 38.9317 / 39.4650 / 40.0150 / 41.0650 / 41.5983 / 42.1483 / 42.6650; V-Peak 163.3 – 167.0 gegen Ruhewert 132 |
| ~40.5 | Bonus-Intro auf Vollausschlag | Schild-Y 83.96, V 166.01 |

Gemessene Pulsabstaende: 550, 533, 550, 517 ms. **Mittel 538 ms**, das entspricht 112 Schlaegen
pro Minute [VERMUTET] auf den Takt der Musik gelegt.

**Das Bonus-Intro ist ein Overlay, kein Szenenwechsel.** Im Frame 40.532 s bleiben das
Walzenfeld und die gruene Kopfleiste (`729 Win ways`) hinter der Grafik lesbar. Darueber liegt
ein Erpresserbrief-Schriftsatz `8` (gruen) / `CIVIL WAR` (weiss auf roten, gekippten
Papierstreifen) / `FREE SPINS` (schwarz auf gruenem Streifen) vor einem gezeichneten blauen
Tourbus mit Kennzeichen `NOL1M1T`, dazu zwei weisse Fackellichter links und rechts und Flammen
auf den Walzen. Das ist die **Gegenposition zu Mental**: Mental schneidet die Welt weg, Punk
Rocker legt das Ereignis auf die Welt drauf.

### 3.7 Gewinnpraesentation [BEOBACHTET]

Vollbildplakate, **je nach Stufe ein anderes Motiv und eine andere Palette**:
- 96.5 s: `LONDON CALLING` — Himmelblau nach Rosa verlaufender Abendhimmel, schwarze
  Punksilhouette mit Pistole in Anschlag, Betrag `20.09` in weiss-schwarzer Blockschrift.
- 128.5 s: `KEEP CALM, MO FUN` — Grasgruen, gezeichnetes Portraet eines Punks mit
  Irokesenschnitt, `Mo Fun` in Rot-Gelb, Betrag `25.52` mit schwarzer Kontur.
- 136.5 s: gelbes Feld, Betrag `43.60`.

Anders als bei Mental (immer dieselbe Pergamentakte, nur anderer Patiententext) wechselt bei
Punk Rocker das **ganze Bild** pro Gewinnstufe.

---

## 4. Was daraus fuer eigene Assetpakete folgt

### 4.1 Die Trennlinie

Alle drei Spiele ziehen dieselbe Linie:

**Unveraenderlich** (das ist die Wiedererkennung):
1. Der Feldrahmen. San Quentin r = 0.998 / ΔY 1.8 %. Mental Y = 0.0 in beiden.
2. Die Symbolzeichnung und ihre Palette. Mental: Feld-Medianhue 28.2° → 27.1°, **Δ 1.1°**.
3. Der HUD-Balken unten (`GESAMTKOSTEN` / `EINSATZ` / `GUTHABEN`), die gelbe Lautsprechertaste
   unten links, der Turbo-Blitz unten rechts — gleiche Position, gleiche Farbe, ungedimmt.
4. Der Freispielzaehler ist in allen drei Spielen **dieselbe Komponente**: weisser
   Rechteckrahmen ohne Fuellung, `x 1917..2077`, **160 px breit, 128–134 px hoch**.
5. Persistente Zaehler tragen ihren Stand ueber die Grenze (Mental `1/4` → `6/6`).

**Veraenderlich** (das ist das Ereignis):
1. Das Hintergrundgemaelde: entweder ausgetauscht (Mental, San Quentin) oder gegradet
   (Punk Rocker) — aber nie beides halb.
2. Der Streifen unmittelbar ueber dem Feld (Punk Rocker: gruener Balken → fahrender Zug).
3. Neue Vordergrundebenen: Silhouettenpublikum (San Quentin), Multiplikatorschilder
   (Punk Rocker), Halo-Ring (Mental).
4. Die Layoutposition der Info-Spalte (San Quentin: exakt 200 px nach oben).

### 4.2 Zahlen zum Anlegen

Wenn du nur einen Zustand hast und einen zweiten brauchst, sind das die belegten Groessen:

- **Kontrastweg (Mental):** Umgebung auf **10 bis 13 % der Basishelligkeit**, Blaukanal auf
  **0**, Detailkontrast auf **40 %** (defokussieren). Feld unangetastet lassen. Ergebnis:
  Feld:Umgebung von 1.6 : 1 auf **15 : 1**.
- **Schleierweg (Punk Rocker):** Luma **x 0.28 bis 0.45** (Vignette: aussen und oben staerker),
  Saettigung **x 0.5**, Farbwinkel **innerhalb 3°** halten. Logo und HUD **ausnehmen** (dort
  Luma x 0.84).
- **Temperaturweg (San Quentin):** Helligkeit oben nur **−11 %**, dafuer Farbwinkel um
  **180°** drehen (228° blau → 47° rot) und Saettigung **+76 %**. Die Verdunklung kommt aus
  einer **neuen schwarzen Vordergrundebene**, die die untere Bildhaelfte um 58 % zieht.

### 4.3 Zeiten zum Anlegen

| Vorgang | Mental | San Quentin | Punk Rocker |
|---|---|---|---|
| Bruch ins Bonusbild | **harter Schnitt, ≤33 ms** | — | Abdunkeln **117 ms** |
| Aufblenden der Intro-Grafik | 350 ms | — | Overlay, Fackelpuls **538 ms** |
| Standzeit Intro-Bild | 1.33 s | — | ~4 s |
| Auflösung Intro → Karte | 250 ms | — | — |
| Karte → Feld / Zustandswechsel | **467 ms** Kreuzblende | **617 ms** Kreuzblende | Zugeinfahrt ~1.8 s |
| Abschlussbild ein | — | 117 ms | — |
| Gewinnkarte oeffnet | 66 ms Schwarzblitz + 150 ms | — | — |

Die maschinelle Gesamtdauer des Mental-Intros, ohne Spielerwartezeit, ist **2.46 s**. Nolimit
haelt den Zustandswechsel also unter drei Sekunden und schiebt die Laenge in einen
Bestaetigungsknopf, den der Spieler selbst drueckt.

### 4.4 Die Antwort auf die Leitfrage

**Was sich aendert, ist der Raum. Was gleich bleibt, ist das Geraet.**

Das Walzenfeld ist in allen drei Titeln ein geschlossener Gegenstand: Rahmen, Raster,
Symbolzeichnung, Symbolpalette. Er wird zwischen Basisspiel und Freispielen mit
Messgenauigkeit **nicht** angefasst — 1.8 % Helligkeitsunterschied beim Rahmen, 1.1 Grad
Farbunterschied bei den Symbolen. Der Spieler schaut in beiden Zustaenden auf denselben
Apparat.

Der Raum um diesen Apparat herum wird dagegen komplett neu gebaut: anderes Gemaelde, andere
Tageszeit, andere Farbtemperatur, neue Figuren im Vordergrund. Und die schmale Leiste
unmittelbar ueber dem Feld — bei Punk Rocker 1120 x 92 px, also **4.6 % der Bildflaeche** —
traegt den groessten Teil der Ereignis-Information: Restspiele, gesammelte Multiplikatoren,
Feature-Plaketten.

Wer nur einen Zustand baut, baut das Geraet und vergisst den Raum. Dann fuehlen sich die
Freispiele nicht an wie ein Ereignis, weil sich **nichts** ereignet hat — der Spieler sieht
weiter genau dasselbe Bild, nur mit einem Zaehler in der Ecke.
