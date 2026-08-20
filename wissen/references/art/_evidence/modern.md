# Moderne Anbieter — Kunst-Beweisaufnahme

Zweck: die BANDBREITE der Medien belegen, die aktuelle Studios verwenden. Nicht "der moderne
Look" — es gibt ihn nicht. Was es gibt: pro Titel EIN Medium, das durch Rahmen, Hintergrund,
Symbole, Buttons und Logo durchgehalten wird.

Kennzeichnung:
- `[GEMESSEN]` — Zahl stammt aus einem Pixel/Bereich eines echten Frames, Datei + Zeit genannt.
- `[BEOBACHTET]` — visuell aus einem Frame gelesen, nicht numerisch belegt.
- `[VERMUTET]` — Schluss, kein direkter Beleg.

Farbwerte sind sRGB-Hex aus dem dekodierten Frame. `Y601` ist die BT.601-Studio-Swing-Luma
(16–235), dieselbe Skala wie in unserer Pragmatic-Outline-Messung (`Y=38`-Untergrenze).
Aufnahmen sind VFR — hier wird nichts gezaehlt, nur Sekunden fuer die Frame-Extraktion genannt.

Extraktion durchgehend: `ffmpeg -ss <t> -i <datei> -frames:v 1 out.png` (Seek vor Input).
Messskript: `<scratchpad>/pal.py` (Pixelprobe, Bereichsmittel, Median-Cut-Palette,
Dunkelquantil fuer Outline-Nachweis).

---

## 1. Hazakura Ways — Relax Gaming

Datei: `C:\Users\noski\Desktop\SLOT REF CORPUS\ways\Hazakura Ways relax gaming.mp4`
(2114 x 1178, 124.56 s). Frames bei t = 20 / 65 / 95 / 110 / 120 s.

### MEDIUM
**Digitale Oelmalerei / Matte Painting, weich geblendet.** Kein Vektor, kein Cel, kein Druck.
Die Charaktersymbole (alter Schwertmeister, Geisha) sind vollstaendig durchmodellierte Portraits
mit gemischten Halbtoenen — Haut, Bart und Stoff gehen ohne Kante ineinander ueber
`[BEOBACHTET, t=95 s, Crop 270 px um das Meister-Symbol]`. Die Holzmuenzen der niedrigen Symbole
tragen sichtbare, gerichtete Pinselstriche in der Maserung (diagonale Streifen quer ueber die
Scheibe) `[BEOBACHTET, t=20 s, 4x-Zoom]`. Hintergrund (Pagodendach, Kirschbluete, Laternen) ist
im selben Medium gemalt — dieselbe weiche Kantenbehandlung, dieselbe Pinselgroesse.

### LINIE
**Es gibt keine Outline. Ueberhaupt keine.** Das ist der wichtigste Messwert dieses Titels.

| Probe | Bereich | Ergebnis |
|---|---|---|
| Dunkelstes 0.5 % im Bereich der linken Muenzkante (nur Holzrand, kein Suitsymbol), `[415,130,32,80]` | Muenze Pik | `#996147`, **Y601 = 111.0**; absolutes Minimum `#7C665E`, Y = 108.5 `[GEMESSEN, t=20 s]` |
| Dunkelstes 0.5 % ueber die ganze Muenze inkl. Piksymbol, `[415,92,150,155]` | Muenze Pik | `#06653D`, Y = 74.5; Minimum `#015837`, **Y = 66.0** `[GEMESSEN, t=20 s]` |

Lies das so: der dunkelste Punkt der ganzen Muenze ist ein **tiefes Gruen** — der Schattenton
des Piksymbols selbst. Nirgends im Symbol existiert ein Ton unter Y = 66, und der Holzrand kommt
nicht unter Y = 108. Zum Vergleich: Pragmatic geht nie unter Y = 38, unsere eigenen Symbole gingen
auf Y = 16. Hazakura liegt noch **70 Y-Stufen ueber Pragmatic** — dieser Titel arbeitet komplett
ohne Kontur.

Was die Silhouette stattdessen traegt:
1. **Schlagschatten.** Jede Muenze wirft einen weichen Schatten nach unten-rechts auf den
   Rollen-Hintergrund `[BEOBACHTET, t=20 s]`.
2. **Bildrahmen statt Outline.** Die hohen Symbole (Portraits, Schwerter, Rose) sitzen in einem
   eigenen gemalten Rahmen mit Maeander-Ecken — blau-lackiert bei den Schwertern, rot-gold bei
   den Portraits `[BEOBACHTET, t=20/95 s]`. Der Rahmen uebernimmt die Aufgabe, die sonst die
   Outline haette: er trennt das gemalte Bild vom Rollenfeld. Dadurch darf das Portrait innen
   voellig kantenlos bleiben.
   **Uebertragbar:** wer malerisch generiert, braucht keinen Strich, sondern eine Fassung.

### SCHATTIERUNG
Kontinuierlicher Verlauf, gemalt, keine Stufen. Die Muenze ist eine echte Volumenscheibe:
Lichtkante oben-links `#FCA371` (Y = 173.9) am inneren Feld, Koerperton `#D57D44` (Y = 140.4) am
Rand `[GEMESSEN, t=20 s, px (460,130) und (490,105)]` — rund 33 Y-Stufen Spanne allein im Holz,
in weichem Verlauf. Kein Cel-Shading, keine harten Terminatoren. Die Suitsymbole (Pik, Stern,
Herz) sind ebenfalls nicht flach: sie haben eine eingesenkte Kante mit dunklerer Innenschattierung
und einen matten Aufhellungsstreifen `[BEOBACHTET, 4x-Zoom]`.

### PALETTE `[GEMESSEN, t=20 s]`
Warm-Erd-Basis, kalte Akzente nur in den Symbolen.

| Rolle | Hex | Y601 |
|---|---|---|
| Rollenfeld (Reispapier/Tatami) | `#E6D5A9` … `#EFE2B9` | 199.0 … 209.4 |
| Aussenrahmen Holz, Lichtseite | `#A9836D` | 136.1 |
| Aussenrahmen Holz, Koerper | `#8B574A` / `#925036` | 102.8 / 99.1 |
| Aussenrahmen Holz, Kerntiefe | `#4B2D2B` | 62.2 |
| Muenze Holz Licht | `#F2C165` | 185.3 |
| Muenze Holz Koerper | `#DE7745` | 139.8 |
| Muenze Holz Schatten | `#C47648` | 132.9 |
| Suit Pik gruen | `#35B37D` | 132.1 |
| Suit Pik tiefster Ton | `#015837` | 66.0 |
| Schwert-Kachel Feld blau | `#3C96A1` | 122.8 |
| Schwert-Kachel Fassung violettblau | `#4E59AB` | 97.6 |
| Schwert-Kachel tiefster Ton | `#090516` | 23.0 |

Bemerkenswert: der einzige wirklich dunkle Wert im ganzen Rollenfeld (`Y = 23`) sitzt **im
Motivinneren** der Schwert-Kachel (Schattenraum hinter den Klingen), nicht an einer Kante. Tiefe
Werte werden als Raum benutzt, nicht als Strich.

Hintergrundbereich (Kachelspalte ueber die volle Hoehe, `[540,30,250,460]`) `[GEMESSEN]`:
`#143E62` (26.8 %, Y = 62.0) Nachthimmelblau, `#288FA9` (24.1 %, Y = 114.9) Dachziegelblau —
das Kalt-Warm-Paar Nachtblau gegen Holzbraun traegt die ganze Szene.

### TEXTUR
Sichtbare Pinselstruktur, kein Korn, kein Papierraster, kein Rauschen. Die Muenze zeigt
gerichtete Striche in Maserungsrichtung, die Portraits weiche runde Pinselansaetze
`[BEOBACHTET, 3–4x-Zoom]`. Das Rollenfeld hat eine ganz leichte, ungleichmaessige Papierstruktur
(Helligkeit schwankt in derselben Flaeche zwischen Y = 172.9 und Y = 209.4 im Median-Cut derselben
60 x 60 px Box `[GEMESSEN, t=20 s, [560,270,60,60]]`) — also ein gemalter, nicht ein prozeduraler
Untergrund.

### LICHTMODELL
Eine Hauptquelle, **oben-links**, weich. Beleg: Lichtkante der Muenze oben-links (`#FCA371`,
Y = 173.9), Schattenseite unten-rechts, Schlagschatten faellt nach unten-rechts
`[GEMESSEN + BEOBACHTET, t=20 s]`. Zweite, schwaechere warme Quelle in der Szene: die Papierlaterne
rechts oben im Hintergrund, die im Freispiel-Zustand (t = 95 s) das rechte Holz waermer faerbt
`[BEOBACHTET]`. Keine Rimlights, keine Specular-Glanzpunkte auf den Symbolen — matte Oberflaechen.

### VERBUND: Rahmen / Hintergrund / Bonus-Buy / Logo
- **Rahmen.** Kein aufgesetzter UI-Rahmen. Der Rollenkasten ist ein **gemaltes Objekt der Szene**:
  ein Holzgebaeude, dessen Balken vorne durchlaufen. Der Rahmen ist also nicht "um" den
  Hintergrund gelegt, er ist ein Teil desselben Bildes, mit demselben Pinsel gemalt, im selben
  Licht `[BEOBACHTET, t=20 s]`.
- **Hintergrund.** Setzt sich links und rechts ueber die Rahmenkante hinaus fort (Pagodendach,
  Kirschbaum, Steinlaternen). Er ist **dunkler und entsaettigter** als das Rollenfeld — die
  Rollenflaeche ist mit Y ≈ 199–209 der hellste Bereich des Bildes, der Hintergrund liegt bei
  Y ≈ 62–115 `[GEMESSEN, t=20 s]`. Rund **90–140 Y-Stufen** Trennung zwischen Spielfeld und Umfeld.
  Das ist die Lesbarkeits-Mechanik: nicht Outline, sondern Grosswert-Trennung.
- **Bonus-Buy ("KAUFEN-FEATURE").** Haengendes Holzschild links am Gebaeude, unten fuenfeckig
  zugespitzt, mit Balkenaufhaengung — wieder ein Objekt der Szene, kein UI-Element
  `[BEOBACHTET, t=20 s]`. Werte `[GEMESSEN, t=20 s]`:
  - Panel-Orange `#DD8221` (Y = 141.5)
  - Zierlinie Gold, duenn, nur Ecken `#D49950` (Y = 155.4)
  - Holzfassung `#7C5238` (Y = 94.7)
  - Schrift-Fuellung `#FFFFF1` (Y = 233.6)
  - Schrift-Kontur, dunkelstes 0.5 % ueber dem Textband `[110,925,190,30]`: `#2B1F09`,
    Y = 43.4; Minimum `#221907`, **Y = 38.0**
  Also: die Symbole tragen **null** Outline, die **Schrift** dagegen sehr wohl — und zwar exakt
  bei Y = 38, demselben Boden, den Pragmatic einhaelt. Und der Konturton ist kein Neutralschwarz,
  sondern ein sehr dunkles Braun (`#221907`, R>G>B) — der Tiefton des Holzes darunter.
  **Regel daraus:** Outline nur an Typografie, nicht an Bildinhalt; und dort im Tiefton der Umgebung.
- **Bonus-Buy vs. MEGA BET.** Rechts spiegelbildlich dasselbe Schild mit "MEGA BET". Beide
  Schilder haengen symmetrisch am Gebaeude — die zwei teuersten Aktionen sind als Paar gebaut
  `[BEOBACHTET, t=20 s]`.
- **Gewinn-Panel.** Grosse Summen erscheinen auf einer aufgerollten **Papierrolle** mit roten
  Quasten und Goldstaeben (t = 120 s) — wieder Objekt statt Dialog. Die Rolle ist im selben
  Malstil gehalten; die Zahl `44.40` sitzt als rot gefuellte, kantengehaertete Type darauf
  `[BEOBACHTET, t=120 s]`.
- **Freispiel-Zustand.** Statt einer neuen Palette wird die vorhandene **abgedunkelt**: nicht
  gewinnende Kacheln fallen auf ~Y = 60–90, gewinnende bleiben auf voller Helligkeit
  `[BEOBACHTET, t=65 s]`. Kein Farbwechsel, nur Wertabsenkung.
- **Spiel-Logo.** In dieser Aufnahme **nicht sichtbar** — der Ladebildschirm zeigt nur das
  Studio-Logo (weisse Groteskschrift "RELAX / GAMING" auf Schwarz, t = 14 s) `[BEOBACHTET]`.
  Kein Beleg fuer das Titel-Logo aus diesem Korpus.

### Was dieser Titel fuer das Paket-Prompting beweist
1. Ein durchgaengig gemalter Titel kann **ohne jede Outline** funktionieren, wenn (a) jedes
   Bildsymbol eine gemalte Fassung bekommt und (b) das Spielfeld ~100 Y-Stufen heller ist als
   das Umfeld.
2. Rahmen und Hintergrund sind **ein einziges Bild**, nicht zwei Assets. Der Rahmen ist die
   Architektur, in der der Hintergrund steht.
3. Der Bonus-Buy-Button ist **ein Objekt aus der Welt** (haengendes Holzschild), nicht ein
   Rechteck mit Farbverlauf.

---

## 2. Motor Ways — Paperclip Gaming

Dateien: `...\ways\motor ways paperclip.mp4` (67.01 s) und `... part 2.mp4` (55.44 s),
je 2114 x 1178. Frames bei t = 5 / 20 / 40 / 60 s (Teil 1) und t = 10 / 24 / 30 / 36 s (Teil 2).

Der maximale Gegensatz zu Hazakura im selben Genre. Und der einzige Titel im Korpus, bei dem
**alle vier Assets des Kunden gleichzeitig sichtbar sind**: Logo, Rahmen, Hintergrund,
Bonus-Buy-Karte.

### MEDIUM
**Drei Behandlungen in einem Titel, aber ein Formvokabular.** Nicht "flacher Vektor" pauschal —
gemessen sind es drei klar getrennte Verfahren:

1. **Symbole** = Aufkleber. Nahezu flache Fuellung + weisser Keyline-Rand + schwarzer
   Schlagschatten.
2. **Rahmen** = airgebrushtes Aluminium. Voller, stufenloser Verlauf, ohne jede Kontur.
3. **Hintergrund** = facettierter Flachton. Harte Kanten zwischen flachen Ebenen, wie
   Low-Poly-Papierschnitt, ebenfalls ohne Kontur.

Zusammengehalten werden sie durch: durchgehend **stark gerundete Formen**, keine spitzen Ecken,
und dadurch, dass **nur die Symbole und der Kauf-Button Farbe haben** (siehe PALETTE).

### LINIE
Hier liegt der wichtigste Zahlenbeleg der ganzen Datei.

**Symbol "A", Querschnitt bei y = 220, x = 645…790** `[GEMESSEN, motor_20.png]`:

| x-Bereich | Breite | Farbe | Y601 | Was es ist |
|---|---|---|---|---|
| 645–654 | 10 px | `#282828` | 50.4 | Zellenhintergrund |
| 657–661 | **5 px** (mit Kanten 657–663 ≈ **7 px**) | `#FDFFFF` | **234.5** | **weisser Keyline-Rand** |
| 664–761 | ~98 px | `#FA4538` → `#FC4A31` | 120.5 → **123.1** | Fuellung |
| 764–769 | 6 px | `#FFFFFF` | 233.3–235.0 | Keyline rechts |
| 771 | 1 px | `#0A0A0A` | 24.6 | Schlagschattenkante |

Zwei Dinge daran:
- Die **Fuellung schwankt ueber 98 px um ganze 2.6 Y-Stufen**. Das ist praktisch flach — aber
  eben nicht ganz. Ein zweiter, separat gezeichneter Formschatten liegt als dunklere,
  hartkantige Flaeche darueber (rechts oben am Buchstaben, im 4x-Zoom klar abgesetzt)
  `[BEOBACHTET]`. Also: flacher Grundton **plus** eine harte Schattenflaeche, nicht ein Verlauf.
- Die Kontur ist **weiss, 5–7 px bei 2114 px Bildbreite** (≈ 0.3 % der Bildbreite), nicht dunkel.
  Auf dem dunklen Rollenfeld (Y = 50) wird der Symbolumriss also durch **Aufhellung** getrennt,
  nicht durch Abdunklung.

**Logo "MOTOR WAYS", Querschnitt bei y = 243, x = 140…280** `[GEMESSEN, motor_20.png]`:

| x-Bereich | Breite | Farbe | Y601 | Was es ist |
|---|---|---|---|---|
| 140–146 | 7 px | `#E6E6E6` | 213.5 | weisser Aussen-Heiligenschein |
| 148–157 | **9 px** | `#1A1A1A` | **38.3** | **schwarze Innenkontur** |
| 162–182 | 21 px | `#C9C8CD` | 188.5 | Buchstabenflaeche, Ebene 1 |
| 185–192 | 8 px | `#D5D4D9` | 198.8 | Buchstabenflaeche, Ebene 2 |
| 203–232 | 30 px | `#D6D5DA` | 199.7 | Buchstabenflaeche, Ebene 3 |
| 235–239 | 5 px | `#1A1A1A` | 38.3 | Kontur zwischen zwei Buchstabenstrichen |
| 257–266 | 10 px | `#1A1A1A` … `#19181B` | **37.2–38.9** | Kontur |

**Das Logo hat also eine doppelte Kontur: aussen weiss (~7 px), innen dunkel (~9 px).**
Und der dunkle Ton liegt bei **Y = 37.2 bis 38.9** — praktisch identisch mit der
Pragmatic-Untergrenze Y = 38 und mit dem Hazakura-Schrifttiefton Y = 38.0. Drei unabhaengige
Studios, drei voellig verschiedene Medien, derselbe Konturboden. Das ist keine Zufallszahl,
das ist eine Branchenkonvention.

`#1A1A1A` ist neutral (R = G = B, S = 0.0 %). Das widerspricht unserer Regel 5 nicht, es praezisiert
sie: die Kontur ist ein Tiefton **der Objektfarbe** — und die Objektfarbe ist hier ein neutrales
Grau (`#D6D5DA`, S = 2.3 %). Bei neutralem Objekt ist auch die Kontur neutral. Der Fehler war nie
"neutral", der Fehler war **Y = 16**.

**Reines Schwarz kommt vor — aber nie als Kontur.** Dunkelstes 0.5 % im ganzen Rollenfeld
`[640,130,480,400]` = `#000000`, Y = 16.0 `[GEMESSEN, motor_20.png]`. Das ist der Schlagschatten
unter den Aufklebersymbolen, nicht deren Rand. Und `#000000` (Y = 16) ist auch die Titelschrift
in der Bonus-Karte `[GEMESSEN, motor2_30.png, px (906,620)]` — reines UI, keine Bildkunst.
**Regel: Y = 16 nur fuer Schatten und UI-Fliesstext. Bildkanten nie unter Y ≈ 38.**

**Rahmen: gar keine Linie.** Querschnitt quer durch die linke Metallschiene, y = 503, x = 495…620
`[GEMESSEN, motor_20.png]` — ein einziger stufenloser Verlauf:
`Y = 161.7 → 150.9 → 140.8 → 135.4` (Koerper), dann Glanzstreifen `Y = 199.8 → 218.7 → 220.4`
ueber nur **3 px**, dann Abfall `195.5 → 166.3 → 118.2 → 84.7 → 55.5 → 43.5` (Kernschatten/Fuge),
dann wieder hoch auf `168.9` (naechste Schiene). Nirgends ein Sprung, der eine Kontur waere.
Reine Zylindermodellierung: **Spannweite Y = 43.5 … 220.4 = 177 Stufen auf 125 px**.

### SCHATTIERUNG
- Symbole: flacher Grundton + **eine** harte Schattenflaeche + 1–2 winzige weisse
  Glanzflecken (rechteckig, abgerundet) `[BEOBACHTET, 4x-Zoom Symbol A]`.
- Logo: **Facettenschattierung**, gemessen als diskrete Plateaus Y = 188.5 / 198.8 / 199.7 —
  flache Ebenen mit ~11 Y-Stufen Sprung, keine Verlaeufe `[GEMESSEN]`.
