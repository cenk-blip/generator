# Zustandsdesign — Nolimit City, Teil 2

Titel: **Tombstone R.I.P**, **True Grit Redemption 2**, **Blood & Shadow 2**, **Bushido Ways xNudge**.

Frage, die dieses Dokument beantwortet: **Wie viel aendert sich beim Wechsel Basisspiel → Freispiele,
und was bleibt gleich, damit man das Spiel noch wiedererkennt?**

Methode: Frames per PTS-Seek (`-ss` vor `-i`) aus `C:\Users\noski\Desktop\SLOT REF CORPUS\ways\`.
Alle Aufnahmen 2114x1178, **VFR** — es wurde nie gezaehlt, immer per Zeitstempel gegriffen.
Fuer die Uebergangsmessung wurde das Fenster mit `-copyts -vsync 0` dekodiert und jeder
Ausgabeframe ueber `showinfo` seinem echten `pts_time` zugeordnet.

Vergleichsregel: **dieselbe Box in beiden Zustaenden**, Koordinaten immer angegeben,
Format `x,y,BxH` im 2114x1178-Raster.

Legende: **[GEMESSEN]** = Zahl aus Pixeln. **[BEOBACHTET]** = im Bild sichtbar, nicht in Zahlen
gefasst. **[VERMUTET]** = Schlussfolgerung.
Luma Y = 0.299R + 0.587G + 0.114B, 0–255. S = HSV-Saettigung in %.
`r` = Pearson-Korrelation der Luma-Struktur derselben Box in beiden Zustaenden.
**r ≈ 1 = dasselbe Bild, nur umgefaerbt. r ≈ 0 = anderes Bild.**

## Das Ergebnis in einem Satz

> **Die Welt wird umgebaut, das Spielzeug nicht.** Bei allen vier Titeln aendert sich der
> Hintergrund massiv — Luma um −65 % bis +20 %, Saettigung um Faktor 10 oder Farbton um bis zu
> 142 Grad. **Die Symbolgrafik und die Geometrie des Walzenfensters bleiben in allen vier
> Faellen unangetastet** (Rahmenkorrelation r = 0,93 / 0,985 / 0,998; Saettigungsmedian der
> Tombstone-Symbole in Basis **und** Bonus exakt 0,0 %).

Die vier Titel unterscheiden sich nur darin, **wie teuer** sie den Umbau machen:
von „zwei Stoffbahnen umfaerben" (Bushido) bis „zwei komplette Welten malen" (Tombstone).
Beide fuehlen sich beim Spielen wie ein Ereignis an.

---

# 1. Tombstone R.I.P — der harte Weltwechsel

Quelle: `tombstone rip part 1.mov` (Basis), `tombstone rip part 2.mov` (Kauf, Intro, Freispiele, Ausstieg).

## Gefundene Zustaende **[GEMESSEN, PTS]**

| Zustand | Zeitfenster (PTS, part 2) | Kennzeichen |
|---|---|---|
| Basisspiel | p1 15,0–21,5 s; p2 5,3–8,88 s; p2 ab 266,2 s | grauer Himmel, Stadt im Nebel |
| Kaufmenue | p2 0,3–3,0 s | zwei Karten + xBet, dunkles Panel |
| Kauf-Bestaetigung | p2 3,0–5,0 s | pinkes Plattform-Modal (Stake-Engine-Chrome, kein Spielasset) |
| Scatter-Anspannung | p2 6,4–8,85 s | HANG-Symbole brennen an, Weltbild noch Basis |
| **Bonus-Intro A — Figurenkarte** | p2 **8,883–13,80 s** (4,92 s) | „EDDA GIRL", Vollbild, monochrom |
| **Bonus-Intro B — Ortskarte** | p2 **14,35–20,37 s** (6,02 s) | „BOOTHILL", Abendhimmel, Gehenkter |
| Freispiele | p2 21,3–260,7 s | Feuerwelt |
| Gewinnpraesentation | z. B. 41,5–44 s; 100–104 s | Papierposter ueber dem Feld |
| Bonus-Abschluss | p2 262,8–265,0 s | „LEAVE TOMBSTONE WHILE YOU CAN", Endsumme |

## Der Vergleich — dieselbe Box in beiden Zustaenden **[GEMESSEN]**

Boxen im 2114x1178-Raster. Basis = `part1 @ 19,5 s`, Freispiele = `part2 @ 216,0 s`
(beide Walzen stehen still, kein Blur).

| Box | Was | Basis (R,G,B / Y / S% / Spread) | Freispiele (R,G,B / Y / S% / Spread) | Aenderung |
|---|---|---|---|---|
| `30,430,300x500` | Hintergrund links | 139,139,143 / **139,3** / **8,1** / 19,9 | 96,29,15 / **50,0** / **86,0** / 88,1 | Y −64 %, S ×10,6 |
| `1750,110,330x280` | Hintergrund rechts oben | 161,163,166 / **163,0** / 2,7 / — | 0,0,0 / **0,0** / 0,0 / — | Himmel → schwarz |
| `430,280,60x560` | Rahmenpfosten links | 76,65,58 / **67,7** / **24,2** / 15,9 | 117,49,27 / **66,7** / **74,7** / 90,4 | **Y ±1 %**, S ×3,1 |
| `740,25,630x65` | Titelbalken | 76,64,57 / 66,3 / 23,1 / 22,5 | 152,72,33 / 91,9 / 77,8 / 124,4 | Y +39 %, S ×3,4 |
| `520,150,180x790` | Walzenspalte 1 | 89,86,85 / 87,0 / **Smed 0,0** / 6,8 | 101,93,88 / 94,0 / **Smed 0,0** / 22,4 | Y +8 %, **S unveraendert** |
| `1420,110,260x120` | Plakette rechts | 48,41,36 / 42,3 / 26,7 | 123,32,18 / 56,4 / 80,2 | Inhalt getauscht (R.I.P-Logo → `x13`) |

Lesart der Zeile „Rahmenpfosten": **die Helligkeit des Rahmens aendert sich um 1 Prozent, die
Saettigung verdreifacht sich, der Kanalabstand (max−min) versechsfacht sich von 15,9 auf 90,4.**
Das ist die Signatur von „gleiches Holzasset, andere Farbabstimmung plus additiver Glutsaum" —
nicht von einem zweiten gemalten Rahmen. **[GEMESSEN, daraus VERMUTET: ein Asset, zwei Gradings.]**

Lesart der Zeile „Walzenspalte": der **Median der Saettigung ist in beiden Zustaenden exakt 0,0 %**.
Die Symbolkarten bleiben unbunt. Was steigt, ist nur der Mittelwert des Kanalabstands
(6,8 → 22,4), und das kommt vom orangen Streiflicht auf den Kanten und vom Feuer, das in den
Spalten zwischen den Walzen durchscheint. **Die Symbolgrafik wird nicht umgefaerbt.**

## Zusaetzliche Ebenen in den Freispielen **[BEOBACHTET]**

Neu gegenueber der Basis: Lavaboden ueber die ganze Breite, Funken/Ascheflug, Glutsaum an
allen Holzkanten des Rahmens, Mondsichel oben links im schwarzen Himmel, Multiplikatorplakette
oben rechts (`x1` → `x19` ueber den Lauf), Restspielzaehler als weisses Rechteck unten rechts,
Zeile „GESAMTKOSTEN 3 000" unten links (nur weil gekauft). Der Ways-Zaehler oben links bleibt
an derselben Stelle, zaehlt aber hoch (108 → 216 → …).

## Der Uebergang, in Millisekunden **[GEMESSEN, signalstats auf Box `30,430,300x500`]**

| Von → Nach | Beginn (PTS) | Ende (PTS) | Dauer | Was passiert |
|---|---|---|---|---|
| Basis → Figurenkarte | 8,850 | **8,883** | **≈33 ms (1 Frame)** | **harter Schnitt**, Y 127,4 → 58,1 |
| Figurenkarte → Ortskarte | 13,800 | 14,350 | **550 ms** | Kreuzblende, SAT 2,2 → 20,0, Y 64,4 → 71,3 |
| Ortskarte → Freispiele | 20,365 | 21,30 | **935 ms** | Absacken auf Y 52,2 (bei 20,75), dann Zuenden auf SAT-Spitze 34,5 (21,28), Einpendeln 32 |
| Freispiele → Basis | 265,04 | 266,19 | **1150 ms** | Aufblende, Y 42 → 131, SAT 0,6 → 5,9 |

Vom Ausloeser bis zur stehenden Freispielwelt: **8,883 s → 21,30 s = 12,4 Sekunden Zeremonie.**
Der Rueckweg dauert **1,15 s**. Verhaeltnis Eintritt zu Austritt **rund 11 : 1**.

## Die Palettentreppe des Intros **[GEMESSEN, Box `30,430,300x500`]**

| Schritt | S% (Median) | Y (Median) | Kanalabstand |
|---|---|---|---|
| Basis | 8,1 | 139,3 | 19,9 |
| Figurenkarte (11,0 s) | 11,6 | 51,6 | **5,7** | 
| Ortskarte (16,0 s) | 61,9 | 65,8 | 56,1 |
| Freispiele (216 s) | 86,0 | 50,0 | 88,1 |

Der erste Schritt geht **nicht** Richtung Bonusfarbe, er geht Richtung **Null**: die Figurenkarte
ist unbunter als das Basisspiel (Kanalabstand 5,7 gegen 19,9) und um 63 % dunkler. Erst der
zweite Schritt bringt Farbe. Die Zeremonie loescht die Welt, bevor sie die neue anschaltet.

## Gewinnpraesentation **[GEMESSEN, `43,0 s` und `103,0 s`]**

Das Walzenfeld wird von einem **an vier Nagelkoepfen aufgehaengten Papierbogen** verdeckt.
Auf dem Bogen: gemalte Galgenszene vor Abendhimmel, Betrag in gelben Blockziffern
(RGB-Spitzen bei 255,205,40), darunter ein Wort in fliessender Lava („TESTING", „PREPPING",
„R.I.P").

| Box | Freispiele (216 s) | Gewinnkarte (43 s) |
|---|---|---|
| `30,430,300x500` Umfeld | Y 50,0 / S 86,0 | **Y 13,5 / S 100,0** |
| `530,150,1050x800` Feldmitte | Y 86,4 / S 6,5 | **Y 97,8 / S 59,8** |

Die Welt wird auf **ein Viertel** ihrer Helligkeit gedimmt, die Karte liegt bei Y 98.
Helligkeitsverhaeltnis Karte zu Umfeld **7,2 : 1**. Es wird nicht heller gemacht, sondern
**alles andere ausgeschaltet**.

## Nachtrag Tombstone: was ausgetauscht und was nur umgefaerbt wird **[GEMESSEN]**

Test: Pearson-Korrelation der Luma-Struktur derselben Box in beiden Zustaenden, beide Frames
**aus derselben Aufnahme** (`part 2 @ 269,5 s` gegen `part 2 @ 216,0 s`; Aufnahmen 1 und 2 sind
nicht pixelgleich ausgerichtet und duerfen fuer diesen Test nicht gemischt werden).
Kontrolle: der Lautsprecherknopf der Plattform ergibt r = 0,93 — das Verfahren stimmt.

| Box | r | Deutung |
|---|---|---|
| `30,430,300x500` Hintergrund | **−0,20** | anderes Bild |
| `430,280,60x560` Rahmenpfosten | **−0,25** | Oberflaeche neu gemalt, **Hell/Dunkel invertiert** |
| `740,25,630x65` Titelbalken | **+0,80** | dasselbe Brett, nur umgefaerbt |
| `690,1085,730x55` Bodenschild | **+0,77** | dasselbe Schild, nur umgefaerbt |
| `470,110,220x130` Ways-Plakette | **+0,76** | dieselbe Plakette |
| `520,150,180x790` Walzenspalte | +0,48 | gleiches Zellgitter, andere Symbole |

Der negative Wert beim Pfosten ist der interessanteste Befund. Die **Geometrie ist identisch** —
der aufgenagelte Metallflicken und die Nagelloecher liegen im Bonus an genau derselben Stelle.
Nur die Oberflaeche ist neu: **wo im Basisspiel der dunkle Riss war, sitzt im Bonus die
gluehende Naht.** Das kehrt die Hell-Dunkel-Verteilung um, deshalb r < 0.

> Uebertragbare Regel: **Glut in die Risse legen, die im Basiszustand schon da sind.**
> Nicht neu zeichnen, sondern die vorhandene Dunkelzeichnung als Leuchtmaske benutzen.

---

# 2. True Grit Redemption 2 — der Weltwechsel ohne Weltwechsel

Quelle: `True Grit Redemption 2.mov`, eine durchgehende Aufnahme (alle Frames pixelgleich
ausgerichtet, Korrelationstest zulaessig).

## Gefundene Zustaende **[GEMESSEN, PTS]**

| Zustand | Zeitfenster | Kennzeichen |
|---|---|---|
| Basisspiel | 6,5–21,5 s; 159,2–164,4 s | Winterdaemmerung, Schnee, blauer Himmel |
| Kaufmenue | 11–15 s | drei Kacheln + zwei rote Kopfzeilen |
| Kauf-Bestaetigung | 15–18 s | pinkes Plattform-Modal |
| **Bonus-Intro** | **22,27–26,02 s** (3,75 s) | Leinwandtafel „VENGEANCE SPIN", Wolf, „10" |
| Freispiele | 26,77–155,0 s | dieselbe Welt in Violett |
| Gewinnpraesentation | z. B. 51–53 s; 83–86 s; 146–150 s | aufreissende Leinwand, Goldziffern |
| Zusatzkauf im Bonus | 147–150,6 s | „Kaufe Extra VENGEANCE SPIN 84.00 JA/NEIN" |
| Bonus-Abschluss | 155,6–158,1 s | Gesamtsumme 337.10 |

## Der Vergleich — dieselbe Box in beiden Zustaenden **[GEMESSEN]**

Basis = `10,0 s`, Freispiele = `130,0 s`.

| Box | Was | Basis (RGB / Y / S% / Hue) | Freispiele (RGB / Y / S% / Hue) | Aenderung |
|---|---|---|---|---|
| `40,70,300x340` | Himmel + Baeume links | 73,82,94 / 80,6 / 24,5 / **224,3°** | 59,52,61 / 55,0 / 17,6 / **284,0°** | Y −32 %, S −28 %, **Hue +59,7°** |
| `1700,60,300x300` | rechts oben | 43,44,52 / 44,7 / 17,6 / 236,2° | 33,28,33 / 29,6 / 20,5 / 301,5° | Y −34 %, Hue +65,3° |
| `195,185,115x680` | Holzturm links (Rahmen) | 27,29,36 / 29,1 / 25,4 / 233,9° | 24,20,27 / 22,1 / 24,2 / 279,0° | Y −24 %, **S ±1 Pkt**, Hue +45,1° |
| `390,420,60x110` | Laterne am Rahmen | 34,37,47 / **37,5** / 29,0 / 229,4° | 73,57,65 / **61,9** / 24,1 / 324,8° | **Y +65 %** — sie brennt |
| `40,960,280x150` | Schneeflaeche unten links | 53,56,43 / 55,7 / 25,4 / 240,3° | 52,42,33 / 45,5 / 22,7 / 310,3° | Y −18 %, Hue +70° |
| `460,370,36x715` | Rahmen des Walzengitters | 48,39,38 / 42,3 / **26,1** / 342,6° | 47,37,35 / 39,8 / **26,1** / 2,5° | **fast identisch** |
| `470,350,1160x740` | Walzenfeld gesamt | 53,46,43 / 48,0 / 26,6 | 58,52,50 / 53,6 / 20,0 | Y +12 %, S −25 % |
| `1480,150,150x120` | Multiplikator-Raute | 59,62,63 / 63,1 / 31,6 / 234,5° | **214,133,67 / 152,1 / 61,5 / 27,2°** | Stein → Gold (erst ab hohem x) |

## Die Kernmessung: es ist dasselbe Bild **[GEMESSEN]**

Pearson-Korrelation der Luma-Struktur, Basis gegen Freispiele, dieselbe Box, dieselbe Aufnahme:

| Box | r |
|---|---|
| `40,70,300x340` Himmel/Baeume links | **0,999** |
| `195,185,115x680` Holzturm links | **0,985** |
| `1700,60,300x300` rechts oben | 0,940 |
| `390,420,60x110` Laterne | 0,769 |
| `40,960,280x150` Schneeflaeche | **0,239** |

**r = 0,999** heisst: es ist **pixelgenau dieselbe Hintergrundmalerei**. Kein zweites Bild,
kein zweiter Rahmen. Der gesamte Moduswechsel besteht aus:

1. **Farbrotation +59,7° von Blau nach Violett** bei gleichzeitig **sinkender** Saettigung
   (24,5 % → 17,6 %) und −32 % Luma. Nicht bunter, sondern kaelter-fauliger und dunkler.
2. **Eine Lichtquelle wird eingeschaltet**: die Laterne am Rahmen steigt um +65 % Luma und
   dreht ihren Farbton von 229° (blau) auf 325° (rosa-magenta). Sie ist die einzige Stelle im
   Bild, die heller wird, waehrend alles andere dunkler wird.
3. **Der Schnee verschwindet** (r = 0,24): die einzige Bildregion, die wirklich getauscht wird.
   Aus weissem Schnee wird nackter dunkler Boden. **[GEMESSEN + BEOBACHTET]**
4. **Feuer laeuft ueber den oberen Querbalken** — eine additive Ebene ueber dem unveraenderten
   Holz. **[BEOBACHTET]**

## Zusaetzliche Ebenen in den Freispielen **[BEOBACHTET/GEMESSEN]**

* **Pro-Zellen-Multiplikator**: in jeder Zelle oben rechts eine goldene Zahl (`1X`, `5X`, `6X`,
  `8X`, `10X`, `25X`, `30X`, `33X`). Diese Ebene existiert im Basisspiel nicht. Sie ist der
  eigentliche Modusunterschied — nicht die Farbe.
* **Multiplikator-Raute** oben rechts: im Basisspiel blaugrauer Stein mit `IX`
  (RGB 59,62,63, S 31,6 %). Bei hohem Wert Guss in **Gold** (RGB 214,133,67, Y 152,1, S 61,5 %).
  Der Materialwechsel haengt am **Zahlenwert**, nicht am Modus — bei `1X` in den Freispielen ist
  die Raute noch derselbe Stein wie im Basisspiel (`FS 34 s`: RGB 59,60,58).
* Restspielzaehler unten rechts, Zeile „GESAMTKOSTEN 239" unten links.
* Glutkanten an den Balken, Rauch ueber dem Feld.

## Der Uebergang, in Millisekunden **[GEMESSEN, Box `40,70,300x340`, signalstats YAVG]**

| Von → Nach | Beginn | Ende | Dauer | Y-Verlauf |
|---|---|---|---|---|
| Basis → Abdunkeln | 21,55 | 22,27 | **720 ms** | 98,7 → 32,9 |
| Intro-Tafel steht | 22,27 | 26,02 | 3,75 s | konstant 32,9 |
| Aufblenden in die Freispiele | 26,02 | 26,77 | **750 ms** | 32,9 → 71,3 |
| Freispiele → Abschlusskarte | 155,01 | 155,63 | **620 ms** | 71,3 → 32,9 |
| Abschlusskarte → Basis | 158,13 | 159,18 | **1050 ms** | 32,9 → 98,7 |

Gesamte Eintrittszeremonie **5,2 s**, Austritt **1,05 s** (ohne Abschlusskarte).
Verhaeltnis **5 : 1** — bei Tombstone waren es 11 : 1.

## Der wichtigste Einzelbefund: ein einziger Abdunkelungswert **[GEMESSEN]**

Box `40,70,300x340`, Luma-Median (voller Bereich, PIL):

| Zustand | Y-Median |
|---|---|
| Bonus-Intro (25,0 s) | **17,6** |
| Gewinnpraesentation (52,0 s) | **17,6** |
| Gewinnpraesentation (84,0 s) | **17,6** |
| Bonus-Abschluss (156,0 s) | **17,6** |

Vier verschiedene Ereignisse, **derselbe Wert auf die Zehntelstelle**. Es gibt genau **eine**
Abdunkelungsebene im Spiel, mit genau einer Deckkraft, und sie wird fuer jede Karte
wiederverwendet. Basis 80,6 → 17,6 = 22 %; Freispiele 55,0 → 17,6 = 32 %. Der Wert ist
**absolut**, nicht prozentual: die Ebene ist so dicht, dass es fast egal ist, was darunter liegt.

## Gewinnpraesentation **[BEOBACHTET/GEMESSEN]**

Eine **aufgerissene Leinwand mit gluehenden Rissraendern** faehrt ueber das Feld, darauf ein
gemaltes Gesicht („The death of Tiny"), Blutspritzer in Deckrot. Der Betrag steht in
**gegossenen Goldziffern mit Rissen** (RGB-Spitze 236,178,63) davor, ausserhalb der Leinwand,
und ist damit heller als alles andere im Bild. Umfeld auf Y 17,6, Ziffern bis Y 190 —
Verhaeltnis rund **11 : 1**.

---

# 3. Blood & Shadow 2 — Welt getauscht, Rahmen behalten, Symbole unangetastet

Quelle: `blood & shadow 2 no limit part 1.mp4` (144,9 s, eine Aufnahme).
Im Korpus fehlt der Ruecksprung in die Basis — die Aufnahme endet im zweiten Bonus.

## Gefundene Zustaende **[GEMESSEN, PTS]**

| Zustand | Zeitfenster | Kennzeichen |
|---|---|---|
| Basisspiel | 2,5–25,5 s | Kirchenschiff, blaugrauer Stein, weisse Kerzen |
| Kaufmenue | 19,5–25,3 s | fuenf Kacheln, zwei rote Kopfzeilen |
| **Uebergang (Ritual)** | **25,5–31,0 s** (5,5 s) | Walzen verbrennen, Siegel wird gezeichnet, Schwarzhalt |
| Freispiele Stufe 1 | 31,0–96,0 s | rote Welt, Sammelleiste `x/80` |
| **Uebergang Stufe 2** | 96,0–106,5 s (10,5 s) | Aufloesen, Karte „Spins 10", Neuaufbau |
| Freispiele Stufe 2 | 106,5–144,9 s | dieselbe rote Welt, Rot bis in den Anschlag |
| Gewinnpraesentation | z. B. 113–118 s; 134–139 s | Vollbild-Illustration, weisse Pinselziffern |

## Der Vergleich — dieselbe Box in beiden Zustaenden **[GEMESSEN]**

Basis = `12,0 s`, Freispiele Stufe 1 = `63,0 s`, Stufe 2 = `130,0 s`.

| Box | Was | Basis | FS Stufe 1 | FS Stufe 2 | r (Basis→FS1) |
|---|---|---|---|---|---|
| `100,25,240x85` | Fenster oben links | 25,26,31 / Y 26,3 / S 21,4 / H **225,6°** | 22,3,5 / Y 9,3 / S **84,0** / H **351,8°** | 36,0,0 / Y 11,4 / S **100** | **0,05** |
| `1900,30,200x280` | Fenster oben rechts | 22,22,25 / Y 22,4 / S 15,4 / H 230,3° | 22,2,3 / Y 8,9 / S 84,0 / H 351,9° | 32,0,0 / Y 10,0 / S 100 | 0,59 |
| `1760,320,100x300` | Wand rechts Mitte | 40,38,40 / Y 38,7 / S 11,5 / H 243,8° | 30,17,19 / Y 22,9 / S 48,3 / H 352,0° | 48,12,15 / S 76,3 | **0,01** |
| `40,640,300x300` | Kirchenbaenke links | 24,22,22 / **Y 22,7** / S 8,9 / H 347° | 42,37,31 / **Y 38,3** / S 12,8 / H 16,9° | 47,39,33 / Y 41,3 / S 22,2 | **0,00** |
| `1800,480,290x250` | Kerzen rechts | 34,32,33 / Y 32,7 / S 13,5 | 41,22,25 / Y 28,5 / S 25,0 | 48,14,16 / S 52,4 | −0,18 |
| `420,215,35x730` | **Steinrahmen des Walzenfensters** | 30,33,38 / **Y 32,5** / S **20,4** / H 225,0° | 37,35,38 / **Y 36,0** / S **16,7** / H 293,8° | 41,32,38 / Y 36,0 / S 24,6 | **0,926** |

Lesart:

* Der **Hintergrund wird getauscht** (r = 0,00–0,05). Blaugraues Steingewoelbe → blutrote
  Behaenge. Luma −65 %, Saettigung ×3,9, Farbton **+126°** von Blau nach Rot.
* Der **Rahmen bleibt** (r = 0,93). Er wird **heller** (+11 %) und **weniger** gesaettigt
  (20,4 → 16,7), Farbton von 225° auf 294°. Der Rahmen geht also gegen den Strom: die Welt wird
  roter und dunkler, der Rahmen wird blasser und heller. Genau das haelt ihn lesbar.
* Die **Kirchenbaenke werden um 69 % heller** (Y 22,7 → 38,3) und drehen von 347° auf 17° —
  von kaltem Rot ins Orange. Das ist Kerzenlicht, das im Basisspiel noch nicht auf sie faellt.
  r = 0,00, weil zusaetzlich zwei schwarze Ziegenboecke davorsitzen. **[GEMESSEN + BEOBACHTET]**

## Die Symbole bleiben **[GEMESSEN]** — Gegenprobe an identischen Symbolen

Nicht das Feld gesamt vergleichen (die Symbolmischung aendert sich), sondern **dasselbe Symbol**:

| Symbol | Basis (`bs 9,0 s`) | Freispiele (`bs 45,0 s`) |
|---|---|---|
| Leviathan-Glyphe (Pergamentkachel) | 74,58,48 / Y 61,6 / **S 35,9** | 60,48,41 / Y 50,6 / **S 34,7**; 58,37,30 / Y 44,8 / **S 35,1** |
| Priesterin (dunkle Kachel) | 23,16,13 / Y 19,4 / **S 20,0** | 18,16,14 / Y 16,4 / **S 16,9** |

**Saettigungsunterschied ≤ 1,2 bzw. 3,1 Prozentpunkte.** Die Symbolgrafik ist dieselbe Datei.

Gegenprobe von der anderen Seite: misst man das **ganze Feld** (`470,140,1180x840`), sieht es aus
wie eine Umfaerbung — Anteil klar bunter Pixel (S>40, V>25) Basis 2,0–10,4 %, Freispiele
7,6–29,0 %; Farbtonverteilung Basis **94–98 % Rot**, Freispiele Rot 66–90 % plus **Blau 4–18 %,
Gelb 4–11 %, Gruen 1–5 %**. Diese Bunt-Zunahme kommt **nicht** von umgefaerbten Symbolen,
sondern (a) vom roten Hintergrund, der durch leere Zellen scheint, und (b) von einer anderen
Symbolmischung. **Wer nur das Feld misst, zieht hier den falschen Schluss.**

## Die zweite Bonusstufe: dieselbe Welt, Rot in den Anschlag **[GEMESSEN]**

| Box | FS Stufe 1 | FS Stufe 2 |
|---|---|---|
| `100,25,240x85` | RGB 22,**3**,**5** — S 84,0 | RGB 36,**0**,**0** — **S 100,0** |
| `1900,30,200x280` | RGB 22,**2**,**3** — S 84,0 | RGB 32,**0**,**0** — **S 100,0** |
| `1760,320,100x300` | S 48,3 | S 76,3 |
| `420,215,35x730` Rahmen | S 16,7 / H 293,8° | S 24,6 / H 307,0° |

Die Eskalation der zweiten Stufe ist **kein neues Bild**, sondern: **Gruen- und Blaukanal auf
exakt 0 druecken und Rot anheben.** Aus 22,3,5 wird 36,0,0. Saettigung von 84 auf den
Maximalwert 100. Das ist eine Ein-Parameter-Steigerung, kein zweites Asset.

## Der Uebergang **[GEMESSEN, Vollbild-YAVG]**

| PTS | Y (Vollbild) | Was |
|---|---|---|
| bis 25,5 | 53,5 | Basis steht |
| 25,5–26,3 | 55,3 → 48,2 | Walzen loesen sich auf |
| **27,53** | **77,8** | **Feuerblitz, +45 % ueber Basis** |
| 28,3–28,5 | 44,8 → 40,7 | Absturz ins Schwarze |
| 29,0 | 42,8 | rotes Siegel blitzt |
| 29,5–30,3 | 38,3 | **Schwarzhalt, 0,8 s** |
| 30,5–31,0 | 45,9 → 52,2 | neue Welt faehrt hoch |

Gesamtdauer **5,5 s**. Die Dramaturgie ist **hell → schwarz → hell**, nicht „umblenden".
Der Blitz bei 27,53 s ist der hellste Frame der ganzen Sequenz; unmittelbar danach der
dunkelste. **Spitze und Loch liegen 0,8 Sekunden auseinander.**

Zweite Stufe (96,0–106,5 s): dieselbe Dramaturgie, aber **10,5 s** lang, mit einem
Dunkelhalt von 99,0 bis 102,8 s (3,8 s), auf dem die Karte „Spins 10" steht.

## Gewinnpraesentation **[BEOBACHTET/GEMESSEN]**

Kein Overlay auf dem Feld, sondern eine **eigene, vollformatige Illustration**: dieselbe Kirche
aus neuer Kameraposition, Blick durch das Mittelschiff auf eine Guillotine, brennendes
Pentagramm im Boden, Kerzenreihen, im Vordergrund Ziegen-, Wolfs- und Rabenfiguren als
Ruecken-Silhouetten.

Der Betrag steht in **weissen, handgezogenen Pinselziffern** — kein Gold. Umfeld
(`1760,320,100x300`) faellt auf Y 0,7, die Ziffern liegen bei Y 250+.
Das ist der einzige der vier Titel, der **nicht** auf Gold setzt; er bleibt bei seinen zwei
Farbfamilien Rot und Knochenweiss.

---

# 4. Bushido Ways xNudge — nur die Faerbung zweier Stoffbahnen

Quelle: `bushido no limit part 1.mov` (Basis, Intro, Freispiele),
`bushido no limit part 2.mov` (Freispiele, Abschluss, Rueckkehr).
Korrelationen ausschliesslich innerhalb von Teil 1 gerechnet.

## Gefundene Zustaende **[GEMESSEN, PTS]**

| Zustand | Zeitfenster | Kennzeichen |
|---|---|---|
| Basisspiel | p1 2,5–20,75 s; p2 ab 45,66 s | **blaue** Noren-Banner links und rechts |
| **Bonus-Intro** | p1 **20,748–23,465 s** (2,72 s) | Samurai, rote Fahne, „8 SHOGUN SPINS" |
| Freispiele | p1 23,48–53 s; p2 0–42,0 s | **rote** Noren-Banner |
| Bonus-Abschluss | p2 42,16–45,63 s (3,47 s) | goldene Kabuto-Maske, „GESAMTGEWINN 42.85" |

## Der Vergleich — dieselbe Box in beiden Zustaenden **[GEMESSEN]**

Basis = `p1 12,0 s`, Freispiele = `p1 49,5 s`.

| Box | Was | Basis (RGB / Y / S / Hue) | Freispiele (RGB / Y / S / Hue) | r |
|---|---|---|---|---|
| `160,40,180x370` | Banner links | **29,45,75** / 43,5 / 60,0 / **219,3°** | **103,23,19** / 47,1 / 81,5 / **1,1°** | **0,933** |
| `1810,40,180x370` | Banner rechts | 42,69,105 / 66,6 / 59,5 / 215,3° | 109,31,28 / 60,4 / 77,8 / 344,7° | **0,934** |
| `30,110,120x360` | Himmel links | 38,60,88 / 56,3 / **57,5** / 213,9° | 64,64,88 / **67,7** / **35,3** / 243,0° | **0,948** |
| `30,750,320x300` | brennendes Dorf | 161,88,61 / 107,7 / 54,8 / 10,5° | 174,88,59 / 111,8 / 59,8 / 10,8° | 0,781 |
| `390,220,60x830` | **Rahmenpfosten links** | **86,42,25 / 53,7 / 71,6 / 16,5°** | **86,42,25 / 53,7 / 71,4 / 16,5°** | **0,998** |
| `480,50,1150x95` | oberer Querbalken | 103,58,39 / Ymed 75,8 / **Yp95 90,3** | 113,66,45 / Ymed 77,8 / **Yp95 141,3** | 0,675 |

Das ist der sparsamste Moduswechsel der vier Titel:

1. **Zwei Stoffbahnen werden umgefaerbt.** Dasselbe Tuch (r = 0,93), Farbton **219° → 1°**,
   also **+142° von Indigo nach Zinnober**, Saettigung 60 → 81,5, Luma **+8 %**. Das Wappen,
   die Faltenzeichnung, die ausgefransten Kanten und die Bindeschnuere sind identisch.
2. **Der Himmel wird heller und blasser**: Luma **+20 %**, Saettigung von 57,5 auf 35,3, also
   **−39 %**. Rauch statt Daemmerung. Farbton nur +29°.
3. **Das brennende Dorf aendert sich nicht** (Y +4 %, Hue 10,5° → 10,8°). Das Feuer war schon
   im Basisspiel da; es ist der gemeinsame Nenner, an dem der Wechsel gemessen wird.
4. **Der Rahmen ist pixelgleich** (r = 0,998, RGB-Median identisch auf die Einerstelle).
5. Am oberen Querbalken glimmen die vier Kerben (`I II III IIII`) auf. Messbar **nur im
   oberen Perzentil**: Median 75,8 → 77,8 (+3 %), aber **Yp95 90,3 → 141,3 (+56 %)**.
   Das ist die Signatur eines kleinen selbstleuchtenden Elements auf einer unveraenderten
   grossen Flaeche — Median ruehrt sich nicht, die Spitze springt.

## Farbrollentausch **[BEOBACHTET]**

Im Basisspiel sind die Weltbanner **blau**. In den Freispielen sind die Weltbanner **rot**, und
der **neue** Zaehler („N SHOGUN SPINS", rechts) haengt auf einem **blauen** Banner. Blau und Rot
tauschen die Rollen: was Grundton war, wird Akzent, und umgekehrt. Der Zaehler haengt dabei an
derselben Art Aufhaengung wie die Weltbanner — er ist ein drittes Noren, kein UI-Kasten.

## Der Uebergang **[GEMESSEN, Box `160,40,180x370`]**

| Von → Nach | letzter Frame davor | erster Frame danach | Dauer |
|---|---|---|---|
| Basis → Intro-Karte | 20,715 (Y 55,96 / H 292,4°) | **20,748** (Y 33,73 / H 165,3°) | **≤33 ms — harter Schnitt** |
| Intro-Karte → Freispiele | 23,465 (Y 33,72) | **23,482** (Y 49,81 / S 32,5) | **≤17 ms — harter Schnitt** |
| Freispiele → Abschlusskarte | p2 42,013 (Y 50,36 / H 166,6°) | p2 **42,163** (Y 36,65 / H 291,2°) | ≤150 ms — harter Schnitt |
| Abschlusskarte → Basis | p2 45,630 (Y 36,66) | p2 **45,663** (Y 55,60) | **≤33 ms — harter Schnitt** |

**Bushido blendet nirgends.** Vier Zustandswechsel, vier Schnitte. Die Intro-Karte steht
**2,72 s** — die kuerzeste Zeremonie der vier Titel. Nach dem Schnitt in die Freispiele laeuft
noch ein leises Nachziehen von 900 ms (Y 49,81 → 50,66, S 32,5 → 33,8); das ist das Feuer im
Hintergrund, das anzieht, kein Uebergangseffekt.

Beachtenswert: beim Austritt springt die **Welt zuerst zurueck** (42,163 s: Banner wieder blau),
und **erst darueber** liegt die Abschlusskarte. Die Karte wird also im Basiszustand gezeigt,
nicht im Bonuszustand. Die Karte dimmt die Welt dabei auf Y 36,65 gegen Y 55,60 = **66 %** —
ein sehr viel schwaecheres Abdunkeln als bei True Grit (22 %).

## Gewinnpraesentation **[BEOBACHTET]**

Vergroesserte **goldene Kabuto-Maske mit Oni-Gesicht** auf einem schwarzen Tuscheklecks
(ausgefranste Pinselrandkante, kein weicher Schatten). „GESAMTGEWINN" in **roter Pinselschrift**,
der Betrag in **goldenen Blockziffern mit Metallschliff**. Kein eigener Hintergrund — die Welt
bleibt sichtbar und wird nur leicht gedimmt.

---

# Synthese — wie viel aendert sich, und was bleibt gleich?

## Die vier Titel nebeneinander **[GEMESSEN]**

| | Tombstone R.I.P | True Grit Redemption 2 | Blood & Shadow 2 | Bushido Ways |
|---|---|---|---|---|
| **Hintergrund** | **getauscht** (r −0,20) | **identisch** (r **0,999**) | **getauscht** (r 0,01–0,05) | **identisch** (r 0,948) |
| Luma Hintergrund | 139,3 → 50,0 (**−64 %**) | 80,6 → 55,0 (−32 %) | 26,3 → 9,3 (−65 %) | 56,3 → 67,7 (**+20 %**) |
| Saettigung Hintergrund | 8,1 → 86,0 (**×10,6**) | 24,5 → 17,6 (**−28 %**) | 21,4 → 84,0 (×3,9) | 57,5 → 35,3 (**−39 %**) |
| Farbton-Drehung | 21° → 10° (−11°) | 224° → 284° (**+60°**) | 226° → 352° (**+126°**) | 219° → 1° (**+142°**) |
| **Rahmen** | Geometrie gleich, Flaeche neu (r −0,25) | identisch (r 0,985) | identisch (r **0,926**) | **pixelgleich** (r **0,998**) |
| Luma Rahmen | 67,7 → 66,7 (**±1 %**) | 29,1 → 22,1 (−24 %) | 32,5 → 36,0 (**+11 %**) | 53,7 → 53,7 (**±0 %**) |
| **Symbolgrafik** | unbunt in beiden (Smed **0,0 / 0,0**) | unveraendert | unveraendert (ΔS ≤ 3 Pkt) | unveraendert |
| **Neue Ebene** | Multiplikatorplakette, Lava, Funken | **Pro-Zellen-Multiplikator**, Laterne an | Kerzenzaehler, Sammelleiste, Ziegenfiguren | Zaehler-Noren, gluehende Kerben |
| **Intro-Dauer** | **12,4 s** (2 Karten) | 5,2 s (1 Tafel) | 5,5 s (Ritual-Animation) | **2,72 s** (1 Karte) |
| **Uebergangsart** | Schnitt, dann 550 / 935 ms Blenden | reine Blenden 720 / 750 ms | Blitz → Schwarzhalt → Aufbau | **nur Schnitte** |
| **Austritt** | 1,15 s | 1,05 s | (nicht im Korpus) | ≤33 ms Schnitt |
| Verhaeltnis Ein : Aus | **11 : 1** | 5 : 1 | — | ~82 : 1 |

## Antwort auf die zentrale Frage

**Was sich aendert, ist die Welt. Was gleich bleibt, sind die Symbole und die Fassung.**

Bei allen vier Titeln — ueber vier voellig verschiedene Medien hinweg — gilt:

1. **Die Symbolgrafik wird nie angefasst.** Tombstone misst in Basis und Bonus einen
   Saettigungsmedian von exakt 0,0 % im Walzenfeld. Blood & Shadow zeigt dieselbe
   Pergamentkachel mit 35,9 % gegen 34,7 % Saettigung. True Grit legt Multiplikatorzahlen
   **auf** die Symbole, statt sie zu ersetzen. Bushido veraendert am Feld gar nichts.
   Das Symbolset ist der Ausweis des Spiels — es wird nicht umgefaerbt, nicht neu gezeichnet,
   nicht ausgetauscht.

2. **Das Walzenfenster behaelt seine Geometrie.** Vier von vier: r = 0,926 / 0,985 / 0,998,
   und bei Tombstone stimmen Nagelloecher und Metallflicken auf den Pixel, obwohl die
   Oberflaeche neu gemalt ist. **Der Rahmen ist die Konstante, an der das Auge sich festhaelt.**

3. **Wo der Hintergrund getauscht wird, bleibt der Rahmen auf seinem Luma-Band stehen** —
   Tombstone ±1 %, Blood & Shadow +11 %, Bushido ±0 %. Waehrend die Welt um 64 % dunkler oder
   20 % heller wird, ruehrt sich die Fassung nicht. Das ist der Grund, warum die Freispiele
   nicht wie ein anderes Spiel wirken.

   **Die Ausnahme bestaetigt die Regel:** True Grit senkt den Rahmen um 24 % mit — weil dort
   das *ganze Bild* eine einzige Farbabstimmung ist (r = 0,999 auch am Rahmen). Wer den
   Hintergrund nicht tauscht, darf den Rahmen mitziehen. Wer ihn tauscht, darf nicht.

4. **Die Weltaenderung laeuft ueber genau eine dominante Achse pro Titel:**
   * Tombstone: **Saettigung** (×10,6, 8,1 → 86,0 %) — von unbunt nach vollbunt.
     Der Farbton dreht dabei nur um **−11°** (21,3° → 10,2°). Die Welt bleibt orange-braun,
     sie wird nur von Grau **eingefaerbt**.
   * True Grit: **Farbton** (+60°) bei *sinkender* Saettigung — von blau nach violett.
   * Blood & Shadow: **Farbton** (+126°) und Saettigung (×3,9) — von blau nach rot.
   * Bushido: **Farbton der Textilien** (+142°) bei fast gleicher Helligkeit — von indigo
     nach zinnober.

   Keiner der vier dreht alles gleichzeitig. **Eine Achse fuehrt, die anderen folgen leicht
   oder halten still.** Es gibt genau zwei brauchbare Wege: **Farbton stark drehen** (60–142°)
   **oder** **Saettigung stark aendern** (×3,9 bis ×10,6 hoch, oder −28 bis −39 % runter).

## Die Rangfolge des Aufwands **[VERMUTET, aus den Messungen abgeleitet]**

Wenn der Kunde nur ein Budget fuer *eine* Zustandsaenderung hat, ist Bushido die Antwort:

| Stufe | Was gebaut wird | Beispiel | gemessener Effekt |
|---|---|---|---|
| **1 — billigste** | **zwei Textilbahnen umfaerben** + einen kleinen Emissionsanteil | Bushido | Farbton +142°, Yp95 am Balken +56 % |
| 2 | Farbrotation ueber das ganze Bild + eine Lichtquelle einschalten | True Grit | Hue +60°, Laterne +65 % Luma |
| 3 | Hintergrund austauschen, Rahmen behalten und *gegen* die Welt abstimmen | Blood & Shadow | BG r 0,01, Rahmen r 0,93 |
| 4 — teuerste | Hintergrund **und** Rahmenoberflaeche neu malen | Tombstone | alles r ≈ 0, Symbole unveraendert |

Stufe 1 kostet ein Asset-Duplikat mit anderem Farbton. Stufe 4 kostet zwei komplette Welten.
**Alle vier fuehlen sich beim Spielen wie ein Ereignis an.** Der Unterschied ist nicht Qualitaet,
sondern Preis.

## Wo der neue Zaehler haengt **[BEOBACHTET, vier von vier]**

Keiner der vier legt eine UI-Box in die Szene. Der Bonuszaehler haengt **immer an einem
bereits vorhandenen Moebel**:

* Tombstone: an derselben Kette wie das R.I.P-Schild, an derselben Stelle, gleiche Plakettenform.
* True Grit: in derselben steinernen Raute, die im Basisspiel `IX` zeigt.
* Blood & Shadow: als Kerze auf dem Giebel des Walzenrahmens, plus Sammelleiste in der
  Sockelleiste, die schon vorher da war (`0/20` im Basisspiel).
* Bushido: als drittes Noren an derselben Bambusstange wie die Weltbanner.

Zusaetzlich haben **alle vier** an derselben Stelle unten rechts ein weisses, abgerundetes
Rechteck mit der Restspielzahl — das ist Plattform-Chrome, kein Spielasset — und, wenn gekauft,
unten links die Zeile „GESAMTKOSTEN <Betrag>".

## Wie ein Ereignis inszeniert wird — die vier Dramaturgien

| Titel | Form | Kernzahl |
|---|---|---|
| Tombstone | **Loeschen, dann anzuenden**: harter Schnitt auf eine *monochrome* Figurenkarte (Kanalabstand faellt von 19,9 auf **5,7**), dann Kreuzblende in die Ortskarte (S 2,2 → 20,0 in 550 ms), dann Zuenden (935 ms) | Palettentreppe 8 → 12 → 62 → 86 % Saettigung |
| True Grit | **Vorhang**: eine einzige Abdunkelungsebene mit **konstantem** Wert Y 17,6, darauf eine haengende Leinwand | 4 verschiedene Ereignisse, alle bei Y **17,6** |
| Blood & Shadow | **Ritual**: Feuerblitz (Y 77,8, +45 % ueber Basis) → Absturz → **0,8 s Schwarzhalt** → Aufbau | hellster und dunkelster Frame **0,8 s** auseinander |
| Bushido | **Schnittfolge**: vier Zustandswechsel, vier harte Schnitte, keine einzige Blende | Intro **2,72 s**, Rueckweg **≤33 ms** |

Die Gemeinsamkeit: **kein Titel blendet direkt von der Basiswelt in die Bonuswelt.** Zwischen
den beiden Zustaenden liegt immer entweder ein Schnitt oder ein Dunkelwert. Es gibt nie eine
Kreuzblende Basis → Bonus, in der beide Welten gleichzeitig sichtbar sind.

## Gewinnpraesentation — vier Varianten desselben Prinzips

| Titel | Traeger | Ziffern | Umfeld |
|---|---|---|---|
| Tombstone | angenagelter Papierbogen mit gemalter Szene | gelbe Blockziffern (255,205,40) | Y 50,0 → **13,5** (auf 27 %) |
| True Grit | aufgerissene Leinwand mit gluehenden Rissraendern | Goldguss mit Rissen | Y 55,0 → **17,6** (auf 32 %) |
| Blood & Shadow | eigene Vollbild-Illustration, neue Kamera | **weisse Pinselziffern** | Y 22,9 → **0,7** (auf 3 %) |
| Bushido | goldene Kabuto-Maske auf Tuscheklecks | Goldblock mit Metallschliff | Y 55,6 → **36,7** (auf 66 %) |

Prinzip in einem Satz: **Die Zahl wird nicht heller gemacht, das Umfeld wird ausgeschaltet.**
Tombstone erreicht ein Verhaeltnis Karte zu Umfeld von 7,2 : 1, True Grit rund 11 : 1.
Bushido dimmt am wenigsten (auf 66 %) — und ist der Titel, der die Karte im **Basiszustand**
zeigt, wo die Welt ohnehin ruhiger ist.

---

# Was daraus fuer einen Prompt-Satz folgt

Fuer ein Asset-Paket mit zwei Zustaenden braucht der Kunde pro Spiel:

**Immer identisch, nur einmal bauen:**
* Symbolsatz (alle Symbole, alle Kacheln) — **null Aenderung**
* Walzenfenster-Geometrie und Zellraster — **null Aenderung**
* Logo — null Aenderung

**Zweimal bauen, als Paar:**
* Hintergrund in zwei Fassungen — entweder als zwei Bilder (Tombstone, Blood & Shadow) oder
  als ein Bild mit zwei Farbabstimmungen (True Grit, Bushido)
* Rahmen: bei Tombstone-Aufwand mit **Glut in denselben Rissen**, die im Basiszustand dunkel
  sind; sonst dasselbe Asset, Luma **nicht** mitverschieben (±1 % bis +11 %)
* die zwei bis drei Stoff-/Schild-/Plaketten-Elemente in zwei Farbtoenen

**Nur fuer den Bonus:**
* eine Emissionsebene fuer Kanten und Kerben (erkennbar daran, dass sie nur das obere
  Perzentil hebt: Median +3 %, Yp95 +56 %)
* eine Partikelebene (Funken, Asche, Rauch)
* eine Zaehlerplakette **in der Form eines im Basisspiel schon vorhandenen Moebels**
* eine Intro-Karte (eine oder zwei) und eine Abschlusskarte
* **eine einzige** Abdunkelungsebene mit festem Wert, die fuer Intro, Gewinnkarte,
  Zusatzkauf und Abschluss wiederverwendet wird

**Zahlenvorgaben, die sich aus dem Korpus ableiten lassen [GEMESSEN → VERMUTET]:**
* **Genau eine** der beiden Achsen stark bedienen, nicht beide halb:
  * Farbtonweg: Drehung **60° bis 142°** (True Grit 60°, Blood & Shadow 126°, Bushido 142°).
  * Saettigungsweg: Faktor **×3,9 bis ×10,6** hoch (Tombstone ×10,6, Blood & Shadow ×3,9)
    **oder** −28 % bis −39 % runter (True Grit, Bushido). Nie „ein bisschen".
  * Tombstone geht den Saettigungsweg und dreht den Farbton nur um −11° — das reicht,
    weil die Saettigung von 8 auf 86 % geht.
* Luma des Rahmens bei getauschtem Hintergrund: **±1 % bis +11 %**, Zielwert **±5 %**.
  Bei durchgehender Farbabstimmung des ganzen Bildes darf der Rahmen mitgehen (True Grit −24 %).
* Luma des Hintergrunds: **−65 % bis +20 %** — die Richtung ist frei, der Betrag muss gross sein.
* Intro-Dauer: **2,7 s bis 12,4 s**; Rueckweg **≤33 ms bis 1,15 s**. Der Rueckweg ist
  in allen Faellen **mindestens fuenfmal kuerzer** als der Hinweg.
* Abdunkelung fuer Karten: auf **3 % bis 66 %** der Weltluma, mit **einem** festen Wert pro Spiel.

---

# Anhang A: Kaufmenues der vier Titel **[BEOBACHTET/GEMESSEN]**

Alle drei aufgezeichneten Menues (Tombstone, True Grit, Blood & Shadow) sind **gleich gebaut**:

* Zwei Gruppen mit je einer **pinken Pillen-Ueberschrift**: `⚡ Nolimit Bonus` (die Feature-Kaeufe)
  und `⋙ Nolimit Booster` (Einsatzmodifikatoren). Die Pille ist Plattform-Chrome, kein Spielasset.
* Karten im Querformat, **weisser Rand mit gerissener Kante**, rechts eine schmale
  **goldgelbe Leiste**. Auf jeder Karte ein **Miniaturbild des eigenen Features** mit dem
  Feature-Namen **in der Schrift des Spiels** — nie ein generisches Icon.
* Der **Preis steht unter der Karte**, mittig, als Kirsch-Glyphe + Zahl. Nicht auf der Karte.
* Rechts ausserhalb: Einsatz-Stepper (`−` / `+`) und der Spin-Knopf.

| Titel | Bonus-Optionen (Preis in Einsaetzen) | Booster-Optionen |
|---|---|---|
| Tombstone R.I.P | HANG EM HIGH 8 Freespins **70** · BOOTHILL 10 Freespins **3 000** | xBET **1,10** |
| True Grit Redemption 2 | RECKONING SPINS **66** · VENGEANCE SPINS **239** · LUCKY DRAW (25/50/25 %) **260** · REDEMPTION SPINS **669** | BONUS **1,50** · GRITTY 5x **7,50** · GRITTIER 20x **30** · GRITTIEST 500x **1 869** |
| Blood & Shadow 2 | 6 HALIFAX GIBBET Spins **100** · LUCKY DRAW (40/40/20 %) **240** · 10 REIGN OF TERROR Spins **500** | xBET **2,50** · 100 % Split-Wild 1 Spin **66** |

Ablesbare Staffelung:

* **Zwei bis vier** Bonus-Optionen, **eins bis vier** Booster.
* Preisspreizung innerhalb der Bonus-Gruppe: True Grit **66 → 669** (×10,1),
  Blood & Shadow **100 → 500** (×5), Tombstone **70 → 3 000** (**×42,9**).
* Die **LUCKY-DRAW-Karte** ist ein Zufallsmix aus den anderen Optionen und wird **zwischen**
  der zweitteuersten und der teuersten Option eingepreist (True Grit 260 gegen 239/669;
  Blood & Shadow 240 gegen 100/500). Sie ist grafisch als einzige mit **Prozentzahlen** beschriftet.
* Die Booster-Reihe steigt bei True Grit multiplikativ: 1,50 → 7,50 → 30 → 1 869
  (×5, ×4, ×62). Der letzte Sprung ist bewusst brutal.
* Der Kauf laeuft ueber **ein zweites, pinkes Plattform-Modal** („Die Gesamtkosten … werden bei
  jeder Drehung von Ihrem Guthaben abgezogen", Knopf `AKTIVIEREN`, Haken „Nicht erneut anzeigen").
  Das ist bei Tombstone und True Grit pixelgleich — Stake-Engine-Chrome, nicht vom Studio.

---

# Anhang B: Beweismittel

Alle Frames per `ffmpeg -ss <t> -i <datei> -frames:v 1` (Seek **vor** Input), Zeit in Sekunden
PTS. Quelle immer `C:\Users\noski\Desktop\SLOT REF CORPUS\ways\`. Alle Aufnahmen 2114x1178, VFR.

| Kuerzel | Datei | Zeiten (s) |
|---|---|---|
| `tomb1_*` | `tombstone rip part 1.mov` | 16,5 · 19,5 |
| `tomb_*` | `tombstone rip part 2.mov` | 1 · 3 · 7,8 · 8,5 · 11 · 12 · 16 · 17 · 19 · 30 · 42 · 43 · 60 · 102 · 103 · 168 · 174 · 216 · 228 · 262 · 264 · 265,5 · 267,5 · 268 · 269 · 269,5 · 270 · 270,3 |
| `tg_*` | `True Grit Redemption 2.mov` | 8 · 9 · 10 · 10,5 · 12 · 18 · 20 · 22 · 23 · 24 · 25 · 26 · 30 · 34 · 44 · 52 · 66 · 70 · 84 · 100 · 128 · 130 · 148 · 156 · 158 · 160 · 162 · 163 · 164 |
| `bs_*` | `blood & shadow 2 no limit part 1.mp4` | 5 · 6 · 7,5 · 9 · 12 · 15 · 18 · 19,5 · 22 · 26 · 27 · 28 · 29 · 30 · 31 · 32 · 42 · 45 · 51 · 57 · 63 · 72 · 78 · 81 · 100 · 102 · 104 · 108 · 112 · 117 · 120 · 126 · 130 · 138 |
| `bu1_*` | `bushido no limit part 1.mov` | 4,5 · 6 · 9 · 12 · 13,5 · 16,5 · 19,5 · 21 · 22,5 · 25,5 · 27 · 31,5 · 37,5 · 43,5 · 46,5 · 49,5 |
| `bu2_*` | `bushido no limit part 2.mov` | 12 · 30 · 44 · 47 · 49,5 |

**Messwerkzeuge** (im Arbeitsverzeichnis, wiederverwendbar):

* `znb_sheet.py <video> <praefix> <t0> <t1> <schritt> <spalten> <out.png> [breite]` —
  Kontaktbogen zum Auffinden der Zustaende.
* `znb_pts.py` / `znb_track.py <video> <t0> <t1> <x> <y> <w> <h>` — Uebergangsmessung.
  Dekodiert das Fenster mit `-copyts -vsync 0`, croppt auf die Box, laeuft durch
  `signalstats` und `metadata=print`, gibt **pro echtem Frame** `pts_time`, `YAVG`, `SATAVG`,
  `HUEAVG` aus. Damit ist jede Millisekundenangabe in diesem Dokument nachpruefbar.
  Achtung: `signalstats` liefert Y im Videobereich (16–235); Umrechnung
  `Y_voll = (Y_video − 16) × 255 / 219`.
* `znb_cmp.py <spec.json>` — Boxvergleich ueber mehrere Zustaende (RGB-Median, Y-Median/Mittel/
  p05/p95/Std, S-Median/Mittel/p95, zirkularer Hue-Median ueber Pixel mit S>12, Kanalabstand).
  Zeichnet die Boxen zur Kontrolle in die Frames.
* `znb_corr.py <spec.json>` — Pearson-Korrelation der Luma-Struktur derselben Box in zwei
  Zustaenden. **Der entscheidende Test dieses Dokuments.** r ≈ 1 = dasselbe Bild, nur umgefaerbt.
  r ≈ 0 = anderes Bild. r < 0 = dieselbe Zeichnung mit **invertierter** Hell-Dunkel-Verteilung
  (Glut in den Rissen).
* `znb_col.py <spec.json>` — Anteil klar bunter Pixel (S>40 bzw. S>60 bei V>25) und
  Farbtonverteilung in sechs Sektoren.

**Methodische Warnungen aus dieser Untersuchung:**

1. **Korrelationen nie ueber zwei Aufnahmen hinweg rechnen.** `tombstone part 1` und
   `part 2` sind um rund 16 px horizontal und 20 px vertikal gegeneinander verschoben; der
   Kontrolltest am Lautsprecherknopf ergab r = 0,03 statt 0,93. Innerhalb einer Aufnahme
   stimmt der Test (r = 0,93 an derselben Stelle).
2. **Boxen duerfen sich nicht ueberlappen.** Eine Fensterbox, die das Logo mitfasst, meldet
   r = 0,91 fuer einen Hintergrund, der in Wahrheit komplett getauscht ist.
3. **Das Walzenfeld gesamt ist kein Symbolmass.** Die Symbolmischung aendert sich mit dem
   Modus; der Hintergrund scheint durch leere Zellen. Immer **dasselbe Symbol** in beiden
   Zustaenden aufsuchen und einzeln messen.
4. **Ein selbstleuchtendes Detail sieht man nicht im Median.** Bushidos gluehende Kerben
   heben den Median um 3 %, das 95. Perzentil um 56 %. Wer nur Mittelwerte misst, uebersieht sie.
