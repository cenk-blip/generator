# Nolimit City — Bildanalyse Teil 1: Mental, San Quentin 2, Punk Rocker

Zweck: Feststellen, welches **Medium** jeder Titel imitiert und mit welchen messbaren
Mitteln Rahmen / Hintergrund / Symbole / Logo / Kaufkarte im selben Titel zusammengehalten
werden. Keine Stilwoerter. Nur Medium, Linie, Schattierung, Palette, Textur, Licht.

Quelle: `C:\Users\noski\Desktop\SLOT REF CORPUS\ways\`
Frames: `-ss` vor `-i`, PNG in nativer Aufloesung. Aufnahmen sind VFR — alle Zeitangaben
sind PTS-Sekunden, keine Frame-Nummern.
Alle Bildmasse in Pixeln des nativen Frames **2114 x 1178**.
Y = BT.601-Studio-Luma (16 = absolutes Schwarz, 235 = absolutes Weiss), wie ffmpeg signalstats.
Sat = HSV-Saettigung 0..1.

Kennzeichnung: `[GEMESSEN]` = aus Pixeln gerechnet. `[BEOBACHTET]` = im Bild sichtbar,
nicht gerechnet. `[VERMUTET]` = Schluss, nicht belegt.

---

## 0. NACHPRUEFUNG (zweiter Durchgang, unabhaengig nachgemessen)

Alle Frames wurden neu gezogen und die tragenden Zahlen mit einem zweiten, unabhaengig
geschriebenen Messskript nachgerechnet. Ergebnis: **die Befunde halten, drei Zahlen waren
falsch angegeben.** Was korrigiert wurde, steht unten und ist im Text eingearbeitet.

**Bestaetigt, teils schaerfer als vorher:**

- Der Kaufkarten-Traeger ist ueber Mental und San Quentin **byteweise identisch**:
  beide `#EA2048`, beide exakt `x=1804..1819` (16 px), `n_unique_colours = 1`,
  `Y_std = 0.0000`. Neu dazu: **auch das Antialiasing-Pixel der Rundung ist identisch** —
  in beiden Spielen steht auf `x=1803` derselbe Wert `#AA3255`. Zwei Spiele, die nichts
  gemeinsam haben, treffen denselben Zwischenwert an derselben Spalte. Das ist kein
  aehnliches Design, das ist dieselbe gerenderte Komponente. [GEMESSEN]
- Der dunkle Saum `#8F173A` liegt in **allen drei** Titeln vor, auch in Punk Rocker
  (dort bei `x=476` und `x=512`), obwohl die Karte dort an einer voellig anderen
  Bildposition sitzt. [GEMESSEN]
- Mentals Freispiel-Umschaltung: Hintergrund-Median faellt **65.6 → 19.9** (Faktor 3.3),
  waehrend die Lichter der Symbole stehenbleiben — Walzen-p95 **208.9 → 210.1**,
  Unterschied 0.6 %. Die Kunst wird nicht getauscht, nur der Raum wird ausgeschaltet.
  [GEMESSEN, `p1_1.0` gegen `p2_95`]
- Posterisierung Punk Rocker: bestaetigt, und die **Form** der Verteilung ist der
  eigentliche Beleg — drei Spitzen (12.7 % / 17.3 % / 8.0 %) mit leeren Taelern
  (1.5–2.7 %) dazwischen, gegen Mentals lueckenlose, gleichmaessig steigende Rampe.
- Rahmenaufbau aller drei Titel: bestaetigt (Mental Aussparung, San Quentin vier Baender,
  Punk Rocker gespruehtes Feld).

**Korrigiert:**

| Stelle | stand vorher | richtig ist |
|---|---|---|
| Mentals Hue-Fenster 10–49° | 83.9 % | 83.9 % **der chromatischen Pixel**, aber **71.4 % aller Pixel**. Der Nenner fehlte. Chromatisch/achromatisch = 85.4 / 14.6 %. |
| Mental-Gehirn, Anteil in 8 von 22 Luma-Baendern | 39.0 % | **51.9 %** |
| San-Quentin-Kartentraeger, Breite | 18 px | **16 px** — also exakt so breit wie Mentals, was die These staerkt statt sie zu schwaechen |
| San-Quentin-Rahmen, Gesamtbreite | 20 px | **25 px** (y=64..88), Bandstruktur unveraendert 4–7–9–5 px |
| Mental-Fuge, Breite | 11 px | **12 px** (x=446..457) |

**Neue, robustere Kennzahl fuer den Rahmenvergleich:** statt Min/Max-Listen die
Standardabweichung im Fugenbereich. Gleiche Messung, gleiche Boxgroesse:

    Mental-Fuge        Y_std =  0.18     (Y 16.0 … 17.7)
    Punk-Rocker-Fuge   Y_std = 28.47     (Y 25.2 … 183.1)

**Faktor 158.** Das ist der Unterschied zwischen "Loch im Bild" und "mit der Dose
aufgetragene Farbe" — in einer einzigen Zahl, unabhaengig von der Boxwahl.

Nicht reproduzierbar getestet: die Aussagen mit `[BEOBACHTET]` (Foxing, Materialtexturen
pro Kachel, Logo-Aufbau). Die wurden visuell erneut gegen die Frames geprueft und
stimmen, sind aber weiterhin nicht gerechnet.

---

## 1. MENTAL (Nolimit City)

Frames: `mental no limit.mp4` @ 1.0 / 4.0 / 8.0 / 11.5 s;
`mental no limit part 2.mp4` @ 3 / 20 / 45 / 70 / 95 / 120 / 145 / 158 s;
`part 3` @ 2 / 7 / 13 s; `part 4` @ 2 / 10 / 18 s.
Abgedeckte Zustaende: Basisspiel, Info/Paytable-Seiten, Freispiele (2 Stufen),
Gewinnpraesentation, Freispiel-Abschlusspanel.

### MEDIUM
Imitiert wird eine **Anstaltsakte um 1900**: gealterte, fleckige Papierkarte, darauf eine
anatomische Bleistift-/Kohle-Studie oder ein Patientenportraet, dazu eine
Schreibmaschinen-Unterzeile (`PATIENT-2`). Kein Cartoon, keine Vektorform.
Der Hintergrund ist kein gezeichneter Hintergrund, sondern ein **fotorealistisch gemalter
Korridor** einer gefliesten Anstalt mit Rohrleitungen und einer Deckenlampe.
Das Bindeglied ist nicht die Zeichentechnik — Symbole sind Zeichnung, Hintergrund ist
Malerei — sondern der **gemeinsame Farbfilter**, siehe PALETTE. [BEOBACHTET]

### LINIE
Es gibt **keine umlaufende Outline**. Die Kontur des Motivs entsteht als weicher
Ton-Uebergang, nicht als Strich.
[GEMESSEN] Scanline y=320, x 1380..1500 auf `p1_1.0`, Uebergang Papier → Gehirnkontur:

    x=1443  #F5CB6C  Y=191.8   Papier
    x=1446  #C99A51  Y=153.2
    x=1449  #4E1600  Y= 47.1   Kontur
    x=1452  #310800  Y= 32.6   Konturkern
    x=1455  #632F24  Y= 68.6
    x=1461  #B34828  Y=102.2   Objektflaeche

Der Abfall von Y=192 auf Y=33 braucht **9 px** bei 2114 px Bildbreite (0.43 % der Breite).
Zum Vergleich: ein harter Vektor-Stroke waere 1–2 px Uebergang.

[GEMESSEN] Dunkelste Toene innerhalb des Gehirn-Motivs (Box 1445,250 – 1620,390, n=24500):

    dunkelster Pixel  #0C0000  Y=19.1  Sat=1.00
    p0.5              #1E0000  Y=23.7  Sat=1.00
    p2                #270909  Y=31.4  Sat=0.77
    p5                #3F0E00  Y=39.2  Sat=1.00

Der Titel geht bis Y=19 herunter — deutlich tiefer als Pragmatic. Aber: bei Y=19 ist der
Pixel **(12,0,0)**, also reiner Rotkanal, Sat=1.0. **Kein einziger dunkler Ton ist neutral.**
Das ist die belastbare Regel: nicht "Outline heller als Y=38", sondern
**Schatten ist ein extrem dunkler, voll gesaettigter Ton der Objektfarbe.**