- Rahmen: voller Airbrush-Verlauf (siehe oben).
- Hintergrund: Facetten wie beim Logo. Die Autos im Hintergrund sind aus flachen Ebenen mit
  harten Kanten gebaut, ohne Verlauf und ohne Kontur `[BEOBACHTET, t = 20 s]`.

### PALETTE `[GEMESSEN, motor_20.png / motor2_30.png]`
Der eigentliche Trick dieses Titels ist keine Farbe, sondern **die Abwesenheit von Farbe im
Hintergrund**.

| Rolle | Hex | Y601 | Saettigung |
|---|---|---|---|
| Hintergrundwand | `#8B8B8B` | 135.4 | **0.0 %** |
| Hintergrund oben rechts, Median-Cut `[1560,60,520,400]` | `#C5C4C4` 21.7 %, `#898787` 20.0 %, `#A6A6A7` 15.8 %, `#D3D3D3` 14.5 %, `#DEDEDF` 14.4 %, `#B3B2B3` 13.6 % | 132.5 … 206.8 | **alle ≤ 1 %** |
| Rahmen Aluminium, Koerper | `#A3A2A5` | 155.7 | 1.8 % |
| Rahmen Glanzkante | `#EEEEEE` | 220.4 | 0.0 % |
| Rahmen Kernschatten | `#202020` | 43.5 | 0.0 % |
| Zellenhintergrund | `#282828` / `#262628` | 50.4 / 48.8 | ~0–2 % |
| Symbol rot | `#FC4733` | 121.5 | **79.8 %** |
| Symbol Keyline weiss | `#FDFFFF` | 234.5 | 0.8 % |
| Logo Kontur | `#1A1A1A` | 38.3 | 0.0 % |
| Logo Flaeche | `#D6D5DA` | 199.7 | 2.3 % |
| Bonus-Karte Grund | `#FFFFFF` | 235.0 | 0.0 % |
| Bonus-CTA Cyan | `#39DBF9` | 165.4 | **77.1 %** |

**Der ganze obere rechte Hintergrund ist unter 1 % gesaettigt** — eine reine Grauwertstudie.
Farbe existiert an genau zwei Stellen: in den Symbolen (S ≈ 80 %) und auf dem Kauf-Button
(S ≈ 77 %). Die Werbeflaeche ist der Wettbewerb um die Aufmerksamkeit, und sie wird gewonnen,
indem der Rest still gestellt wird.

### TEXTUR
Fast sauber, aber nicht ganz. Auf der roten Symbolfuellung liegt ein feines, gleichmaessiges
Rauschen — im 4x-Zoom als Koernung ueber der Flaeche sichtbar `[BEOBACHTET]`; numerisch aeussert
es sich als die 2.6-Y-Streuung ueber 98 px flache Fuellung `[GEMESSEN]`. Der Aluminiumrahmen hat
eine schwache Buerstenrichtung. Kein Papier, kein Raster, kein Halbton.

### LICHTMODELL
**Eine harte Quelle, oben, leicht links.** Beleg: der Glanzstreifen der Metallschiene liegt
3 px breit bei Y ≈ 220 auf der **oberen/linken** Flanke, der Kernschatten Y ≈ 43 auf der unteren
`[GEMESSEN, y = 503]`; Symbol-Schlagschatten faellt nach **unten-rechts**, in `#000000`
`[GEMESSEN + BEOBACHTET]`. Die Haerte des Glanzstreifens (177 Y-Stufen auf 125 px, davon der
Sprung auf 220 innerhalb von 3 px) zeigt eine **kleine, harte Quelle** — Werkstattstrahler, kein
weiches Fenster. Passt zum Motiv. Der Hintergrund dagegen ist praktisch schattenlos flach
beleuchtet — er soll nicht mitspielen.

### VERBUND: Rahmen / Hintergrund / Logo / Bonus-Buy
- **Rahmen.** Ein Motorblock-/Kennzeichenrahmen aus Aluminium: abgerundetes Rechteck, an den vier
  Ecken runde Schraubenaugen, links und rechts querstehende Bolzen, oben ein Rohrstutzen
  `[BEOBACHTET, t = 20 s]`. Er ist **nicht** in die Szene eingebaut wie bei Hazakura — er
  schwebt als eigenes Objekt vor dem Hintergrund und wirft Schatten auf ihn. Das ist der andere
  gangbare Weg: Rahmen als Vordergrundobjekt, nicht als Architektur.
- **Hintergrund.** Werkstattinnenraum, facettiert, entsaettigt, **weichgezeichnet** (die Kanten
  der Hintergrundobjekte sind unscharf, die Symbole scharf) `[BEOBACHTET, t = 36 s]`. Drei
  Trennmittel gleichzeitig gegen das Spielfeld: Saettigung (0 % gegen 80 %), Schaerfe (unscharf
  gegen scharf), Wert (Y ≈ 135–207 gegen Zellen bei Y ≈ 50).
- **Logo.** Sitzt **frei im Hintergrund links oben**, nicht auf dem Rahmen. Aufbau: dunkles,
  abgerundetes Wolkenpolster als Traeger, darauf die Wortmarke; weisser Aussenrand (~7 px),
  dunkle Innenkontur (~9 px, Y = 38.3), Buchstaben in Facettengrau ("MOTOR") und Facettenblau
  ("WAYS"). Drei Buchstaben sind durch Werkzeuge **ersetzt**: das O von MOTOR ist eine
  Sechskantmutter, das T eine Schraube, das Y von WAYS ein Gabelschluessel
  `[BEOBACHTET, 3x-Zoom]`. Das ist die Logo-Mechanik: Buchstabensubstitution durch Themenobjekte,
  gebaut im selben Facettenverfahren wie der Hintergrund.
- **Bonus-Buy.** Zwei Ebenen `[BEOBACHTET, motor2_30.png]`:
  1. **Kartenreihe** — drei nebeneinanderliegende Karten: `EXTRA CHANCE $3.00 [ACTIVATE]`,
     mittlere Karte, `NITRO BONUS $300.00 [BUY]`. Jede Karte: oben ein **Standbild des
     Spielfelds im jeweiligen Zustand** als Vorschaubild, darunter weisse Textflaeche, unten ein
     vollbreiter Farbbutton. Der CTA-Ton unterscheidet die Karten (gold bei ACTIVATE, cyan bei BUY).
  2. **Bestaetigungsdialog** — weisse Karte `#FFFFFF`, oben dasselbe Vorschaubild (Rollenfeld mit
     `x10` in jeder Spalte), darunter vier Blitz-Icons in Cyan, Titel `ENGINE BONUS` in
     schwarzer Groteskschrift `#000000`, zwei Zeilen Erklaerungstext, der Preis `$100.00` gross
     und fett, ganz unten der vollbreite Cyan-Button `CONFIRM` `#39DBF9` mit weisser Versalschrift.
     Dunkelstes 0.5 % ueber dem Button: `#37D9F9`, Y = 163.9 — **der Button hat keinerlei Kontur
     und keinen Verlauf**, er ist eine einzige Cyanflaeche `[GEMESSEN, [660,900,800,60]]`.

  **Wichtig fuer den Kunden:** die Bonus-Buy-Karte ist hier bewusst **kein** Kunstobjekt im
  Spielstil, sondern glattes, neutrales App-UI — weisse Karte, schwarze Groteskschrift, flacher
  Farbbutton. Der Spielstil steckt nur im **Vorschaubild oben auf der Karte**. Das ist der
  zweite gangbare Weg neben Hazakuras Holzschild und deutlich billiger zu generieren: eine
  neutrale Kartenhuelle, in die das gestylte Bild eingesetzt wird.
- **Gewinn-Panel.** "TOTAL WIN" (t = 60 s, Teil 1): Wortmarke in denselben abgerundeten
  Fettbuchstaben mit weissem Aussenrand und dunkler Innenkontur, Farbverlauf orange→rot in den
  Buchstaben, flankiert von zwei Zielflaggen, oben ein Pokal. Der Betrag steht auf einem
  **Nummernschild** — weiss-graues Rechteck mit dickem gerundetem Rand und zwei Nieten, Ziffern
  in Blau mit weisser Kontur `[BEOBACHTET]`. Wieder: Themenobjekt statt Dialogflaeche.

### Was dieser Titel fuer das Paket-Prompting beweist
1. **Die Kontur muss nicht dunkel sein.** Auf dunklem Feld trennt ein **weisser** Keyline-Rand
   (5–7 px bei 2114 px Breite) besser als jede Abdunklung.
2. **Y = 38 ist der Boden, nicht Y = 16.** Bestaetigt an zwei weiteren Studios.
   Reines Schwarz ausschliesslich fuer Schlagschatten und UI-Text.
3. **Ein Titel darf drei Verfahren mischen** (Aufkleber / Airbrush-Metall / Facettenflaeche),
   solange Formensprache (durchgehend gerundet) und Farbdisziplin (Hintergrund entsaettigt,
   Farbe nur wo geklickt wird) durchgehalten werden.
4. **Der Hintergrund darf farblos sein.** Gemessene Saettigung unter 1 %. Das ist keine
   Sparmassnahme, das ist die Lesbarkeitsstrategie.

---

## 3. Graffiti Ways — Studio unbekannt (Aggregator-Titel)

Datei: `...\ways\graffiti ways.mov` (158.38 s, 2114 x 1178).
Frames bei t = 8 / 25 / 50 / 80 / 110 / 140 s.

Das dritte Medium — und der einzige Titel im Korpus, der die **schwere schwarze Kontur**
tatsaechlich fuehrt. Genau die Machart, die der Kunde meint, wenn er "cartoon-maessig cool"
sagt. Gleichzeitig der Titel mit dem messbar schwaechsten Aufbau; beides gehoert in die Notiz.

### MEDIUM
**Aufkleber-Cartoon / Supercell-Schule.** Dicke schwarze Kontur + satte, hartkantig gebaenderte
Fuellung. Kein Verlauf im klassischen Sinn: die Modellierung besteht aus 2–3 flachen Farbstufen
mit **harter Kante** dazwischen, plus separaten weissen Glanzflecken
`[BEOBACHTET, 4x-Zoom Ringsymbol, t = 25 s]`.

Das Motivthema liefert das Medium gleich mit: **Graffiti ist selbst schon eine Technik mit
schwarzer Outline und flacher Fuellung.** Deshalb sind hier Rahmendekor und Symbole zwangslaeufig
im selben Verfahren gebaut — die Tags auf dem U-Bahn-Wagen sind mit demselben Strich gezeichnet
wie die Buchstabensymbole `[BEOBACHTET, t = 8 s, 3x-Zoom Rahmenoberkante]`. Das ist der billigste
verfuegbare Weg zu Kohaerenz: **ein Thema waehlen, das selbst ein Zeichenverfahren ist.**

Ausnahme: der **Hintergrund** ist ein gerendertes/fotorealistisch anmutendes Gassenbild und
gehoert stilistisch nicht dazu (siehe unten).

### LINIE
**Reines Schwarz, Y = 16.** Direkt gemessen, mehrfach, in mehreren Elementen:

| Element | Messung | Ergebnis |
|---|---|---|
| Buchstabe "A", Querschnitt y = 255 | linke Kontur x 884–887 (**4 px**), rechte x 942–947 (**6 px**), aeussere x 1012–1014 (3 px) | `#000000`, **Y = 16.0** / `#010000`, Y = 16.3 `[GEMESSEN, graf_110.png]` |
| Schrift "BONUS", Querschnitt y = 507 | x 646–647 (2 px), 654–656 (3 px), 690–692 (3 px), 710–714 (5 px) | `#010007` Y = 16.9, `#010205` Y = 17.8, `#00010E` Y = 17.9 `[GEMESSEN, graf_110.png]` |
| Steinfassung des Bonussymbols, y = 460 | x 646–647 (2 px) | `#000002`, **Y = 16.2** `[GEMESSEN, graf_110.png]` |
| Ganzes Ringsymbol `[660,180,220,200]` | dunkelstes 0.5 % | `#000000`, **Y = 16.0** `[GEMESSEN, graf_80.png]` |
| Ganzes Rollenfeld `[640,150,900,800]` | dunkelstes 0.5 % | `#000000`, **Y = 16.0** `[GEMESSEN, graf_8.png]` |

**Das ist genau der Wert, auf den unsere eigenen Symbole gingen.** Hier ist der Beleg, dass es
diesen Weg im Markt gibt — aber er wird von einem namenlosen Aggregator-Titel gefahren, nicht von
Pragmatic, Relax oder Paperclip. Die drei genannten halten Y ≈ 38 als Boden. Wenn der Kunde
Y = 16 will, bekommt er den Look dieses Titels: laut, lesbar, aber ohne die Wertigkeit der
gemessenen Konkurrenz.

Konturbreite: **2–6 px bei 2114 px Bildbreite**, also **duenner** als der Motor-Ways-Keyline
(9 px). Der Eindruck von "dick" entsteht nicht durch Breite, sondern durch den vollen
Schwarzkontrast gegen gesaettigte Fuellungen.

Zweiter Konturring: die Symbole tragen zusaetzlich eine **duenne farbige Innenkante** im
Aufhellton der Fuellung (am Polizisten als cyanfarbene Innenlinie an Bart und Schulter
`[BEOBACHTET, 4x-Zoom]`) — Kontur aussen schwarz, Rimlight innen farbig.

### SCHATTIERUNG
Harte Farbstufen, keine Verlaeufe.
Ring, gemessen `[GEMESSEN, graf_80.png, [660,180,220,200]]`:
Gold-Lichtstufe `#FBE089` (Y = 206.8, 13.7 %) — Gold-Koerper `#D27903` (Y = 131.2) —
Gold-Schattenstufe `#917450` (Y = 119.5, 18.4 %). Zwischen Licht und Koerper liegen
**76 Y-Stufen mit harter Kante**, kein Uebergang. Dazu weisse, hartkantige Glanzflecken auf
der Ringflanke und ein 4-strahliger Sternglanz auf dem Diamanten `[BEOBACHTET]`.
Der Diamant selbst ist facettiert: flache Dreiecksebenen in Cyan `#57DEDF` (Y = 172.1)
bis Weiss, jede Facette eine Flaeche `[BEOBACHTET + GEMESSEN]`.

### PALETTE `[GEMESSEN, graf_8.png / graf_80.png]`

| Rolle | Hex | Y601 | Saettigung |
|---|---|---|---|
| Rollenfeld (Wagenfenster), flach | `#292047` / `#262148` | 49.6 / 49.4 | 55 % |
| Wagenkarosse blauviolett | `#2E3986` | 69.7 | 66 % |
| Kontur (ueberall) | `#000000` | **16.0** | – |
| Symbol Gold Licht | `#FBE089` | 206.8 | 45.4 % |
| Symbol Gold Koerper | `#D27903` | 131.2 | **98.6 %** |
| Symbol Gold Schatten | `#917450` | 119.5 | 44.8 % |
| Diamant Cyan | `#57DEDF` | 172.1 | 61.0 % |
| BONUS-Schrift Cyan | `#0CE4FF` | 159.0 | **95.3 %** |
| Bonus-Button Schrift | `#FFFFFC` | 234.7 | 1.2 % |

**Hintergrund, Median-Cut** `[GEMESSEN, graf_8.png]`:
- links `[60,300,350,500]`: `#5C104D` (21.4 %, S = 82.6 %), `#44386A` (18.5 %, S = 47.2 %),
  `#635486` (16.0 %, S = 37.3 %), `#3C2057` (15.4 %, S = 63.2 %), `#344E86` (15.1 %, S = 61.2 %),
  `#7F1869` (13.6 %, S = 81.1 %)
- rechts `[1700,250,380,500]`: `#242A48` (28.9 %), `#3A5E79`, `#38887A` (S = 58.8 %),
  `#6EB36A` (S = 40.8 %), `#4D1F6F`

### TEXTUR
Sauber. Kein Korn, kein Papier, kein Raster im Vordergrund. Die einzige "Textur" ist gemalt:
**Farbnasen** (Drips) unter jedem Buchstabensymbol und unter den Tags auf dem Wagen — als Form
gezeichnet, mit derselben schwarzen Kontur `[BEOBACHTET, t = 80/110 s]`.
Ausnahme: die Beschriftung des Bonus-Buttons hat einen **Farbversatz-Rand** (magenta links,
cyan/gelb rechts) — nachgeahmter Druckversatz als Aufklebereffekt `[BEOBACHTET, 4x-Zoom]`.

### LICHTMODELL
Eine Quelle, **oben, sehr weit oben**, hart. Glanzflecken liegen bei allen Symbolen auf der
Oberkante, Schattenstufen unten `[BEOBACHTET]`. Kein Schlagschatten der Symbole auf das
Rollenfeld — die Symbole stehen direkt auf der Flaeche. Der Hintergrund hat sein eigenes,
voellig anderes Licht (Tageslicht von hinten durch die Gasse), das mit dem Symbollicht **nicht
abgestimmt** ist. Das ist der sichtbarste Bruch des Titels.

### VERBUND: Rahmen / Hintergrund / Bonus-Button / Logo
- **Rahmen.** Die Rueckseite eines U-Bahn-Wagens: blauviolette Karosse `#2E3986`, oben eine
  gewoelbte Dachkante, in den oberen Ecken zwei Fenster, unten links und rechts je zwei
  Rueckleuchten (rot/grau). Darueber sind **Graffiti-Tags gespruht**, die den Rahmen an drei
  Stellen ueberlappen: gelbes Throw-up mit rotem und magentafarbenem Fuellstueck oben, magenta
  links, gruen-orange mit Nasen rechts `[BEOBACHTET, t = 8 s]`. Das Rollenfeld ist die
  Fensterflaeche des Wagens — **ein einziger, voellig flacher Farbton** `#292047`, ohne
  Zellentrennung, ohne Textur, ohne Vignette `[GEMESSEN]`. Extrem billig herzustellen und
  funktioniert, weil die Symbole schwarz konturiert sind.
- **Hintergrund — der gemessene Bruch.** Drei Zahlen nebeneinander:

  | Titel | Hintergrund-Saettigung | Hintergrund-Schaerfe (Laplace-Varianz) | Symbol-Schaerfe | Verhaeltnis |
  |---|---|---|---|---|
  | Motor Ways | **0.0 – 1.5 %** | 113.9 | 2494.0 | 22 : 1 |
  | Hazakura Ways | mittel | 85.3 | 221.4 | 2.6 : 1 |
  | **Graffiti Ways** | **37 – 83 %** | **6.1 / 8.5** | 1682.5 | **200–275 : 1** |

  `[GEMESSEN: Laplace-Varianz ueber Graustufen, 3x3-Kernel, Boxen wie oben genannt]`

  Lies das so: es gibt **drei Kanaele**, ueber die ein Titel Spielfeld von Umfeld trennen kann —
  **Wert**, **Saettigung** und **Schaerfe**. Jeder Titel waehlt andere:
  - Hazakura trennt fast nur ueber **Wert** (Feld Y ≈ 199–209 gegen Umfeld Y ≈ 62–115), und
    laesst Schaerfe und Saettigung fast gleich. Deshalb wirkt es wie ein Bild aus einem Guss.
  - Motor Ways trennt ueber **alle drei** gleichzeitig, moderat dosiert.
  - Graffiti Ways hat ueber Wert **keinerlei** Trennung (Feld Y = 49.6, Hintergrund Y = 53–110 —
    das Feld ist sogar dunkler als sein Umfeld) und ueber Saettigung ebenfalls nicht (Hintergrund
    bis S = 83 %, Symbole S = 45–99 % — sie konkurrieren direkt). Es bleibt **nur die
    Unschaerfe**, und die wird entsprechend brutal aufgedreht: Faktor 200–275 statt 22.

  **Fuer das Paket-Prompting:** wenn der Hintergrund mitgeneriert wird, muss im Prompt mindestens
  ein Trennkanal explizit stehen. "Gleicher Stil" allein erzeugt genau diesen Fehler — vier
  Assets, die zusammenpassen und sich gegenseitig auffressen.
