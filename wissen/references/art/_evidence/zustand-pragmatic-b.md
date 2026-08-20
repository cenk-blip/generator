# Zustandsdesign Pragmatic Play, Teil B

Titel: **The Dog House Megaways 1000**, **Zeus vs Hades Gods of War**, **Sweet Bonanza 1000**,
dazu **Starlight Princess 1000** als vierte Gegenprobe (liegt ebenfalls im Ordner).

Quelle: `C:\Users\noski\Desktop\SLOT REF CORPUS\pragmatic-08-08\`
Alle Aufnahmen sind VFR (r_frame_rate 60/1, avg_frame_rate z.B. 273075/4778 = 57,15).
Jede Zeitangabe ist ein PTS-Wert in Sekunden, keine Framenummer.
Jeder Zustandsvergleich benutzt DIESELBE Boxkoordinate in beiden Zustaenden, aus DERSELBEN
Aufnahme (gleiche Fenstergroesse). Box steht neben jeder Zahl.

Messwerkzeug: `_evidence/tools/probe.py` plus vier neue Helfer im Scratchpad
(`cmp.py` = Boxvergleich mit Modalfarbe und Dunkelviertel, `tl.py` = Zeitreihe ueber PTS,
`stat.py` = Einzelbildboxen, `hue.py` = Hue-Verteilung nur ueber Symbolpixel).
Kennzahlen: Y = BT.601-Luma 0-255. H = Hue in Grad, gemittelt nur ueber Pixel mit S > 25
(unbunte Pixel haben keinen sinnvollen Hue). modeRGB = haeufigste Farbe bei 16er-Quantisierung,
das ist der Flaechenton des Feldes und nicht die Symbole. dk = Mittel des dunkelsten Viertels
(= Hintergrundplatte und Schatten). br = Mittel des hellsten Zehntels (= Lichter).

---

## 0. Die zentrale Antwort: wie viel aendert sich, was bleibt

**Es aendert sich genau eine Ebene: die Kulisse. Alles, was der Spieler bedient oder liest,
bleibt stehen.**

Was Pragmatic in allen vier gemessenen Titeln ANFASST:

| Ebene | Groesse der Aenderung (gemessen) |
|---|---|
| Himmel / Fernhintergrund | Y −69 % bis +11 %, Hue 0 bis 285 Grad Drehung |
| Boden / Nahhintergrund | Y −64 % bis −55 %, Saettigung −42 bis +25 |
| Flaeche hinter den Walzen | Hue-Drehung 4 bis 63 Grad, Y −42 % bis −10 % |
| UI-Leiste links | Kaufknoepfe raus, Freispielzaehler rein |
| neue Ebenen davor | Multiplikatorrahmen, Partikel, Ranken, Zaehler |

Was Pragmatic NICHT anfasst:

| Ebene | Beleg |
|---|---|
| Geometrie des Walzenfensters | in allen vier Titeln pixelgleich, Boxvergleich funktioniert ueberhaupt nur deshalb |
| Rahmen (Zeus) | modeRGB 53,69,89 in Basisspiel UND Freispielen, Ymed 81,0 gegen 80,9 |
| Logo | modeRGB 250,247,25x in beiden Zustaenden (Zeus), Spitzlicht-Y 234,5 gegen 234,6 (Dog House) |
| Symbolfarben | Sweet Bonanza Banane RGB 222,208,13 gegen 223,209,13; Herz 241,13,35 gegen 241,12,35. Zeus Gold H 39,8 gegen 38,5 Grad |

**Die Faustregel, die aus den Zahlen faellt:** aendere die Kulisse um 50 bis 70 Prozent Helligkeit
oder um 40 bis 80 Grad Hue, und lass Rahmen, Logo und Symbole exakt in Ruhe. Die
Wiedererkennung haengt nicht am Hintergrund, sie haengt am Rahmen und an den Symbolen. Sobald
diese beiden stehen, darf hinter ihnen fast alles passieren.

**Dass es EINE Ebene ist und nicht zwei Spiele, sieht man an der Kohaesion:** in Zeus vs Hades
hat derselbe Steinrahmen im Olymp-Modus Hue 209,6 Grad und im Hades-Modus Hue 214,1 Grad —
4,5 Grad Abstand, genau der Streubereich, den `kohaesion.md` fuer eine zusammengehoerige Szene
misst (4 bis 12 Grad ueber acht Assets). Der Rahmen ist EIN Asset mit ZWEI Beleuchtungen, nicht
zwei Assets.

---

## 1. The Dog House Megaways 1000

Aufnahme: `the-dog-house-megaways-1000_aufnahme_intro-freispielwahl-basegame.mov`
2194x1226, 127,41 s. Basisspiel und Freispiele liegen in DERSELBEN Datei, also identisches
Fenster, identische Boxen.

### 1.1 Gefundene Zustaende [GEMESSEN, Zeitstempel = PTS]

| Zustand | PTS-Fenster | Gezogene Frames |
|---|---|---|
| Startbildschirm / Feature-Erklaerung | 0,0 - 17,5 | 1,0 / 5,0 / 10,0 / 15,0 |
| BASISSPIEL | 18 - 61,5 | 30,0 / 45,0 / 58,0 |
| BONUS-INTRO A: Freispielwahl (2 Karten) | 61,8 - 66,5 | 62,0 / 66,0 |
| Ruecksprung Basisspiel (Wahl quittiert) | 66,6 - 69,3 | 67,0 / 68,5 |
| BONUS-INTRO B: Gratulationskarte | 69,4 - 71,2 | 69,5 / 70,5 / 70,9 |
| UEBERGANG: Schwarzframe + Cutscene | 71,46 - 74,00 | 71,50 / 72,10 / 73,30 / 73,95 |
| FREISPIELE | 74,0 - 102 | 78,0 / 82,0 / 98,0 |
| GEWINNPRAESENTATION (Endabrechnung) | 103 - 112 | 105,0 / 110,0 |
| Rueckkehr Basisspiel | 113 - 127 | 115,0 / 120,0 |

### 1.2 Basisspiel gegen Freispiele, gleiche Boxen [GEMESSEN]

A = Mittel aus PTS 30,0 / 45,0 / 58,0 (Basisspiel)
B = Mittel aus PTS 78,0 / 82,0 / 98,0 (Freispiele)

| Box (x,y,w x h) | Groesse | A: RGBmed, Y, S, H | B: RGBmed, Y, S, H | Delta |
|---|---|---|---|---|
| himmel_LO `24,24,200x130` | Himmel links oben | 91,157,248 · Y 146,0 · S 70,1 · H 218,3 | 1,54,115 · Y 45,6 · S 99,0 · H 217,4 | **Y −100,4 (−69 %), H −0,9 Grad, S +28,9** |
| himmel_RO `1950,24,220x110` | Himmel rechts oben | 78,140,249 · Y 127,6 · S 75,0 · H 219,5 | 1,47,110 · Y 41,9 · S 99,2 · H 219,4 | **Y −85,7 (−67 %), H −0,1 Grad, S +24,2** |
| dach_L `130,130,300x55` | Dachschindeln | 94,27,19 · Y 50,6 · H 4,9 | 65,2,22 · Y 24,4 · H 340,3 | Y −52 %, H −24,6 Grad |
| boden_LU `40,985,180x80` | Gras/Weg links unten | 220,195,59 · Y 190,0 · S 73,2 · H 51,0 | 74,74,56 · Y 69,0 · S 31,5 · H 72,5 | **Y −64 %, S −41,7, H +21,5 Grad** |
| boden_RU `1975,975,190x90` | Gras/Zaun rechts unten | 239,192,91 · Y 194,1 · S 61,0 | 98,80,91 · Y 87,9 · S 28,0 | Y −55 %, S −33,0 |
| nachbarhaus_R `2010,380,170x260` | Nachbarhaus rechts | 198,140,140 · Y 146,4 · H 12,7 | 111,97,51 · Y 101,4 · H 41,1 | Y −31 %, H +28,4 Grad (Fensterlicht an) |
| haus_wand_L `300,300,90x700` | Hauswand hinter Walze | 102,50,31 · Y 64,0 · dkH 6,7 | 82,26,90 · Y 51,1 · dkH 296,4 | **dkH −70,3 Grad: Braun wird Violett** |
| rahmen_pfosten_R `1900,400,55x400` | Holzpfosten rechts | 223,135,66 · Y 154,3 | 127,92,63 · Y 97,9 | Y −37 % |
| rahmen_balken_O `700,232,300x26` | Holzbalken oben | 227,135,59 · Y 154,1 · H 26,6 | 169,62,71 · Y 96,9 · H 359,6 | Y −37 %, H −27 Grad |
| walzenfenster `300,270,1580x760` | ganzes Walzenfenster | dkRGB 82,29,27 · dkY 45,1 · dkH 2,4 | dkRGB 69,20,67 · dkY 40,2 · dkH 299,7 | **dkH −62,7 Grad, dkY nur −11 %** |
| walzen_oberkante `420,272,1400x40` | Oberkante Feld | dkRGB 80,29,27 · dkH 0,3 · dkY 44,6 | dkRGB 79,12,41 · dkH 327,4 · dkY 35,8 | dkH −32,9 Grad, dkY −20 % |
| logo `640,10,760x240` | Spiellogo | brY **234,5** | brY **234,6** | **Spitzlicht identisch** |
| megaways_feld `1700,20,300x120` | Megaways-Zaehler | Y 81,0 · S 78,0 | Y 48,2 · S 88,5 | Y −41 %, S +10,5 |

**Lesart.**
- Der Himmel ist NICHT neu gezeichnet, er ist neu belichtet. Der Hue steht auf 218-219 Grad in
  beiden Zustaenden (Abweichung 0,1 bis 0,9 Grad, das ist Messrauschen). Nur Y faellt um zwei
  Drittel und S steigt an die Klemmgrenze (99 von 100). Tag wird Nacht ueber Wert und
  Saettigung, nicht ueber Farbton.
- Die Hauswand hinter den Walzen ist der einzige Teil, der wirklich UMGEFAERBT wird:
  dunkelster Ton dreht von 6,7 Grad (Rotbraun) auf 296,4 Grad (Violett), also −70 Grad. Damit
  hat das Walzenfeld eine andere Farbfamilie als im Basisspiel, ohne dass ein einziges Symbol
  angefasst wurde.
- Der Boden verliert Saettigung (73,2 → 31,5) waehrend der Himmel Saettigung gewinnt
  (70,1 → 99,0). Das ist ein bewusster Gegenlauf: nachts ist der Himmel die Farbquelle und der
  Boden nur noch Silhouette.
- Das Logo bleibt dieselbe Datei. Y des hellsten Zehntels 234,5 gegen 234,6. Kein Nachtfilter
  darueber. Das ist der Wiedererkennungsanker.

### 1.3 Zusaetzliche Ebenen in den Freispielen [BEOBACHTET, Frames 78,0 / 82,0 / 98,0]

- Links verschwinden BEIDE Basisspiel-Knoepfe und werden durch EINE Tafel ersetzt:
  - Basisspiel: `FEATURE KAUFEN` (rot facettiert, goldener Knochen als Zierstueck oben,
    Unterzeile `3 OPTIONEN`), Box rund `30,370,250x230`; darunter `SPEZIAL-EINSAETZE`
    (blauviolett, blauer Knochen, `3 OPTIONEN` plus Schiebeschalter), Box rund `30,655,250x240`.
  - Freispiele: eine rote Tafel `5 VERBLEIBENDE FREE SPINS`, Box rund `0,520,225x220`.
  Die Freispieltafel benutzt **dieselbe rote Facettentextur und denselben goldenen Knochen**
  wie der Kaufknopf des Basisspiels. Ein Asset, zwei Beschriftungen.
- Ranken mit rosa Blueten wachsen an beiden Rahmenpfosten hoch (im Basisspiel nur gruene
  Blaetter ohne Bluete).
- Gluehwuermchen/Funken als Partikel im Walzenfeld.
- Multiplikatoren als goldene Hundehuetten-Symbole mit `2X`/`3X`-Schild und Kettenrahmen im
  Feld. Diese Rahmen existieren im Basisspiel nicht.
- Die Fenster der Nachbarhaeuser und die Laterne leuchten (Box `2010,380,170x260`: Hue springt
  von 12,7 auf 41,1 Grad = warmes Lampenlicht gegen kaltes Umgebungslicht).
- Der Megaways-Zaehler oben rechts laeuft in den Freispielen bis 144 statt 60 im gezeigten
  Basisspiel-Frame; das Feld selbst ist dasselbe Asset, nur 41 % dunkler.

### 1.4 Der Uebergang, in Millisekunden [GEMESSEN, Abtastung 50 ms, Ganzbild-Y]

| PTS | Y mean | Was zu sehen ist |
|---|---|---|
| 70,90 | 108,9 | Gratulationskarte "IHR GEWINN 7 FREE SPINS" steht |
| 71,10 | 95,2 | Karte leer, Holztafel schliesst |
| 71,30 - 71,45 | 105,8 - 105,9 | Basisspiel wieder frei sichtbar, stabil |
| **71,50** | **22,7** | **Schwarzframe (−79 % gegen 71,45)** |
| 71,55 | 133,5 | Wolkenblende oeffnet, Cutscene sichtbar |
| 71,65 | 160,0 | Blende fast offen |
| 71,70 - 73,65 | 163 - 173 | **Cutscene laeuft** (S mean 36-45, H 55-88 Grad, gruen-gelb) |
| 73,70 | 134,4 | Abblende beginnt |
| 73,75 | 93,3 | |
| 73,80 | 66,9 | Hue bereits 347,6 = Freispielszene liegt dahinter |
| 73,85 | 52,3 | |
| 73,90 | 32,7 | |
| **73,95** | **21,9** | **dunkelster Punkt** |
| 74,00 | 81,1 | Freispiele sichtbar |
| 74,10 | 84,9 | eingeschwungen, ab hier konstant |

- Letzter Basisspielframe 71,45 → erster Freispielframe 74,00 = **2550 ms Gesamtuebergang**.
- Der Eintritt ist ein **harter Schnitt ueber einen einzigen Schwarzframe** (etwa 50-80 ms).
  Kein Ausblenden. 71,45 hell, 71,50 schwarz, 71,55 schon Cutscene.
- Der Austritt ist eine **Abblende ueber 250 ms** (73,70 Y 134 → 73,95 Y 22) und dann ein
  harter Schnitt auf die Freispiele. Asymmetrisch zum Eintritt, mit Absicht: rein wird
  geschnitten (Ueberraschung), raus wird geblendet (Beruhigung).
- Cutscene-Dauer sichtbar 71,55 - 73,75 = **2200 ms**.
- Die Himmelsbox `24,24,200x130` liefert von 74,10 bis 74,90 exakt denselben Mittelwert
  12,53,110 ueber fuenf Abtastungen. Der Freispielhintergrund ist eine **statische Platte**,
  keine animierte Schleife (die Animation steckt nur in den Partikeln und den Ranken).

### 1.5 Die Cutscene selbst [BEOBACHTET, Frames 71,70 - 73,65]

Vollbild-Illustration: vier Hunde (Beagle, Mops, Rottweiler, Yorkshire mit rosa Schleife)
rennen von rechts nach links durch einen Waldstreifen. Maskiert wird sie durch eine
**wolkenfoermige Irisblende**, nicht durch ein Rechteck: bei 71,70 ist nur eine
Wolkenkontur offen, bei 71,90 das Vollbild. Palette der Cutscene: Y mean 163-173, S mean 36-45,
H 55-88 Grad. Das ist eine deutlich hellere und deutlich UNGESAETTIGTERE Palette als das
Basisspiel (Y 106, S 69) und als die Freispiele (Y 85, S 68). Der Zwischenzustand ist also
farbig zurueckgenommen, damit der Sprung von Tag nach Nacht nicht als Farbknall gelesen wird,
sondern als Ortswechsel.

---

## 2. Zeus vs Hades Gods of War

Zwei Achsen von Zustandsdesign in einem Spiel:
**(a)** Moduswahl OLYMP gegen HADES vor dem ersten Spin, **(b)** Basisspiel gegen Freispiele
innerhalb eines Modus. (a) ist die grosse Aenderung, (b) die kleine.

Aufnahmen (alle 2186x1238, damit boxgleich):
`zeus-vs-hades_aufnahme_intro-volatilitaetswahl-olymp-basegame.mov` (40,36 s) = Olymp,
`zeus-vs-hades_aufnahme_hades-bonuskauf-freispiele-nice-sensational.mov` (130,43 s) = Hades.
(Die Dateien `olymp-freispiele.mov` und `super-bonuskauf-freispiele.mov` liegen in 2120x1182
und in einem anderen Seitenverhaeltnis (1,794 gegen 1,766) vor; sie sind deshalb NICHT
boxvergleichbar und nur als Beobachtung verwendet.)

### 2.1 Gefundene Zustaende [GEMESSEN]

| Zustand | Datei | PTS-Fenster | Frames |
|---|---|---|---|
| Moduswahl (Splitscreen Zeus / Hades) | intro-volatilitaetswahl | 0 - 2,5 | 1,0 |
| BASISSPIEL Olymp | intro-volatilitaetswahl | 3 - 40 | 10,0 / 25,0 / 37,0 |
| Kaufmenue (2 Karten) | hades-bonuskauf | 1,8 - 3,6 | 2,0 / 3,0 |
| Kaufbestaetigung (X / Haken) | hades-bonuskauf | 3,8 - 5,5 | 4,0 / 5,0 |
| BASISSPIEL Hades (Ausloesespin) | hades-bonuskauf | 6 - 10,9 | 8,0 / 9,5 / 10,5 |
| UEBERGANG: Feuersaeule | hades-bonuskauf | 10,9 - 12,2 | 11,0 / 11,6 / 12,0 / 12,2 |
| BONUS-INTRO: Silberplakette "10 FREE SPINS" | hades-bonuskauf | 12,6 - 14,0 | 12,8 / 13,5 |
| FREISPIELE Hades | hades-bonuskauf | 14,4 - 119 | 18,0 / 30,0 / 105,0 |
| GEWINNPRAESENTATION NICE / SUPERB / SENSATIONAL / MEGA | hades-bonuskauf | mehrfach | 40,0 / 60,0 / 90,0 / 115,0 |
| Endabrechnung "GRATULATION $872,00 MIT 10 FREE SPINS" | hades-bonuskauf | 119 - 123 | 120,0 |

### 2.2 Achse (a): OLYMP gegen HADES, gleiche Boxen [GEMESSEN]

A = Olymp, PTS 10,0 / 25,0 / 37,0. B = Hades, PTS 8,0 / 9,5 / 10,5.

| Box | A Olymp | B Hades | Delta |
|---|---|---|---|
| rahmen_saeule_L `430,300,40x600` | modeRGB 122,166,200 · Y 133,5 · S 49,8 · dkH 209,6 | modeRGB 53,69,89 · Y 81,0 · S 38,0 · dkH 214,1 | **Y −39 %, S −11,8, H nur +4,5 Grad** |
| rahmen_balken_O `700,60,400x40` | Y 126,5 · H 209,3 | Y 75,0 · H 223,0 | Y −41 %, H +13,7 Grad |
| walzenfeld `500,120,1150x900` | modeRGB 21,33,105 · Ymed 53,4 · dkH 235,0 | modeRGB 50,10,97 · Ymed 51,3 · dkH 275,0 | **Y praktisch gleich (−4 %), dkH +40 Grad** |
| hg_R_mitte `1900,700,240x300` | modeRGB 49,114,155 · Y 112,7 · H 202,4 | modeRGB 151,17,9 · Y 76,3 · H 3,0 | **H +160 Grad (Cyan → Rot), Y −32 %** |
| hg_RO `1900,20,240x120` | modeRGB 22,46,92 · H 215,5 | modeRGB 214,39,39 · H 2,2 | **H +147 Grad** |
| hg_L_unten `20,850,200x250` | modeRGB 45,113,166 · Y 91,1 · H 211,1 | modeRGB 184,31,10 · Y 70,1 · H 357,9 | H +147 Grad, Y −23 % |
| logo `1740,180,420x180` | modeRGB **250,247,252** (4,0 % Flaeche) | modeRGB **250,247,253** (4,0 % Flaeche) | **identisch** |
| kaufen_plakette `30,110,380x90` | Y 66,4 · S 87,8 | Y 43,7 · S 97,8 | Y −34 % |

**Das ist die interessanteste Zahl im ganzen Bericht:** der Steinrahmen um die Walzen hat in
beiden Modi denselben Hue (209,6 gegen 214,1 Grad, Abstand 4,5 Grad — genau die Streuung, die
`kohaesion.md` fuer eine zusammengehoerige Szene misst). Er ist nur um 39 % abgedunkelt und
etwas entsaettigt. Pragmatic baut also NICHT zwei Rahmen, sondern EINEN Rahmen und zwei
Beleuchtungen. Der komplette Modusunterschied faellt auf den Hintergrund (Hue-Drehung 147 bis
160 Grad, Cyan-Marmor gegen Rot-Lava) und auf das Walzenfeld (nur 40 Grad Drehung, Blau 235
nach Violett 275, bei GLEICHER Helligkeit).

### 2.3 Achse (b): Basisspiel Hades gegen Freispiele Hades, gleiche Boxen [GEMESSEN]

A = PTS 8,0 / 9,5 / 10,5. B = PTS 18,0 / 30,0 / 105,0.

| Box | A Basisspiel | B Freispiele | Delta |
|---|---|---|---|
| rahmen_saeule_L `430,300,40x600` | modeRGB 53,69,89 · Ymed 81,0 · dkH 214,1 | modeRGB 53,69,89 · Ymed 80,9 · dkH 213,6 | **null. Rahmen ist unveraendert.** |
| rahmen_balken_O `700,60,400x40` | modeRGB 54,68,89 · Y 75,0 | modeRGB 53,69,90 · Y 81,5 | Modalfarbe gleich, Y +9 % (Streulicht) |
| walzenfeld `500,120,1150x900` | modeRGB 50,10,97 · Ymed 51,3 · dkH 275,0 | modeRGB 39,4,82 · Ymed 46,0 · dkH 270,4 | **Y −10 %, H −4,6 Grad. Feld wird nur nachgedunkelt.** |
| hg_RO `1900,20,240x120` | modeRGB 214,39,39 · H 2,2 · Y 61,5 | modeRGB 38,1,97 · H 285,0 · Y 49,3 | **H +283 Grad: Rot → Violett** |
| hg_R_mitte `1900,700,240x300` | Y 76,3 · Yp95 137,0 · H 3,0 | Y 86,1 · Yp95 162,3 · H 350,9 | **Y +13 %, Yp95 +18 %** |
| hg_L_unten `20,850,200x250` | Y 70,1 · Yp95 132,9 | Y 102,8 · Yp95 207,4 | **Y +47 %, Yp95 +56 %** |
| hg_L_oben `20,20,200x120` | modeRGB 36,2,7 · H 356,7 | modeRGB 22,0,61 · H 265,5 | **H +269 Grad** |
| logo `1740,180,420x180` | modeRGB 250,247,253 | modeRGB 250,247,252 | identisch |

**Lesart.** In Zeus vs Hades wird zum Freispiel NICHTS am Spielbrett angefasst: Rahmen bit-gleich,
Feld nur 10 % dunkler, Symbole gleich. Die gesamte Aenderung liegt im Hintergrund, und sie
laeuft in die GEGENRICHTUNG zu Dog House: der Hintergrund wird HELLER (+47 % links, +13 %
rechts, Spitzlichter +56 %) und bekommt eine zweite Farbfamilie dazu (Violett 265-285 Grad neben
dem bestehenden Rot 350-358 Grad). Ausserdem faellt die linke UI-Leiste
(`VOLATILITAET WAEHLEN` mit den beiden Modusmuenzen, Box ca. `15,109,377x675`) weg und gibt eine
Landschaft frei, die im Basisspiel verdeckt war: Obsidiansaeulen, Lavafluss, Treppe.
Das ist ein billiger und sehr wirksamer Trick — der Bonus fuehlt sich weiter an, weil das
Bildfenster auf denselben Pixeln mehr Welt zeigt.

### 2.4 Der Uebergang, in Millisekunden [GEMESSEN, Abtastung 200 ms, Ganzbild-Y]

| PTS | Y mean | RGB mean | Was passiert |
|---|---|---|---|
| 10,60 - 10,80 | 63,4 / 63,5 | 114,41,45 | Basisspiel, Walzen stehen |
| 11,00 | 125,8 | 194,107,39 | **Feuersaeule bricht von unten durch, +98 % in 200 ms** |
| 11,20 | 139,6 | 219,116,48 | |
| 11,40 | 162,3 | 233,145,59 | |
| 11,60 | 167,2 | 235,155,48 | |
| 11,80 | 164,6 | 229,153,48 | |
| **12,00** | **191,5** | **225,201,51** | **Spitze: Vollbild-Gelbweiss, Y ist 3,0-fach Basisspiel** |
| 12,20 | 68,9 | 108,55,36 | Zusammenbruch in 200 ms |
| 12,40 | 78,4 | 123,65,27 | Restfeuer |
| 12,60 | 65,0 | 101,51,37 | Silberplakette faehrt hoch |
| 12,80 - 13,50 | 49,8 - 53,3 | 82,40,42 | "GRATULATION / IHR GEWINN / 10 FREE SPINS" |
| 14,00 | 42,5 | 64,31,40 | Plakette schliesst, Szene am dunkelsten |
| 14,50 | 46,9 | 78,32,39 | Freispiele beginnen |
| 15,00 - 16,00 | 68,9 / 73,9 | 115,46,58 | eingeschwungen |

- Feuerphase 10,85 - 12,20 = **1350 ms**, davon 1000 ms Anstieg und 200 ms Abfall. Die Kurve
  ist stark asymmetrisch (langsam laden, schnell entladen).
- Gesamt Basisspiel → laufende Freispiele: 10,85 → 14,50 = **3650 ms**, davon 1900 ms
  Plakettenkarte.
- Hintergrundbox rechts `1900,700,240x300` waehrend der Feuersaeule: Y 82,0 (11,00) → 208,2
  (12,00) → 42,0 (12,60). Der Hintergrund wird also **erst um 154 % ueberbelichtet und dann
  unter den Ausgangswert gedrueckt**, bevor die Freispielplatte einblendet. Dieses
  Ueberschwingen nach unten (42,0 gegen 80,2 im Basisspiel) macht das anschliessende Aufhellen
  auf 96,1 (PTS 15,00) als Aufgehen lesbar.
- Anders als bei Dog House gibt es KEINEN Schwarzframe. Pragmatic verdeckt den Wechsel hier mit
  Ueberhelligkeit statt mit Dunkelheit — passend zur Feuerwelt.

---

## 3. Sweet Bonanza 1000

Aufnahme: `sweet-bonanza-1000_aufnahme_bonuskauf-freispiele.mov`, 2194x1242, 133,06 s.
Basisspiel und Freispiele in derselben Datei.

### 3.1 Gefundene Zustaende [GEMESSEN]

| Zustand | PTS-Fenster | Frames |
|---|---|---|
| BASISSPIEL (mit Kaufleiste links) | 0 - 16,7 | 3,0 / 8,0 / 15,0 |
| UEBERGANG: Lutscher-Vollbildwischer | 16,72 - 17,90 | 16,80 / 17,30 / 17,80 |
| FREISPIELE, Kulisse steht bereits | 17,90 - 18,9 | 18,0 |
| BONUS-INTRO: Karte "IHR GEWINN 10 FREE SPINS" | 18,9 - 22,6 | 19,5 / 21,0 |
| FREISPIELE | 22,8 - 128 | 28,0 / 40,0 / 70,0 |
| GEWINNPRAESENTATION NICE / SENSATIONAL | 48-56 / 84-127 | 50,0 / 90,0 / 120,0 |
| Endabrechnung "GRATULATION $244,20 MIT 10 FREE SPINS" | 128 - 133 | 130,0 |

Bemerkenswert: der Wischer laeuft VOR der Gratulationskarte. Der Spieler sieht erst die neue
Welt, dann die Zahl. Bei Dog House ist es umgekehrt (Karte, dann Cutscene, dann Welt).

### 3.2 Basisspiel gegen Freispiele, gleiche Boxen [GEMESSEN]

A = PTS 3,0 / 8,0 / 15,0. B = PTS 28,0 / 40,0 / 70,0.

| Box | A Basisspiel | B Freispiele | Delta |
|---|---|---|---|
| himmel_LO `30,40,200x120` | modeRGB 0,122,229 · Y 108,0 · S 99,6 · H 204,5 | modeRGB 92,20,231 · Y 84,6 · S 55,7 · H 257,2 | **H +52,7 Grad, Y −22 %, S −43,9** |
| himmel_RO `1750,40,200x120` | modeRGB 0,123,231 · Y 106,4 · H 207,6 | modeRGB 93,21,231 · Y 68,2 · H 247,6 | **H +40,0 Grad, Y −36 %** |
| eistuete_L `40,380,150x220` | RGBmed 250,201,115 · Y 197,0 · H 36,9 | RGBmed 148,125,205 · Y 137,6 · H 256,4 | **H +219,5 Grad, Y −30 %** |
| landschaft_LU `30,900,200x150` | modeRGB 246,249,226 · Y 204,9 · H 16,8 | modeRGB 225,249,253 · Y 213,4 · H 221,7 | **Y +4 % (heller!), H +204,9 Grad** |
| landschaft_RU `1800,900,180x150` | modeRGB 252,216,249 · Y 200,2 · S 34,5 | modeRGB 176,101,253 · Y 142,1 · S 59,7 | Y −29 %, S +25,2 |
| walzenfeld `560,200,1300x820` | modeRGB 197,215,227 (2,5 %) · Ymed 176,9 · S 51,1 | modeRGB 170,98,253 (13,6 %) · Ymed 101,8 · S 76,2 | **Y −42 %, S +25,1, Modalanteil ver-5-facht** |
| rahmen_U `700,1046,900x22` | modeRGB 252,217,200 · Y 228,8 · S 15,6 · H 322,9 | modeRGB 179,103,253 · Y 134,8 · S 61,8 · H 269,9 | **Y −41 %, S +46,2, H −53 Grad** |

**Lesart.**
- Sweet Bonanza dreht den Farbton weiter als Dog House (+40 bis +53 Grad am Himmel gegen
  0,1 Grad bei Dog House) und dunkelt dafuer viel weniger ab (−22 bis −36 % gegen −67 bis −69 %).
  Zwei verschiedene Rezepte fuer dieselbe Aufgabe: Dog House macht Nacht, Sweet Bonanza macht
  eine andere Welt bei gleicher Tageszeit.
- Der Himmelsmittelwert geht von 50,150,222 nach 128,80,227. Blau bleibt praktisch stehen
  (+5), Rot steigt um 78, Gruen faellt um 70. Die Drehung ist also ein reiner Rot-Gruen-Tausch
  bei festgehaltenem Blaukanal. Das ist ein direkt nachbaubares Rezept.
- Die hellen Zuckerfelsen links unten werden NICHT dunkler (Y 204,9 → 213,4), sie kippen nur von
  warmweiss (H 16,8) nach kaltweiss (H 221,7). Pragmatic haelt die Wertestruktur der Landschaft
  fest und faerbt nur. Deshalb erkennt man die Kulisse sofort wieder.
- Das Walzenfeld ist der groesste Einzelunterschied: im Basisspiel eine fast weisse,
  halbtransparente Platte (modeRGB 197,215,227, nur 2,5 % Flaechenanteil = kein flacher Ton,
  sondern ein Verlauf), in den Freispielen eine gesaettigte Violettplatte (170,98,253, 13,6 %
  Flaechenanteil = flach und einheitlich). Der Kontrast der Symbole gegen das Feld kehrt sich
  damit um: hell-auf-hell wird zu hell-auf-dunkel.
- Die Zuckerstangen-Umrandung des Feldes wechselt von orange-weiss gestrichelt (Y 228,8, S 15,6)
  auf rot-weiss gestrichelt (Y 134,8, S 61,8). Gleiche Form, andere Farbe.

### 3.3 Der Uebergang, in Millisekunden [GEMESSEN, Abtastung 100 ms]

| PTS | Y mean (Ganzbild) | H (S>25) | Was passiert |
|---|---|---|---|
| 16,60 - 16,70 | 147,4 / 146,1 | 285 / 293 | Basisspiel |
| **16,80** | **137,8** | **339,7** | Lutscher decken das Bild, Hue springt 47 Grad |
| 16,90 - 17,70 | 136 - 138 | 345 - 347 | **Vollflaechige Lutscherwand, Y konstant** |
| 17,80 | 127,1 | 309,4 | Wand loest sich auf |
| 17,90 | 114,9 | 258,0 | Freispielkulisse sichtbar |
| 18,00 - 18,30 | 113 - 115 | 258 | eingeschwungen |

- Deckphase 16,80 - 17,75 = **950 ms**. Gesamt 16,72 - 17,90 = **1180 ms**.
- **Die Helligkeit bleibt waehrend des ganzen Wischers stehen.** Y mean 146 → 137 → 115.
  Yp95 steht bei 236-245 durchgehend. Kein Blitz, kein Schwarzframe. Pragmatic wechselt hier
  ueber TEXTUR (hunderte rot-weisse Lutscherspiralen als Vollbildmuster), nicht ueber Licht.
- Der Wischer ist zugleich Markeninhalt: der Lutscher ist das hoechste Symbol des Spiels. Der
  Uebergang zeigt also 950 ms lang nur das teuerste Symbol, formatfuellend.

---

---

## 4. Starlight Princess 1000 als vierte Gegenprobe

Aufnahme `starlight-princess-1000_aufnahme_bonuskauf-freispiele.mov`, 2174x1254, 139,29 s.
A = PTS 2,0 / 6,0 / 10,0 (Basisspiel). B = PTS 30,0 / 55,0 / 110,0 (Freispiele).
(PTS 6,0 zeigt das Feld leer, weil die Walzen drehen — deshalb ist der Feldwert dort sauber.)

| Box | A Basisspiel | B Freispiele | Delta |
|---|---|---|---|
| himmel_RO `1750,30,180x90` | modeRGB 8,68,138 · Ymed 61,5 · H 211,1 | modeRGB 92,42,118 · Ymed 68,2 · H 286,3 | **H +75,2 Grad, Y +11 %** |
| boden_LU `40,1080,180x90` | modeRGB 168,205,234 · Y 190,8 · H 206,2 | modeRGB 103,71,151 · Y 85,1 · H 263,2 | H +57 Grad, Y −55 % |
| walzenfeld `500,220,1250x700` | modeRGB 0,57,136 · Ymed 53,2 · dkH 218,9 | modeRGB 88,0,136 · Ymed 44,4 · dkH 279,7 | **H +60,8 Grad, Y −17 %** |
| rahmen_gold_O `500,120,1000x35` | dkH 14,2 · Ymed 103,7 | dkH 3,1 · Ymed 130,4 | Gold bleibt Gold, Y +26 % |
| figur_prinzessin `1930,500,200x500` | modeRGB **251,241,234** · Smed 37,0 · H 21,8 | modeRGB **251,242,234** · Smed 56,6 · H 352,2 | **Weiss identisch, Mitteltoene +19,6 Saettigung** |

Bestaetigt das Muster ein viertes Mal: der Rahmen bleibt Gold, das Weiss im Kleid der Figur ist
auf einen Wert genau dasselbe (251,241,234 gegen 251,242,234), und der Wechsel laeuft ueber
Himmel (+75 Grad), Boden (−55 % Y) und Feld (+61 Grad).
**Neu gegenueber den anderen drei:** hier wird die FIGUR mit umgezogen. Die Prinzessin
bekommt in den Freispielen Fluegel und ein anderes Kostuem, ihre Mitteltoene drehen von H 21,8
(warm) nach H 352,2 (magenta) und gewinnen 19,6 Punkte Saettigung, waehrend ihre Lichter
unveraendert bleiben. Das ist derselbe Trick wie beim Himmel, nur auf einem Charakter.

---

## 5. Verschiebt sich die Symbolpalette? [GEMESSEN]

Verfahren: im Walzenfenster alle Pixel einer Farbfamilie (Hue-Fenster) mit S > 40 und V > 40
sammeln und Median von H, S, V, RGB bilden. Damit wird die Feldflaeche ausgeschlossen und nur
Symbolzeichnung gemessen.

| Titel · Symbol | Basisspiel | Freispiele | Delta |
|---|---|---|---|
| Sweet Bonanza · Banane (H 40-70) | H 56,5 · S 94,1 · RGB 222,208,13 | H 56,5 · S 94,0 · RGB 223,209,13 | **1 von 255 in einem Kanal** |
| Sweet Bonanza · Herz (H 330-20) | H 353,1 · S 93,6 · RGB 241,13,35 | H 353,0 · S 94,0 · RGB 241,12,35 | **1 von 255** |
| Zeus · Gold (H 30-60) | H 39,8 · S 85,1 · Y 174,1 | H 38,5 · S 85,1 · Y 168,6 | H −1,3 Grad, Y −3 % |
| Zeus · Blau (H 190-240) | H 216,5 · S 95,5 | H 211,9 · S 94,1 | H −4,6 Grad |
| Zeus · Magenta (H 280-330) | H 313,6 · S 100,0 | H 314,8 · S 98,2 | H +1,2 Grad |
| Dog House · Gelb (H 30-60) | H 39,1 · S 69,0 · Y 191,1 | H 41,1 · S 69,4 · Y 181,3 | H +2,0 Grad, **Y −5 %** |
| Dog House · Violett (H 270-325) | H 285,7 · S 64,3 · Y 145,7 | H 290,2 · S 69,2 · Y 112,2 | H +4,5 Grad, **Y −23 %** |

**Antwort: nein.** Der Hue der Symbole bewegt sich um 1 bis 5 Grad, das ist unterhalb der
Kohaesionsschwelle von `kohaesion.md`. Die Saettigung bewegt sich um 0 bis 5 Punkte.
Sweet Bonanza und Zeus liefern die Symbole bitgleich.

Der einzige Titel, der die Symbole ueberhaupt anfasst, ist Dog House Megaways, und auch dort
nur ueber den WERT, nicht ueber die Farbe: die Symbole verlieren 5 bis 23 % Luma. Das ist ein
globaler Multiplikator, der die Symbole in die Nachtszene einbindet, keine Umfaerbung.
Praktisch: eine Multiply-Ebene mit 0,8 bis 0,95 ueber den Symbolen reicht.

Gegenprobe ueber die ganze Hue-Verteilung im Walzenfenster (12 Bins zu 30 Grad, nur Pixel mit
S > 50 und V > 60):
- Zeus, Box `520,140,1100x860`: Summe der Absolutdifferenzen zwischen Basisspiel und
  Freispielen **8,4 Prozentpunkte** ueber alle 12 Bins. Praktisch identisch.
- Dog House, Box `420,290,1400x720`: **31,3 Prozentpunkte**, davon +13,8 allein im Bin
  30-60 Grad. Das sind die goldenen Multiplikatorrahmen, die in den Freispielen dazukommen —
  also eine zusaetzliche Ebene, keine verschobene Palette.
- Sweet Bonanza: das Verfahren ist hier NICHT gueltig, weil die Freispiel-Feldplatte selbst
  gesaettigt ist (modeRGB 170,98,253, S rund 61) und damit durch den Filter faellt. Deshalb
  oben die Einzelsymbolmessung.

---

## 6. Kaufmenues

Vier Menues gemessen. Alle vier folgen demselben Bauplan, unterscheiden sich aber in Ort,
Anzahl und Farbstrategie.

### 6.1 Der gemeinsame Bauplan

1. **Szene abdunkeln, Farbton nicht anfassen.** Dog House, Box `24,24,200x130` (Himmel):
   Ymed 146,0 ohne Menue gegen 34,5 mit offenem Menue = **Faktor 0,236, also −76 %**. Hue
   218,3 gegen 218,3 Grad, also **null Drehung**. Auch `1950,24,220x110`: 127,5 → 30,1
   (−76 %), H 219,5 → 219,4. Und `1975,975,190x90` (Boden): 194,2 → 43,7 (−77 %),
   H 54,2 → 54,1. Das ist eine schwarze Deckflaeche mit rund 76 % Deckkraft, kein Farbfilter.
   Nebenwirkung, die man mitmessen kann: Ystd faellt von 34,7 auf 7,5, die Szene wird flach.
2. **Ein Traeger in der Spielsprache**, nicht ein Systemdialog: Dog House ein rot facettiertes
   Paneel mit Goldrand und einem goldenen KNOCHEN als Zierstueck oben mittig; Zeus zwei
   haengende Schriftrollen an Goldstangen; Sweet Bonanza drei gestapelte Bonbontafeln;
   Dog House Spezialwette ein violettes Holzpaneel mit blauem Knochen und Cyan-Glimmrand.
3. **Preis in einer eigenen Kapsel**, immer mit demselben Asset ueber alle Stufen. Zeus:
   Preispille links modeRGB **114,253,39**, rechts **114,252,38** — dasselbe Gruen fuer
   300 $ und 600 $. Der Preis ist NICHT der Traeger der Rangordnung.
4. **Eine Zeile Klartext pro Option**, die sagt, was man kauft. Die Zeile wird laenger, je
   teurer die Stufe.
5. **Basiseinsatz-Stepper unter den Karten** (Minus, Feld, Plus). Immer unten mittig,
   beschriftet `BASISEINSATZ` (Dog House) bzw. `GESAMTEINSATZ` (Zeus).
6. **Schliessen-Kreuz.** Dog House rotes X oben rechts im Paneel; Zeus ein grosser roter
   X-Knopf unten mittig zwischen den beiden Rollen. Immer rot, immer ohne Text.
7. **Zweiter Klick als Bestaetigung, in einem kleineren Dialog.** Dog House PTS 3,6 - 4,2:
   `BESTAETIGEN & KAUFEN` mit der gewaehlten Karte verkleinert wiederholt, darunter
   `ABBRECHEN` (grau umrandet) und ein gruener Haken. Zeus PTS 4,0 - 5,5: ein Kasten
   `FREE SPINS KAUFEN / $300,00` mit rotem X links und gruenem Haken rechts.
   Abbrechen ist immer links und farblos, Bestaetigen immer rechts und gruen.

### 6.2 The Dog House Megaways 1000 — ZWEI Menues, sechs Einstiege

**Menue A: FEATURE KAUFEN** (`the-dog-house-megaways-1000_aufnahme_freispiele-lang.mov`,
PTS 2,4 - 3,4). Drei Karten nebeneinander, gleiche Hoehe, gleiche Breite:

| Karte | Preis bei 2,00 $ Einsatz | Vielfaches | Zeile darunter |
|---|---|---|---|
| FREE SPINS | 200,00 $ | **100x** | STANDARD FREE SPINS |
| SUPER FREE SPINS 1 | 1.000,00 $ | **500x** | SUPER BONUS FREE SPINS ODER ALL SUPER BONUS FREE SPINS ZUFAELLIG |
| SUPER FREE SPINS 2 | 5.000,00 $ | **2500x** | EIN STICKY ODER ZUFAELLIGES WILD MIT MINIMUM 25x MULTIPLIKATOR GARANTIERT |

Preisleiter 1 : 5 : 25. Bestaetigt durch Spielregeln Seite 4/8
(`spielregeln_04_spezialeinsaetze-bonuskauf-drei-stufen.png`).

Farbstaffelung der Kartenfuellung, gemessen an Frame PTS 2,8:

| Karte | Box | modeRGB | Hue | Ymed |
|---|---|---|---|---|
| 1 FREE SPINS | `175,500,85x130` | 232,37,1 | **11,4** | 88,7 |
| 2 SUPER FS 1 | `790,500,60x130` | 250,135,2 | **26,5** | 151,2 |
| 3 SUPER FS 2 | `1440,500,70x130` | 251,183,3 | **42,3** | 184,8 |

**Das ist eine gleichmaessige Hue-Rampe von +15,1 und +15,8 Grad Richtung Gelb, bei
+70 % und +22 % Luma.** Dieselbe Rampe, die `kohaesion.md` fuer die Symbolhierarchie misst
(+17 bis +40 Grad Richtung Gelb), wird hier fuer die Preisstufen wiederverwendet.
Rot-Orange = billig, Orange = mittel, Goldgelb = teuer.

Zweite Staffelung, unabhaengig von der Farbe: **Nietenzahl**. Karte 1 hat keine Nieten,
Karte 2 zwei Pfotenabdruck-Nieten (oben links und rechts), Karte 3 vier (alle Ecken).
Dritte Staffelung: **Randfarbe** — Karte 1 silberblau (modeRGB 171,196,244), Karte 2
lachsrot, Karte 3 gold (251,202,12).
Panelfuellung dahinter: modeRGB 170,23,22, Ymed 72,1 — also dunkler als jede der drei Karten,
damit alle drei aus dem Paneel heraustreten.

**Menue B: SPEZIALWETTE WAEHLEN** (`..._spezialwette-bonus-freispiele-cutscene.mov`, PTS 74,0).
Drei Karten, aber das sind Einsatzmodi, keine Kaeufe:

| Karte | Preis | Einsatz-Multiplikator (Regeln S. 4/8) | Wirkung |
|---|---|---|---|
| ANTE-EINSATZ | 6,00 $ | 60x statt 20x | 10x hoehere Chance auf Free Spins |
| SUPER-SPIN 1 | 40,00 $ | 400x | jeder Spin mindestens 2 zufaellige Wilds, Free Spins gesperrt |
| SUPER-SPIN 2 | 1.000,00 $ | 10000x | jeder Spin mindestens 3 Wilds, davon eins mit mindestens 25x, Free Spins gesperrt |

Farbstaffelung an PTS 74,0, alle Boxen `...,500,600x60`:

| Karte | modeRGB | Hue | Ymed | Smed | Randfarbe Hue |
|---|---|---|---|---|---|
| 1 ANTE | 71,2,184 | 263,9 | 45,6 | 98,9 | 250,1 |
| 2 SUPER-SPIN 1 | 103,19,218 | 267,3 | 65,8 | 91,7 | 273,7 |
| 3 SUPER-SPIN 2 | 148,59,200 | 281,9 | 103,0 | 70,1 | 307,7 |

Gegenlaeufig zum Kaufmenue: hier laeuft die Rampe nach MAGENTA (+3,4 und +14,6 Grad, Rand
+23,6 und +34,0 Grad), Luma steigt (+44 %, +57 %) und **Saettigung faellt** (98,9 → 91,7 → 70,1).
Die teuerste Karte ist also die hellste und die mildeste — sie wirkt wie beleuchtet, nicht wie
angemalt. Panelfuellung modeRGB 35,18,102 mit **76,2 % Flaechenanteil**, das heisst die Platte
ist praktisch flach, damit die drei Karten die einzigen Farbereignisse sind.

**Sechs Einstiege insgesamt** (3 Spezialeinsaetze + 3 Kaeufe), auf zwei Menues verteilt und
mit zwei getrennten Knoepfen in der linken Leiste (`FEATURE KAUFEN` rot, `SPEZIAL-EINSAETZE`
blau). Die Farbtrennung der beiden Knoepfe ist die Trennung der beiden Menues.

### 6.3 Zeus vs Hades — zwei Optionen, aber vier Preise ueber zwei Modi

Menue an PTS 2,0 - 3,6 der Hades-Aufnahme. **Zwei haengende Schriftrollen**, keine Karten:

| Rolle | Flaeche (Box) | modeRGB | Hue | Ymed | Preis (Einsatz 2,00 $) | Vielfaches |
|---|---|---|---|---|---|---|
| links FREE SPINS KAUFEN | `400,560,250x100` | 116,0,135 | **292,1** | 48,6 | 300,00 $ | 150x |
| rechts SUPER FREE SPINS KAUFEN | `1350,620,200x70` | 213,106,4 | **19,1** | 86,8 | 600,00 $ | 300x |

Abstand der beiden Optionen: **273 Grad Hue (bzw. 87 Grad auf dem kuerzeren Weg) und +79 % Luma.**
Das ist der groesste Farbabstand zwischen zwei Optionen im ganzen Vergleich. Dazu bekommt nur
die rechte Rolle einen Strahlenkranz hinter sich und zwei Zusatzzeilen:
`MIT EINEM EXPANDIERENDEM WILD-SYMBOL GARANTIERT` oben und `SEHR HOHE VOLATILITAET` unten.
Die linke Rolle hat keine Zusatzzeile. Beide Preispillen sind identisch gruen (114,253,39 /
114,252,38).

Preisleiter je Modus, aus `spielregeln_03_maxwin-bonuskauf-je-modus.png`:

| Modus | Standard Free Spins | Spezial Free Spins | Verhaeltnis |
|---|---|---|---|
| OLYMP | **75x** | 300x | 1 : 4 |
| HADES | **150x** | 300x | 1 : 2 |

Der Standardkauf kostet im Hades-Modus das Doppelte, der Spezialkauf kostet in beiden Modi
gleich viel. Der Abstand zwischen den beiden Optionen halbiert sich damit, wenn man in den
volatileren Modus wechselt. Max. Gewinn in beiden Modi 15.000x.

Zusaetzlich: **die Moduswahl selbst ist ein Menue** und liegt VOR dem ersten Spin
(`intro-volatilitaetswahl...mov`, PTS 0 - 2,5). Splitscreen, links Zeus in Blau
`IM OLYMP SPIELEN`, rechts Hades in Rot `IM HADES SPIELEN`. Danach bleibt der Umschalter
dauerhaft in der linken Leiste als Schriftrolle `VOLATILITAET WAEHLEN` mit zwei Muenzen
(`HOCH / OLYMPUS`, `SEHR HOCH / HADES`). Der Umschalter verschwindet in den Freispielen.

### 6.4 Sweet Bonanza 1000 — Menue ohne Menue

Sweet Bonanza hat gar kein Modal. Die Kaufoptionen liegen **dauerhaft als drei gestapelte
Tafeln in der Szene**, linke Leiste, Box rund `230,85,250x630`. Gemessen an PTS 8,0:

| Tafel | Box | RGBmed | Hue | Ymed | Bedeutung |
|---|---|---|---|---|---|
| KAUFEN FREE SPINS 200,00 $ | `235,95,240x130` | 251,87,175 | **333,2** (Pink) | 136,2 | 100x, garantiert mindestens 4 Scatter |
| KAUFEN SUPER FREE SPINS 1.000,00 $ | `235,255,240x130` | 252,149,74 | **18,1** (Orange) | 166,8 | 500x, zusaetzlich alle Multiplikatoren mindestens 20x |
| EINSATZ 2,50 $ DOPPEL CHANCE | `235,415,240x230` | 121,180,47 | **84,7** (Gruen) | 146,2 | Ante 25x statt 20x, verdoppelte Free-Spins-Chance, Kauf gesperrt |

Alle drei Tafeln haben modeRGB nahe 253,252,253 — der haeufigste Ton ist das Weiss der
Schrift und der Glanzlichter. Die Tafeln sind also hauptsächlich Typografie.

**Die Farbregel ist hier am klarsten ablesbar:** die beiden KAEUFE laufen auf einer warmen
Rampe Pink 333 → Orange 18 Grad mit +22 % Luma. Der ANTE-Schalter, der kein Kauf ist, bekommt
eine voellig andere Familie (Gruen, 84,7 Grad) und einen Schiebeschalter mit `AUS`-Zustand
statt eines Preises. Farbe trennt hier Funktionsklassen, nicht nur Preisstufen.
Bestaetigt in `spielregeln_03_maxwin-antebet-bonuskauf.png`: 100x und 500x fuer die Kaeufe,
25x statt 20x fuer den Ante, und der Ante DEAKTIVIERT den Kauf. Max. Gewinn 25.000x.

Starlight Princess 1000 baut die Leiste identisch (PTS 2,0: `EINSATZ 2,50 DOPPEL CHANCE AUF
SIEG FEATURE` gruen-violett an derselben Stelle links).

### 6.5 Was der Kunde davon uebernehmen sollte

- **Zwei bis drei Kaufoptionen, nicht mehr.** Dog House 3, Zeus 2, Sweet Bonanza 2. Wo es mehr
  gibt (Dog House sechs), sind sie auf zwei getrennte Menues mit zwei getrennten Knoepfen
  aufgeteilt.
- **Preisleiter 1 : 5 : 25** (Dog House) oder **1 : 2 bis 1 : 4** (Zeus, Sweet Bonanza). Beides
  funktioniert, aber der Sprung muss ueber alle Stufen konstant im Verhaeltnis sein.
- **Farbe traegt den Rang, nicht der Preis.** Preiskapsel gleich lassen, Kartenfuellung um
  15 Grad Hue je Stufe Richtung Gelb drehen und um 40 bis 70 % Luma anheben.
- **Zusatzzeilen wachsen mit dem Preis** (7 → 10 → 11 Woerter bei Dog House). Die teuerste
  Option hat immer den laengsten Text. Das liest sich als mehr Inhalt fuer mehr Geld.
- **Ein Zierstueck aus der Spielwelt am Traeger** (Knochen, Schriftrollenstange, Bonbonrand).
  Kostet einen Asset und macht aus einem Dialog einen Teil des Spiels.
- **Szene mit 76 % Schwarz abdecken, Hue nicht anfassen.** Gemessen, nicht geschaetzt.

---

## 7. Gewinnpraesentation

### 7.1 Der Grundmechanismus: alles halbieren, ein Objekt verdoppeln [GEMESSEN]

Zeus vs Hades, normale Freispiele (PTS 18 / 30 / 105) gegen Gewinnpraesentation
(PTS 45 / 65 / 95), gleiche Boxen:

| Box | Freispiele | Gewinnpraesentation | Faktor |
|---|---|---|---|
| hg_R_mitte `1900,700,240x300` | Ymed 86,1 | 29,2 | **0,34** |
| hg_L_unten `20,850,200x250` | 102,8 | 60,5 | 0,59 |
| rahmen_saeule_L `430,300,40x600` | 80,9 | 38,3 | **0,47** |
| logo `1740,180,420x180` | 128,5 | 47,5 | **0,37** |
| plakettenzone `700,380,800x180` | 60,7 | **127,3** | **2,10** |
| bannerzone `600,60,1000x260` | Yp95 172,2 · Ystd 53,4 | Yp95 **243,5** · Ystd **87,5** | +41 % Spitze, +64 % Kontrast |

Sweet Bonanza, dieselbe Rechnung (Freispiele PTS 28/40/70 gegen SENSATIONAL PTS 90/100/120):

| Box | Freispiele | Gewinnpraesentation | Faktor |
|---|---|---|---|
| himmel_LO `30,40,200x120` | Ymed 84,6 · H 257,2 | 35,1 · H 258,7 | **0,41**, Hue unveraendert |
| himmel_RO `1750,40,200x120` | 68,2 | 29,8 | **0,44** |
| landschaft_LU `30,900,200x150` | 213,4 | 96,6 | **0,45** |
| rahmen_U `700,1046,900x22` | 134,8 | 53,1 | **0,39** |

**Regel: Kulisse auf 0,34 bis 0,59 druecken, Hue dabei nicht drehen (257,2 → 258,7 Grad), und
die Gewinnplakette auf das Doppelte hochziehen.** Der Kontrast zwischen Plakette und Umgebung
geht damit von etwa 1 : 0,7 auf etwa 1 : 0,25.

### 7.2 Die Stufen [BEOBACHTET + GEMESSEN]

Zeus vs Hades zeigt in einer Aufnahme vier benannte Stufen: **NICE!** (PTS 40-46),
**SENSATIONAL!** (PTS 58-66), **SUPERB!** (PTS 88-101), **MEGA!** (PTS 113-117).

Alle vier benutzen **dasselbe Wortbild-Rezept**: eine dicke, steinern wirkende Versalschrift,
oben in der Stufenfarbe, nach unten in reines Weiss auslaufend, mit einer Flammenfahne auf
jedem Buchstabenkopf. Nur zwei Dinge wechseln:

| Stufe | Farbe oben | Flamme | Wortbreite |
|---|---|---|---|
| NICE! | Gruen | gruen | passt ins Bild |
| SENSATIONAL! | Magenta/Violett | orange-gold | laeuft ueber den Bildrand |
| SUPERB! | Blau | dunkelblauer Rauch | laeuft ueber den Bildrand |
| MEGA! | Rot/Rosa | rot | laeuft ueber den Bildrand |

**Die Plakette darunter ist in allen vier Stufen dasselbe Asset.** Box `700,380,800x180`,
gemessen ueber alle vier Stufenframes: Ymean 128,3 / 137,4 / 146,1 / 143,8, RGBmean
209,105,33 bis 226,125,43, Hue 22,0 bis 25,8 Grad. Streuung 3,8 Grad Hue und 14 % Luma —
das ist eine Plakette, nicht vier. Produktionsfolge: **1 Plakette, N Wortbilder.**

Dog House Megaways macht es umgekehrt: das Wortbild ist in beiden gezeigten Stufen dasselbe
goldgelbe Lettering, aber die KNOCHENPLAKETTE und der Hintergrundschleier wechseln die Farbe
(MEGA! bei PTS 120 mit weisser Knochenplakette auf blauem Schleier, NICE! bei PTS 180 mit
gruener Knochenplakette auf gruenem Schleier). Also: **1 Wortbild-Stil, N Plakettenfarben.**
Beides ist zulaessig; entscheidend ist, dass genau EIN Element pro Stufe wechselt und der Rest
steht.

Sweet Bonanza legt zusaetzlich eine **Muenz- und Bonbonschuettung** ueber die ganze Szene.
Messbar an Box `560,200,1300x820`: modeRGB kippt von 170,98,253 (Violett, Feld) auf 212,0,0
(Rot, Schuettung), Hue von 264,4 auf 330,9 Grad. Die Schuettung ist also die
Komplementaerfarbe zur Freispielkulisse — warmes Orangerot gegen kaltes Violett. Dasselbe bei
Zeus, wo Goldmuenzen gegen die violett-rote Unterwelt fallen.

### 7.3 Zaehlwerk

In allen drei Titeln zaehlt die Zahl in der Plakette hoch, waehrend das Wortbild steht.
Zeus, Aufnahme `moduswechsel-olymp-hades.mov` (Dateiname irrefuehrend, sie enthaelt eine
SENSATIONAL-Praesentation) [GEMESSEN]: PTS 1,0 → 456,58 $, PTS 3,0 → 569,08 $,
PTS 5,0 → 681,58 $, PTS 7,0 → 794,02 $, PTS 9,0 → 900,00 $ (Endwert).
Schritte: 112,50 / 112,50 / 112,44 / 105,98 je 2,0 s. Also **56,25 $ je Sekunde bei 2,00 $
Einsatz, das sind 28,1 x Einsatz je Sekunde**, und der letzte Schritt bricht ein, weil der
Endwert erreicht ist.
Der Ausschnitt beginnt bereits bei 456,58 $, der Zaehler laeuft also schon rund 8 s. Linear
hochgerechnet dauert der Lauf von 0 auf 900,00 $ rund **16 s** [VERMUTET, extrapoliert].
Nach Erreichen des Endwerts bei PTS 9,0 steht das Wortbild noch bis PTS 10,5, also
**rund 1500 ms** [GEMESSEN].

### 7.4 Der Ausstieg aus den Freispielen

Alle drei Titel enden mit derselben Karte: `GRATULATION! / IHR GEWINN / <Betrag> / MIT
<n> FREE SPINS / AN BELIEBIGER STELLE KLICKEN, UM FORTZUFAHREN`.
- Dog House PTS 103-112, Karte auf einer Holztafel, Hintergrund bereits wieder Tag.
- Zeus PTS 119-123, Karte auf der Silberplakette, Hintergrund Hades.
- Sweet Bonanza PTS 128-133, Karte auf einer Bonbonkarte, Hintergrund bereits wieder
  Basisspiel-Hellblau.

**Wichtig fuer den Kunden:** bei Dog House und Sweet Bonanza ist die Kulisse hinter der
Abschlusskarte schon wieder die BASISSPIEL-Kulisse. Der Rueckweg wird also nicht inszeniert,
er wird unter der Karte versteckt. Nur der Hinweg bekommt eine Cutscene bzw. einen Wischer.

---

## 8. Baurezept, direkt uebertragbar

Fuer ein Spiel mit einem Basisspiel und einer Freispielrunde braucht es folgende Assets,
und nur diese:

**Einmal, fuer beide Zustaende:**
- Walzenrahmen (1 Asset). In Zeus in beiden Zustaenden modeRGB 53,69,89 identisch.
- Logo (1 Asset). Spitzlicht-Y 234,5 gegen 234,6.
- Symbolsatz (1 Satz). Hue-Drift ueber den Zustandswechsel 1 bis 5 Grad.
- UI-Zeile unten (Guthaben, Einsatz, Spinknopf).

**Zweimal, je Zustand:**
- Himmel/Fernhintergrund. Rezept A (Dog House): gleicher Hue, Y mal 0,31, S auf 99.
  Rezept B (Sweet Bonanza): Hue +40 bis +53 Grad, Y mal 0,64 bis 0,78. Rezept C
  (Starlight): Hue +75 Grad, Y unveraendert.
- Boden/Nahhintergrund. In allen Titeln Y mal 0,36 bis 0,45.
- Flaeche hinter den Walzen. Entweder umgefaerbt (Dog House −63 Grad, Starlight +61 Grad,
  Sweet Bonanza Hell→Dunkel) oder nur nachgedunkelt (Zeus, −10 % Y bei −4,6 Grad Hue).

**Nur im Freispielzustand:**
- Zaehlerplakette links, exakt an der Stelle des Kaufknopfes.
- Multiplikatorrahmen um Symbole (Dog House: goldene Kette, +13,8 Prozentpunkte im
  Hue-Bin 30-60).
- Partikel (Gluehwuermchen, Funken, Sterne).
- Bewachsung/Beleuchtung der bestehenden Kulissenobjekte (Ranken mit Blueten, Fensterlicht:
  Nachbarhaus Hue 12,7 → 41,1 Grad).

**Uebergang, drei erprobte Bauformen:**

| Form | Titel | Dauer | Helligkeitsverlauf |
|---|---|---|---|
| Schnitt + Cutscene + Abblende | Dog House | 2550 ms | 106 → 23 (1 Frame) → 165 (2200 ms) → 22 (250 ms) → 81 |
| Ueberbelichtung | Zeus | 3650 ms | 63 → 192 (1000 ms Anstieg, 200 ms Abfall) → 47 |
| Texturwischer bei konstanter Helligkeit | Sweet Bonanza | 1180 ms | 146 → 137 (950 ms) → 115 |

Die billigste Form ist der Texturwischer: eine einzige Vollbildkachel aus dem hoechsten Symbol,
1180 ms, keine Beleuchtungsarbeit, kein Schwarzframe. Die teuerste ist die Cutscene.

**Kaufmenue:**
- Szene mit Schwarz auf 24 % druecken, Hue nicht drehen.
- 2 oder 3 Optionen, Preisleiter 1 : 5 : 25 oder 1 : 2.
- Kartenfuellung je Stufe +15 Grad Hue Richtung Gelb und +40 bis 70 % Luma.
- Preiskapsel in allen Stufen dasselbe Asset und dieselbe Farbe.

**Gewinnpraesentation:**
- Kulisse mal 0,34 bis 0,59, Hue unveraendert. Plakette mal 2,1.
- 1 Plakette, N Wortbilder (Zeus) ODER 1 Wortbild, N Plakettenfarben (Dog House). Nie beides.
- Schuettung in der Komplementaerfarbe zur Freispielkulisse.
- Zaehlrate rund **28 x Einsatz je Sekunde**, danach Wortbild noch **1500 ms** stehen lassen.

---

## 9. Grenzen dieser Messung

- Zeus: `olymp-freispiele.mov` und `super-bonuskauf-freispiele.mov` liegen in 2120x1182
  bei Seitenverhaeltnis 1,794, die uebrigen Zeus-Aufnahmen in 2186x1238 bei 1,766. Diese
  beiden sind deshalb NICHT boxvergleichbar und wurden nur zur Zustandsidentifikation benutzt.
  Der Olymp-Freispielzustand ist damit nur [BEOBACHTET], nicht in Zahlen belegt.
- Zeus: die als Basisspiel gemessenen Frames (PTS 8,0 / 9,5 / 10,5) sind der Ausloesespin nach
  dem Kauf; die linke Leiste zeigt dort bereits `BONUS AKTIV` statt `FREE SPINS KAUFEN`.
  Die Kulisse ist zu diesem Zeitpunkt noch die Basisspielkulisse, die UI-Leiste aber nicht mehr.
- `zeus-vs-hades_aufnahme_moduswechsel-olymp-hades.mov` enthaelt keinen Moduswechsel, sondern
  eine SENSATIONAL-Gewinnpraesentation. Dateiname irrefuehrend.
- `zeus-vs-hades_aufnahme_olymp-basegame-lang.mov` zeigt die HADES-Kulisse, nicht Olymp.
  Der echte Olymp-Zustand steckt in `intro-volatilitaetswahl-olymp-basegame.mov`.
- Die Gewinnstufen-Schwellen (ab welchem Vielfachen NICE, SENSATIONAL, SUPERB, MEGA) lassen
  sich aus den Aufnahmen nicht ableiten, weil die angezeigten Betraege nicht monoton mit der
  Stufenbezeichnung wachsen (SUPERB bei 105,99 $ gegen SENSATIONAL bei 119,63 $ im selben
  Lauf). Nicht geraten.
- Alle Aufnahmen bei Einsatz 2,00 $ bzw. 2,50 $ (Ante). Preisangaben in Dollar sind daraus
  hochgerechnet; die Vielfachen stammen aus den Spielregeln-Screenshots und sind belastbar.

---

## 10. Frames auf der Platte

Alle gezogenen Frames liegen unter
`C:\Users\noski\AppData\Local\Temp\claude\C--Users-noski-Desktop-SLOT-SKILL\cf335490-5201-4261-839a-e4cdfe1f7ae5\scratchpad\pb\`
in Unterordnern: `dh_f` `dh_t2` `dh_t3` `dh_menu` `dh_fk` `dh_sw` `dh_lang` (Dog House),
`zh_f` `zh_t2` `zh_w` `zh_base` `zh_mw` `zi` `zo` (Zeus), `sb_f` `sb_t2` `sb_w` (Sweet Bonanza),
`sp_f` `sp` (Starlight). Dateiname = PTS in Sekunden.
Messskripte im selben Ordner: `cmp.py`, `tl.py`, `stat.py`, `hue.py`, `grid.py`, `sheet.py`,
`grab.sh` (Mehrfach-Seek in einem ffmpeg-Aufruf; wichtig, weil der ffmpeg-Prozessstart auf
diesem Rechner rund 5 s kostet und Einzelaufrufe sonst 12 s pro Frame brauchen).