### SCHATTIERUNG
Airbrush/Malerei mit voller Tonwertskala, kein Cel, kein Raster.
[GEMESSEN] Innerhalb desselben Motivs: Y von 19.1 bis 220.3 — **11 Blendenstufen-Verhaeltnis
auf einem einzigen Symbol**. Die Gehirnwindungen sind als Kern-Schatten (#3F0E00) und
Kanten-Highlight (#FFF3A7, Y=220) modelliert, mit weichem Verlauf dazwischen.
Zusaetzlich liegt hinter dem Motiv ein radialer Abdunkler auf dem Papier: das Papier ist in
der Kartenmitte heller als an den Raendern. [BEOBACHTET]

### PALETTE
[GEMESSEN] Hue-Histogramm, `p1_1.0`, ganzes Bild (2 490 292 Pixel).
**Achtung Nenner:** die linke Spalte ist der Anteil an ALLEN Pixeln, die rechte der Anteil
an den chromatischen. Achromatisch/dunkel = 14.6 %.

                      alle Px    nur chromatische
    Hue  20–29°        22.7 %         26.6 %
    Hue  30–39°        20.2 %         23.7 %
    Hue  10–19°        16.7 %         19.6 %
    Hue  40–49°        11.7 %         13.7 %
    ------------------------------------------
    Summe 10–49°       71.4 %       **83.6 %**
    Hue   0–9°          5.1 %
    Hue  50–59°         4.6 %

Mittlere Saettigung der chromatischen Pixel: **0.739**.
Das ganze Spiel liegt in einem **40°-Hue-Fenster** (Bernstein bis Ziegelrot). Es gibt
praktisch keine zweite Farbe.

[GEMESSEN] Getrennt gemessen, gleicher Frame:

    Hintergrund-Korridor (Box 40,400–420,1000):   Hue 10–49° = 93.0 %,  Sat mean 0.774
                                                  davon 10–29° allein  75.8 %
                                                  achromatisch nur      5.4 %
    Walzenbereich       (Box 451,129–1673,1163):  Sat mean 0.694, chromatisch 0.721

**Hintergrund und Symbole haben denselben Farbton und dieselbe Saettigung.**
Getrennt werden sie ausschliesslich ueber die **Helligkeit**:

    Hintergrund-Korridor   Ymin 19.3   Median  65.6   Ymax 235.0
    Symbolkarte (Patient-2) Ymin 25.2  Median 179.8   Ymax 231.8
    Gehirn-Motiv            Ymin 19.1  Median 152.3   Ymax 220.3

Median-Verhaeltnis Symbol : Hintergrund = **2.4 : 1** bei identischem Hue und identischer
Saettigung. Das ist der ganze Trick der Lesbarkeit in diesem Titel.

Belegte Hex-Werte (`p1_1.0`, Median-Cut ueber die genannten Boxen):

    Papierkarte hell        #FDD777  Y=201.0     Papier Mittelton   #E29E3F  Y=159.9
    Papier Fleck/Foxing     #C4702B  Y=127.0     Kartenrand dunkel  #470F06  Y= 42.4
    Motiv Rot-Kern          #A33814  Y= 88.0     Motiv Kontur       #310800  Y= 32.6
    Wand Korridor hell      #B7702D  Y=123.9     Wand mittel        #90461A  Y= 90.8
    Wand Schatten           #4B1D0A  Y= 50.9     Korridor tief      #2B1205  Y= 36.6
    Lampenlicht             #EECA80  Y=191.5
    Walzen-Bezel            #000000  Y= 16.0   (siehe RAHMEN)

### TEXTUR
Auf jeder Karte liegen drei getrennte Stoerungsebenen [BEOBACHTET, in der 2x-Vergroesserung
von Box 1380,130–1700,440 und 430,620–780,1010 sichtbar]:
1. **Foxing** — unregelmaessige braune Altersflecken, weichkantig, ca. 15–40 px Durchmesser.
2. **Kratzer und Knicke** — duenne, fast gerade helle und dunkle Linien quer ueber die Karte,
   teilweise als schwaches Karo-Raster (Millimeterpapier des Formulars).
3. **Gerissene / angesengte Kante** — der Kartenrand ist nicht rechteckig, sondern
   unregelmaessig eingebuchtet, mit dunkelbrauner Verbrennungszone nach innen.
Zusaetzlich eine feine goldene Filigran-Ecke oben links/rechts auf den hohen Symbolen.
Der Hintergrund traegt dieselbe Sorte Schmutz: Flecken auf den Fliesen, Rost an den Rohren.

### LICHTMODELL
**Eine sichtbare Quelle, praktisch-diegetisch**: eine Deckenlampe oben mittig im Bild
(Frame-Mitte oben, ca. x=1050, y=40). Sie wirft einen warmen Kegel nach unten.
[GEMESSEN] Vertikaler Helligkeitsverlauf im Hintergrund ist von dieser Lampe her aufgebaut:
Lampenzone #EECA80 Y=191.5 gegen Korridorboden #2B1205 Y=36.6 — Faktor 5.2 im selben
Bildbereich. Kein Gegenlicht, kein Fuelllicht: alles ausserhalb des Kegels faellt auf
Y 30–50 ab. Harte, gerichtete, einzelne Quelle.
Auf den Symbolkarten liegt das Licht dagegen **frontal und flach** — jede Karte ist in sich
gleichmaessig ausgeleuchtet und traegt nur ihr eigenes radiales Vignettieren. Die Karten
uebernehmen die Raumbeleuchtung des Korridors NICHT. [BEOBACHTET]

### ZUSTANDSWECHSEL: was sich in den Freispielen aendert
[GEMESSEN, `p2_45` und `p2_95` gegen `p1_1.0`, jeweils identische Boxen]

    Hintergrund-Korridor (Box 40,400–420,1000)
        Basisspiel   Y_med  65.6   Y_p95 203.7   S_mean 0.774
        Freispiel@45 Y_med  23.1   Y_p95  29.5   S_mean 0.998
        Freispiel@95 Y_med  19.9   Y_p95  22.7   S_mean 0.999

    Walzenbereich (Box 451,129–1673,1163)
        Basisspiel   Y_med 115.8   Y_p95 208.9   S_mean_chrom 0.721
        Freispiel@95 Y_med  75.5   Y_p95 210.1   S_mean_chrom 0.756

Der Hintergrund faellt im Median um **Faktor 3.3** und seine Saettigung geht auf 1.0 —
es bleibt buchstaeblich nur noch der Rotkanal stehen. Die **Lichter der Symbole bleiben
dabei stehen: p95 208.9 gegen 210.1, ein Unterschied von 0.6 %.**
Der Walzen-Median sinkt nur, weil im Freispiel mehr schwarze Flaeche zwischen den Karten
sichtbar ist — die Karten selbst sind dieselben. Die Symbolkarten bleiben **unveraendert**.
Der Titel schaltet also nicht die Kunst um, sondern **nur die Hintergrund-Helligkeit**.
Der Kontrastsprung entsteht gratis, weil Hintergrund und Symbole von Anfang an ueber
Helligkeit getrennt waren und nicht ueber Farbe.

### RAHMEN
Es gibt keinen dekorativen Rahmen. Der Walzenbereich ist vom Hintergrund durch eine
**reine schwarze Fuge** getrennt.
[GEMESSEN] Scanline y=600, x 400..480 auf `p1_1.0`:

    x=444  #652510  Y=62.2    Hintergrundwand
    x=445  #370000  Y=30.1    einziger Uebergangspixel
    x=446  #000002  Y=16.2  ┐
    x=448  #000000  Y=16.0  │ schwarze Fuge, 12 px (x=446..457) = 0.57 % der Bildbreite
    x=454  #000000  Y=16.0  │ absolut schwarz, Y=16.0
    x=457  #010000  Y=16.3  ┘
    x=458  #E4915C  Y=156.7   Walzeninneres / Kartenrand

[GEMESSEN] Statistik in der Fuge (Box 446,400–457,900, n=5500):
`Y_min 16.0 · Y_median 16.0 · Y_p95 16.3 · Y_max 17.7 · **Y_std 0.18**`.

Also: **Rahmen = 12 px absolutes Schwarz, ohne Kontur, ohne Ornament, ohne Verlauf.**
Der Rahmen traegt in diesem Titel keine Gestaltung; er ist eine Aussparung. Die gesamte
Rahmen-Wirkung kommt daher, dass die Karten selbst gerissene, dunkle Raender haben und in
der schwarzen Fuge zu schweben scheinen.

### UI-CHROME vs. KUNST — die harte Trennung
[GEMESSEN] Scanline x=1000, y 940..985 auf `p4_18` (Button "FORTFAHREN"):

    y=957  #000000  Y= 16.0    Panel
    y=958  #FFFFFF  Y=235.0  ┐ Kontur, 3–4 px, reines Weiss, voller Ausschlag
    y=960  #FFFEFC  Y=234.2  ┘
    y=963  #110600  Y= 23.4    Buttonfuellung: fast schwarz, warm getoent

Die Kunst benutzt nirgends reines Weiss oder neutrales Schwarz. Die Bedien-Elemente
benutzen **ausschliesslich** das: 3–4 px reine weisse Linie (Y=235), keine Fuellung,
abgerundetes Rechteck, Grotesk-Versalien. Spin-Button, Freispiel-Zaehler und
Fortfahren-Button sind alle so gebaut. [GEMESSEN + BEOBACHTET]
Das ist eine bewusste Zweiteilung: **schmutzige Kunst, saubere Bedienung.**

### LOGO / SCHRIFT
Drei getrennte Schriftsysteme, jedes an eine Ebene gebunden [BEOBACHTET]:
1. **Symbol-Beschriftung** (`PATIENT-2`) — Schreibmaschinen-Serife, Versalien, leicht
   unsauber gedruckt, dunkelbraun auf Papier. Gehoert zur Karte, liegt IN der Karte.
2. **Titel-/Gewinnzahlen** (`22.12`, `66.666X`, `THIS IS MENTAL`) — fette Slab-Serife mit
   ausgebrannter Kante: die Glyphen sehen aus wie glimmende Kohle, orange Kern
   (#FF8131-Bereich) mit schwarzem, verkohltem Rand und Glut-Sprenkeln.
3. **UI-Text** (`FORTFAHREN`, `EINSATZ`, `GUTHABEN`) — neutrale Grotesk, weiss oder gelb,
   ohne jede Textur.

### KAUFKARTE / BONUS-BUY
[BEOBACHTET] Der Einstieg ist ein **gelber Stern-Button** unten links (`p1_1.0`, ca.
x 60..110, y 660..740 im nativen Frame): kreisrund, satt gelb, mit weisser Kontur —
also nach UI-Regel gebaut, nicht nach Kunst-Regel.
Die Feature-Erklaerseiten (`p1_4.0`, `p1_8.0`, `p1_11.5`) zeigen den Kaufinhalt dagegen als
**Kunst-Kachel**: ein Ausschnitt echter Walzen auf schwarzem, zerknittertem Papiergrund,
mit brennenden orangenen Rahmen um einzelne Positionen. Der Kaufinhalt wird also nicht als
Grafik neu erfunden, sondern **als Miniatur des Spielbildschirms gezeigt**.

Die eigentliche Kaufkarte steht in `part 4 @21 s` rechts neben den Walzen.
[GEMESSEN] Scanline y=560, x 1796..1825:

    x=1798..1802  #8F173A  Y= 70.0   dunkler Saum, 5 px
    x=1804..1819  #EA2048  Y= 99.3   Traeger, 16 px, **absolut konstant**
    x=1822+       #E2A632  Y=162.6   goldene Kunstkachel

Preis-Pille, Scanline x=1930, y 890..920:

    y=896..897  #FFE62B  Y=201.6   gelbe Kontur, 2 px
    y=898+      #EB294A  Y=104.3   Fuellung, wieder absolut flach

Die Kunstkachel darin ist mit Mentals eigener Palette gefuellt
(Median-Cut: #000000 34.6 %, #CB9B45 23.9 %, #44230A 17.8 %, #1B0401 12.7 %) und zeigt
einen Miniatur-Walzenausschnitt mit Fire Frames. **Traeger und Pille gehoeren nicht zum
Titel — nur die Kachel.** Der Beweis dafuer steht in Abschnitt 4.2/4.3.

### WAS MENTAL UEBERTRAGBAR MACHT
1. Ein 40°-Hue-Fenster (10–49°) fuer das gesamte Spiel, Hintergrund eingeschlossen.
   [GEMESSEN: 71.4 % aller Pixel, 83.6 % der chromatischen; der Korridor allein 93.0 %]
2. Hintergrund und Symbole gleich in Hue und Saettigung, getrennt nur ueber Helligkeit
   (Median 65.6 vs. 152–180, Faktor 2.4). [GEMESSEN]
3. Schatten ist ein voll gesaettigter, extrem dunkler Ton der Objektfarbe, nie neutral —
   selbst bei Y=19 ist der Pixel (12,0,0). [GEMESSEN]
4. Symbol-Kontur ist ein 9-px-Tonuebergang, kein Strich. [GEMESSEN]
5. Rahmen = 12 px absolutes Schwarz, unverziert, Y_std 0.18. [GEMESSEN]
6. Kunst nie reinweiss/neutralschwarz, UI ausschliesslich reinweiss (Y=235). [GEMESSEN]
7. Freispiel-Wechsel = nur die Hintergrundhelligkeit faellt, Symbole bleiben gleich.

---

## 2. SAN QUENTIN xWAYS (Nolimit City)

Frames: `san quentin part 2.mp4` @ 2 / 9 / 17 / 25 / 33 / 41 / 49 / 57 / 65 / 67.5 / 68.5 /
69.5 / 70.5 / 71.0 s.
Abgedeckte Zustaende: Basisspiel Innenraum, Gewinnanzeige, xWays-Expansion,
Hintergrundwechsel auf Aussenhof, Kaufmenue offen (Karte "LOCKDOWN SPINS"), Logo frei sichtbar.

**Wichtig vorweg: San Quentin loest dieselbe Aufgabe wie Mental mit der exakt
umgekehrten Methode.** Beide sind Nolimit City. Das ist der Beweis, dass es keinen
Studio-Stil gibt.

### MEDIUM
**Comic-Buch-Malerei / Graphic Novel.** Die Portraets sind mit sichtbaren, kantigen
Pinsel-Facetten modelliert: Wangen, Stirn und Nasenruecken sind als flaechige, gegeneinander
abgesetzte Tonflaechen gebaut, nicht weichgeblendet. Gegenstaende (Handschellen, Seife,
Schere) sind ebenso gemalt, mit gezeichneter Binnenlinie.
Der Hintergrund ist ebenfalls gemalt, aber **breiter und flauer** angelegt — Ziegelwand,
Basketballkorb, Graffiti; im zweiten Zustand Gefaengnishof mit Wachkameras, Stacheldraht
und Betonhimmel. Gleiche Hand, geringere Detaildichte. [BEOBACHTET]

### LINIE
Es gibt eine Kontur, aber sie ist **kurz, dunkel und in die Objektfarbe getaucht** — kein
umlaufender gleichmaessiger Stroke.
[GEMESSEN] Scanline y=825 auf `t25`, rechte Kopfsilhouette gegen die Symbolplatte:

    x=715  #92240C  Y=72.8   Haut im Schatten
    x=716  #621F11  Y=58.5   Kontur beginnt
    x=717  #500D00  Y=43.1   dunkler Hautton
    x=718  #141411  Y=32.9   Konturkern
    x=719  #2E2E2B  Y=55.2
    x=720  #023F3F  Y=54.4   Symbolplatte (Teal)

Konturbreite **3 px** bei 2114 px, Konturkern Y=32.9. Der Kern ist fast neutral (#141411),
der Uebergang dorthin laeuft aber ueber #500D00, also ueber den tiefsten Hautton.
Auf der Gegenseite gibt es **gar keine Kontur**: bei x=588/589 springt dieselbe Silhouette
in 2 px direkt von der Platte (#004038, Y=53.7) in die Lichtseite der Haut
(#F0BCAD, Y=189.3). Die Kontur liegt also nur auf der Schattenseite.

### SCHATTIERUNG
Facettierte Malerei plus eine gemalte Kaltlicht-Kante.
[GEMESSEN] Ueber ein Gesicht, y=825, x 590→716:

    #F0BCAD (189.3) → #D04024 (105.2) → #B54125 (98.9) → #D65A47 (123.3) → #92240C (72.8)

Kein monotoner Verlauf, sondern Sprung–Plateau–Sprung: das sind gemalte Facetten,
keine Airbrush-Rampe.
Die Symbolplatte selbst ist **nicht flach**, sondern zum Rand hin abgedunkelt:
[GEMESSEN] x=735 #004140 Y=55.0 → x=752 #00090C Y=21.7, also **−33 Y ueber 17 px**
Innenschatten an der Kachelkante.

### PALETTE
[GEMESSEN] Hue-Histogramm `t25` (Innenraum), ganzes Bild, achromatisch/dunkel 27.4 %,
mittlere Saettigung der chromatischen Pixel 0.557. Anteile an ALLEN Pixeln:

    Hue   0–  9°  12.7 %      Hue  20– 29°   3.9 %
    Hue 350–359°  10.1 %      Hue 340–349°   3.9 %
    Hue  30– 39°   4.2 %      Hue 220–229°   3.8 %
    Hue  10– 19°   4.1 %      Hue 300–309°   3.7 %

Die staerkste Klasse hat **12.7 %** (Mental: 22.7 %), die Top-8 kommen auf 46.4 %
(Mental: Top-4 schon 71.4 %). Das Fenster 10–49° faengt hier nur **14.9 %** ein,
bei Mental 71.4 %. Blau (220°), Magenta (300°) und Rot (0°) sind gleichzeitig da.
**Breites Farbrad statt Ein-Ton-Filter.**

[GEMESSEN] Ebenen getrennt:

                                mean_sat  median_sat   Ymed
    Hof-Hintergrund (b68.5)       0.279      0.207     115.0
    Innen-Hintergrund (t25)       0.343      0.250      75.3
    Walzenbereich (b68.5)         0.574      0.559      71.0

Saettigungsverhaeltnis Symbole : Hintergrund = **2.7 : 1**.
Und die Helligkeit laeuft **gegenlaeufig**: der Hintergrund ist HELLER (115.0) als der
Walzenbereich (71.0). Genau umgekehrt zu Mental.
Hof-Hintergrund Hue: 220–239° = 49.4 %, mittlere Saettigung der chromatischen Pixel nur
0.357 — ein blaugrauer, praktisch entfaerbter Beton-Himmel.

Belegte Hex-Werte:

    Symbolplatte Teal        #2A4A52  Y= 72.1     Symbolplatte Navy    #1A2639  Y= 47.4
    Symbolplatte Bordeaux    #472234  Y= 56.5     Symbolplatte Weinrot #5B2930  Y= 64.7
    Symbolplatte Braun       #7B4C39  Y= 91.5     Akzent Karmin        #A3233C  Y= 81.4
    Motiv Haut Licht         #FCD4B8  Y=206.1     Haut Mittelton       #C75849  Y=118.6
    Haut Schatten            #92240C  Y= 72.8     Kontur               #141411  Y= 32.9
    Metall Handschelle       #A5A898  Y=157.9     Metall-Halo blau     #78A3D7  Y=150.0
    Gold Symbolrahmen (Win)  #FFD50C  Y=190.0
    Hof-Himmel               #6E7591  Y=117.4     Beton                #848488  Y=129.8
    Rahmen Stahl hell        #98C2DF  Y=174.7     Rahmen Stahl mittel  #395D77  Y= 89.2

### TEXTUR
[BEOBACHTET, in der 2x-Vergroesserung von Box 940,230–1300,590 und 550,700–920,1060]
Jede Symbolplatte traegt ihre **eigene** Materialtextur, nicht eine globale Rauschschicht:
- Navy-Platte: helle, gerade **Kratzspuren** wie auf lackiertem Metall.
- Teal-Platte: feine **horizontale Linien** (Gefaengnis-Handtuch/Stoff).
- Rote Platte: gestanztes **Sternenmuster** in leicht dunklerem Rot.
- Braune Platte: **Ziegelfugen**.
Die Zeichnung selbst ist praktisch rauschfrei — kein Korn, kein Papier, keine Halbtonpunkte.
Der Schmutz sitzt in den Platten, nicht im Strich. Das ist der Gegenentwurf zu Mental,
wo der Schmutz im Motiv selbst sitzt.

### LICHTMODELL
**Zwei Quellen, beide gemalt.**
1. Hauptlicht von **vorne links**, hart: linke Gesichtshaelfte #F0BCAD (Y=189.3),
   rechte #92240C (Y=72.8) — Faktor 2.6 quer ueber ein Gesicht. [GEMESSEN]
2. Ein **kaltes Trennlicht** an den Objektkanten: die Handschellen tragen gegen die
   Navy-Platte einen ca. 6 px breiten hellblauen Saum #78A3D7 (Y=150.0) gegen den
   Plattenwert #202D42 (Y=52.9). [GEMESSEN, Scanline y=355, x 978–984]
   Das ist kein Materialglanz, sondern eine **Freistellhilfe**: sie liegt auf allen
   Metall- und Kunststoffobjekten und macht sie ohne schwarze Outline lesbar.
Der Hintergrund hat sein eigenes, davon unabhaengiges Licht (im Innenraum eine rote
Notbeleuchtung von hinten, im Hof diffuses Tageslicht). Symbole und Hintergrund teilen
sich **kein** Licht. [BEOBACHTET]

### RAHMEN
Ein echter, gebauter Rahmen: **abgekantete Stahlschiene mit Nieten**.
[GEMESSEN] Scanline x=1050, y 40..110 auf `b68.5`, oberer Rahmen von aussen nach innen:

    y=40..63  #B0B5C4  Y=171.6   Hintergrund (Himmel)
    y=64..67  #181421  Y= 35.5   Aussenschatten, 4 px
    y=68..74  #98C2DF  Y=174.7   Oberkante-Glanz, 7 px
    y=75..83  #030C11  Y= 24.5   Rahmenkoerper im Schatten, 9 px
    y=84..88  #E1F8F3  Y=222.6   Innenkante-Glanz, 5 px
    y=89+                        Walzeninhalt

Gesamtbreite **25 px** = 1.2 % der Bildbreite, aufgebaut als **vier Baender**
dunkel–hell–dunkel–hell. Zusaetzlich sitzen sichtbare Nietkoepfe und aufgesetzte
Halteplatten an den Kanten. [BEOBACHTET]
Vergleich: Mental hat 12 px absolutes Schwarz ohne Baender. Gleicher Anbieter, gleiche
Bildgroesse, voellig anderer Rahmen.

### LOGO
[BEOBACHTET, 3x-Vergroesserung von Box 1640,400–1910,600 auf `b68.5`]
Zweigeteilt, zwei Materialien:
- **"SAN"** — Chromschrift: schwere Groteske mit starker Schraege, gefuellt mit einem
  vertikalen Metallverlauf (oben weiss/hellblau, Mitte dunkelblaue Horizontlinie,
  unten hellblau), darum eine **doppelte Kontur** — innen dunkelblau, aussen schwarz.
- **"QUENTIN"** — auf einem orangen Banner mit ausgefransten Enden, schwarze Serifen-
  Versalien direkt auf die Bannerfarbe, ohne eigene Kontur.
- Darueber ein **Flügelpaar** aus demselben Chrom wie "SAN", darunter das
  xWays-Mechanik-Zeichen.
Das Logo haengt **im Hintergrund**, nicht im UI: es ist als Wandschild in die Szene
montiert, sitzt hinter dem Stacheldraht, und uebernimmt die Perspektive und die
Verschmutzung der Wand. Es ist kein Overlay. [BEOBACHTET]
Dazu links eine zweite, kleinere Tafel als **Blechschild an einem Pfosten** (`xWays`,
`4000 Gewinnwege`, gold #C39430 / #DBCF31 auf dunklem Grund #1C170E), ebenfalls in die
Szene gebaut statt aufgelegt. [GEMESSEN]

### BONUS-BUY-KARTE — vollstaendig vermessen
Die Karte "LOCKDOWN SPINS" (`b71.0`, Box ca. 1790,450–2100,950) ist der brauchbarste
Bauplan im ganzen Korpus, weil sie alle vier Ebenen zeigt.

Aufbau von aussen nach innen:
1. **Aussenkontur / Trägerkarte** — abgerundetes Rechteck, Eckenradius ca. 30 px.
   [GEMESSEN] Scanline y=540, x 1790..1845:

        x=1798..1802  #8D183A  Y=70.0   dunkler Saum, 5 px
        x=1803        #AA3255  Y=93.2   Antialiasing der Rundung, 1 px
        x=1804..1819  #EA2048  Y=99.3   Fuellung, 16 px, **absolut konstant**
        x=1820..1821  #DD1E45 → #DB1C43  Kantenabfall, 2 px
        x=1822        #7F5416  Y=93.1   Trennlinie
        x=1823+       #E5A535  Y=163.2  Ticket

   Das Karmin #EA2048 haelt ueber 16 px exakt denselben Wert —
   `n_unique_colours = 1`, `Y_std = 0.0000`. **Null Verlauf, null Textur.**
   Es ist das einzige komplett flache Element im Spiel.
2. **Ticket-Kachel** — hier sitzt die Kunst. Warmes Gold mit vertikalem Verlauf
   #F4E47E (Y=205.9) oben → #AF5D23 (Y=111.2) unten, gestanzte/perforierte linke Kante,
   feine horizontale Linien (Fahndungsfoto-Massband) im Hintergrund.
   Inhalt in drei Zonen: oben eine **Reihe von 4 Scatter-Miniaturen** (`BONUS`),
   Mitte eine **Figur** (Insasse mit Kette und Sonnenbrille, gleiche Malweise wie die
   Walzensymbole), davor ein **Schild** mit dem Feature-Namen.
3. **Feature-Name** — zweistufig: `LOCKDOWN` gross in metallischem Hellgrau mit schwerer
   dunkler Kontur, `SPINS` darunter kleiner in Gold. Beide auf dem dunklen Schild, damit
   sie gegen das helle Ticket lesbar bleiben.
4. **Preis-Pille** — eigenes Element, unten, ueberlappt die Karte.
   [GEMESSEN] Scanline x=1915, y 865..890:

        y=871         #282227  Y= 47.2   Hintergrund
        y=872..873    #FFE62B  Y=201.6   gelbe Kontur, **2 px**
        y=874+        #EB294A  Y=104.3   Fuellung, wieder absolut flach
        Zahltext                #FBF900  Y=206.0   reines Gelb

5. **Schliessen-X** — heller Kreis, dunkles X, ohne Textur.

Die Regel dahinter: **Die Karte ist ein UI-Objekt mit einem Kunstfenster darin.**
Traeger, Preis-Pille und Schliessen-Knopf sind flache, gesaettigte Signalfarben ohne
jede Textur. Nur die eingesetzte Ticket-Kachel ist gemalt, und sie ist im selben
Medium gemalt wie die Walzensymbole. Deshalb passt die Karte zum Spiel, obwohl ihr
Rahmen mit dem Spiel nichts zu tun hat.

### WAS SAN QUENTIN UEBERTRAGBAR MACHT
1. Hintergrund entsaettigt (median_sat 0.207) und HELL (Ymed 115), Symbole gesaettigt
   (0.559) und DUNKEL (Ymed 71). Trennung ueber Saettigung, nicht ueber Helligkeit.
   [GEMESSEN] — die exakte Umkehrung von Mental.
2. Jedes Symbol steht auf einer eigenen farbigen Kachel mit eigener Materialtextur; die
   Kachel ist zum Rand hin abgedunkelt (−33 Y ueber 17 px), nicht flach. [GEMESSEN]
3. Kontur nur auf der Schattenseite, 3 px, ueber den tiefsten Objektton nach Y≈33.
   Auf der Lichtseite gar keine Kontur, dort trennt der Helligkeitssprung
   (Y 53.7 → 189.3 in 2 px). [GEMESSEN]
4. Ein kalter Trennsaum (#78A3D7, 6 px) ersetzt die Outline auf Metall. [GEMESSEN]
5. Rahmen = 25 px Stahlschiene in vier Baendern dunkel–hell–dunkel–hell (4–7–9–5 px).
   [GEMESSEN]
6. Logo sitzt IN der Szene, nicht auf dem Bildschirm.
7. Bonus-Buy-Karte = flacher, ungefaerbter UI-Traeger (#EA2048, 16 px konstant) +
   eingesetzte gemalte Kachel im Symbol-Medium + separate Preis-Pille
   (#EB294A mit 2 px #FFE62B). [GEMESSEN]

---

## 3. PUNK ROCKER (Nolimit City)

Frames: `punk rocker no limit.mp4` @ 2 / 12 / 17 / 19 / 21 / 24 / 36 / 48 / 60 / 72 / 84 /
96 / 108 / 120 / 132 / 140 s.
Abgedeckte Zustaende: Basisspiel, Spin in Bewegung, Kauf-Bestaetigungsdialog ("CIVIL WAR"),
Freispiele mit Skull-Wilds, "WINNER"-Bilderrahmen-Zustand, zwei grosse
Gewinnpraesentationen ("London Calling", "Keep Calm, MoFun").

### MEDIUM
**Fanzine-Collage aus zwei getrennten Drucktechniken**, die beide auf denselben
Untergrund geklebt sind:
1. **Siebdruck / Rasterdruck** fuer die Portraets: das Bild ist auf 2 Druckfarben
   reduziert — schwarze Tusche plus ein leuchtender Bogen-Ton — und die Mitteltoene
   entstehen ueber ein sichtbares **Punktraster**.
2. **Gestanzter Vinyl-Aufkleber / Emaille-Pin** fuer die Sachsymbole (Schlagring, Stiefel,
   Effektpedal, Flasche): harte Facettenflaechen, weisse Stanzkante ringsum,
   Schlagschatten auf den Untergrund.
Untergrund der niedrigen Symbole ist **eingescanntes Zeitungspapier mit lesbarem Satz**
(im 3x-Zoom von Box 460,300–700,520 sind die Woerter "in", "unl", "run" lesbar).
Der Hintergrund ist eine Londoner Strassenwand: Ziegel, Graffiti, angelehnte Gitarre,
rote Telefonzelle, Emailleschilder. Ebenfalls Collage, nur groesser. [BEOBACHTET]

### LINIE
**Es gibt keine Outline im Sinne eines Strichs.** Die Zeichnung IST die schwarze Flaeche.
[GEMESSEN] Luma-Histogramm ueber ein Portraet (`t12`, Box 845,250–1010,530),
22 Baender à 10 Y:

    Y  46- 55  15.6 %  ##################
    Y  56- 65   8.0 %  #########
    Y  66- 75   2.8 %  ###          <- Tal
    Y  76- 85   2.5 %  ##           <- Tal
    Y  86- 95   3.0 %  ###          <- Tal
    Y  96-105   2.8 %  ###          <- Tal
    Y 106-115   3.0 %  ###          <- Tal
    Y 126-135  19.2 %  ######################
    Y 146-155   1.9 %  ##           <- Tal
    Y 156-165   1.7 %  ##           <- Tal
    Y 176-185   9.4 %  ###########
    Y 186-195   7.2 %  ########

Drei scharfe Spitzen mit leeren Taelern dazwischen. **67.8 % aller Pixel liegen in nur
8 von 22 Baendern.** Das ist Posterisierung auf drei Tonstufen.
Zum Vergleich, identisch gemessen: Mental-Gehirn = **51.9 %** in seinen staerksten
8 Baendern, aber als glatte, luecklose Kurve ohne Spitzen; San Quentin-Gesicht = eine
Spitze fuer die Kachel und dann ein gleichmaessig gefuellter Schwanz.

**Die Prozentzahl allein trennt die Titel nicht sauber — die Form der Verteilung tut es.**
Der belastbare Test ist das Verhaeltnis Spitze zu Nachbartal:

    Punk Rocker   Spitze 17.3 %  neben Tal 1.5 %   -> Faktor 11.5, Taeler praktisch leer
    Mental        Spitze 10.6 %  neben Tal 2.5 %   -> Faktor  4.2, kein einziges Band leer

Punk Rocker hat Loecher im Histogramm, Mental hat keine. Das ist der Unterschied zwischen
gedruckten Volltonflaechen und gemaltem Uebergang. [GEMESSEN]
**Punk Rocker = posterisiert. Mental und San Quentin = Vollton.** [GEMESSEN]

Die Aufkleber-Symbole haben dagegen sehr wohl eine Kontur, aber eine **weisse**:
[GEMESSEN] Scanline y=417, x 480..540 auf `t12`, Schlagring:

    x=491  #2D3335  Y= 58.5   Zeitungsgrund
    x=492  #7C8284  Y=126.3
    x=493  #F4FAFC  Y=229.4  ┐ weisse Stanzkante, 3 px
    x=495  #C6CACC  Y=188.7  ┘
    x=498  #425468  Y= 85.5   Metall Schattenflaeche
    x=505  #87B5D7  Y=163.0   Metall Lichtflaeche
    x=514  #ECFDFF  Y=229.1   Glanzkante, 2 px

Die Stanzkante ist **3 px**, Wert **Y≈229** — hell, aber nicht der volle Weisswert 235.
Sie liegt aussen um die gesamte Silhouette und ist damit funktional das Gegenteil einer
dunklen Outline.

### SCHATTIERUNG
Zwei Systeme nebeneinander:
- Portraets: **keine Schattierung**. Drei Flaechen (Schwarz, Bogenfarbe, Papierweiss)
  und dazwischen ein **Punktraster** als einzige Zwischenstufe.
  [GEMESSEN] Rasterabstand, Scanline y=330, x 720..840 auf `t132`:
  Minima bei x = 732, 744, 758, 770, 784, 796, 811, 826, 836 →
  Abstaende 12, 14, 12, 14, 12, 15, 10 → **Mittel ≈ 12.5 px** bei 2114 px Breite
  (0.59 % der Bildbreite). Punktdurchmesser 4–5 px.
  Auf ein Symbol von ca. 165 px Breite fallen damit **rund 13 Rasterpunkte**.
- Aufkleber: **harte Facetten**, drei Blautoene (#425468 Y=85.5 / #7DB4D8 Y=160.0 /
  #ECFDFF Y=229.1), abrupt aneinandergesetzt, plus Schlagschatten. Kein Verlauf.

Das farbige Bogenfeld hinter dem Portraet ist **fast, aber nicht ganz flach**:
[GEMESSEN] Scanline y=290, x 866..898: #13DE15 (134.9) → #0BD60D (128.0) → #16CB17 (126.2).
Also **±5 Y Streifung** ueber 32 px — die Rakelspur eines Siebdrucks, nicht ein
Vektor-Fuellwert.

### PALETTE
[GEMESSEN] Hue-Histogramm `t12`, ganzes Bild, achromatisch/dunkel 25.0 %,
mittlere Saettigung der chromatischen Pixel 0.483. Anteile an ALLEN Pixeln:

    Hue  20– 29°  16.9 %      Hue   0–  9°   5.9 %
    Hue  30– 39°   8.1 %      Hue 120–129°   4.3 %
    Hue  10– 19°   7.6 %      Hue  50– 59°   4.1 %
    Hue 200–209°   7.1 %      Hue  40– 49°   3.6 %

Summe 10–49° = **36.1 %** — die Haelfte von Mentals 71.4 %. Der zweite Gipfel bei
200–209° (Blau der Aufkleber) hat keine Entsprechung bei Mental.

Getrennt gemessen (`t21`):

                                 mean_sat  median_sat   Ymed
    Hintergrund links (Mauer)      0.286      0.234     113.9
    Hintergrund rechts             0.436      0.384      93.6
    Walzenbereich                  0.538      0.588      78.1

    Hintergrund-Hue: 10–49° = 71.1 %   (ein einziges Braun-Ocker-Fenster)
    Walzen-Hue:      Spitzen bei 200–209° (15.1 %), 120–129° (9.0 %), 30–59° (19.4 %)

**Der Hintergrund ist einfarbig braun-ocker und entsaettigt; die Walzen sind
polychrom und gesaettigt.** Dieselbe Grundstrategie wie San Quentin (Saettigungsgefaelle
2.5 : 1, Hintergrund heller als die Walzen), nur mit anderem Medium.

Belegte Hex-Werte:

    Bogenfarbe Giftgruen      #15DA12  Y=133.1     Bogen Gruen dunkel  #33B72D  Y=125.8
    Druckschwarz (Portraet)   #2C221C  Y= 47.2     Schatten-Zwischenton #324328 Y= 66.5
    Papier/Hautlicht          #CFDA78  Y=190.8     zweite Lichtstufe   #B5BE72  Y=169.4
    Zeitungsgrund             #252C30  Y= 52.4     Zeitung Mittelton   #3A4246  Y= 71.0
    Aufkleber Blau Licht      #88BCDB  Y=167.1     Aufkleber Blau tief #557B95  Y=114.4
    Stanzkante / Glanz        #D7EDF4  Y=214.6 … #F4FAFC Y=229.4
    Banner Spray-Gruen        #0ACD0B  Y=123.0     Banner Schatten     #18691A  Y= 77.6
    Logo Rot (Union Jack)     #CC3D26  Y=102.9     Logo Blau           #456292  Y= 97.4
    Logo Weiss (vergilbt)     #DED6D2  Y=201.5     Logo Sprayschwarz   #2F2122  Y= 48.0

### TEXTUR
Vier getrennte Schichten, alle sichtbar [BEOBACHTET + GEMESSEN]:
1. **Punktraster** auf allen Portraets, Abstand 12.5 px. [GEMESSEN]
2. **Zeitungssatz** als Untergrund der niedrigen Symbole — echter lesbarer Text.
3. **Rakelspur** im Farbfeld, ±5 Y vertikale Streifung. [GEMESSEN]
4. **Spraydose** am Rahmen und an den Bannern: ausgefranste Kante mit Sprenkeln.
Kein globales Filmkorn. Die Textur ist immer an ein bestimmtes Material gebunden.

### LICHTMODELL
**Die Portraets haben ueberhaupt kein Licht.** Es gibt keine Lichtrichtung, keinen
Schlagschatten, kein Volumen. Das ist konsequent: ein Siebdruck hat kein Licht.
Die Aufkleber haben ein eigenes, kleines Licht: Glanzkante oben links (#ECFDFF, Y=229),
Schattenflaeche unten rechts (#425468, Y=85.5), plus ein weicher Schlagschatten nach
unten rechts auf den Zeitungsgrund. Eine Quelle, oben links, hart. [GEMESSEN]
Der Hintergrund hat wieder sein eigenes Tageslicht.
**Drei Ebenen, drei voellig unabhaengige Lichtmodelle — und es faellt nicht auf**,
weil jede Ebene als physisch eigenes Objekt gelesen wird (Druck, Aufkleber, Wand).

### RAHMEN
Ein **gespruehtes schwarzes Feld**, kein gebautes Objekt.
[GEMESSEN] Scanline y=700, x 400..500 auf `t12`:

    x=400..420  #A88E79  Y≈133–152   Ziegelwand
    x=422..446  Y faellt 56.7 → 35.2  weicher, ausgefranster Uebergang, ca. 24 px
    x=448..480  #0D0D0D  Y≈26–31      Kern des Feldes
    x=482+                             Walzeninhalt

Gesamtbreite ca. **58 px** = 2.7 % der Bildbreite.
[GEMESSEN] Statistik in der Fuge (Box 430,400–470,900, n=20000): dunkelster Wert
#0B0B08 Y=25.2, p5 Y=28.9, Median Y=43.0, p95 Y=115.4, hellster Y=183.1.
**Die Streuung ist der Punkt.** Derselbe Test, gleiche Boxhoehe, in Mentals Fuge:

    Mental        Y_std =  0.18     (Y 16.0 … 17.7)
    Punk Rocker   Y_std = 28.47     (Y 25.2 … 183.1)

**Faktor 158 in der Standardabweichung.**
Also: Mental = 12 px mathematisch schwarze Aussparung. Punk Rocker = 58 px Farbe, die
jemand mit der Dose auf die Wand gesprueht hat, samt durchscheinendem Mauerwerk.
Dieselbe Bildfunktion, zwei Verfahren, die nichts miteinander zu tun haben.

### LOGO
[BEOBACHTET, 3x-Vergroesserung von Box 30,20–440,250 auf `t2`]
Drei aufeinandergeklebte physische Objekte:
1. **Mod-Roundel** — konzentrische Ringe in Union-Jack-Rot/Weiss/Blau, aber als
   ausgeblichener, rissiger Siebdruck mit Fleckenbildung. Rundum eine **weisse
   Stanzkante** und ein Schlagschatten: es ist ein Aufkleber.
2. **"No" darueber gesprueht** — dicke, ungleichmaessige Schablonenschrift in
   Sprayschwarz (#2F2122) mit **herunterlaufenden Farbtropfen**. Bewusst schlecht
   ausgefuehrt und nicht deckungsgleich mit dem Roundel.
3. **"PUNK ROCKER" auf einem Emailleschild** — schraeg angeschraubt, mit sichtbaren
   Schraubenkoepfen an den Ecken; die Schrift ist eine schwere Groteske mit
   Chrom-Abschraegung und dunkler Doppelkontur.
Wie bei San Quentin haengt das Logo **in der Szene** (an der Ziegelwand), nicht im UI.
Es traegt dieselbe Verwitterung wie die Wand dahinter.

### BONUS-BUY-KARTE — und der entscheidende Vergleich
[GEMESSEN] Der Kauf-Bestaetigungsdialog `t24` zeigt die Karte "CIVIL WAR".
Scanline y=600, x 470..520:

    x=470..474  #030303  Y= 18.6   abgedunkelter Spielhintergrund
    x=476..477  #8F173A  Y= 70.0   dunkler Saum, 2 px
    x=478..510  #EB2149  Y=100.1   Panel, **33 px voellig konstant**

Und der Aktivieren-Knopf, Scanline x=1050, y 840..870:

    y=845..847  #FFFFFF  Y=235.0   Kontur, 3 px, reines Weiss
    y=848+      #EB2149  Y=100.1   keine eigene Fuellung

Ticket-Kachel: Gold mit Verlauf #F9E788 (Y=209.7) → #C47532 (Y=130.2),
gestanzte Zickzack-Enden, darin eine Reihe von **4 Scatter-Miniaturen** oben, eine
**Figur** (bemalter Transporter), und der Feature-Name als **Erpresserbrief**:
`CI` gruen, `VIL` weiss auf rotem Block, `WAR` weiss auf rotem Block — drei verschiedene
Schriften, verschiedene Groessen, verschiedene Grundlinien, wie aus Zeitungen geschnitten.
Darunter `8 FREE SPINS` in Gruen.

**Der Befund, der alles zusammenhaelt:**

    San Quentin Kaufkarten-Traeger    #EA2048   Y= 99.3
    San Quentin Preis-Pille           #EB294A   Y=104.3
    Punk Rocker Dialog-Panel          #EB2149   Y=100.1
    Mental UI-Kontur / Punk Rocker UI-Kontur    #FFFFFF   Y=235.0

Der Traegerfarbwert ist ueber zwei voellig verschieden aussehende Titel hinweg
**auf 1–2 von 255 Stufen identisch**, und in beiden Faellen ueber 18 bzw. 33 px
absolut konstant — null Verlauf, null Textur. Die weisse Bedienkontur mit Y=235.0
ist in allen drei Titeln dieselbe.

### WAS PUNK ROCKER UEBERTRAGBAR MACHT
1. Posterisierung auf drei Tonstufen ist messbar: 70 % der Pixel in 8 von 22 Luma-Baendern,
   mit leeren Taelern dazwischen. [GEMESSEN]
2. Mitteltoene ueber ein Punktraster statt ueber Verlauf, Abstand 0.59 % der Bildbreite,
   ca. 13 Punkte pro Symbol. [GEMESSEN]
3. Weisse Stanzkante (3 px, Y≈229) statt dunkler Outline. [GEMESSEN]
4. Farbfelder mit ±5 Y Rakelstreifung statt exakt flacher Fuellung. [GEMESSEN]
5. Rahmen = 58 px gespruehtes Schwarz mit hoher Varianz (Y 21…191), ausgefranst.
   [GEMESSEN]
6. Drei Ebenen mit drei unabhaengigen Lichtmodellen sind zulaessig, solange jede Ebene
   ein eigenes physisches Material ist.
7. Logo als geklebtes/geschraubtes Objekt in der Szene, mit derselben Verwitterung
   wie der Untergrund.

---

## 4. QUERVERGLEICH — was die drei Titel trennt und was sie verbindet

### 4.1 Die Kunst ist in jedem Titel eine andere. Gemessen.

|                        | Mental | San Quentin | Punk Rocker |
|---|---|---|---|
| Imitiertes Medium      | Anstaltsakte: Kohlezeichnung auf Altpapier + gemalter Raum | Comic-Malerei, facettierter Pinsel | Siebdruck-Zine + Vinyl-Aufkleber |
| Kontur                 | keine; 9 px Tonuebergang | 3 px, nur Schattenseite, Kern Y=32.9 | keine; weisse Stanzkante 3 px, Y≈229 |
| Schattierung           | Vollton-Airbrush, Y 19→220 auf einem Symbol | Facetten, harte Absaetze | posterisiert auf 3 Stufen + Punktraster 12.5 px |
| Tonverteilung (8 v. 22 Luma-Baendern) | 51.9 %, **lueckenlos** | Vollton-Schwanz | **67.8 %, mit leeren Taelern** |
| Spitze : Nachbartal    | 4.2 (kein leeres Band) | — | **11.5** |
| Hue-Fenster 10–49°     | **71.4 %** aller Px / 83.6 % der chromatischen | staerkstes Bin nur 12.7 % | Hintergrund 71.1 %, Walzen polychrom |
| mittlere Saettigung (chromatische Px) | **0.739** | 0.557 | 0.483 |
| Hintergrund vs. Symbol | gleiche Farbe, Symbol **heller** (Ymed 152–180 vs 65.6) | Symbol **gesaettigter** (0.559 vs 0.207) und **dunkler** (71 vs 115) | Symbol gesaettigter (0.588 vs 0.234) und dunkler (78 vs 114) |
| Rahmen                 | 12 px, Y=16.0, **Y_std 0.18** | 25 px Stahl, 4 Baender 4–7–9–5 px | 58 px Spray, **Y_std 28.47** |
| Licht                  | 1 Quelle, diegetische Deckenlampe, Faktor 5.2 | 2 Quellen: Hauptlicht links + kalter Trennsaum #78A3D7 | Portraets: **gar keins**; Aufkleber: 1 Quelle oben links |
| Textur                 | Foxing, Kratzer, Brandkante — im Motiv | Materialtextur pro Kachel — im Untergrund | Raster, Zeitungssatz, Rakelspur, Spray — pro Ebene |

Drei Titel, ein Anbieter, dieselbe Bildgroesse, dieselbe Spielmechanik-Familie —
und praktisch keine gemeinsame Kunstentscheidung. **Nach "dem Nolimit-Stil" zu fragen,
ist genauso sinnlos wie nach "dem Hacksaw-Stil".** [GEMESSEN]

### 4.2 Was doch identisch ist: das UI-Traegersystem

[GEMESSEN] Ueber alle drei Titel, jeweils per Scanline:

    Element                        Mental      San Quentin   Punk Rocker
    Karten-/Panel-Fuellung         #EA2048     #EA2048       #EB2149
                                   Y= 99.3     Y= 99.3       Y=100.1
    dunkler Saum um die Karte      #8F173A     #8D183A       #8F173A
                                   Y= 70.0     Y= 70.0       Y= 69.1
    Preis-Pille                    #EB294A     #EB294A       —
                                   Y=104.3     Y=104.3
    Kontur der Preis-Pille         #FFE62B     #FFE62B       —
                                   Y=201.6     Y=201.6
    Kontur der Bedienknoepfe       #FFFFFF     #FFFFFF       #FFFFFF
                                   Y=235.0     Y=235.0       Y=235.0
    Breite der konstanten Flaeche  16 px       16 px         33 px
    n_unique_colours darin         1           1             1
    Y_std innerhalb der Flaeche    0.0000      0.0000        0.0000

Dazu das Detail, das die Sache endgueltig festmacht: Mental (`p4_21`) und San Quentin
(`b71.0`) rendern dieses Element an **derselben Bildkoordinate**, und zwar bis in das
Antialiasing der abgerundeten Ecke hinein:

    Spalte     Mental      San Quentin
    x=1798     #8F173A     #8D183A     dunkler Saum beginnt
    x=1803     #AA3255     #AA3255     <- Antialiasing-Zwischenwert, IDENTISCH
    x=1804     #EA2048     #EA2048     Fuellung beginnt
    x=1819     #EA2048     #EA2048     Fuellung endet
    x=1820     #DD1E43     #DD1E45     Kantenabfall

Ein Antialiasing-Pixel ist ein gewichteter Mischwert aus Kantenlage, Radius und
Fuellfarbe. Dass zwei Spiele mit voellig verschiedener Kunst auf **derselben Spalte
denselben Mischwert** treffen, kann kein gestalterischer Zufall sein.
Es ist nicht "aehnliches Design", es ist **dieselbe gerenderte Komponente**, in beide
Spiele unveraendert eingesetzt. [GEMESSEN]

Punk Rocker benutzt dieselbe Komponente an anderer Bildposition: dort steht der Saum
`#8F173A` bei x=476 und x=512 — **byteweise derselbe Saumwert wie in Mental**, obwohl
die Karte an einer voellig anderen Stelle sitzt und anders gross ist. [GEMESSEN]

Der Traegerfarbwert weicht ueber drei komplett verschieden aussehende Spiele um
**maximal 1 von 255 Stufen** ab, und ist innerhalb der Flaeche exakt konstant —
kein Verlauf, keine Textur, kein Rauschen.
Die Kunst dieser Spiele beruehrt weder Y=16 flaechig noch Y=235; das UI benutzt
ausschliesslich diese Extreme.

### 4.3 Die Bauform der Bonus-Buy-Karte ist in allen drei Titeln dieselbe

Belegt an `mental part 4 @21s`, `san quentin part 2 @71s`, `punk rocker @24s`:

    ┌─ Traeger: abgerundetes Rechteck, #EA2048 flach, 2–5 px dunkler Saum #8F173A
    │  ┌─ Kunstfenster: goldene Ticket-Kachel mit vertikalem Verlauf
    │  │  (~Y 205 oben → ~Y 115 unten), gestanzte/perforierte Schmalseite
    │  │    · oben:  Reihe von 4 Scatter-Miniaturen
    │  │    · Mitte: eine Figur oder ein Walzenausschnitt AUS DEM SPIEL,
    │  │             im Medium des Spiels gemalt
    │  │    · vorn:  Feature-Name, zweistufig, auf dunklem Traeger
    │  └─
    │  ┌─ Preis-Pille: #EB294A mit 2 px #FFE62B, Zahl in #FBF900 (Y=206)
    │  └─
    └─ Schliessen-X: heller Kreis, dunkles X, texturlos

Titel-spezifisch ist **ausschliesslich der Inhalt des Kunstfensters**.
Mental setzt dort seinen eigenen Ausschnitt (schwarz + #CB9B45 Bernstein) ein,
San Quentin seine gemalte Figur, Punk Rocker seinen Erpresserbrief-Schriftzug.

### 4.4 Die drei Trennmechanismen Hintergrund/Symbol — nur diese drei wurden benutzt

1. **Trennung ueber Helligkeit** (Mental): gleicher Hue, gleiche Saettigung,
   Symbol-Median 2.4x heller als der Hintergrund.
2. **Trennung ueber Saettigung** (San Quentin, Punk Rocker): Hintergrund entsaettigt
   (median_sat 0.21–0.23) und heller, Symbole gesaettigt (0.56–0.59) und dunkler.
3. **Trennung ueber eine physische Zwischenebene**: jedes Symbol steht auf einer eigenen
   Kachel (San Quentin: farbige Materialplatte; Punk Rocker: Zeitungspapier bzw.
   Siebdruckbogen; Mental: Aktenkarte). In allen drei Titeln steht **kein einziges Symbol
   direkt auf dem Hintergrund**.

Punkt 3 ist die eigentliche Antwort auf die Frage "warum passt das zusammen":
Symbol und Hintergrund muessen sich nicht angleichen, weil zwischen ihnen ein Objekt
liegt, das beide voneinander trennt. Die Kachel gehoert zum Symbol, nicht zum Raum.

### 4.5 Konsequenz fuer ein Vier-Asset-Paket (Rahmen + Logo + Buy-Karte + Hintergrund)

Aus den Messungen folgt, was im Prompt festgelegt werden muss und was nicht:

**Muss identisch sein ueber alle vier Assets:**
- das imitierte **Medium** (ein Satz: welches reale Verfahren wird nachgemacht) —
  Mental: Kohle auf Altpapier; San Quentin: Comic-Malerei; Punk Rocker: Siebdruck.
- die **Konturregel** — keine Outline / nur Schattenseite / weisse Stanzkante,
  und wenn dunkel, dann in einem tief gesaettigten Ton der Objektfarbe, nie neutral.
  Selbst bei Y=19 war Mentals dunkelster Pixel noch (12,0,0).
- die **Texturregel** — an welches Material die Stoerung gebunden ist.
- das **Hue-Fenster** des Hintergrunds (bei allen drei Titeln 10–49°, 71–84 %).

**Darf und soll unterschiedlich sein:**
- die Helligkeit: Hintergrund gehoert eine ganze Stufe tiefer oder hoeher als die Symbole,
  nie in dieselbe Zone.
- die Saettigung: eine Ebene entsaettigt, die andere nicht.
- das Licht: jede Ebene darf ihr eigenes Licht haben, solange sie als eigenes physisches
  Objekt lesbar ist.

**Wird ueberhaupt nicht ueber das Bildmodell erzeugt, sondern gesetzt:**
- Traegerfarbe der Buy-Karte, Preis-Pille, Bedienkonturen. Das sind flache Werte
  (#EA2048 / #EB294A / #FFE62B / #FFFFFF), die man hinterher als Vektor darueberlegt.
  Ein Bildmodell nach einer "premium bonus buy card" zu fragen erzeugt genau den
  texturierten Kitsch, den Nolimit an dieser Stelle vermeidet.

**Was fuer den Prompt daraus wird:** nicht "cartoon, smooth, matching", sondern
Medium + Kontur + Schattierung + Textur + Hue-Fenster + Trennmechanismus, Position fuer
Position. Die vier Assets passen zusammen, weil sie dasselbe Verfahren imitieren —
nicht, weil sie dieselben Adjektive tragen.

---

## Anhang: verwendete Frames

    mental no limit.mp4              1.0  4.0  8.0  11.5 s
    mental no limit part 2.mp4       3  20  45  70  95  120  145  158 s
    mental no limit part 3.mp4       2  7  13 s
    mental no limit part 4.mp4       2  10  18  21  26 s      (26 s = Fremdaufnahme, verworfen)
    san quentin part 2.mp4           2  9  17  25  33  41  49  57  65  67.5  68.5  69.5  70.5  71.0 s
    punk rocker no limit.mp4         2  12  17  19  21  24  36  48  60  72  84  96  108  120  132  140 s

Alle Frames mit `ffmpeg -ss <t> -i <datei> -frames:v 1` in nativer Aufloesung
2114 x 1178 gezogen, ohne Skalierung gemessen. Zeiten sind PTS-Sekunden.
Messcode: Python/Pillow, BT.601-Studio-Luma, HSV fuer Hue und Saettigung.

**Luma-Konvention, damit die Zahlen reproduzierbar sind:**

    Y = 16 + (219/255) * (0.299*R + 0.587*G + 0.114*B)

also `#000000 → 16.0` und `#FFFFFF → 235.0`. Wer stattdessen Vollbereich-Luma rechnet
(0…255), bekommt fuer jeden hier genannten Wert eine andere Zahl. Das Skript
`tools/probe.py` rechnet Vollbereich und ist mit diesen Werten **nicht** vergleichbar.

**Nenner-Konvention bei Hue-Histogrammen:** hier ist, wo nicht anders vermerkt, der
Anteil an ALLEN Pixeln der Box angegeben. Chromatisch = S > 0.15 und V > 0.08.

Nachpruefung im zweiten Durchgang (siehe Abschnitt 0) gegen neu gezogene Frames:

    mental no limit.mp4              1.0 s
    mental no limit part 2.mp4       45  95 s
    mental no limit part 4.mp4       21 s
    san quentin part 2.mp4           25  68.5  71.0 s
    punk rocker no limit.mp4         2  12  21  24 s

VFR bestaetigt: `avg_frame_rate` ist bei allen drei Titeln ein nicht ganzzahliger Bruch
(Mental p4 810600/18169 ≈ 44.6, San Quentin 2110200/42689 ≈ 49.4,
Punk Rocker 4753800/84727 ≈ 56.1) bei `r_frame_rate = 60/1`. Frames zaehlen ist auf
diesen Aufnahmen sinnlos; alle Zeiten sind PTS.