- **Bonus-Button.** Unten links, ein liegendes Rechteck mit stark gerundeten Ecken. Aufbau von
  aussen nach innen `[BEOBACHTET, 4x-Zoom, t = 8 s]`:
  1. aeusserer Ring aus gespruehten Graffiti-Formen (magenta, gelb, gruen, violett, flach,
     schwarz konturiert),
  2. dicke schwarze Innenkontur,
  3. Innenflaeche: **rote Ziegelmauer**, dunkel, als Untergrund,
  4. Wortmarke `BONUS` in weissen Fettversalien `#FFFFFC` mit schwarzer Kontur und
     Farbversatz-Rand.

  Also dieselbe Bauform wie Hazakuras Holzschild — **ein Objekt aus der Welt**, hier eine
  getaggte Wand — aber innerhalb der UI-Leiste statt in der Szene.
- **Logo.** In dieser Aufnahme **nicht sichtbar**; der Titel steht nur in der Aufnahmeleiste
  des Recorders `[BEOBACHTET]`. Kein Beleg.

### Was dieser Titel fuer das Paket-Prompting beweist
1. **Y = 16 existiert im Markt** — als schwere schwarze Cartoonkontur, 2–6 px bei 2114 px Breite.
   Er ist nicht "falsch", er ist eine andere Liga. Wer ihn will, muss ihn absichtlich waehlen.
2. **Ein Thema, das selbst ein Zeichenverfahren ist** (Graffiti, Siebdruck, Tafelkreide, Stickerei),
   erzwingt Kohaerenz zwischen Rahmendekor und Symbolen praktisch von allein.
3. **Kohaerenz allein reicht nicht.** Hier passen Rahmen und Symbole perfekt zusammen — und der
   Hintergrund reisst es trotzdem ein, weil er weder im Wert noch in der Saettigung zurueckweicht.
   Der Prompt fuer den Hintergrund braucht eine eigene, messbare Anweisung.

---

# TEIL B — Web-Quellen

**Methodenhinweis zur Genauigkeit.** Ab hier stammen die Messungen aus Presse-Screenshots im
Web, nicht aus eigenen Aufnahmen. Aufloesungen liegen bei 900–1441 px Breite statt 2114 px.
Konsequenzen, die bei jeder Zahl mitzudenken sind:
- **Linienbreiten sind nur als Prozent der Bildbreite vergleichbar**, nicht in Pixeln.
- **Duenne dunkle Linien werden durch das Herunterskalieren aufgehellt.** Ein hier gemessener
  Y-Minimalwert ist eine **Obergrenze**; der wahre Wert im Original kann tiefer liegen.
  Umgekehrt gilt: misst man hier `Y = 16`, ist das sicher echt.
- **Laplace-Varianz ist aufloesungsabhaengig** und darf nicht gegen die 2114-px-Werte aus Teil A
  gestellt werden — nur innerhalb derselben Bildgroesse.
Messung erfolgte im Browser ueber Canvas-`getImageData` auf gleich-origin geladenen Bildern
(Funktion `__M`, gleiche Kennzahlen wie `pal.py`/`scan.py`).

---

## 4. Cauldron — Peter & Sons

Quelle: `https://www.bigwinboard.com/wp-content/uploads/2021/02/cauldron-slot-base.jpg`
(900 x 506, Basisspiel) und `.../cauldron-slot-feat.jpg` (1441 x 831, Key Art / Logo).

Der strukturell radikalste Titel der ganzen Sammlung — und ausgerechnet fuer die Frage des
Kunden der wichtigste, weil er zeigt: **eines der vier Assets kann komplett entfallen.**

### MEDIUM
**Weich gerenderte, entsaettigte Objektmalerei unter starker Farbbeleuchtung.**
Im 5x-Zoom auf die Symbolzone: keine Kontur, keine Facette, kein Pinselstrich — glatte,
airbrushartige Volumenmodellierung mit klar lesbarer Tiefe (Holzstiele, Metallbeschlaege,
Blattformen) `[BEOBACHTET]`. Die **Eigenfarben der Objekte sind stumpf** (mattes Braun, mattes
Olivgruen); alles Bunte im Bild kommt aus der Beleuchtung, nicht aus dem Material.

Die Beschriftung dagegen ist **handgelettert** — die Buchstaben von `BONUS` auf dem Holzschild
sind ungleich hoch, leicht schief, mit unregelmaessigen Serifen `[BEOBACHTET, 5x-Zoom]`. Dieser
bewusste Handzittereffekt ist der einzige Ort, an dem man "gezeichnet" sieht.

### LINIE
**Keine.** Dunkelstes 0.5 % der Symbolzone `[300,190,280,130]`: `#1A0304`, **Y = 24.6**
`[GEMESSEN]`. Das ist kein Konturwert, sondern der tiefste Schatten in den Motiven selbst
(Spalt unter dem Holzschild). Die Silhouetten werden getragen von:
1. **Farbigem Rimlight** — eine cyanfarbene Lichtkante an allen nach oben/hinten zeigenden
   Kanten (Beschlaege, Blattraender) `[BEOBACHTET, 5x-Zoom]`.
2. **Wertsprung gegen den Hintergrund** an den Unterkanten.

### SCHATTIERUNG
Voller, weicher Verlauf. Zusaetzlich eine zweite, gegenfarbige Lichtquelle: jedes Objekt hat
eine **magentafarbene Unterlichtung** vom Kessel und eine **cyanfarbene Oberlichtung** vom
Hintergrund. Das ist klassische **Zweifarben-Gegenbeleuchtung** (warm/kalt getauscht in
Magenta/Cyan) und der eigentliche Kitt dieses Titels.

### PALETTE `[GEMESSEN, cauldron-slot-base.jpg]`

| Bereich | Top-Toene (Anteil, Y, S) |
|---|---|
| Hintergrund links `[130,130,120,230]` | `#55246B` 13.8 % Y = 66.6 S = 65.8 % · `#752389` 10.6 % Y = 77.1 S = 74.4 % · `#662479` 7.7 % Y = 72.3 · `#2D2D49` 7.0 % Y = 57.1 · `#862295` 5.1 % Y = 81.8 S = 77.5 % |
| Hintergrund oben Mitte (Teal-Schein) `[380,115,200,60]` | `#26E6B4` 14.7 % **Y = 159.5 S = 83.4 %** · `#25D8AC` 11.5 % Y = 151.2 · `#31AF93` 3.2 % Y = 131.0 |
| Symbolzone `[300,190,280,130]` | Mittel `#956794` Y = 120.6; dunkelstes 0.5 % `#1A0304` Y = 24.6 |
| Kesselglut | `#EF63FA` Y = 151.8 S = 60.4 % |
| Buehnenrand (Kesselrand, hellster Punkt) | `#FFCFFF` **Y = 210.8** S = 18.8 % |

Der ganze Titel laeuft auf **zwei Farbfamilien**: Magenta/Violett (Y 57–82) unten und aussen,
Teal/Cyan (Y 131–160) oben und hinten. Die Symbole liegen im Mittelwert genau dazwischen
(Y = 120.6). **Kein einziger neutraler Ton im Bild.**

### TEXTUR
Sauber, kein Korn, kein Papier. Was Struktur erzeugt, ist ausschliesslich das Blattwerk, das von
oben links und rechts ins Bild haengt.

### LICHTMODELL
**Zwei Quellen, beide farbig, beide weich, gegenlaeufig:**
1. **Magenta von unten** aus dem Kessel — Hauptquelle, hellster Punkt im ganzen Bild ist der
   Kesselrand mit `#FFCFFF`, Y = 210.8 `[GEMESSEN]`.
2. **Teal von hinten oben** — Umgebungsschein `#26E6B4`, Y = 159.5, S = 83.4 % `[GEMESSEN]`.
Kein weisses Licht, keine harte Kante, keine Sonne. Die Objekte werden von der Szene eingefaerbt.

### VERBUND: Rahmen / Hintergrund / Logo / Bonus
- **Rahmen: es gibt keinen.** Kein Kasten, keine Zellen, keine Trennlinien, kein UI-Rand um die
  Walzen. Die Symbole schweben frei ueber dem Kesselrand `[BEOBACHTET]`. Was die Spielflaeche
  definiert, ist ein **Lichtfeld**: eine helle, magentafarbene Zone in der Bildmitte, die zu den
  Raendern hin dunkler wird, plus schwach leuchtende senkrechte Lichtsaeulen an den Walzengrenzen.
  **Fuer den Kunden:** das vierte Asset (Rahmen) kann durch eine Lichtsetzung im Hintergrundbild
  ersetzt werden. Das spart pro Spiel ein komplettes Asset und macht die Passung trivial, weil
  es nichts mehr zu passen gibt.
- **Hintergrund.** Naechtliches Dickicht, Blattwerk oben links und rechts als Vordergrundvorhang,
  in der Mitte ein grosser Teal-Schein. Schaerfe gegen die Symbole gemessen
  `[GEMESSEN, 900 px]`: Hintergrund LapVar = 678.3, Symbolzone LapVar = 2456 — **Verhaeltnis
  3.6 : 1**. Also nur leichte Weichzeichnung; die Trennung laeuft hier ueber **Wert** (Symbole
  Y ≈ 120 gegen Hintergrundflanken Y ≈ 57–82) und ueber **Farbtemperatur**, nicht ueber Schaerfe.
  (Der Wert ist wegen der kleineren Bildbreite nicht mit den 2114-px-Werten aus Teil A
  vergleichbar.)
- **Logo.** Wortmarke `cauldron` in **handgezeichneter Kleinschreibung**, als dreidimensionale
  Holzbuchstaben modelliert: matte braune Holzflaeche, weiche Rundungen, an den Kanten leichte
  Abnutzung; kein Kontur, kein Aussenrand. Hinterlegt ist ein **gruen-cyanfarbener Schein**, der
  aus den Buchstaben nach aussen strahlt, plus drei schwebende Kristalle
  `[BEOBACHTET, cauldron-slot-feat.jpg]`. Im Spiel sitzt dasselbe Logo klein oben links, direkt
  im Hintergrund. Also: **Logo im selben Material wie die Symbole** (Holz), nicht als Typografie
  mit Kontur — der genaue Gegenentwurf zu Motor Ways.
- **Bonus-Symbol.** Ein Holzschild, das an zwei Metallbeschlaegen unter einem Trichter haengt,
  mit handgelettertem `BONUS` in cremeweisser Schrift. Wieder Objekt statt Grafik.

### Was dieser Titel fuer das Paket-Prompting beweist
1. **Farbiges Licht ist der billigste Kohaerenzkleber.** Wenn alle vier Assets im selben
   Zweifarben-Licht stehen (hier Magenta von unten, Teal von oben), passen sie zusammen, auch
   wenn Motiv und Detailgrad voellig verschieden sind. Das laesst sich in einem Prompt in einem
   Satz festlegen und ist deutlich zuverlaessiger als jede Stiladjektiv-Beschreibung.
2. **Materialfarben stumpf, Lichtfarben satt.** Gemessen: Objekte matt (Holzbraun, Olivgruen),
   Umgebung S = 65–83 %. Wer die Objekte selbst bunt macht, verliert diese Steuerbarkeit.
3. **Der Rahmen ist optional.** Ein Lichtfeld tut es auch.

---

## 5. Big Bamboo 2 — Push Gaming

Quelle: `https://www.bigwinboard.com/wp-content/uploads/2025/10/Big-Bamboo-2-slot-img-a.jpg`
(900 x 496, Basisspiel).

Der Titel, der unsere **Regel 5 (Outline im Tiefton der Objektfarbe)** direkt und mehrfach
belegt — mit einer brauchbaren Zahl fuer den Abstand.

### MEDIUM
**Jade / Porzellan.** Weich gerundete, leicht durchscheinende Steinformen mit sanftem Glanz.
Nicht flach, nicht malerisch, nicht Aufkleber: die Symbole sehen aus wie geschliffene, polierte
Halbedelsteine, jeder mit einem eingravierten Schriftzeichen in der Flaeche
`[BEOBACHTET, 5x-Zoom Symbolgitter]`. Das Rollenfeld ist **Reispapier**, der Rahmen **roter
Lack mit Gold**, der Hintergrund **Bambuswald mit Jade-Mondtor** — vier verschiedene Materialien,
aber alle im selben Verfahren gerendert (weicher Verlauf, ein Glanzpunkt, duenne farbige Kontur).

### LINIE — die Kernmessung
Duenne Kontur, **immer im Farbton der Fuellung**, nie neutral. Zwei Querschnitte
`[GEMESSEN, Big-Bamboo-2-slot-img-a.jpg]`:

**Gruenes Pik, y = 72, x = 370…392**

| x | Farbe | Y601 | Rolle |
|---|---|---|---|
| 370–371 | `#F6F8E8` / `#BDCBAF` | 226.9 / 184.0 | Reispapier / Kantenblend |
| 372–373 | `#3F5C35` / **`#295622`** | 83.7 / **73.2** | **Kontur — dunkles Gruen** |
| 375 | `#8AD590` | 172.9 | Lichtkante der Fuellung |
| 380–384 | `#398643` … `#2D793B` | 104.7 … **94.3** | dunkelster Fuellton |
| 389 | `#9BD9A0` | **180.9** | zweiter Glanz |
| 391–392 | `#335D2C` / `#708766` | 80.3 / 122.8 | Kontur rechts |

**Rotes Kreuz, y = 72, x = 438…461**

| x | Farbe | Y601 | Rolle |
|---|---|---|---|
| 438 | `#DACDBF` | 194.0 | Reispapier |
| 439 | **`#49261E`** | **56.8** | **Kontur — dunkles Rotbraun** |
| 441 | `#BA6065` | 122.0 | Lichtkante |
| 449–450 | `#8A282C` | **75.9** | dunkelster Fuellton |
| 458 | `#C9797F` | 141.0 | Glanz |
| 460 | `#482624` | 57.2 | Kontur rechts |

Daraus die verwertbare Regel:

> **Die Kontur liegt rund 20 Y-Stufen unter dem dunkelsten Fuellton — und im selben Farbton.**
> Gruen: Kontur Y = 73.2, dunkelste Fuellung Y = 94.3 → **Δ = 21.1**
> Rot: Kontur Y = 56.8, dunkelste Fuellung Y = 75.9 → **Δ = 19.1**

Das ist erheblich praeziser als "kein Schwarz". Die Konturfarbe ist der jeweilige Objektton mit
abgesenktem Wert: `#295622` ist Gruen (G = 0x56 dominiert), `#49261E` ist Rot (R = 0x49
dominiert). Nirgends R = G = B.

Konturbreite: **1–2 px bei 900 px Bildbreite** ≈ **0.15–0.22 % der Bildbreite**. Auf 2114 px
umgerechnet waeren das 3–5 px, also in derselben Groessenordnung wie Motor Ways' Keyline.
(Vorbehalt: bei 900 px kann die tatsaechliche Kontur im Original noch etwas dunkler sein als
gemessen — siehe Methodenhinweis.)

### SCHATTIERUNG
Weicher Verlauf mit **zwei** Glanzstellen pro Symbol: ein breiter Lichtbereich oben
(Gruen Y = 172.9) und ein zweiter, engerer Glanz weiter rechts (Y = 180.9) — typisch fuer
poliertes, leicht transluzentes Material. Spanne innerhalb einer Fuellung:
Gruen Y = 94.3 … 180.9 (**87 Stufen**), Rot Y = 75.9 … 141.0 (**65 Stufen**) `[GEMESSEN]`.
Also **satte Verlaufsschattierung UND Kontur** — genau die Kombination aus unserer Regel 3,
hier belegt.

### PALETTE `[GEMESSEN, Big-Bamboo-2-slot-img-a.jpg]`

| Rolle | Hex | Y601 | S |
|---|---|---|---|
| Rollenfeld Reispapier (52.3 % der Zellenflaeche) | `#F4EFE3` | **221.6** | 7.0 % |
| Rollenfeld, zweiter Papierton (25 %) | `#F3EDDE` | 219.6 | 8.6 % |
| Zellenrahmung / Ornamentecken | `#C3AE99` | 168.8 | 21.5 % |
| Symbol Gruen: Kontur / dunkelste Fuellung / Glanz | `#295622` / `#2D793B` / `#9BD9A0` | 73.2 / 94.3 / 180.9 | – |
| Symbol Rot: Kontur / dunkelste Fuellung / Glanz | `#49261E` / `#8A282C` / `#C9797F` | 56.8 / 75.9 / 141.0 | – |
| Rahmen Lack tief | `#771A2A` 8.1 % / `#86192E` 5.6 % | 63.5 / 67.4 | **78–82 %** |
| Rahmen Lack Lichtseite | `#B93B57` 5.9 % | 101.7 | 68.1 % |
| Rahmen Kernschatten | `#270B09` 5.8 % | 32.2 | 77.7 % |
| Hintergrund Jade-Tor | `#67CEB4` / `#71E6CA` | 163.9 / 180.5 | 50.3 / 50.7 % |
| Hintergrund Bambus / Erde | `#3A6744` 8.5 %, `#4B714A` 5.9 %, `#CAA88E` 10.4 %, `#AC927A` 7.9 % | 89.7 … 166.6 | 27–44 % |

### TEXTUR
Papierstruktur im Rollenfeld (feine Faserung), sonst sauber. Jedes Feld traegt ein duennes
**Eckwinkel-Ornament** in Beige `#C3AE99` — Struktur ueber Ornament statt ueber Rauschen
`[BEOBACHTET, 5x-Zoom]`.

### LICHTMODELL
Eine weiche Quelle, **oben**, leicht frontal. Belege: Glanz jedes Symbols an der Oberkante,
Schatten unten; der Rahmen hat oben `#B93B57` (Y = 101.7) und im Kern `#270B09` (Y = 32.2)
`[GEMESSEN]`. Zusaetzlich ein **kaltes Fuelllicht von hinten** durch das Jade-Mondtor
(`#71E6CA`, Y = 180.5), das die Silhouetten des Rahmens von hinten abhebt `[BEOBACHTET]`.

### VERBUND: Rahmen / Hintergrund / Logo
- **Rahmen.** Rot lackierter Holzrahmen im Torii-/Tempeltor-Schnitt: waagerechter Balken oben
  mit geschwungenen Enden, senkrechte Pfosten, unten goldene Beschlaege. Er steht als eigenes
  Objekt vor dem Hintergrund `[BEOBACHTET]`.
- **Hintergrund.** Bambuswald, dahinter ein grosses kreisrundes Jade-Mondtor mit einer
  Ringinschrift. Werttrennung zum Spielfeld `[GEMESSEN]`: Rollenfeld Y ≈ 220, Hintergrund
  Mittelwert Y = 123.9 → **rund 96 Y-Stufen** — praktisch derselbe Abstand wie bei Hazakura
  (90–140). Schaerfetrennung: Hintergrund LapVar = 604.6, Symbolzone LapVar = 4668.9
  → **7.7 : 1** (bei 900 px; nicht mit Teil A vergleichbar).
- **Logo.** Oben links im Rahmen, `BIG BAMBOO II` in gruenen Jade-Blockbuchstaben mit goldener
  Fassung; das `II` als eigenes Feld darunter `[BEOBACHTET]`. Also: **Logo im selben Material
  wie die Symbole** (Jade + Gold) — dieselbe Loesung wie bei Cauldron (Holz), nicht die
  Typografie-Loesung von Motor Ways.

### Was dieser Titel fuer das Paket-Prompting beweist
1. Die verwertbare Konturformel: **gleicher Farbton wie die Fuellung, Wert etwa 20 Y-Stufen
   unter dem dunkelsten Fuellton.** Zweimal unabhaengig gemessen (Δ = 21.1 und 19.1).
2. **Kontur und satter Verlauf schliessen sich nicht aus.** Fuellungsspanne 65–87 Y-Stufen bei
   gleichzeitig vorhandener Kontur.
3. **Ein Material pro Asset, ein Renderverfahren fuer alle.** Jade / Papier / Lack / Bambus sind
   vier Materialien, aber alle mit weichem Verlauf, einem Glanz und farbiger Kontur gebaut. So
   passt ein Paket zusammen, ohne dass alle vier Assets gleich aussehen muessen.

---

## 6. Cygnus 4 — ELK Studios

Quelle: `https://www.bigwinboard.com/wp-content/uploads/2023/11/cygnus-4-slot-1.jpg`
(900 x 496, Basisspiel).

Der Gegenpol zu allem bisherigen: **dunkel auf dunkel**, kein heller Spielfeldgrund, keine
Kontur, keine Cartoonform. Wichtig, weil er einen **vierten Trennkanal** vorfuehrt, den bisher
keiner benutzt hat.

### MEDIUM
**Gerendertes Schmuckstueck.** Emaille auf Metall. Jedes Symbol ist eine runde Scheibe:
schwarzer Onyx- oder farbiger Emaillegrund als **Kugelabschnitt** (kein flacher Kreis — der
Verlauf ist kugelfoermig), umlaufender **Goldring**, darauf ein Goldrelief (heraldisches Pferd,
Loewe) oder ein **geschliffener Facettenstein** (Rubin, Smaragd, Saphir)
`[BEOBACHTET, 14x-Zoom]`. Kein Zeichenstil — Materialsimulation.

Der Hintergrund ist eine **naechtliche Architekturkulisse** (Tower of London, Themse, Segelschiff,
Mond) in gemalter, atmosphaerischer Manier. Also **anderes Verfahren als die Symbole** — und
trotzdem stimmig, weil beide in derselben Nachtbeleuchtung stehen.

### LINIE
**Keine Kontur.** Der Uebergang von Hintergrund zu Symbol laeuft ueber den Goldring, nicht ueber
einen Strich. Querschnitt durch eine gruene Scheibe, y = 244 `[GEMESSEN]`:

| x | Farbe | Y601 | Rolle |
|---|---|---|---|
| 448–452 | `#473148` … `#473746` | 66.0 … 68.8 | Hintergrundmauerwerk |
| 453 | `#3E270F` | 53.1 | Schattenkante des Rings |
| 454 | `#A8885C` | 136.7 | Ring, Anstieg |
| 455 | `#E9CC90` | 192.8 | Ring |
| 456 | `#F6E09A` | 207.2 | Ring |
| 457 | `#F6F0A2` | **216.0** | **Ring, Scheitel — hellster Punkt der Walzenflaeche** |
| 458 | `#9FB061` | 155.1 | Abfall |
| 459–460 | `#1B4D00` / `#005D00` | 61.8 / 62.9 | **innerer Schattenrand (dunkelgruen)** |
| 463 | `#27E853` | 151.1 | Emaille, Lichtseite |
| 466–476 | `#0DE54C` … `#1BE34E` | 142.2 … 145.0 | Emaille, Koerper |

Die Silhouette entsteht also aus einer **Hell-Dunkel-Hell-Folge in 8 px**: Schatten (Y = 53) →
Glanz (Y = 216) → Schatten (Y = 62) → Fuellung (Y = 143). Kein Strich, sondern ein modellierter
Rand. **Kontrastspanne 163 Y-Stufen auf 8 px** — deswegen liest sich das Symbol trotz dunklem
Umfeld sofort.

Reines Schwarz kommt vor: dunkelstes 0.5 % der Walzenflaeche `[330,215,230,180]` = `#000001`,
**Y = 16.3** `[GEMESSEN]` — das ist der **Onyxgrund der niedrigen Symbole**, also Material, nicht
Kontur. Dritter Titel, bei dem Y = 16 auftritt und dritter, bei dem es **nie eine Kante** ist.

### SCHATTIERUNG
Kugelverlauf plus Speculars. Die Emaillefläche ist eine Halbkugel mit Lichtpunkt oben links, der
Goldring ein Torus mit umlaufendem Glanzband, das Relief darauf hat eigene Mikroschattierung
`[BEOBACHTET, 14x-Zoom]`. Emaillespanne Gruen Y = 142.2 … 158.1 (nur **16 Stufen** — die Fuellung
ist absichtlich flach gehalten, damit das Relief lesbar bleibt).

### PALETTE `[GEMESSEN, cygnus-4-slot-1.jpg]`
Ein tiefdunkles Bild. Wichtig sind die Mittelwerte, nicht die Spitzen.

| Bereich | Mittel | dunkelstes 0.5 % | hellster Punkt |
|---|---|---|---|
| Walzenflaeche `[330,215,230,180]` | `#45413F` **Y = 72.9** | `#000001` Y = 16.3 | `#FFFFE3` Y = 232.3 |
| Hintergrund links `[60,150,150,220]` | `#2E3560` **Y = 64.1** | `#0A0C28` Y = 28.5 | `#FFFFFF` Y = 235.0 |
| Himmel oben `[380,60,250,80]` | `#5180E1` Y = 123.5 | `#090400` Y = 20.4 | `#E8FFFF` Y = 229.1 |

Top-Toene:
- Walzenflaeche: `#0E0D0B` 17.7 % (Y = 27.4) · `#2F2C30` 8.1 % (Y = 54.8) · `#32314B` 6.7 % ·
  `#2A130C` 4.3 % (Y = 37.6, S = 71.9 %) · `#48374E` 4.1 %
- Hintergrund: `#2B2D4D` 20.4 % (Y = 57.1, S = 44.1 %) · `#141733` 17.9 % (Y = 37.5, S = 60.3 %) ·
  `#1B244B` 12.5 % (Y = 48.4, S = 63.1 %) · `#4B68F0` 4.5 % (Y = 111.0, S = 68.7 %)
- Himmel: `#568CFA` 34.5 % (Y = 133.4, S = 65.5 %) · `#6698FC` 18.2 % · `#467AF9` 10.8 %
- Symbolakzente: Gold `#F6F0A2` (Y = 216.0) · Emaillegruen `#0DE54C` (Y = 142.2, S = **94 %**)

### TEXTUR
Sauber, gerendert. Die einzige Struktur ist Mauerwerk und Sternenhimmel im Hintergrund.

### LICHTMODELL
Zwei Quellen, beide kalt:
1. **Mondlicht von hinten/oben** — der Himmel `#568CFA` (Y = 133.4) ist die hellste grosse
   Flaeche und beleuchtet die Architektur von hinten `[GEMESSEN]`.
2. **Frontales Schluesselicht oben links** auf die Symbole — Glanzpunkt der Emaillekugel oben
   links, Ringglanz oben `[BEOBACHTET]`.
Warme Punktquellen nur als Motiv: Strassenlaternen und Fenster (`#2A130C`, Y = 37.6, S = 71.9 %).

### VERBUND: Rahmen / Hintergrund / Logo
- **Rahmen.** Nicht als Kasten, sondern als **zwei senkrechte Obelisken** links und rechts des
  Gitters, dazwischen ein duenner Sockel unten. Zwischen den Symbolen ist die Flaeche
  **vollstaendig durchsichtig** — die Architektur des Hintergrunds ist zwischen den Scheiben
  sichtbar `[BEOBACHTET, 5x-Zoom]`. Also: **kein Rollenfeld-Asset ueberhaupt**, wie bei Cauldron,
  aber ohne Lichtfeld — hier traegt jedes Symbol seine eigene Fassung (den Goldring) mit sich.
  **Fuer den Kunden die dritte Variante:** Rahmen pro Symbol statt Rahmen ums Gitter.
- **Hintergrund — der vierte Trennkanal.** Die drei bekannten Kanaele versagen hier fast alle:
  - **Wert:** Walzenflaeche Y = 72.9 gegen Hintergrund Y = 64.1 → **nur 8.8 Stufen**. Praktisch nichts.
  - **Saettigung:** Hintergrund S = 44–68 %, Symbolakzente S bis 94 %. Kaum Vorsprung.
  - **Schaerfe:** Hintergrund LapVar = 345.6, Symbolzone LapVar = 6461.2 → **18.7 : 1**. Hilft.
  - **FARBTON:** Das ganze Bild ist **blau** (`#2B2D4D`, `#568CFA`, `#1B244B`). Die Symbole
    tragen die einzigen **warmen und gruenen** Toene im Bild: Gold `#F6F0A2` und Emaillegruen
    `#0DE54C` `[GEMESSEN]`. Die Symbole liegen im Farbkreis auf der **Gegenseite** des
    Hintergrunds.

  Das ist der Kanal, den Motor Ways, Hazakura und Graffiti Ways alle nicht nutzen:
  **Komplementaerkontrast im Farbton.** Damit kann ein Hintergrund dunkel UND gesaettigt bleiben,
  ohne das Spielfeld zu erschlagen — er muss nur in einer anderen Farbfamilie liegen.
- **Logo.** Klein, oben mittig ueber dem Gitter: ein blaues Rundemblem mit einem stilisierten
  weissen Schwan/Sternbild, darunter der Schriftzug. Zu klein fuer eine Messung
  `[BEOBACHTET]`. Der Titelname erscheint stattdessen als Klartext in der oberen UI-Leiste
  ("11:47 CYGNUS 4") — bei diesem Studio ist das Logo bewusst kein Blickfang.

### Was dieser Titel fuer das Paket-Prompting beweist
1. **Komplementaerer Farbton ist ein vollwertiger Trennkanal.** Blauer Hintergrund, goldene und
   gruene Symbole. Das kostet nichts und laesst dem Hintergrund seine Wucht.
2. **Rahmen kann pro Symbol statt ums Gitter gebaut werden.** Ein umlaufender Metallring am
   Symbol ersetzt den Rollenkasten vollstaendig.
3. **Kontrast auf kurzer Strecke schlaegt Kontrast auf grosser Flaeche.** 163 Y-Stufen innerhalb
   von 8 px am Symbolrand machen ein dunkles Symbol auf dunklem Grund lesbar.

---

## 7. Punk Penguin — Print Studios

Quelle: `https://www.bigwinboard.com/wp-content/uploads/2026/05/Punk-Penguin-slot-1.jpg`
(900 x 505, Basisspiel).

Wieder ein voellig anderes Medium — und dasjenige, das der aktuellen Bildmodell-Praxis am
schwersten faellt, weil es ausdruecklich **nach Handarbeit aussieht**.

### MEDIUM
**Zeichnung auf Papier, koloriert wie ein Risograph/Siebdruck.**
Belege aus dem 14x-Zoom `[BEOBACHTET]`:
- Die Objekte (zerdrueckte Getraenkedosen, Pinguine) sind mit **Tuschelinie plus Kreuz- und
  Kritzelschraffur** gezeichnet, nicht gerendert. Die Dosenformen sind bewusst unsauber, die
  Beulen mit Strichbuendeln modelliert.
- Die **Zellenflaechen** sind Pastellwaschungen mit einem **sichtbaren Rasterpunktmuster**
  (Halbtonraster) — im 14x-Zoom als regelmaessiges Punktgitter ueber der ganzen Flaeche erkennbar.
- Jede Zelle ist ein **Zweifarbenverlauf** (z. B. Rosa nach Blau, Ocker nach Rosa) — die
  Farbe wechselt innerhalb der Zelle, wie bei einem Riso-Zweifarbendruck mit Verlaufsraster.
- Die Zellentrennungen sind **von Hand gezogene, leicht krumme Tuschelinien**, keine geraden
  UI-Kanten.
- Der Hintergrund (Felsen, Palmen, Graffiti "PUNK'S DEAD", "ROCK") ist eine **Graphitzeichnung**
  in fast reinem Grau.

### LINIE
**Reines Schwarz, sehr duenn.** Querschnitt quer ueber eine Zellengrenze, y = 110
`[GEMESSEN]`:

| x | Farbe | Y601 |
|---|---|---|
| 320–321 | `#A6BAC1` / `#889B9F` | 171.3 / 144.6 |
| **322** | `#081012` | **27.9** |
| **323** | `#010000` | **16.3** |
| 324 | `#675956` | 95.7 |
| 325 ff. | `#C8B1AB` | 173.3 |

Also eine **2–3 px breite Linie bei 900 px Bildbreite** (≈ 0.3 % der Breite), Kern bei
**Y = 16.3**. Dasselbe an der Dosenkontur, y = 125: x = 321 `#0D1B1C` (Y = 35.7),
x = 322 `#000002` (**Y = 16.2**), x = 323 `#100805` (Y = 24.6) `[GEMESSEN]`.

Damit ist ein Muster ueber alle sieben Titel geschlossen:

> **Titel, deren Medium ein Zeichenmedium ist (Tusche, Spraydose, Graphit), fahren Y ≈ 16.
> Titel, deren Medium ein Material ist (Jade, Metall, Lack, Oelfarbe, Emaille), fahren nie
> unter Y ≈ 38 und meist gar keine Kontur.**
> Belege: Punk Penguin Y = 16.2 · Graffiti Ways Y = 16.0 · Motor-Ways-**Logo** (typografisch)
> Y = 38.3 · Hazakura-**Schrift** Y = 38.0 · Big Bamboo 2 Y = 56.8/73.2 (farbig) ·
> Hazakura-Symbole Y = 108+ (keine) · Cauldron Y = 24.6 (keine) · Cygnus 4 (keine).

Die Frage ist also nicht "Outline ja/nein" oder "wie dunkel", sondern:
**welches Medium wird imitiert.** Die Outline folgt daraus zwangslaeufig.

### SCHATTIERUNG
**Schraffur.** Volumen entsteht durch Strichdichte, nicht durch Verlauf: dichtere Striche in den
Beulen der Dose, offene Flaeche im Licht. Zusaetzlich Weissflaechen als Glanz (ausgesparte
Flaechen, keine aufgemalten Lichter) `[BEOBACHTET, 14x-Zoom]`. Der Farbverlauf der Zellen ist
davon **voellig unabhaengig** — er beschreibt keine Form, er ist reine Druckflaeche.

### PALETTE `[GEMESSEN, Punk-Penguin-slot-1.jpg]`
Zwei Zonen mit einem klaren Saettigungsunterschied.

**Gitterzone** `[250,40,390,420]` — Mittel `#857E7D` Y = 125.7, dunkelstes 0.5 % `#010102`
Y = 16.9, hellster Punkt `#FFFFFF` Y = 235.0. Top-Toene:

| Hex | Anteil | Y601 | S |
|---|---|---|---|
| `#93AAAF` | 6.8 % | 156.9 | 15.9 % |
| `#B5988E` | 6.2 % | 153.3 | 21.9 % |
| `#B68FB0` | 5.4 % | 152.0 | 21.5 % |
| `#8CAF8F` | 4.9 % | 154.4 | 19.9 % |
| `#0B0A0B` | 4.6 % | 25.2 | 9.7 % |
| `#738D95` | 4.4 % | 131.0 | 22.4 % |

Einzelne Zellenwaschungen: Mint `#829AA4` (Y = 143.1, S = 20.7 %) · Flieder `#9F907D`
(Y = 141.7, S = 21.4 %) · Cyan `#849FA6` (Y = 146.3, S = 20.5 %) · Rosa `#BD8BAE`
(Y = 151.6, S = 26.5 %).
**Alle Pastelltoene liegen zwischen Y = 141 und 152 und zwischen S = 20 und 27 %.** Ein sehr
enges Band — das ist gewollt: die Zellen sollen sich untereinander nicht ueberbieten.

**Hintergrund** `[20,120,170,300]` — Mittel `#75695D` Y = 108.3, dunkelstes 0.5 % `#000000`
Y = 16.0. Top-Toene: `#322D2C` 10.4 % (Y = 55.9, **S = 11.9 %**) · `#0A0806` 9.9 % ·
`#A89594` 8.6 % (**S = 12.2 %**) · `#534D4C` 7.7 % (**S = 8.5 %**) · `#99898A` 6.3 %
(**S = 10.1 %**) · `#E5B88E` 6.0 % (Y = 181.5, S = 38.2 %, Abendhimmel).

Felsbereich `[40,180,90,120]`: `#332D2C` (S = 14.9 %), `#544B4A` (S = 12.6 %), `#463A36`
(S = 22.5 %) — plus zwei gruengelbe Graffiti-Toene `#514E12` (S = 78 %) und `#72702A` (S = 63.3 %),
die als einzige Farbflecken im Grau stehen.

### TEXTUR
Der texturreichste Titel der Sammlung. Drei Strukturen ueberlagert:
1. **Halbtonraster** ueber allen Zellenwaschungen `[BEOBACHTET, 14x-Zoom]`,
2. **Schraffur** in den gezeichneten Objekten,
3. **Papier/Graphitkorn** im Hintergrund.

Messbar: Laplace-Varianz Hintergrund = 3107.5, Symbolgitter = 3687.1 `[GEMESSEN, 900 px]` —
**Verhaeltnis 1.19 : 1**. Der Hintergrund ist praktisch **genauso detailreich** wie die Symbole.
Das ist der Gegenentwurf zu Graffiti Ways (200 : 1) und der extremste Wert der ganzen Sammlung.

### LICHTMODELL
**Kein Lichtmodell im ueblichen Sinn.** Es gibt keine erkennbare Lichtquelle, keine
Schlagschatten der Symbole, keine gerichteten Glanzpunkte. Volumen wird zeichnerisch durch
Schraffurdichte behauptet, nicht beleuchtet. Einzige Lichtaussage: ein warmer Abendhimmel
`#E5B88E` (Y = 181.5) hinter der Kulisse `[GEMESSEN]`.
**Fuer den Prompt heisst das:** wer dieses Medium will, darf keine Lichtrichtung vorgeben —
sie wuerde das Modell in Richtung Rendering ziehen.

### VERBUND: Rahmen / Hintergrund / Logo / Bonus
- **Rahmen.** Ein grober Steinrahmen, in derselben Graphitmanier gezeichnet wie der Hintergrund,
  mit Blattranken oben — er ist **Teil der Zeichnung**, nicht ein separates Objekt
  `[BEOBACHTET]`. Wie bei Hazakura: Rahmen = Architektur des Hintergrundbildes.
- **Hintergrund — fuenfter Trennkanal: FLAECHENTEILUNG.** Die drei bekannten Kanaele sind hier
  fast alle schwach:
  - **Wert:** Gitter Y = 125.7 gegen Hintergrund Y = 108.3 → nur **17.4 Stufen**.
  - **Schaerfe:** 1.19 : 1 → **praktisch null**.
  - **Saettigung:** Gitter S = 16–27 %, Hintergrund S = 8.5–14.9 % → nur rund **10 Prozentpunkte**.

  Was das Spielfeld trotzdem sofort lesbar macht, ist die **Geometrie**: ein regelmaessiges Raster
  aus 25 hart abgegrenzten, farbig gefuellten Rechtecken steht gegen eine voellig unregelmaessige
  gezeichnete Kulisse. **Ordnung gegen Unordnung.** Das ist ein eigener, sehr billiger Trennkanal:
  er kostet keinen einzigen Farbwert und funktioniert selbst dann, wenn Wert, Saettigung und
  Schaerfe alle gleich bleiben.
- **Bonus-/Feature-Buy.** Rechts in der UI-Saeule als `FEATURE BET` mit einem gezeichneten
  Sternabzeichen auf einem Banner — im selben Zeichenstil, in Grau/Gold, kein Farbknall
  `[BEOBACHTET]`. Bemerkenswert: **die teuerste Schaltflaeche des Spiels schreit hier nicht.**
  Genau umgekehrt zu Motor Ways (Cyan, S = 77 %).
- **Logo.** Wortmarke `PUNK PENGUIN` oben links als Klartext in der UI-Leiste; unten links steht
  das Studio-Logo `PRINT`. Ein Bildlogo ist in diesem Screenshot nicht sichtbar `[BEOBACHTET]`.

### Was dieser Titel fuer das Paket-Prompting beweist
1. **Flaechenteilung ist ein Trennkanal.** Regelmaessiges Raster gegen unregelmaessige Kulisse
   trennt auch dann, wenn Wert, Saettigung und Schaerfe versagen.
2. **Der Zellhintergrund kann das Farbelement sein.** Statt bunte Symbole auf grauem Feld hier
   graue Zeichnungen auf bunten Feldern. Das entkoppelt Symbolproduktion von Farbgestaltung —
   fuer den Kunden interessant, weil die Zellwaschungen ein separates, extrem billiges Asset sind.
3. **Wer Handzeichnung will, muss Licht weglassen.** Kein Schlagschatten, keine Lichtrichtung,
   keine Speculars — sonst kippt das Ergebnis ins Gerenderte.

---

## 8. Phantom Pulse — Print Studios (Kurzeintrag, als Gegenprobe)

Quelle: `https://www.bigwinboard.com/wp-content/uploads/2026/02/phantom-pulse-slot-1.jpg`
(900 x 504, Basisspiel).

Hier steht nur ein einziger Punkt drin, aber ein wichtiger: **derselbe Verlag, dasselbe Jahr,
das genaue Gegenteil des Mediums.** Print Studios macht Punk Penguin (Tuschezeichnung, kein
Licht, Halbtonraster) und Phantom Pulse (selbstleuchtende Kristalle im Dunkeln) nebeneinander.
Das schliesst die Frage nach einem "Studio-Stil" endgueltig — sie ist genauso sinnlos wie bei
Nolimit City.

### MEDIUM
**Selbstleuchtende Kristall-/Glasformen, weich airgebrushtet.** Die Symbole sind geschliffene
oder organisch gewachsene Kristalle mit **weisser Kernhelligkeit** in der Mitte und farbigem
Abfall nach aussen — sie strahlen, statt beleuchtet zu werden `[BEOBACHTET, 11x-Zoom]`.
Keine Kontur, kein Strich. Innenzeichnung durch hellere Adern und Kanten.

### LINIE
Keine. Die **Zellentrennung ist heller als die Zelle** — ein duennes violettes Gitternetz
(~`#4E3353`, Y ≈ 69) auf dunkleren Feldern `[GEMESSEN + BEOBACHTET]`. Also die exakte Umkehrung
von Punk Penguin, wo die Trennlinie schwarz (Y = 16.2) auf hellen Feldern liegt.

### PALETTE `[GEMESSEN, phantom-pulse-slot-1.jpg]`

| Bereich | Mittel | dunkelstes 0.5 % | hellster Punkt | Top-Toene |
|---|---|---|---|---|
| Gitter `[315,20,275,270]` | `#4A4364` Y = 78.6 | `#04051E` Y = 22.3 | `#FFFEFF` **Y = 234.5** | `#2E2738` 19 % (Y = 52.7) · `#30294A` 15.6 % (Y = 56.3) · `#261B34` 8.3 % · `#18172E` 6.4 % (Y = 38.3) · `#4A2F51` 6 % |
| Hintergrund `[170,60,120,210]` | `#393F74` Y = 73.6 | `#0D0428` Y = 25.4 | `#FFFEFF` Y = 234.5 | `#2E2B4E` 18.2 % (S = 45.4 %) · `#19356D` 15.7 % (Y = 60.0, **S = 76.8 %**) · `#172D57` 8.4 % · `#2B5394` 7.2 % (Y = 83.3) |

Bemerkenswert: **Gitter (Y = 78.6) und Hintergrund (Y = 73.6) unterscheiden sich um 5 Y-Stufen.**
Praktisch keine Werttrennung — wie bei Cygnus 4. Was trennt, ist wieder der **Farbton**:
der Hintergrund ist reines Blau (`#19356D`, `#2B5394`), die Symbole sind Magenta, Gruen und
Gold. Und der Kern jedes Symbols erreicht **Y = 234.5** — die einzigen fast-weissen Punkte im
ganzen Bild sitzen in den Symbolen.

Schaerfe `[GEMESSEN, 900 px]`: Hintergrund LapVar = 1036.9, Gitter LapVar = 2231.9 → **2.2 : 1**.

### LICHTMODELL
**Emissiv.** Es gibt keine externe Quelle. Jedes Symbol ist selbst die Lichtquelle und wirft
einen farbigen Schein auf sein Feld. Der Hintergrund wird von zwei kalten Flaechenlichtern
(blau, links und rechts) aufgehellt `[BEOBACHTET]`.

### Wofuer dieser Titel zaehlt
- **Trennkanal "hellster Punkt".** Wenn Wert, Saettigung und Schaerfe alle flach sind, reicht es,
  dass die **Spitzlichter ausschliesslich in den Symbolen** liegen (Y = 234.5 im Symbol gegen
  Y ≈ 83 als hellsten Hintergrundton).
- **Kein Studio-Stil.** Zwei Titel eines Verlags, ein Jahr auseinander, ohne eine einzige
  gemeinsame Eigenschaft in Medium, Linie, Schattierung, Palette, Textur oder Licht.

---

## 9. Massive Studios — die LOGO-Formel

Quelle: Lobby-Kacheln von `slotcatalog.com/en/soft/Massive-Studios`, 490 x 323 px je Kachel.
Gesehen: Buffaloads, Super Mega Monsters, Rooster's Revenge, Zombie Rabbit Invasion,
Drac's Stacks, Bonsai Banzai, The Ringmaster's Whopping Wins, Hyde & Seek, Hot Rocks,
Mac & Cheese, Chameleon Bonaparte, Jittery Critters `[BEOBACHTET, 12 Kacheln nebeneinander]`.

Dieser Eintrag ist keine Stilbeschreibung — es ist die **Bauanleitung fuer das Logo**, das
zweite der vier Assets, die der Kunde braucht. Zwoelf Titel eines Studios, zwoelf verschiedene
Themen, **eine einzige Konstruktion**:

1. Fette, stark gerundete Versalien, leicht auf einem Bogen oder Keil angeordnet
2. Buchstabenflaeche mit **senkrechtem Farbverlauf** (hell oben, satt unten)
3. **Weisser Aussenrand** um die gesamte Wortmarke als eine Kontur, nicht pro Buchstabe
4. Dahinter eine **dunkle Extrusion / Schlagschatten** nach unten
5. Optional ein Traeger dahinter: Banner, Schild, Holzplanke, Kreis
6. Eine Figur oder ein Themenobjekt, das den Rand der Wortmarke **ueberlappt**

### Gemessen an Hot Rocks `[GEMESSEN, hot-rocks-7061649.webp, 490 x 323]`

Querschnitt durch den Buchstaben `H`, **y = 85 (obere Buchstabenhaelfte)**:

| x | Breite | Farbe | Y601 | Rolle |
|---|---|---|---|---|
| 121–127 | 7 px | `#F69539` → `#C98000` | 159.9 … 132.1 | Goldornament davor |
| 131 | 1 px | `#580000` | 38.6 | Trennkante |
| **134–142** | **9 px** | `#FFFDFF` | **234.0** | **weisser Aussenrand** |
| 151–166 | **16 px** | `#D8C7EB` | 194.8 | Buchstabenflaeche, oben |
| **170–183** | **14 px** | `#FDFFFF` | 234.5 | weisser Rand (Innenschenkel) |
| 191–199 | 9 px | `#D2C6E5` | 192.2 | naechste Flaeche |

Derselbe Buchstabe, **y = 150 (untere Buchstabenhaelfte)**:

| x | Breite | Farbe | Y601 | Rolle |
|---|---|---|---|---|
| 134–141 | 8 px | `#FBFDFD` | 232.8 | weisser Aussenrand |
| **149–165** | **17 px** | `#560537` | **46.0** | Buchstabenflaeche, unten |
| 174–182 | 9 px | `#FFFEFF` | 234.5 | weisser Rand |
| 191–199 | 9 px | `#560631` | 45.9 | Flaeche unten |

Zwei Zahlen, die sich direkt in einen Prompt uebersetzen lassen:

> **(a) Der senkrechte Verlauf in EINEM Buchstaben umfasst 149 Y-Stufen.**
> Oben `#D8C7EB` (Y = 194.8, helles Lavendel), unten `#560537` (Y = 46.0, tiefes Magenta).
> Das ist keine Tonwertkorrektur, das ist der Verlauf als Gestaltungsmittel. Genau das, was
> "flat solid fills, no gradients" verhindert.
>
> **(b) Die Konturbreite betraegt rund die Haelfte der Buchstabenstrichbreite.**
> Hot Rocks: Kontur 8–9 px, Strich 16–17 px → **Verhaeltnis 0.53**.
> Motor Ways (2114 px, Teil A): dunkle Kontur 9 px, Strich 21–30 px → **0.30–0.43**;
> weisser Aussenhalo 7 px → 0.23–0.33.
> **Brauchbare Spanne: Kontur = 30–55 % der Strichbreite.** Das ist aufloesungsunabhaengig und
> gehoert so in den Prompt, nicht als Pixelzahl.

Weiteres `[BEOBACHTET, 4x-Zoom auf das H]`:
- Der weisse Rand liegt **aussen um die Wortmarke als Ganzes**, nicht um jeden Buchstaben einzeln —
  wo zwei Buchstaben sich beruehren, laeuft er nicht dazwischen durch.
- Zwischen weissem Rand und Buchstabenflaeche liegt eine schmale dunkelviolette Zone
  (Innenschatten), die die Flaeche vom Rand abhebt.
- Das Goldband und die Figur **ueberlappen** die Wortmarke von links — das Logo ist nicht
  freistehend, es ist in eine kleine Szene eingebunden.

### Was dieser Eintrag fuer das Paket-Prompting beweist
1. Ein Slot-Logo ist **kein Schriftzug, sondern ein gebauter Stapel**: Verlaufsflaeche +
   Innenschatten + weisser Aussenrand + dunkle Extrusion + Traeger + ueberlappendes Objekt.
   Diese sechs Schichten kann man einzeln in einem Prompt benennen.
2. Die **Farbe des Logos muss nicht die Farbe des Spiels sein.** Hot Rocks: Logo Magenta/Cyan,
   Hintergrund tiefes Nachtblau `#0D2555` (Y = 46.3, S = 84.7 %) `[GEMESSEN]`. Das Logo ist der
   Fremdkoerper, der auffaellt — das ist beabsichtigt.
3. Zwoelf Titel, zwoelf Themen, eine Konstruktion. **Das Logo ist das einzige der vier Assets,
   bei dem eine feste Formel funktioniert.** Rahmen, Hintergrund und Bonus-Karte muessen dem
   Medium des Titels folgen; das Logo folgt der Lobby.

---

# TEIL C — Stake-Engine-Studios (Krypto-Casino-Umfeld)

**Warum dieser Teil.** Die Studios in Teil A und B liefern an klassische Casinos. Der Kunde baut
fuer ein Krypto-Casino, und dort kommt die direkte Konkurrenz aus einer anderen Ecke: kleine
Studios, die ueber **Stake Engine** ausliefern und teils exklusiv fuer Stake produzieren. Deren
Titel sind der Massstab, an dem sein Paket gemessen wird.

**Quellenlage.** Diese Studios haben keine Bigwinboard-Reviews. Belastbare Screenshots liegen bei
**slotcatalog.com** (1184–1329 px Breite, also besser als die 900 px aus Teil B) und auf den
Studio-Seiten selbst. Der Methodenvorbehalt aus Teil B gilt weiter: gemessene Y-Minima sind
**Obergrenzen**, Linienbreiten nur als Prozent der Bildbreite vergleichbar.

**Zur Suche nach "Hyper Play": es gibt dieses Studio nicht.** `[GEMESSEN, Websuche]`
Was unter dem Namen existiert, ist (a) **Hyperplay**, eine Turbo-/Spinverlauf-**Funktion von
Pragmatic Play** (2025 eingefuehrt, kein Kunststil, reine UI) und (b) ein Web3-Spielelauncher
ohne Bezug zu Slots. Es gibt keine Kunstrichtung, die man hier messen koennte. Der Name gehoert
aus der Studioliste gestrichen, damit ihn niemand ein zweites Mal sucht.

---

## 10. Hel's Domain — Valkyrie Studio

Quelle: `https://slotcatalog.com/userfiles/image/games/valkyrie/52366/hel-s-domain-7128834.webp`
(1184 x 660, Basisspiel). Erschienen 2026-06-01, laeuft ueber Stake Engine.

Das erste **echte Zeichenmedium mit Tuschekontur** im Korpus, das trotzdem nicht nach Zine oder
Druck aussieht — und der Titel, der zeigt, dass ein Titel **zwei verschiedene Linienregime
gleichzeitig** fahren kann, ohne auseinanderzufallen.

### MEDIUM
**Getuschte Comic-Zeichnung, koloriert mit entsaettigten Waschungen; die Symbole zusaetzlich
malerisch durchmodelliert.** Zwei Behandlungen, klar getrennt nach Rolle:

1. **Kulisse** (Buecherregal, Steinbogen, Buecher, Schriftrollen, Kerzen) — jedes Objekt hat eine
   umlaufende **Tuschekontur**, die Flaechen darin sind fast flach und stark entsaettigt
   `[BEOBACHTET, 6x-Zoom auf [40,250,150,130]]`. Das ist Inking im Comicsinn: Kontur zuerst,
   Farbe hinterher.
2. **Symbole** (Buch, Schaedel, Geldsack, Edelsteine) — dieselbe Herkunft, aber voll ausmodelliert
   mit Verlauf, Glanz und Eigenschatten, dazu ein farbiger **Aussenschein**
   `[BEOBACHTET, 7x-Zoom]`.

Die Figur rechts (Hel) ist im selben Strich gezeichnet wie die Kulisse und ueberlappt den Rahmen.

### LINIE — zwei Regime in einem Titel
Das ist die Kernmessung dieses Eintrags.

**(a) Kulisse: reine schwarze Tusche, 1 px.** Querschnitt quer ueber die Buchruecken im
Hintergrundregal, y = 275 `[GEMESSEN, hel_base.png]`:

| x | Farbe | Y601 | Rolle |
|---|---|---|---|
| **84** | `#050000` | **17.3** | **Tuschelinie** (S = 100 %) |
| 87–91 | `#464142` | 73.2 | Buchruecken, flache Waschung (S = 7.1 %) |
| 93 | `#383133` | 60.1 | Kantenblend |
| **94** | `#000000` | **16.0** | **Tuschelinie, 1 px** |
| 95 | `#271F22` | 45.0 | Kantenblend |
| 96–99 | `#383131` | 59.9 | naechste Waschung |
| **105** | `#070000` | **17.8** | **Tuschelinie** (S = 100 %) |

Drei Linien im selben Querschnitt, alle bei **Y = 16.0 – 17.8**, alle **1 px bei 1184 px
Bildbreite** (≈ 0.08 % der Breite). Das ist der tiefste und duennste Strich der ganzen Sammlung.

**(b) Symbole: chromatische Kontur bei Y ≈ 46–51, plus Aussenschein.**
Querschnitt quer durch die linke Flanke des Geldsack-Symbols, y = 354, von der Zellenrueckwand
nach innen `[GEMESSEN, hel_base.png]`:

| x | Farbe | Y601 | S | Rolle |
|---|---|---|---|---|
| 312–315 | `#16120D` … `#2D1F1D` | 32.0 … 46.0 | 27–41 % | **Zellenrueckwand, fast schwarz** |
| 316–318 | `#3C291D` → `#7E653B` | 54.9 → **105.0** | 52–58 % | **warmer Aussenschein** |
| 320 | `#3B1600` | 42.2 | **100 %** | Konturansatz |
| 324–326 | `#492000` / `#4E2400` | **50.9 / 54.2** | **100 %** | **Kontur, tiefes Orangebraun** |
| 329 | `#491700` | **46.3** | **100 %** | Kontur |
| 330–344 | `#753E23` → `#D07925` | 80.7 → 134.0 | 70–88 % | Sackkoerper, voller Verlauf |
| 350–353 | `#FFEE78` | **213.2** | 53–59 % | Goldbeschlag |

Zwei Dinge, die direkt in einen Prompt gehen:

> **Die Zellenrueckwand ist fast schwarz (Y = 32), und die Silhouette wird nicht durch eine helle
> Keyline getrennt, sondern durch einen SCHEIN in der Eigenfarbe des Symbols:
> Y = 32 → 105 ueber 4 px, also +73 Y-Stufen, ohne jede Linie.**
> Das ist der dritte gemessene Weg, eine Silhouette auf dunklem Grund zu tragen —
> neben Motor Ways' weissem Keyline-Rand (Y = 234, 5–7 px) und Cygnus 4' modelliertem
> Goldring (163 Y-Stufen auf 8 px).

> **Die Symbolkontur ist bei S = 100 % voll gesaettigt und liegt bei Y = 46–51.**
> `#492000` ist reines Orangebraun (R > G > B, B = 0). Kein Neutralwert. Damit bestaetigt dieser
> Titel Regel 5 an einem vierten Studio — und die Y = 38-Untergrenze aus Pragmatic / Motor Ways /
> Hazakura wird eingehalten, obwohl **dasselbe Bild** an anderer Stelle auf Y = 16 geht.

**Die verwertbare Regel daraus:** Y = 16 und Y ≈ 46 schliessen sich nicht aus, sie gehoeren zu
verschiedenen Rollen. **Tusche fuer Gezeichnetes, chromatische Kontur fuer Gerendertes.**
Wer beides im selben Titel will, muss es im Prompt getrennt ansagen.

### SCHATTIERUNG
- Kulisse: **fast keine.** Die Buchruecken sind Flaechen mit S = 7–13 % und ~13 Y-Stufen Spanne
  (`#464142` gegen `#383131`) `[GEMESSEN, y = 275]`. Volumen kommt aus der Kontur, nicht aus dem Ton.
- Symbole: **voller Verlauf.** Geldsack Y = 80.7 … 134.0 im Koerper, Goldbeschlag bis Y = 213.2
  → **132 Y-Stufen Spanne innerhalb eines Symbols** `[GEMESSEN]`. Dazu ein separater Glanz.

Also wieder Regel 3 bestaetigt: **Kontur UND satter Verlauf**, nicht entweder-oder — und hier
sogar mit der Zusatzinformation, dass die flache Behandlung der Kulisse vorbehalten bleibt.

### PALETTE `[GEMESSEN, hel_base.png]`

| Rolle | Hex | Y601 | S |
|---|---|---|---|
| Zellenrueckwand | `#16120D` … `#2D1F1D` | 32.0 … 46.0 | 27–41 % |
| Rahmen Holzbalken, Koerper | `#7C5740` / `#75503D` | 98.0 / 92.3 | 48 % |
| Rahmen Holzbalken, Tiefe | `#482B21` | 59.4 | 54.2 % |
| Rahmen Pfosten links (Mittel) | `#5B3A31` | 73.6 | 46.8 % |
| Hintergrund Regal, Hauptton | `#2C1E1E` (28.9 %) | 45.4 | 31.8 % |
| Hintergrund Regal, Tiefe | `#191011` (17.8 %) | 32.2 | 36.0 % |
| Hintergrund Steinbogen | `#392727` / `#2C262B` | 54.1 / 50.7 | 32 / 14 % |
| Symbol Buch, Tiefton | `#351210` (24.5 %) | 40.3 | 69.8 % |
| Symbol Buch, Koerper | `#8D492F` | 93.6 | 66.7 % |
| Symbol Gem blau, Koerper | `#206288` | 86.9 | 76.5 % |
| Symbol Gem blau, Glanz | `#62DDF0` | 176.1 | 59.2 % |
| Symbol Schaedel, Fassungsviolett | `#6A1D6A` | 68.2 | 72.6 % |
| Symbol Schaedel, Knochen | `#DEC8C3` | 192.9 | 12.2 % |
| Logo Schrift Gold | `#FFC665` / `#FFD15B` | 191.2 / 195.8 | 60–64 % |
| Logo Schrift Kontur | `#2B0C00` | **33.1** | **100 %** |
| Logo Holzgrund | `#5A3924` | 71.4 | 60.0 % |

### TEXTUR
**Sauber, kein Korn, kein Raster, kein Papier.** Struktur entsteht ausschliesslich durch
**gezeichnete Dichte**: Buchreihen, Schriftzeichen auf den Rollen, Spinnweben, Kerzenwachs
`[BEOBACHTET, 6x-Zoom]`. Messbar als Laplace-Varianz: Gitterzone 5275.7 gegen
Hintergrundregal 1527.4 `[GEMESSEN, 1184 px]`. Der Unterschied ist also da, aber klein —
der Hintergrund ist bewusst detailreich gelassen.

### LICHTMODELL
**Kein globales Schluesselicht. Punktquellen im Motiv plus emissive Symbole.**
1. **Kerzen** als sichtbare warme Punktquellen (an den Logopfosten, ueber dem Regal)
   `[BEOBACHTET]`.
2. **Jedes Symbol leuchtet selbst** — der Aussenschein liegt rundum, nicht auf einer Seite
   `[GEMESSEN, y = 354: Anstieg links symmetrisch zum Abfall rechts]`. Damit gibt es
   **keine gemeinsame Lichtrichtung** zwischen Symbolen und Kulisse, und es faellt nicht auf,
   weil die Kulisse ohnehin fast schattenlos flach koloriert ist.

**Fuer den Prompt:** wer getuschte Kulisse mit gerenderten Symbolen mischt, sollte den Symbolen
Eigenleuchten geben statt einer Lichtrichtung. Sonst muessen zwei Lichtmodelle zusammenpassen,
die es nicht tun.

### VERBUND: Rahmen / Hintergrund / Logo / Bonus
- **Rahmen.** Ein **Buecherregal** — waagerechte Holzbalken zwischen den Symbolreihen, senkrechte
  Pfosten an den Seiten, unten ein durchlaufendes Bord, auf dem ein Bierkrug steht
  `[BEOBACHTET]`. Der Rahmen ist also wieder **Moebel der Szene**, nicht UI: dieselbe Loesung wie
  Hazakura (Gebaeude), Punk Penguin (Steinrahmen) und Big Bamboo 2 (Torii). Vier von jetzt zehn
  Titeln bauen den Rahmen als Architektur.
- **Hintergrund.** Gotische Bibliothek, im selben Strich gezeichnet. Die drei Trennkanaele sind
  hier alle **schwach** `[GEMESSEN]`:

  | Kanal | Gitterzone | Hintergrund | Abstand |
  |---|---|---|---|
  | Wert (Y601 Median) | 69.0 | 49.2 (Regal) / 55.1 (Steinbogen) | **14–20 Stufen** |
  | Saettigung (Median) | 49.0 % | 30.5 % / 27.6 % | **18–21 Prozentpunkte** |
  | Schaerfe (LapVar) | 5275.7 | 1527.4 / 435.4 | **3.5 : 1 / 12.1 : 1** |

  Was das Spielfeld trotzdem traegt, ist ein **sechster Trennkanal: die abgedunkelte Zelle.**
  Die Zellenrueckwand (Y = 32) ist **dunkler als der Hintergrund** (Y = 49–55), und jedes Symbol
  wird durch seinen eigenen Schein von dieser Rueckwand abgehoben. Die Trennung passiert also
  nicht zwischen Spielfeld und Umfeld, sondern **innerhalb jeder einzelnen Zelle, auf 4 px.**
  Das ist derselbe Gedanke wie Cygnus 4' Goldring, nur mit Licht statt Metall gebaut — und er
  ist der billigste von allen, weil er den Hintergrund voellig unangetastet laesst.
- **Zellenfassung als Farbcode.** Ueber und unter jedem Symbol sitzt eine schmale
  **Runenleiste** (9 px hoch), und ihre Farbe wechselt **mit dem Symbol**: rot beim Buch
  (`#B54640`, Y = 104.0), violett beim Schaedel, bronzen beim blauen Gem, gold beim Wild
  `[GEMESSEN + BEOBACHTET]`. Die Fassung gehoert also nicht dem Rahmen, sondern dem Symbol.
  **Fuer den Kunden brauchbar:** ein einziges Rahmen-Asset, dessen Zierleiste pro Symbolstufe
  umgefaerbt wird — ein Asset, acht Wertigkeiten.
- **Logo.** Ein **haengendes Holzschild** links im Regal, an zwei Ketten, mit Kerzenhaltern an
  beiden Pfosten und getrockneten Kraeuterbuendeln `[BEOBACHTET, 3x-Zoom]`. Schrift `Hel's
  Domain` in **goldener gebrochener Schrift** (Fraktur/Blackletter), Fuellung `#FFC665`
  (Y = 191.2), Kontur `#2B0C00` (**Y = 33.1, S = 100 %**), Strichbreite 5–6 px, Konturbreite
  2–3 px → **Verhaeltnis 0.4–0.5**, exakt in der Massive-Studios-Spanne von 30–55 %
  `[GEMESSEN, y = 148]`.
  Also: **Logo als Objekt der Szene**, wie Hazakuras Kaufen-Schild und Cauldrons Holzbuchstaben —
  nicht als freischwebende Wortmarke wie bei Motor Ways.
- **Figur.** Hel sitzt rechts im Sessel und **ueberlappt den Rahmen**. Bemerkenswert und messbar:
  sie ist **fast unbunt** — S(Median) = 15.4 % gegen 49.0 % im Gitter `[GEMESSEN, [960,300,180,280]]`.
  Sie traegt gleichzeitig das einzige reine Weiss der Szene (`#FFFFFF`, Y = 235.0, Haar).
  Die Figur ist also so gebaut, dass sie **Wert-Aufmerksamkeit** bekommt, aber **keine
  Farb-Aufmerksamkeit** — sie konkurriert nicht mit den Symbolen.
- **Bonus-Buy.** In diesem Screenshot nicht geoeffnet; links unten sitzt der runde
  **Blitz-Knopf** in Gold auf Schwarz, der bei Stake-Engine-Titeln den Kauf-Dialog oeffnet
  `[BEOBACHTET]`. Kein Beleg fuer die Karte selbst.

### Was dieser Titel fuer das Paket-Prompting beweist
1. **Ein Titel darf zwei Linienregime fahren**, wenn sie nach Rolle getrennt sind: Tusche
   (Y = 16, 1 px) fuer die gezeichnete Kulisse, chromatische Kontur (Y = 46–51, S = 100 %) fuer
   die gerenderten Symbole. Gemessen im selben Bild.
2. **Dunkle Zelle plus Eigenschein schlaegt jede globale Trennung.** +73 Y-Stufen auf 4 px
   rund um jedes Symbol, und der Hintergrund darf bleiben, wie er ist.
3. **Die Zierleiste der Zelle traegt den Farbcode der Symbolstufe** — ein Rahmen-Asset,
   umgefaerbt statt neu generiert.
4. **Die Figur wird entsaettigt, damit die Symbole bunt bleiben duerfen.** S = 15 % gegen 49 %.

---

## 11. Red Strike — Valkyrie Studio (dasselbe Studio, 14 Tage spaeter)

Quelle: `https://slotcatalog.com/userfiles/image/games/valkyrie/52788/red-strike-7129804.webp`
(1329 x 742, Basisspiel). Erschienen 2026-06-15 — **zwei Wochen nach Hel's Domain, gleiches Studio.**

Dieser Eintrag steht hier aus zwei Gruenden. Erstens: er schliesst die Studio-Stil-Frage
endgueltig. Print Studios brauchte drei Monate zwischen Tuschezeichnung und Leuchtkristall
(Eintraege 7 und 8) — **Valkyrie schafft den kompletten Medienwechsel in vierzehn Tagen.**
Zweitens: er liefert den **hoechsten gemessenen Randkontrast der ganzen Sammlung** und ein
Trennschema, das der Kunde direkt uebernehmen kann.

### MEDIUM
**Gerendertes Spielzeug-3D.** Genaehte Lederformen, geschliffenes Chrom, gebuerstetes Metall.
Jedes Symbol ist ein Objekt aus zwei Materialien: ein **Koerper aus genaehtem Leder/Stoff** mit
sichtbarer Narbung und Naht, gefasst in einen **umlaufenden Chromwulst**
`[BEOBACHTET, 6x-Zoom auf [370,495,190,105]]`. Der Hintergrund (Stadion, Tribuene, Himmel, Rasen)
ist gemalt-gerendert im gleichen weichen Verfahren. Kein Strich, keine Facette, kein Korn.

Von Hel's Domain trennt es **alles**: dort Tusche und flache Waschung, hier Materialsimulation
ohne eine einzige Linie.

### LINIE
**Keine — und das ist gemessen, nicht behauptet.** Querschnitt quer durch das `J`-Symbol,
y = 545, vom Rollenfeld nach innen `[GEMESSEN, red_base.png]`:

| x | Farbe | Y601 | S | Rolle |
|---|---|---|---|---|
| 524–529 | `#00164B` … `#09154A` | 34.4 … 36.1 | 88–100 % | Rollenfeld, tiefes Navy |
| 530 | `#2B3954` | 64.0 | 48.8 % | Anstieg |
| 531 | `#9CA7B3` | 157.8 | 12.8 % | Chromwulst |
| **533** | `#EFFFFF` | **230.9** | **6.3 %** | **Chromscheitel** |
| 534–535 | `#155457` → `#23898B` | 72.3 → 107.7 | 75 % | Innenschatten des Wulstes |
| 537–545 | `#0BA8A7` … `#1EB8B4` | 119.9 … 134.1 | 84–95 % | Fuellung Petrol |
| **549** | `#EDF6FF` | **225.8** | **7.1 %** | **Chromwulst rechts** |
| 553–559 | `#061836` … `#020E43` | 34.9 … 30.1 | 78–100 % | Rollenfeld wieder |

Daraus die Kernzahl:

> **Rollenfeld Y = 34 → Chromscheitel Y = 231 innerhalb von 3 px = 197 Y-Stufen.**
> Das ist der staerkste Randkontrast der Sammlung — mehr als Cygnus 4 (163 Stufen auf 8 px)
> und mehr als Motor Ways' weisse Keyline (Y = 50 → 234, aber auf 5–7 px).

Und die zweite, weniger offensichtliche Zahl:

> **Der Wulst ist der einzige unbunte Ton im ganzen Symbol: S = 6.3 %.**
> Er sitzt zwischen einem Rollenfeld mit S = 88–100 % und einer Fuellung mit S = 84–95 %.
> Die Trennung laeuft also **ueber die Entsaettigung**, nicht ueber die Verdunklung.
> Ein neutraler heller Rand zwischen zwei vollgesaettigten Farben — das ist das genaue
> Gegenstueck zur schwarzen Cartoonkontur und kostet keinen einzigen dunklen Pixel.

Reines Schwarz existiert im Bild (`#000000`, Y = 16.0, in der Nahtfuge unter den Symbolen),
**nie als Kante**. Vierter Titel mit demselben Befund.

### SCHATTIERUNG
Voller Verlauf plus mehrfache Speculars. Der Chromwulst ist kein Strich, sondern ein
**modellierter Torus mit zwei Glanzbaendern**: der Querschnitt der linken Rahmenschiene bei
y = 380 zeigt sechs getrennte Glanzmaxima (Y = 201.5, 209.9, 221.8, 192.9, 196.7, 192.6) mit
Taelern dazwischen (Y = 112–137) `[GEMESSEN]`. Die Fuellungen der Symbole sind dagegen relativ
flach gehalten (Petrol Y = 119.9 … 134.1, nur **14 Stufen**), damit die Narbung lesbar bleibt —
derselbe Kunstgriff wie bei Cygnus 4' Emaille (16 Stufen).

### PALETTE `[GEMESSEN, red_base.png]`

| Rolle | Hex | Y601 | S |
|---|---|---|---|
| Rollenfeld, Hauptton | `#0E2566` (25.0 %) | 48.2 | 86.3 % |
| Rollenfeld, Tiefton | `#021C63` (20.2 %) | **40.3** | **98.0 %** |
| Chromwulst Symbol, Scheitel | `#EFFFFF` | **230.9** | **6.3 %** |
| Rahmenschiene, Glanz | `#D5E5FD` | 210.9 | 15.8 % |
| Rahmenschiene, Koerper | `#8796D4` / `#5E6FAC` | 147.0 / 112.9 | 36 / 45 % |
| Rahmenschiene, Fuge | `#0B1E58` | 42.6 | 87.5 % |
| Symbol Petrol (J) | `#0BA8A7` | 119.9 | 93.5 % |
| Symbol Gold (WILD) | `#E7AF32` / `#FAEA81` | 168.4 / 210.8 | 78 / 48 % |
| Hintergrund Himmel | `#2A68D1` (30.1 %) | 99.7 | 79.9 % |
| Hintergrund Tribuene | `#1A438C` (24.1 %) | 70.2 | 81.4 % |
| Hintergrund Rasen | `#273B09` / `#406017` | 56.6 / 83.1 | 85 / 76 % |
| Logo `Strike` Gold, Flaeche | `#DE9200` / `#DB9900` | 146.6 / 149.4 | **100 %** |
| Logo `Strike` Gold, Licht | `#F0BB3E` / `#F2C26E` | 178.0 / 186.7 | 74 / 55 % |
| Logo Kontur | `#472900` / `#452700` | **54.9 / 53.4** | **100 %** |

### TEXTUR
Sauber gerendert, aber **jedes Material traegt seine eigene Mikrostruktur**: Wabenmuster im
Rollenfeld, Ledernarbung in den Symbolkoerpern, Rasenhalme im Vordergrund, Wolkenbaender im
Himmel `[BEOBACHTET, 6x-Zoom]`. Kein Korn, kein Raster, kein Papier — die Struktur ist immer
gegenstaendlich begruendet.

### LICHTMODELL
**Eine helle, weiche Hauptquelle von oben** (Stadionhimmel) plus **harte Kunstlichter** in der
Kulisse (Flutlichtmasten oben rechts, als Motiv sichtbar). Belege: alle Chromwulste tragen ihr
Hauptglanzband auf der **Oberkante**, die Symbolkoerper werden nach unten dunkler; die Schatten
der Symbole fallen kurz nach unten `[BEOBACHTET + GEMESSEN, y = 545 / y = 380]`.
Der Hintergrund steht im selben Tageslicht — hier gibt es, anders als bei Hel's Domain,
**ein gemeinsames Lichtmodell fuer alles**.

### VERBUND: Rahmen / Hintergrund / Logo / Bonus
- **Rahmen.** Ein freistehendes **Chromgestell** mit leicht eingezogenen (konkaven) Seiten, oben
  und unten geschwungen, an den Ecken verstaerkte Backen. Er steht als eigenes Objekt vor der
  Kulisse und wirft Schatten auf den Rasen `[BEOBACHTET]` — dieselbe Loesung wie Motor Ways
  (Rahmen als Vordergrundobjekt), nicht wie Hel's Domain (Rahmen als Moebel).
  **Bemerkenswert:** dasselbe Studio, zwei Wochen Abstand, entgegengesetzte Rahmenphilosophie.
- **Hintergrund — Werttrennung mit umgekehrtem Vorzeichen.** `[GEMESSEN]`

  | Kanal | Rollenfeld | Hintergrund | Abstand |
  |---|---|---|---|
  | Wert (Y601) | **40–48** | 99.7 (Himmel) / 70.2 (Tribuene) | **+22 bis +60 zugunsten des UMFELDS** |
  | Saettigung | 86–98 % | 67–71 % | Feld ist **staerker** gesaettigt |
  | Schaerfe (LapVar) | 4929.2 | 2711.6 / 3546.5 | nur **1.4–1.8 : 1** |

  Das ist die **Umkehrung von Hazakura**. Dort war das Spielfeld 90–140 Stufen **heller** als das
  Umfeld; hier ist es 22–60 Stufen **dunkler**. Beides funktioniert. Was zaehlt, ist der Betrag
  des Abstands, nicht seine Richtung.

  Daraus das eigentlich Uebertragbare — **die zweistufige Trennung**:
  > **Stufe 1: der Rahmen schneidet ein dunkles, hochgesaettigtes Loch (Y = 40, S = 98 %) in eine
  > helle Welt (Y = 100–111).**
  > **Stufe 2: im Loch trennt ein neutraler heller Metallrand (Y = 231, S = 6 %) jedes einzelne
  > Symbol vom Feld.**
  > Zwei Kontraste, zwei verschiedene Mittel, keiner davon eine Linie. Das laesst sich in einem
  > Prompt in zwei Saetzen sagen und ist unabhaengig vom Motiv.
- **Logo — Bestaetigung der Massive-Formel an einem fremden Studio.** Alle sechs Schichten aus
  Eintrag 9 sind vorhanden `[BEOBACHTET, 5x-Zoom]`: fette gerundete Versalien auf einem Bogen /
  Keil; senkrechter Verlauf in der Buchstabenflaeche; weisser Aussenrand um die **ganze**
  Wortmarke; dunkle Extrusion darunter; ein Traeger dahinter (blaues Rundschild mit Strahlen und
  Sternen); und eine **Figur, die die Wortmarke ueberlappt** (der rote Panda von oben links).
  Gemessen `[GEMESSEN]`:
  - Senkrechter Verlauf im Wort `Red`, Spalte x = 112: oben `#E54C29` (Y = 117.1, S = 82.1 %),
    unten `#E40200` (Y = 75.6, **S = 100 %**) → **41.5 Y-Stufen Abfall bei gleichzeitig
    steigender Saettigung.** Also nicht nur dunkler nach unten, sondern auch **bunter**.
    (Hot Rocks: 149 Stufen. Die Formel ist dieselbe, die Amplitude ist Geschmackssache.)
  - Kontur `#472900` / `#452700`, **Y = 53.4–54.9, S = 100 %** — tiefes Orangebraun, der Tiefton
    des Goldes darueber. Wieder kein Neutralschwarz.
  Zwei unabhaengige Studios (Massive, Valkyrie), dieselbe sechsschichtige Konstruktion.
  **Die Logo-Formel aus Eintrag 9 ist damit bestaetigt und nicht studiospezifisch.**
- **Maskottchen — Gegenprobe zu Hel.** Der Panda ist **voll gesaettigt**: S(Median) = 79.3 %
  gegen 15.4 % bei Hel `[GEMESSEN]`. Kein Widerspruch, sondern eine Positionsregel: Hel sitzt
  **im** Gitter und muss zuruecktreten; der Panda steht **ausserhalb** des Rahmens auf der hellen
  Kulisse und darf deshalb bunt sein. **Die Saettigung einer Figur richtet sich danach, ob sie
  das Spielfeld beruehrt.**
- **Multiplikator-Leiste.** Oben auf dem Rahmen aufliegend, eine waagerechte Kapsel mit acht
  Fussballfeldern (`x1` bis `x128`), das aktive Feld in Gold gefasst `[BEOBACHTET]`. Sie ist im
  selben Chrom-und-Navy gebaut wie der Rahmen (`#03266E`, Y = 46.7, S = 97.3 %; Glanz `#E6DCD8`,
  Y = 207.1, S = 6.1 %) `[GEMESSEN]` — also **UI als Rahmenteil**, nicht als aufgesetzte Leiste.
- **Bonus-Buy.** Nicht geoeffnet; wieder der runde Blitz-Knopf links unten `[BEOBACHTET]`.

### Was dieser Titel fuer das Paket-Prompting beweist
1. **Zwei Wochen, ein Studio, kein gemeinsames Merkmal.** Medium, Linie, Schattierung, Palette,
   Textur und Licht sind zwischen Hel's Domain und Red Strike vollstaendig verschieden.
   Nach "dem Stil von Studio X" zu fragen ist nachweislich sinnlos, selbst innerhalb eines Monats.
2. **Der staerkste Trenner ist ein heller, UNBUNTER Rand** (Y = 231, S = 6 %) zwischen zwei
   gesaettigten Farben. 197 Y-Stufen auf 3 px, ohne einen dunklen Pixel.
3. **Zweistufige Trennung**: dunkles Feld gegen helle Welt, heller Rand gegen dunkles Feld.
4. **Die Massive-Logo-Formel gilt studioübergreifend** — hier zum zweiten Mal komplett belegt.
5. **Figurensaettigung folgt der Position**, nicht dem Geschmack: im Feld entsaettigt,
   ausserhalb gesaettigt.

---

## 12. Puffer Stacks — Titan Gaming

Quelle: `https://thetitangaming.com/wp-content/uploads/2026/01/71029c1a-eb34-4414-b443-a76e341c635f-1024x683.webp`
(1024 x 683, Intro-/Regelbildschirm). Studio 2024 aus einer Partnerschaft mit Twist Gaming
entstanden, liefert ueber Stake Engine, Titel sind Stake-exklusiv.
Lobby-Kacheln zusaetzlich von `thetitangaming.com/games/` (je 408 x 546).

**Der wichtigste Eintrag der Datei fuer den Auftrag des Kunden.** Nach Motor Ways ist dies der
zweite Bildbeleg, auf dem **alle vier gefragten Assets gleichzeitig** stehen — Logo, Hintergrund,
Kartenrahmen und die Bild-in-Karte-Konstruktion — und der einzige, bei dem die vier
**nachweislich in einem einzigen Verfahren** gebaut sind.

### MEDIUM
**Airbrush-Bonbon-3D.** Glasierter Kunststoff und poliertes Gold, alles mit weichem Verlauf
modelliert, alles stark gerundet, **nirgends eine Kontur**. Das Rahmenrohr der Karten ist ein
violetter Schlauch mit einem Glanzband; die Symbole sind Goldgussformen mit mehrfachen
Glanzstellen; der Hintergrund ist ein Unterwasser-Farbverlauf mit ein paar Silhouetten.
Ein Verfahren, vier Assets `[BEOBACHTET, 6x-Zoom]`.

### LINIE
**Keine — in keinem der vier Assets.** Querschnitt quer durch das linke Rahmenrohr der ersten
Karte, y = 300, vom Hintergrund nach innen `[GEMESSEN, titan_puffer_shot.png]`:

| x | Farbe | Y601 | S | Rolle |
|---|---|---|---|---|
| 85–88 | `#210A44` … `#2A084A` | 36.2 … 38.1 | 85–89 % | Hintergrund |
| 89–93 | `#320854` → `#7C1392` | 41.1 → 71.7 | 87–95 % | Anstieg ins Rohr |
| 95–98 | `#F891FF` … `#FC94FD` | 177.7 … **180.1** | **41.5 %** | **Glanzband** |
| 100–103 | `#9935AF` → `#400874` | 99.1 → **47.8** | **93.1 %** | Abfall, Tiefton des Rohrs |
| 104–124 | `#3D107B` → `#3C39AE` | 51.8 → 77.2 | 87 → 67 % | Karteninnenflaeche, steigend |

Kein Sprung, der eine Linie waere — dieselbe reine Zylindermodellierung wie Motor Ways'
Aluminiumschiene. Der **dunkelste Ton des Rohrs ist `#400874`, Y = 47.8 bei S = 93.1 %**:
ein tiefes Violett, kein Neutralwert, und deutlich ueber Y = 38.

Und die Gegenprobe zu Red Strike, die den Unterschied zwischen zwei Materialien festhaelt:

> **Chrom entsaettigt seinen Glanz, Kunststoff nicht.**
> Red Strike, Chromwulst: Scheitel Y = 230.9 bei **S = 6.3 %**.
> Puffer Stacks, Kunststoffrohr: Scheitel Y = 180.1 bei **S = 41.5 %**.
> Wer im Prompt "glossy" schreibt, bekommt das eine oder das andere je nach Zufall.
> Die verwertbare Ansage ist die Saettigung des Glanzlichts, nicht das Wort.

Am Goldsymbol ist der tiefste Ton `#550000` (Y = 37.8, **S = 100 %**) `[GEMESSEN]` — reines
Dunkelrot als Tiefton des Goldes. Auch hier: chromatisch, und **genau auf der Y = 38-Grenze**.

### SCHATTIERUNG
Durchgehend Airbrush-Verlauf, und zwar mit einer Regelmaessigkeit, die sich prompten laesst:
**je heller, desto weniger gesaettigt.**
Belege `[GEMESSEN]`:
- Rahmenrohr: Tiefe S = 93.1 % (Y = 47.8) → Glanz S = 41.5 % (Y = 180.1)
- Karteninnenflaeche, Spalte x = 125 von oben nach unten: S = 85.6 % (Y = 50.9) → S = 66.7 %
  (Y = 77.2, hellste Stelle) → S = 94.0 % (Y = 36.0, unten)
- Logo `STACKS`, Spalte x = 487: S = 48.6 % (Y = 193.6, Lichtkante) → S = 94.4 % (Y = 148.8, Koerper)

Drei verschiedene Objekte, dieselbe Kopplung. Das ist der Unterschied zwischen einem gemalten
Verlauf und einer bloss aufgehellten Farbe — und es ist das, was "flat solid fills" verhindert.

### PALETTE `[GEMESSEN, titan_puffer_shot.png]`

| Rolle | Hex | Y601 | S |
|---|---|---|---|
| Hintergrund Wasser oben | `#062271` (20.6 %) | 45.7 | 94.7 % |
| Hintergrund Wasser, Spanne gesamt | Yp05 = 38.7 … Yp95 = 53.9 | **15 Stufen** | 94.1 % |
| Hintergrund Fels unten | `#031353` / `#092367` | 34.5 / 46.0 | 96 / 91 % |
| Hintergrund Mitte (Lichtkegel) | `#0D2996` | 54.7 | 91.3 % |
| Kartenrohr, Tiefton | `#370966` | 44.6 | 91.2 % |
| Kartenrohr, Koerper | `#C34AD8` | 124.5 | 65.7 % |
| Kartenrohr, Glanz | `#F598FC` / `#FFBBFF` | 180.2 / 200.7 | 39.7 / 27 % |
| Karteninnenflaeche, Mitte | `#4B38BE` | 82.1 | 70.5 % |
| Karteninnenflaeche, unten | `#220654` | 36.0 | 92.9 % |
| Symbol Gold, Koerper | `#F3930E` | 153.9 | 94.2 % |
| Symbol Gold, Licht | `#FBE423` / `#FBEF7F` | 198.8 / 213.4 | 86 / 49 % |
| Symbol Gold, Tiefton | `#550000` | **37.8** | **100 %** |
| Kartentext | `#FEFAFE` | 232.1 | **1.6 %** |
| Logo `STACKS` Flaeche | `#F69313` | 155.1 | 92.3 % |
| Logo `STACKS` Licht | `#FFC583` | 193.6 | 48.6 % |
| Logo Kontur | `#4D2900` / `#522301` | **56.4 / 54.8** | **99–100 %** |

### TEXTUR
**Keine. Und das ist die extremste Messung der ganzen Sammlung.**

Laplace-Varianz des Hintergrunds `[20,40,180,130]` = **2.2** `[GEMESSEN, 1024 px]`.
Die gesamte Wertespanne dieses 180 x 130-Bereichs betraegt 15 Y-Stufen (Yp05 = 38.7,
Yp95 = 53.9). Das ist praktisch ein reiner Verlauf ohne jedes Detail.

Zum Vergleich, innerhalb desselben Bildes: Symbole 1778–1988, Kartenflaeche 1339.8,
Kartentext 6112.2. Also **Symbol zu Hintergrund = 808 : 1** — der hoechste Wert der Sammlung
(Graffiti Ways lag bei 200–275 : 1, Punk Penguin bei 1.19 : 1).

**Fuer den Kunden die direkt verwertbare Zahl:** das Hintergrund-Asset dieses Titels ist fast
nichts — ein gesaettigter Blauverlauf, ein aufgehellter Lichtkegel in der Mitte, ein paar
dunklere Silhouetten am Rand, ein paar Blasen. Es ist **billiger zu generieren als jedes der
anderen drei Assets** und traegt trotzdem die ganze Lesbarkeit.

### LICHTMODELL
**Eine weiche Quelle von oben, plus ein Lichtkegel im Hintergrund selbst.**
Belege: alle Glanzbaender der Rohre liegen auf der linken/oberen Flanke; alle Symbole tragen ihr
Hauptlicht oben; der Hintergrund ist in der Bildmitte am hellsten (`#0D2996`, Y = 54.7) und faellt
zu allen Raendern hin auf Y = 34–46 ab `[GEMESSEN]`. Keine harten Schatten, keine Schlagschatten
auf den Hintergrund, keine zweite Farbquelle. Ein einziges, sehr einfaches Licht — und genau
deshalb passen die vier Assets zusammen.

### VERBUND: alle vier Assets
- **Hintergrund.** Meeresgrund: Blauverlauf, in der Mitte aufgehellt, unten Felsen und Korallen
  als dunklere Silhouetten, ein paar Luftblasen. **Kein Detail, keine Textur, kein Horizont.**
- **Rahmen / Karte.** Drei stehende Karten nebeneinander. Aufbau von aussen nach innen
  `[BEOBACHTET, 6x-Zoom + GEMESSEN]`:
  1. **Rohrrahmen** in Violett/Magenta, stark gerundetes Hochformat, oben zwei nach innen
     eingerollte **Spiralvoluten** als Ecklösung, unten glatt abgerundet. Ein Glanzband auf der
     Aussenflanke.
  2. **Innenflaeche als Lichtpfuetze**: kein flacher Fuellton, sondern ein senkrechter Verlauf,
     der **dort am hellsten ist, wo das Bild sitzt** (Y = 82.1 auf ~40 % Hoehe) und zu beiden
     Enden abfaellt (Y = 50.9 oben, Y = 36.0 unten) — **46 Y-Stufen Spanne** `[GEMESSEN, x = 125]`.
  3. **Bild oben**, in einer eigenen zweiten Fassung (goldener Innenrahmen beim WILD, weisser
     beim Perlensymbol).
  4. **Text unten** in weissen Fettversalien `#FEFAFE` (Y = 232.1, **S = 1.6 %**), ohne Kontur,
     ohne Schatten — er braucht keine, weil der Kartengrund an dieser Stelle auf Y = 36–40
     abgedunkelt ist `[GEMESSEN]`.

  **Das ist die Bauanleitung fuer die Bonus-Buy-Karte des Kunden**, und sie ist deutlich besser
  als Motor Ways' neutrale App-Karte, weil sie im Spielstil bleibt: der Rahmen ist ein
  Themenobjekt, die Innenflaeche ist eine Lichtsetzung, und **jede Zone der Karte bekommt genau
  den Wert, den ihr Inhalt braucht** — hell hinter dem Bild, dunkel hinter dem Text.
- **Symbole.** Gold, Airbrush, mehrfache Glanzstellen, tiefroter Tiefton (`#550000`, Y = 37.8).
  Sie sitzen nicht auf dem Hintergrund, sondern **immer in einer Fassung** — hier in der Karte,
  im Spiel in der Rollenzelle.
- **Trennkanaele.** `[GEMESSEN]`

  | Kanal | Spielinhalt | Hintergrund | Befund |
  |---|---|---|---|
  | Wert (Y601 Median) | 142.8 (Karte) / 158–164 (Symbole) | 42.3 … 56.1 | **+90 bis +120 Stufen** |
  | Saettigung (Median) | 80–92 % | **94.1 – 94.5 %** | **Hintergrund staerker — nicht genutzt** |
  | Schaerfe (LapVar) | 1778 – 1988 | **2.2** | **808 : 1** |
  | Farbton | Gold / Orange | reines Blau | **komplementaer** |

  Bemerkenswert und lehrreich: **die Saettigung wird hier bewusst NICHT als Trenner benutzt.**
  Der Hintergrund ist der gesaettigtste Bereich des ganzen Bildes (94 %). Motor Ways machte das
  genaue Gegenteil (Hintergrund unter 1 %). Beide funktionieren — weil Motor Ways ueber
  Saettigung trennt und Puffer Stacks ueber Wert, Farbton und Detail.
  **Man braucht nicht alle Kanaele. Man braucht zwei, die weit auseinanderliegen.**
- **Logo — und ein Befund, der Eintrag 9 praezisiert.**
  Im Spiel ist das Logo voll gebaut `[BEOBACHTET, 5x-Zoom + GEMESSEN]`: fette gerundete Versalien
  auf zwei Zeilen, leicht gebogen; senkrechter Verlauf in der Flaeche (`PUFFER` violett-rosa,
  `STACKS` gelb-orange, Licht `#FFC583` Y = 193.6 oben gegen Koerper `#F69313` Y = 155.1);
  dunkle chromatische Kontur (`#4D2900`, Y = 56.4, S = 100 %); dunkle Extrusion nach unten;
  als Traeger eine **Ellipse mit umlaufendem Band**; dazu ein Angelhaken, der die Wortmarke
  ueberlappt.
  **Aber: es fehlt der weisse Aussenrand**, den Massive Studios und Red Strike beide fuehren.
  Statt Weiss aussen sitzt hier direkt die dunkle Kontur.

  Und in der **Lobby-Kachel** ist es ein voellig anderes Asset. Gemessen an fuenf Titan-Kacheln
  (Switchcraft, Ninja Rabbit, Million X, Zeus God of Thunder, Puffer Stacks)
  `[BEOBACHTET, 5 Kacheln nebeneinander]`: **schmucklose weisse Fettgroteske, zweizeilig, ohne
  Verlauf, ohne Kontur, ohne Rand, ohne Extrusion**, darunter kleingesperrt `TITAN GAMING`.
  Querschnitt durch ein `P`, y = 405 `[GEMESSEN, titan_puffer_tile.png]`: Grund `#7D0DC7`
  (Y = 74.1, S = 93.5 %) → Schrift `#FFFFFF` (**Y = 235.0, S = 0.0 %**), Uebergang ueber 2 px,
  **kein Rand, kein Schatten, keine Fassung**.

  > **Korrektur zu Eintrag 9:** es gibt nicht ein Logo-Asset, es gibt **zwei**.
  > **(a) Das Lobby-Logo** steht auf einer eigenen Kachel neben hundert anderen und muss aus
  > 200 px Breite lesbar sein. Titan loest das mit reinem Wertkontrast: Y = 235 gegen Y = 74,
  > S = 0 % gegen S = 93 % — **161 Y-Stufen und 93 Saettigungspunkte, ohne ein einziges
  > Dekorelement.**
  > **(b) Das Spiel-Logo** steht im Bild ueber dem Rollenfeld und darf der sechsschichtige Stapel
  > aus Eintrag 9 sein.
  > Massive Studios benutzt (b) auch in der Lobby, Titan benutzt (a). Beides ist belegt.
  > Der Kunde muss also entscheiden, **wofuer** sein Logo ist, bevor er es promptet.
  > Der weisse Aussenrand ist dabei optional: Massive und Red Strike haben ihn, Puffer Stacks
  > nicht — und alle drei funktionieren.

### Was dieser Titel fuer das Paket-Prompting beweist
1. **Vier Assets, ein Verfahren, ein Licht.** Airbrush-Verlauf, keine Kontur, eine weiche Quelle
   von oben. Das ist im Prompt in zwei Zeilen gesagt und traegt Logo, Rahmen, Karte und
   Hintergrund gleichzeitig.
2. **Der Hintergrund ist das billigste Asset, nicht das teuerste.** LapVar = 2.2, Wertespanne
   15 Stufen. Ein Verlauf mit einem Lichtkegel. Wer hier Detail hineingeneriert, arbeitet
   gegen sich.
3. **Die Bonus-Buy-Karte ist eine Lichtpfuetze in einem Rohrrahmen** — hell hinter dem Bild
   (Y = 82), dunkel hinter dem Text (Y = 36). 46 Y-Stufen Spanne innerhalb einer Karte.
4. **Je heller, desto weniger gesaettigt** — an Rohr, Karte und Logo unabhaengig gemessen.
5. **Zwei weit auseinanderliegende Trennkanaele genuegen.** Hier Wert (+90…120) und Detail
   (808 : 1); Saettigung laeuft sogar gegen das Spielfeld und schadet nicht.
6. **Lobby-Logo und Spiel-Logo sind zwei verschiedene Assets** mit verschiedenen Regeln.

---

## 13. Loki's Vault — Valkyrie Studio (Kurzeintrag, dritte Handschrift desselben Studios)

Quelle: `https://slotcatalog.com/userfiles/image/games/valkyrie/47377/lokis-vault-7108624.webp`
(1323 x 716, Basisspiel). Erschienen 2025-11-27, Stake Engine.

Steht hier kurz, weil er das Studio-Argument schliesst: **Valkyrie fuehrt drei Handschriften
nebeneinander** — getuschter Comic (Hel's Domain), gerendertes Spielzeug-3D (Red Strike) und,
hier, **kalte Mattemalerei mit Steinarchitektur**. Als Medium ist er nah an Hazakura und
Cygnus 4; neu ist vor allem, welchen Trennkanal er waehlt.

### MEDIUM
**Kalte Mattemalerei, Symbole als gefasste Scheiben.** Der Hintergrund (Schneeberge, toter Wald,
Nebel) ist weich gemalt, ohne Kontur, stark entsaettigt. Die Symbole sind runde Scheiben mit
**Metallring** und einer gesaettigten Kuppel darin, in die mit sichtbaren, groben Pinselstrichen
Struktur gekratzt ist `[BEOBACHTET, 6x-Zoom]` — also **kein glattes Rendering wie bei Cygnus 4,
sondern gemalte Oberflaeche in einer gerenderten Fassung.**

### LINIE
**Keine.** Querschnitt durch den linken Rand der roten Scheibe, y = 190 `[GEMESSEN]`:

| x | Farbe | Y601 | S | Rolle |
|---|---|---|---|---|
| 732–738 | `#191C22` … `#16171F` | 36.3 … 39.9 | 27–37 % | Rollenstreifen (dunkles Holz) |
| 740 | `#210D00` | 31.0 | 100 % | Schattenkante |
| **742** | `#FFF6BB` | **223.8** | 26.7 % | **Ringscheitel** |
| 744–747 | `#CD9856` … `#C09252` | 146.9 … 153.7 | 57–61 % | Goldring, Koerper |
| 751–753 | `#270000` / `#3C0005` | **26.0 / 31.9** | **100 %** | **innerer Schattenrand, tiefes Rot** |
| 757–763 | `#6E0100` → `#AF2926` | 44.8 → 85.3 | 78–100 % | Kuppel, aufhellend nach innen |

Dieselbe **Hell-Dunkel-Hell-Folge** wie bei Cygnus 4, hier mit **185 Y-Stufen auf rund 2 px**
(Y = 39 → 224). Und wieder: der tiefste Wert am Rand ist **chromatisch** (`#270000`, S = 100 %),
kein Neutralschwarz.

### PALETTE `[GEMESSEN, loki_base.png]`

| Rolle | Hex | Y601 | S |
|---|---|---|---|
| Rollenstreifen Holz | `#1E1F28` / `#161720` | 43.2 / 36.4 | 25 / 31 % |
| Rahmen Stein, Pfosten | `#535B6C` / `#191E2D` | 93.8 / 41.9 | 23 / 44 % |
| Rahmen Stein, Sturz | `#2B2F3B` / `#121522` | 56.5 / 34.5 | 27 / 47 % |
| Hintergrund Berge | `#627A95` / `#4A6079` | 117.3 / 95.2 | 34 / 39 % |
| Hintergrund Wald | `#3C546D` / `#1B2330` | 84.4 / 45.3 | 45 / 44 % |
| Hintergrund Himmel | `#A0C4D7` / `#D5DEE3` | 176.9 / 204.8 | 26 / 6 % |
| Symbol rot, Kuppel | `#890D09` | 58.6 | 93.4 % |
| Symbol rot, Ring | `#FFF6BB` | 223.8 | 26.7 % |
| Symbol violett, Kuppel | `#750C9D` | 67.5 | 92.4 % |

### LICHTMODELL
**Diffuses kaltes Tageslicht von hinten** (heller Himmel, Y = 176.9–204.8, S = 6–26 %), das die
Steinarchitektur als Silhouette stehen laesst. Die Symbolringe tragen ihr Glanzband oben —
ein zweites, frontales Licht nur fuer die Symbole `[BEOBACHTET + GEMESSEN]`.

### VERBUND und Trennkanal
- **Rahmen.** Ein **Steintor** mit eingemeisselten Runen in den Pfosten, schwerer Sturz oben,
  Sockel unten. Architektur, nicht UI — wie Hel's Domain, aber aus Stein statt Holz.
- **Hintergrund.** Winterlandschaft. Der Trennkanal ist hier eindeutig die **Saettigung**,
  gestuetzt durch den Wert `[GEMESSEN]`:

  | Kanal | Symbole | Kulisse (Berge / Wald / Himmel) |
  |---|---|---|
  | Saettigung | **92–93 %** (Kuppeln) | **26–45 %** |
  | Wert (Y601 Median) | 50–60 (Feld) | 106.3 / 74.0 / 174.3 |
  | Schaerfe (LapVar) | 6058–6341 | 568 / 443 / 282 | 

  Also rund **50 Saettigungspunkte** Vorsprung fuer die Symbole und ein **kalt-gegen-warm**-Paar
  (blaugraue Kulisse gegen rote, violette und goldene Scheiben). Das ist die Cygnus-4-Loesung
  (Komplementaerkontrast) plus die Motor-Ways-Loesung (entsaettigtes Umfeld) zusammen.
- **Logo.** `LOKI'S VAULT` oben links, zweizeilig, goldene Versalien mit **schwerer schwarzer
  Kontur und dunkler Extrusion** — dunkelster Anteil `#000000` (Y = 16.0) mit **26.9 % Flaechen-
  anteil** in der Logobox `[GEMESSEN, [20,55,190,90]]`. Also das dickste, dunkelste Logo der
  Sammlung; die Extrusion ist gross genug, um ein Viertel der Flaeche einzunehmen.

### Wofuer dieser Titel zaehlt
1. **Drei Handschriften in einem Studio, ueber acht Monate.** Zusammen mit Eintraegen 10 und 11
   der bislang staerkste Beleg gegen die Idee eines Studio-Stils.
2. **Entsaettigte Kulisse + vollgesaettigte Symbole (26–45 % gegen 92 %)** ist die robusteste
   Trennung fuer gemalte Hintergruende — sie funktioniert unabhaengig von der Helligkeit.
3. **Ring-Fassung am Symbol statt Kontur**, hier mit 185 Y-Stufen auf 2 px.

---

## 14. The Soapranos — Peter & Sons (Kurzeintrag, Gegenprobe zu Cauldron)

Quelle: `https://www.bigwinboard.com/wp-content/uploads/2026/05/The-Soapranos-slot-feat2.jpg`
(900 x 505, Basisspiel). Quellenklasse wie Teil B — der Methodenvorbehalt gilt.

Derselbe Verlag wie Eintrag 4, fuenf Jahre spaeter, **anderes Medium**: dort weich
airgebrushte Objektmalerei unter Zweifarbenlicht, hier **hartkantige Pinselmalerei mit
Karikaturportraits**. Damit ist die Studio-Stil-Frage jetzt an drei Haeusern belegt
(Nolimit City, Print Studios, Peter & Sons) plus Valkyrie.

### MEDIUM
**Hartkantige digitale Pinselmalerei.** Die Portraits sind aus **flaechigen, eckigen
Pinselfacetten** gebaut — im 6x-Zoom sind einzelne Striche als scharf begrenzte Tonflaechen
erkennbar, nicht verblendet `[BEOBACHTET, [258,78,88,96]]`. Kein Airbrush, keine Kontur,
kein Korn. Haut, Bart und Jacke bestehen aus je 3–5 harten Tonstufen mit Kantenlicht.

### LINIE
**Keine an den Symbolen.** Die einzige Linie im Gitter ist die **Zellentrennung**: 1 px,
`#00040A`, **Y = 19.0, S = 100 %** `[GEMESSEN, y = 120, x = 354]` — ein fast schwarzes,
blaustichiges Trennhaar zwischen zwei Zellen. Die Portraits selbst haben keinerlei Umriss;
sie werden ausschliesslich durch **Kantenlicht** und durch den Wertsprung gegen ihr Zellenfeld
getragen.

### PALETTE und der eigentliche Trick `[GEMESSEN, soap.png]`
**Jede Zelle hat ihr eigenes Farbklima.** Nicht ein gemeinsamer Rollenhintergrund, sondern pro
Feld eine eigene, unscharfe Farbumgebung:

| Zelle | Top-Toene | Y601 | S |
|---|---|---|---|
| Feld violett/blau `[178,82,72,74]` | `#38275D` / `#1C185B` / `#5C2EAD` | 59.1 / 44.2 / 79.8 | 58 / 74 / 73 % |
| Feld magenta `[400,82,86,76]` | `#3B0619` / `#740A30` / `#AE1048` | 36.6 / 55.5 / 75.8 | 90 / 91 / 91 % |
| Portrait selbst `[258,78,88,96]` | `#151A2D` / `#2B233B` / `#B49D96` | 38.9 / 50.5 / 156.1 | 53 / 41 / **17 %** |

Lies das so: **die Zellen sind bunt (S = 58–91 %), die Figuren darin sind es nicht (S = 17–41 %).**
Genau dieselbe Arbeitsteilung wie bei Punk Penguin (graue Zeichnungen auf bunten Feldern) und
dieselbe Logik wie bei Hels Entsaettigung — nur hier auf jede einzelne Zelle angewandt.

Weiteres `[GEMESSEN]`:
- Rahmenbalken links: `#743C75` (Y = 87.5) / `#B35C9A` (Y = 123.4) / Glanz `#EFC9CD` (Y = 198.8)
- Hintergrund Waschsalon links: `#B96B6B` (Y = 127.9, S = 42.2 %), Median **Y = 141.4**
- Hintergrund Tuer rechts: `#0A2867` (Y = 48.8, S = 90.3 %), Median Y = 60.9

### LICHTMODELL
**Zweifarbiges Neonlicht, wie bei Cauldron — aber kaelter gemischt.** Magenta/Rosa von links
(Waschsalon, Y = 141.4, S = 41 %), Cyan/Blau von rechts (Tuer, `#0A2867`, S = 90.3 %). Jedes
Portrait traegt beide Kantenlichter. Das ist der Kitt, der die Karikaturen mit der Kulisse
verbindet — dieselbe Erkenntnis wie in Eintrag 4, an einem anderen Medium bestaetigt:
**farbiges Gegenlicht haelt ein Paket zusammen, unabhaengig vom Zeichenverfahren.**

### VERBUND
- **Rahmen — der minimalste der Sammlung.** Kein Kasten, keine Architektur, kein Metall: nur ein
  **duenner, neonbeleuchteter Balken** um das Gitter, oben und unten mit einer Lichtleiste
  `[BEOBACHTET]`. Er kostet fast nichts und funktioniert, weil jede Zelle ihr eigenes Farbfeld
  mitbringt. **Fuer den Kunden die vierte Rahmenvariante:** Rahmen als blosse Lichtkante.
- **Hintergrund.** Waschsalon, unscharf. Trennkanaele `[GEMESSEN]`: Gitter Ymed = 50.4 gegen
  Hintergrund links Ymed = 141.4 → **91 Y-Stufen** (das Gitter ist das dunkle Loch, wie bei
  Red Strike); Schaerfe 3802.2 gegen 996.6 / 546.2 → **3.8 : 1 / 7.0 : 1**.
- **Logo.** `THE SOAPRANOS` oben links auf einem **Seifenschaum-Klecks** als Traeger, Wortmarke
  mit weisser Fassung und dunkler Extrusion; darin `SOAP` gross und rot herausgestellt,
  `THE`/`RANOS` kleiner `[BEOBACHTET]`. Wieder ein Traeger aus dem Thema statt eines Banners.

### Wofuer dieser Titel zaehlt
1. **Peter & Sons hat keinen Stil.** Cauldron (weich, airgebrusht, Magenta/Teal) und The
   Soapranos (hart facettiert, Neonrosa/Cyan) teilen nur das **farbige Gegenlicht**.
2. **Farbklima pro Zelle statt pro Rollenfeld.** Bunte Felder, entsaettigte Figuren
   (S = 58–91 % gegen 17–41 %). Entkoppelt Symbolproduktion von der Farbgestaltung.
3. **Der Rahmen darf eine blosse Lichtkante sein**, wenn die Zellen die Arbeit machen.

---

# ABSCHLUSS TEIL C — was die fuenf neuen Titel an den Befund anbauen

Alle Zahlen unten stehen oben im Volltext mit Datei, Box und Zeile. Diese Tabellen sind nur der
Zugriff darauf, keine neue Behauptung.

## C.1 Die Medienliste ist auf vierzehn Titel gewachsen — vierzehn Medien

| # | Titel | Studio | imitiertes Medium | Kontur |
|---|---|---|---|---|
| 1 | Hazakura Ways | Relax | digitale Oelmalerei, weich verblendet | keine (tiefster Ton Y = 108 am Holz) |
| 2 | Motor Ways | Paperclip | Aufkleber + Airbrush-Alu + Facettenflaeche | **weiss**, 5–7 px |
| 3 | Graffiti Ways | Aggregator | Aufkleber-Cartoon, Supercell-Schule | schwarz, Y = 16.0, 2–6 px |
| 4 | Cauldron | Peter & Sons | weiche Objektmalerei unter Farblicht | keine |
| 5 | Big Bamboo 2 | Push | Jade / Porzellan | farbig, Y = 56.8 / 73.2 |
| 6 | Cygnus 4 | ELK | Emaille auf Metall, Schmuckstueck | keine (Goldring) |
| 7 | Punk Penguin | Print | Tuschezeichnung + Halbtonraster | schwarz, Y = 16.2 |
| 8 | Phantom Pulse | Print | selbstleuchtende Kristalle | keine (helles Gitternetz) |
| 9 | Hot Rocks u. a. | Massive | (Logo-Formel) | weiss aussen, 30–55 % der Strichbreite |
| **10** | **Hel's Domain** | **Valkyrie** | **getuschter Comic + gemalte Symbole** | **zwei Regime: Y = 16.0 / Y = 46–51** |
| **11** | **Red Strike** | **Valkyrie** | **gerendertes Spielzeug-3D, Chrom + Leder** | **keine (Chromwulst, S = 6.3 %)** |
| **12** | **Puffer Stacks** | **Titan** | **Airbrush-Bonbon-3D** | **keine (Tiefton `#550000`, Y = 37.8)** |
| **13** | **Loki's Vault** | **Valkyrie** | **kalte Mattemalerei + gefasste Scheiben** | **keine (Ring, 185 Y-Stufen / 2 px)** |
| **14** | **The Soapranos** | **Peter & Sons** | **hartkantige Pinselmalerei, Karikatur** | **keine (nur 1 px Zellentrennung, Y = 19)** |

**Drei Haeuser fuehren jetzt nachweislich mehrere Medien nebeneinander:**
Print Studios (7 gegen 8), Peter & Sons (4 gegen 14), **Valkyrie (10 gegen 11 gegen 13 — drei
Medien in acht Monaten, zwei davon vierzehn Tage auseinander).**
Nach "dem Stil von Studio X" zu fragen ist damit an vier Haeusern widerlegt.

## C.2 Die Konturregel, praezisiert

Der Befund aus Eintrag 7 haelt und bekommt eine dritte Zeile:

> **(a) Gezeichnetes Medium** (Tusche, Spraydose, Graphit) → **Y = 16 – 19**, 1–6 px.
> Belege: Punk Penguin 16.2 · Graffiti Ways 16.0 · **Hel's Domain Kulisse 16.0–17.8** ·
> **Soapranos Zellentrennung 19.0**
>
> **(b) Materialmedium** (Jade, Metall, Lack, Oel, Emaille, Kunststoff, Leder) → **keine Kontur,
> oder chromatisch bei Y ≈ 38 – 73.**
> Belege: Big Bamboo 2 56.8 / 73.2 · **Hel's Domain Symbole 46.3–54.2 (S = 100 %)** ·
> **Puffer Stacks 37.8 (S = 100 %)** · Hazakura 108+ · Cauldron, Cygnus 4, Red Strike, Loki: keine
>
> **(c) Typografie** (Logo, Schrift auf Schildern) → **immer eine Kontur, chromatisch,
> Y ≈ 33 – 63**, Breite **30–55 % der Buchstabenstrichbreite.**
> Belege: Motor Ways 37.2–38.9 · Hazakura 38.0 · **Hel's Domain 33.1 (S = 100 %)** ·
> **Red Strike 53.4–54.9 (S = 100 %)** · **Puffer Stacks 54.8–56.4 (S = 99–100 %)** ·
> Hot Rocks: Verhaeltnis 0.53

Neutral (R = G = B) ist die Kontur **nur dann**, wenn das Objekt selbst neutral ist — bisher ein
einziges Mal belegt (Motor Ways, Logo `#1A1A1A` auf `#D6D5DA`). In allen fuenf neuen Titeln ist
jeder gemessene Konturton **voll gesaettigt**, meist S = 100 %.

**Y = 16 als Kante bleibt ausschliesslich Sache gezeichneter Medien.**

## C.3 Wie eine Silhouette auf dunklem Grund getragen wird — jetzt fuenf Verfahren

| Verfahren | Titel | Sprung | Strecke | Saettigung des Randes |
|---|---|---|---|---|
| Weisser Keyline-Rand | Motor Ways | Y 50 → 234 | 5–7 px | 0.8 % |
| Modellierter Goldring | Cygnus 4 | 163 Y-Stufen | 8 px | – |
| **Farbiger Aussenschein** | **Hel's Domain** | **Y 32 → 105** | **4 px** | **52–58 %** |
| **Neutraler Chromwulst** | **Red Strike** | **Y 34 → 231** | **3 px** | **6.3 %** |
| **Gefasster Ring, gemalt** | **Loki's Vault** | **Y 39 → 224** | **2 px** | **26.7 %** |

Die Regel dahinter, die in allen fuenf Faellen gilt:
> **Kontrast auf kurzer Strecke am Symbolrand ersetzt jede globale Trennung.**
> 160–200 Y-Stufen innerhalb von 2–8 px machen ein Symbol lesbar, egal wie dunkel das Umfeld ist.
> Ob das mit Licht, Metall, Weiss oder Farbe gemacht wird, ist eine Materialentscheidung.

## C.4 Trennkanaele Spielfeld gegen Umfeld — jetzt sieben

1. **Wert** — Hazakura +90…140 (Feld heller) · Big Bamboo 2 +96 · **Puffer Stacks +90…120** ·
   **Red Strike −22…−60 (Feld dunkler)** · **Soapranos −91 (Feld dunkler)**
   → **Die Richtung ist frei, der Betrag zaehlt.**
2. **Saettigung** — Motor Ways (Umfeld unter 1 %) · **Loki's Vault (Kulisse 26–45 % gegen
   Symbole 92 %)**
3. **Schaerfe** — Graffiti Ways 200–275 : 1 · **Puffer Stacks 808 : 1 (LapVar 2.2 im Hintergrund)**
4. **Farbton / Komplementaerkontrast** — Cygnus 4 · Phantom Pulse · **Puffer Stacks (Blau gegen Gold)**
5. **Flaechenteilung** (Raster gegen Unordnung) — Punk Penguin
6. **Hellster Punkt liegt nur im Symbol** — Phantom Pulse
7. **Abgedunkelte Zelle + Eigenschein** — **Hel's Domain** (Zelle Y = 32 **dunkler** als der
   Hintergrund Y = 49–55; die Trennung passiert innerhalb der Zelle)

> **Kein Titel benutzt alle sieben. Puffer Stacks laesst die Saettigung sogar gegen sich laufen**
> (Hintergrund 94 %, Symbole 80–92 %) und ist trotzdem der lesbarste der Sammlung, weil Wert und
> Detail extrem weit auseinanderliegen.
> **Zwei weit auseinanderliegende Kanaele genuegen. Ein Prompt muss sagen, welche zwei.**

## C.5 Rahmen — sechs belegte Bauformen

| Bauform | Belege |
|---|---|
| **Architektur der Szene** | Hazakura (Gebaeude) · Punk Penguin (Stein) · **Hel's Domain (Buecherregal)** · **Loki's Vault (Steintor)** |
| **Freistehendes Vordergrundobjekt** | Motor Ways (Alu) · Big Bamboo 2 (Torii) · **Red Strike (Chromgestell)** |
| **Fassung pro Symbol statt ums Gitter** | Cygnus 4 (Goldring) · **Loki's Vault (Scheibenring)** |
| **Gar keiner — nur ein Lichtfeld** | Cauldron |
| **Blosse Lichtkante** | **The Soapranos** |
| **Rohrrahmen als Karte** | **Puffer Stacks** |

## C.6 Die Bonus-Buy-Karte — die brauchbarste neue Bauanleitung

Aus **Puffer Stacks** `[GEMESSEN]`, vier Schichten, alle direkt promptbar:

1. **Rohrrahmen**, stark gerundetes Hochformat, oben zwei eingerollte Spiralvoluten;
   Tiefton `#370966` (Y = 44.6, S = 91 %), Glanzband `#F598FC` (Y = 180.2, S = 40 %).
2. **Innenflaeche als Lichtpfuetze, nicht als Fuellton**: senkrechter Verlauf, hell dort wo das
   Bild sitzt (Y = 82.1), dunkel oben (Y = 50.9) und unten (Y = 36.0) — **46 Y-Stufen** in einer Karte.
3. **Bild oben in einer zweiten, eigenen Fassung.**
4. **Weisser Fetttext unten** (`#FEFAFE`, Y = 232.1, S = 1.6 %), **ohne Kontur und ohne Schatten**
   — er braucht keine, weil der Kartengrund an dieser Stelle auf Y = 36–40 abgedunkelt ist.

Die drei bisher belegten Alternativen bleiben gueltig und sind billiger oder teurer:
Hazakuras **haengendes Holzschild** (Objekt der Szene), Graffiti Ways' **getaggte Wand** (Objekt
in der UI-Leiste), Motor Ways' **neutrale App-Karte** mit gestyltem Vorschaubild.
Print Studios zeigt ausserdem, dass die teuerste Schaltflaeche **nicht schreien muss**
(`FEATURE BET` in Grau/Gold) — das Gegenteil von Motor Ways' Cyan bei S = 77 %.

## C.7 Logo — die Formel gilt, aber es sind zwei Assets

- Die **sechsschichtige Konstruktion** aus Eintrag 9 ist an einem zweiten und dritten Studio
  bestaetigt: **Red Strike** hat alle sechs Schichten, **Puffer Stacks** fuenf von sechs.
- **Der weisse Aussenrand ist optional.** Massive und Red Strike fuehren ihn, Puffer Stacks
  ersetzt ihn durch die dunkle chromatische Kontur. Beides funktioniert.
- **Der senkrechte Verlauf in der Buchstabenflaeche ist Pflicht** und geht mit einer
  Saettigungsbewegung einher: oben heller **und blasser**, unten dunkler **und satter.**
  Belege: Hot Rocks 149 Y-Stufen · **Red Strike 41.5 Stufen, S 82 % → 100 %** ·
  **Puffer Stacks Licht S = 48.6 % gegen Koerper S = 94.4 %**
- **Neu und wichtig: Lobby-Logo ≠ Spiel-Logo.**
  Titan Gaming fuehrt in der Lobby (gepruefte Stichprobe: fuenf Kacheln) **schmucklose weisse Fettgroteske**
  (`#FFFFFF`, Y = 235.0, S = 0 %, auf Grund Y = 74, S = 93.5 % — **161 Y-Stufen und
  93 Saettigungspunkte, kein Dekorelement**), im Spiel dagegen den vollen gebauten Stapel.
  **Vor dem Prompten muss feststehen, wofuer das Logo ist.**

## C.8 Was davon in einen Paket-Prompt gehoert

Aus den fuenf neuen Titeln lassen sich genau die Angaben ableiten, die ein Bildmodell braucht und
die kein Stiladjektiv liefert:

1. **Das imitierte Medium**, als Material benannt (Jade, Chrom, getuschter Comic, Airbrush-Kunststoff),
   nicht als Stimmung.
2. **Die Konturregel dieses Mediums** nach C.2 — inklusive der Ansage, dass die Kontur ein
   **gesaettigter Tiefton der Objektfarbe** ist und nicht neutral.
3. **Die Saettigung des Glanzlichts** — der eine Wert, der Chrom (S = 6 %) von Kunststoff
   (S = 41 %) trennt, und den "glossy" nicht transportiert.
4. **Die Kopplung hell ↔ blass** — je heller die Stelle, desto geringer die Saettigung.
   An Rohr, Karte, Logo und Symbolen unabhaengig gemessen.
5. **Zwei benannte Trennkanaele** aus C.4, mit Betrag. Nicht "gleicher Stil".
6. **Wie viel Detail der Hintergrund haben darf.** Puffer Stacks: Wertespanne 15 Y-Stufen ueber
   180 x 130 px, LapVar 2.2. Das ist eine Anweisung, kein Geschmack.
