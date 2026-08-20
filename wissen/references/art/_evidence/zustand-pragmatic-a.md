# Zustandsdesign — Pragmatic Play, Teil A: Sugar Rush 1000, Gates of Olympus 1000

Frage, die dieses Dokument beantwortet: **Wie viel aendert sich beim Sprung Basisspiel → Freispiele,
und was bleibt gleich, damit man das Spiel noch wiedererkennt?**

Quelle: `C:\Users\noski\Desktop\SLOT REF CORPUS\pragmatic-08-08\`
Aufnahmen 2194×1242, H.264, **VFR**. `r_frame_rate 60/1` luegt; `avg_frame_rate` liegt bei
57.5–57.6. Die Container-PTS laufen im 1/60-Raster, aber Frames werden wiederholt
(showinfo-Checksummen doppeln sich) — **daher nie Frames zaehlen, immer PTS lesen**.
Alle Zeitangaben sind PTS-Sekunden.
Frames gezogen mit `ffmpeg -ss <t> -i <datei> -frames:v 1` (Seek VOR `-i`).
Zeitverlaeufe gemessen mit `ffmpeg -ss t -copyts -i f -vf "crop=…,showinfo" -f null -`;
das liefert pro Frame exakte `pts_time` plus Y/U/V-Mittel der Box, ohne ein einziges Bild zu
schreiben. (Achtung: mit `-copyts` wirkt `-t` als End-Zeitstempel, nicht als Dauer.)

Tags: **[GEMESSEN]** aus Pixeln gerechnet · **[BEOBACHTET]** am Bild abgelesen · **[VERMUTET]** Schluss.

Y = BT.601-Luma 0..255. S = HSV-Saettigung in %. H = HSV-Hue in Grad (Kreis-Median).
`hf_std` = Std nach Abzug eines 5×5-Boxblurs (0.5 = glatt, 8-15 = gemalte Struktur, >20 = Korn).
`MAD` = mittlere absolute RGB-Differenz Pixel gegen Pixel zwischen zwei Bildern derselben Box.

**Vergleichsregel:** jeder Zustandsvergleich benutzt DIESELBE Box in beiden Zustaenden.
Box-Koordinaten stehen bei jeder Zahl (x,y,w,h im 2194×1242-Original).

---

## Der Kernbefund vorweg

Die beiden Titel loesen dieselbe Aufgabe auf **zwei verschiedene Arten**, und beide sind
billiger, als der Effekt vermuten laesst.

> **Gates friert das Spielbrett ein und tauscht nur das Gemaelde dahinter.
> Sugar Rush behaelt jedes Objekt und dreht den ganzen Farbkreis um rund 55 Grad.
> Beide lassen Logo und Symbolpalette voellig unberuehrt.**

Gemessen, gleiche Box in beiden Zustaenden, Kontrollpaar = zwei Frames desselben Zustands.
MAD = mittlere absolute RGB-Differenz Pixel gegen Pixel.

**Gates of Olympus 1000**

| Box | was | Kontrolle | Basis↔Freispiele |
|---|---|---|---|
| `700,250,700,400` | leeres Walzenfeld (beide leer) | — | **0.63** |
| `1900,155,240,55` | Logo „OLYMPUS" | 1.26 | **4.09** |
| `430,100,200,20` | Goldrahmen oben | 1.60 | **4.41** |
| `30,1035,210,95` | Hintergrund Boden links | 0.16 | **42.69** |
| `60,20,220,60` | Hintergrund Himmel oben links | 10.13 | **59.03** |
| `700,1150,300,55` | Hintergrund Boden unten | 0.56 | **68.15** |

**Sugar Rush 1000**

| Box | was | Kontrolle | Basis↔Freispiele |
|---|---|---|---|
| `1935,285,190,90` | Logo-Ziffern „1000" | 0.71 | **1.70** |
| `1930,170,200,90` | Logo-Wort „RUSH" | 0.75 | **2.39** |
| `700,470,600,180` | Walzenfeld Mitte | 0.17 | **14.48** |
| `360,520,32,300` | Gehaeusesteg links | 0.07 | **16.48** |
| `2035,500,150,320` | Hintergrund rechts | 0.27 | **23.92** |
| `600,1085,300,35` | Bedienkonsole unten | 0.38 | **58.16** |

Gates: Feld 0.63 — das ist JPEG-Rauschen, **dasselbe Bild**; Hintergrund 42–68 — **ein anderes
Bild**. Nichts dazwischen. Sugar Rush: alles zwischen 14 und 58, nur das Logo bei 1.7–2.4.

Daraus folgen zwei Bauanweisungen, nicht eine:

**A (Gates): ein Zustandswechsel ist ein Hintergrund-Austausch plus zwei UI-Ebenen plus ein
Uebergangseffekt. Sonst nichts.**
**B (Sugar Rush): ein Zustandswechsel ist eine Hue-Rotation von +55° auf alles Farbige, mit
vier Ausnahmen — Logo, Symbole, Weiss, und der unterste Farbstreifen des Feldes.**

Der Spieler erkennt das Spiel in beiden Faellen wieder, weil **das, worauf er direkt schaut,
stehen bleibt**: die Symbole (Hue-Histogramme in beiden Titeln deckungsgleich) und der
Grundton, gegen den er sie liest. Das Ereignis entsteht am Rand, nicht in der Mitte.

Und die Haelfte, die man leicht uebersieht: **der Uebergang ist laenger und teurer als der
Zielzustand.** Gates braucht 6.35 s von der letzten Basisspiel-Drehung bis zum ersten
Freispiel, davon 5.75 s Karte; Sugar Rush 4.73 s, davon 3.38 s Karte. Wer nur einen zweiten
Zustand baut und keinen Uebergang, hat das Ereignis nicht gebaut.

---

## 1 — Gates of Olympus 1000

Dateien:
`gates-of-olympus-1000_aufnahme_basegame.mov` (130.226 s, 7501 Frames, avg 57.62 fps)
`gates-of-olympus-1000_aufnahme_freispiele-scatter-trigger.mov` (144.250 s, 8292 Frames, avg 57.48 fps)

### 1.1 Gefundene Zustaende (PTS aus der Freispiel-Aufnahme)

| Zustand | von | bis | Dauer | gezogene Frames |
|---|---|---|---|---|
| BASISSPIEL (Kaufdialog + Drehungen) | 0.00 | 11.3833 | 11.38 s | 8.5 s, 28.3 s* |
| Dunkelblende | 11.4333 | 11.4667 | **33 ms** | 11.44 s |
| BONUS-INTRO „GRATULATION! SIE GEWINNEN 15 FREE SPINS" | 11.4833 | 17.2333 | **5.75 s** | 11.50 s, 12.0 s |
| Blitz-Wischer (Uebergang) | 17.1333 | 17.7333 | **600 ms** | 17.26 / 17.47 / 17.53 / 17.62 / 17.70 s |
| FREISPIELE | 17.7333 | 77.15 | | 33.0 s, 35.3 s*, 60.0 s |
| GEWINNPRAESENTATION „NICE!" (1) | 77.15 | ~90.9 | ~13.8 s | 82.0 s, 87.5 s |
| FREISPIELE | ~91 | 114 | | 95.0 s |
| GEWINNPRAESENTATION „NICE!" (2) | 114 | ~128 | | 120.0 s |
| FREISPIELE | ~128 | 135.8500 | | |
| Dunkelblende | 135.8667 | 135.90 | **33 ms** | |
| ABSCHLUSSKARTE „GRATULATION … $27,90 IN 15 FREE SPINS" | 135.87 | 140.35 | **4.48 s** | 138.0 s |
| Blitz-Wischer zurueck | 140.80 | 141.18 | **380 ms** | |
| BASISSPIEL | 141.18 | 144.25 | | 143.0 s |

\* = Frames mit fast leerem Walzenfeld, gesucht ueber das Minimum der Luma-Streuung in der
Feldbox — die brauchbarsten Vergleichsframes, weil dort das Feld selbst sichtbar ist.

### 1.2 HINTERGRUND — komplett anderes Bild [GEMESSEN]

Vier Hintergrundboxen, jeweils identisch in beiden Zustaenden gemessen, auf den beiden
Leerfeld-Frames (Basis 28.3 s, Freispiele 35.3 s):

| Box (x,y,w,h) | Basisspiel RGB / Y / S / H | Freispiele RGB / Y / S / H | Delta |
|---|---|---|---|
| `60,20,220,60` Himmel oben links | 158,94,142 · Y 118.0 · S 42 · H 318 | 93,128,184 · Y 123.9 · S 50 · H 211 | **ΔH −107°**, ΔY +5.9 |
| `30,1035,210,95` Boden unten links | 146,68,5 · Y 86.3 · **S 96** · H 26 | 116,83,63 · Y 90.7 · **S 48** · H 16 | **S halbiert**, ΔY +4.4 |
| `2080,335,110,45` Himmel oben rechts | 211,187,163 · Y 194.4 · S 25 · H 350 | 138,157,164 · Y 147.6 · S 44 · H 248 | ΔY −47, ΔH −102° |
| `700,1150,300,55` Boden unten mitte | 122,89,3 · Y 88.1 · **S 98** · H 40 | 133,142,136 · Y 139.3 · **S 9** · H 116 | **S 98 → 9**, ΔY +51 |

Das Muster ist nicht „dunkler" oder „heller", sondern **Tageszeit- und Materialwechsel**:

- **Basisspiel:** Tempel bei Sonnenuntergang. Himmel rosa-magenta (H 315–320), Boden
  brennendes Orange mit **S 96–98** — praktisch reine Sattfarbe. Zwei Feuerschalen links und
  rechts oben, deren Flammen bis in die Logo-Ecke reichen. Marmor warm durchglüht.
- **Freispiele:** derselbe Tempel bei Nacht. Himmel blau (H 211), Boden **entsaettigt auf S 9–48** —
  aus dem gluehenden Gold wird kuehler, fast neutraler Marmor (133,142,136). Die Feuerschalen
  sind weg; an ihrer Stelle steht ein grosser Mond in der rechten oberen Ecke und ein
  Sternenfeld/Nebel oben links. [BEOBACHTET]
- Der **Luma bleibt in zwei von vier Boxen fast gleich** (+5.9 und +4.4). Der Wechsel wird also
  nicht ueber Helligkeit gefahren, sondern ueber **Hue-Rotation um rund 100 Grad und einen
  Saettigungs-Kollaps**. Das ist der Grund, warum das Spielbrett in beiden Zustaenden gleich gut
  lesbar bleibt: der Kontrast Feld-zu-Hintergrund aendert sich kaum.
- `hf_std` steigt im Hintergrund von 1.56–8.46 (Basis) auf 3.83–15.41 (Freispiele) — der
  Nachthintergrund traegt mehr gemalte Struktur (Sterne, Nebelschlieren, Marmorfugen) als der
  weichgezeichnete Sonnenuntergang. Korn (>20) gibt es in keinem der beiden.

### 1.3 RAHMEN — unveraendert [GEMESSEN]

| Box | Basisspiel | Freispiele | Delta |
|---|---|---|---|
| `420,98,220,24` Goldbalken oben | 236,194,66 · Y 194.6 · S 73 · H 41 | 236,192,66 · Y 193.7 · S 73 · H 47 | **ΔY 0.9 · ΔS 0 · ΔH 6°** |
| `322,400,28,300` Goldsteg links | 170,111,33 · Y 119.3 · S 77 · H 27 | 162,109,34 · Y 117.7 · S 77 · H 26 | ΔY 1.6 · ΔS 0 · ΔH 1° |

MAD auf dem Goldbalken: Kontrolle 1.60, Basis↔Freispiele 4.41 — der Rest ist der duenne
Himmelstreifen am oberen Boxrand, der sich mitaendert. **Der Rahmen wird nicht umgefaerbt,
nicht ausgetauscht, nicht ergaenzt.** Er ist in beiden Zustaenden dasselbe Gold
(S 73, H 41–47, Y 194).

Das ist die wichtigste einzelne Beobachtung fuer den Kunden: der Rahmen ist der Anker. Er
darf sich nicht bewegen, sonst verliert das Spiel seine Identitaet.

### 1.4 WALZENFELD — Pixel fuer Pixel identisch [GEMESSEN]

Box `700,250,700,400`, in beiden Zustaenden ein leeres Feld:

| | Basisspiel | Freispiele |
|---|---|---|
| RGB-Median | 84, 31, 71 | 84, 31, 71 |
| Y-Median | 51.9 | 51.9 |
| S / H | 62 / 314° | 62 / 314° |
| hf_std | 4.67 | 4.25 |
| **MAD gegeneinander** | | **0.63 (p99 = 4.0)** |

Und ueber die grosse Feldbox `450,200,1300,700`, dunkelste 12 % (= das Feld unter den Symbolen),
ueber vier Frames aus beiden Zustaenden: 55,22,48 / 55,21,47 / 55,22,47 / 55,22,47.
Y-Median 34.7 / 34.7 / 34.8 / 34.2.

**Zellenaufteilung, Spaltentrenner, das eingelegte Blitz-Wasserzeichen und der Verlauf von
oben nach unten sind unveraendert.** 6 Spalten × 5 Reihen in beiden Zustaenden.

### 1.5 SYMBOLPALETTE — unveraendert [GEMESSEN]

Hue-Histogramm aller Symbolpixel (S ≥ 45, Y ≥ 70) in der Feldbox `450,200,1300,700`,
aggregiert ueber 131 Basisspiel-Frames und 89 Freispiel-Frames (1 fps, dieselbe Box):

| Hue-Band | 0–30 | 30–60 | 60–90 | 90–120 | 150–180 | 180–210 | 270–300 | 300–330 | 330–360 |
|---|---|---|---|---|---|---|---|---|---|
| Basisspiel | 22.3 % | 38.4 % | 5.9 % | 11.9 % | 2.2 % | 7.6 % | 2.8 % | 3.0 % | 3.5 % |
| Freispiele | 20.3 % | 36.6 % | 5.6 % | 12.7 % | 1.8 % | 11.3 % | 2.5 % | 2.9 % | 4.1 % |

S-Median 68.5 → 70.0. Y-Median 124.0 → 121.8.

**Keine Hue-Verschiebung, keine Saettigungsverschiebung.** Der einzige nennenswerte Ausschlag
ist das Band 180–210° (+3.7 Punkte) — das sind die cyanfarbenen Gewinnrahmen, die in den
Freispielen oefter zuenden, nicht die Symbole selbst.

### 1.6 CHARAKTERFIGUR (Zeus) — nicht neu ausgeleuchtet [GEMESSEN]

Box `1900,380,290,620` (die ganze Figur):
MAD Basis↔Basis (zwei Zeitpunkte) = 46.02 · MAD Basis↔Freispiele = 53.47 · MAD FS↔FS = 45.39.

Die Figur atmet und schwebt, deshalb ist die MAD in allen drei Paaren gleich hoch. Der
Zustandswechsel liegt **innerhalb** der Animationsstreuung. Box `1960,560,110,120` (Guertel/Gewand),
Y-Median 152.7 (Basis) gegen 152.6 (Freispiele), S 59 gegen 62, H 14 gegen 13.

**Zeus wird nicht umgefaerbt und nicht neu beleuchtet, obwohl die Szene hinter ihm von
Sonnenuntergang auf Nacht springt.** Er behaelt seine warme Eigenbeleuchtung. [BEOBACHTET]:
das ist auffaellig falsch und faellt trotzdem nicht auf, weil man in dem Moment auf das Feld
schaut. [VERMUTET]: Produktionsentscheidung — eine Spine-Figur zweimal auszuleuchten kostet
so viel wie ein zweiter Hintergrund und bringt nichts.

### 1.7 LOGO — identisch [GEMESSEN]

Box `1900,155,240,55` (Wort „OLYMPUS"): 137,61,32 · Y 80.9 · S 85 · H 4 gegen
132,61,32 · Y 80.7 · S 85 · H 4. MAD 4.09 gegen Kontrolle 1.26.
Auch die mehrlagige Kontur (weisse Keyline + dunkler Strich + Aussenschein) bleibt gleich.

### 1.8 ZUSAETZLICHE EBENEN [BEOBACHTET, Positionen gemessen]

**Im Basisspiel vorhanden, in den Freispielen weg:**

| Element | Box | Beschreibung |
|---|---|---|
| Kaufknopf „FREE SPINS KAUFEN $200,00" | ca. `11,186,340,200` | violettes Feld, gelbe Ziffern |
| Ante-Schalter „EINSATZ $2,50 / DOPPEL CHANCE AUF SIEG FEATURE / AN ✓" | ca. `22,395,330,300` | heller Marmorstreifen, Y 187.5 in Box `30,500,300,180` |
| Spin-Knopf aktiv | `1620,1080,180,140` | RGB 54,25,1 · Y 30.8 · **S 92** (satter Goldring) |

**In den Freispielen dazugekommen:**

| Element | Box | Beschreibung |
|---|---|---|
| „GESAMTMULTIPLIKATOR"-Kugel | ca. `11,44,340,310` | Saeulenstumpf mit goldenen Fluegeln, darauf eine violette Scheibe mit gelbem Blitz. Box `20,40,320,320`: Y 122.6 · S 64 · H 207 gegen Basis Y 122.8 · S 40 · H 344 |
| Plakette „VERBLEIBENDE FREE SPINS 12" | ca. `44,515,300,145` | gold gerahmte Tafel, violetter Grund, hellblaue Ziffer. Box `30,500,300,180`: Y 79.7 gegen Basis Y 187.5 — **ΔY −108** |
| Spin-Knopf deaktiviert | `1620,1080,180,140` | RGB 70,61,49 · Y 64.0 · **S 28** — entsaettigt und aufgehellt |

**Unveraendert in beiden:** die Auszahlungstafel unten links (`20,700,300,300`: RGB 32,9,15 ·
Y 16.6 · S 72 in beiden), der Tumble-Gewinn-Banner oben (`950,25,300,80`: RGB 40,2,3–4 ·
Y 13.3 · S 97–98 in beiden, wenn er zuendet), Guthaben- und Einsatzzeile unten links.

Der Bannertext darueber wechselt: Basis „MULTIPLIZIERT DEN TUMBLE-GEWINN" bzw.
„SYMBOLE GEWINNEN AN BELIEBIGER STELLE AUF DEM BILDSCHIRM", Freispiele „3X ⟨Scatter⟩ LOESEN
DAS FEATURE AUS" bzw. „⟨Blitz⟩ MULTIPLIZIERT DEN TUMBLE-GEWINN". Gleiche Leiste, anderer Text.

Partikel: in den Freispielen laufen dauerhaft kleine Blitzfunken ueber den Hintergrund
[BEOBACHTET]. Vignette: keine in beiden Zustaenden.

### 1.9 DER UEBERGANG — 6.35 s, drei Takte [GEMESSEN]

Spur der Himmelbox `60,20,220,60` und der Feldbox `450,200,1300,700`, Frame fuer Frame:

**Takt 1 — Dunkelblende, 33 ms.**
Letztes Basisspiel-Bild 11.3833 (Himmel Y 118, U 136, V 156). Bei **11.4333** ein einzelner
Frame mit Himmel Y 38, U 128, V 132, **Ystd 2.5** — also nahezu flaechig neutral-dunkel.
Feldbox gleichzeitig Y 84 → 32. Danach sofort wieder hell.
Das ist keine Ueberblendung, das ist **ein Bild lang Schwarz** als Interpunktion.

**Takt 2 — Bonus-Intro, 5.75 s (11.4833 → 17.2333).**
Ab 11.4833 baut sich die Karte auf: das Spielbrett bleibt sichtbar, wird aber abgedunkelt und
entsaettigt; darueber faehrt der Schriftzug „GRATULATION!" ein. Ab ca. 12.0 s steht die volle
Karte: eine **gold gerahmte Tafel im selben Goldmaterial wie der Spielrahmen**, dunkler
Steingrund, Text „GRATULATION! / SIE GEWINNEN", darunter ein blauer Balken mit „15", darunter
„FREE SPINS", ganz unten die Zeile „ZUM FORTFAHREN AUF BELIEBIGE STELLE DRUECKEN".
Hinter der Tafel ein violetter Radialglanz. Himmelbox in dieser Phase Y 58–73, U 120–126,
V 135–137 — Violettblau, deutlich dunkler als beide Spielzustaende.
Die Karte atmet: Y schwingt in der Himmelbox zwischen **57 und 73** (Minima bei 12.00, 12.95,
15.90 s; Maxima bei 12.50, 13.50, 16.15 s) — rund ±12 %, unregelmaessig, kein Blinken.

**Takt 3 — Blitz-Wischer, 600 ms (17.1333 → 17.7333).**
| PTS | Feldbox Y·U·V | was zu sehen ist |
|---|---|---|
| 17.0500 | 63 · 142 · 140 | Karte faellt, Brett wird sichtbar |
| 17.1333 | 63 · **147 · 124** | erste Blitzaeste, Farbe kippt nach Cyan |
| 17.2167 | 104 · 160 · 100 | Blitze ueber das ganze Bild |
| 17.2500 | 121 · 159 · 104 | **Himmelbox zeigt kurz wieder den Basisspiel-Himmel** (Y 117, U 139, V 150) |
| 17.4833 | **183 · 150 · 67** | Weissblitz-Spitze |
| 17.5167–17.5833 | 180 · 158 · 50 | **100 ms Cyan-Spitze**, Feldbox-Ystd faellt auf 26.3 |
| 17.6000 | 130 · 161 · 84 | Blitze duennen aus |
| 17.6667 | 98 · 152 · 119 | Rahmen wieder da |
| **17.7333** | **84 · 123 · 144** | Feld auf Endwert, identisch zum Basisspiel-Feld |

Der Wischer ist **kein Vorhang und kein Cross-Fade, sondern ein Ueberstrahlen.** Nachgemessen
an der Logo-Box `1900,155,240,55`, die weit ausserhalb des Bretts liegt: die Streuung faellt
von **Ystd 64.7 (ruhender Freispielzustand) auf 28.8–39.7 waehrend der Spitze** — also rund
**55 % Kontrastverlust**, aber nie auf Null. Auch das Vollbild bleibt strukturiert
(Ystd 38.4 bei 17.5167 gegen 57.3 bei 17.80). **Das Bild wird nicht zugedeckt, es wird
ueberblendet bis knapp unter die Lesbarkeitsgrenze.** Genau so viel, dass der harte
Hintergrundtausch darunter durchgeht, und genau so wenig, dass der Spieler das Brett nie
aus den Augen verliert.

Bemerkenswert: bei 17.2500 ist fuer rund 230 ms der **Basisspiel**-Hintergrund wieder da
(U 139, V 150). Der Tausch geschieht erst unter dem Blitz. Wer den Effekt nachbaut, darf also
zwei Bilder hart schalten und braucht keine Ueberblendung.

**Rueckweg, 380 ms, derselbe Effekt spiegelverkehrt.**
Letztes Freispiel-Bild 135.8500. **135.8667** eine Dunkelblende (Y 39, Ystd 4.7, 33 ms).
Abschlusskarte 135.87 → 140.35 (**4.48 s**), Aufbau in 230 ms. Danach 140.35 → 140.77 ein
**Ausblenden ins Dunkle ueber 420 ms** (Y 64 → 39, Ystd faellt auf 4.9). Ab 140.7983 Teal
(Y 119, U 157, V 108), bei **141.0317–141.0650 wieder exakt der Cyan-Wert Y 95, U 166, V 80** —
dasselbe Blitzbild wie beim Hinweg — und ab **141.1817** steht der Basisspiel-Himmel
(Y 119, U 137, V 154).

Ein Effekt, in beide Richtungen benutzt. Das ist die billigste denkbare Loesung und sie
funktioniert.

### 1.10 GEWINNPRAESENTATION [GEMESSEN + BEOBACHTET]

Zwei Auftritte in der Aufnahme (77.15–~90.9 und 114–~128).

**Einleitung, 333 ms.** Vollbild-Luma faellt von Y 92 (77.15) auf Y 53 (77.4833) — **−42 %** —
mit gleichzeitigem Rueckgang der Streuung (Ystd 55 → 29). Das ganze Spielbrett wird also
abgedunkelt UND weichgezeichnet, bevor die Praesentation kommt.

**Die Karte selbst** [BEOBACHTET]: ein Paar grosser weisser Fluegel, dazwischen ein goldenes
Wappenschild mit einem tuerkisen Edelstein; darueber der Schriftzug „NICE!" in blauer
Blockschrift mit weisser Keyline; darunter ein rot gerahmter Balken mit dem laufenden Betrag
($3,39 → $10,92 → $18,44 → $25,97 → $30,10 ueber die Dauer). Der Betrag zaehlt hoch, die Grafik
steht. Hinter den Fluegeln ein magenta-violetter Radialglanz, ganz unten kullern goldene
Muenzen ins Bild.

Die Fluegel-Karte benutzt **dasselbe Gold und dasselbe Tuerkis** wie Rahmen und Multiplikator-
Kugel — sie gehoert materialtechnisch zum Rahmen, nicht zu den Symbolen. Das deckt sich mit
dem Befund aus `pragmatic.md`, dass die Bonus-Buy-Karte immer zur Rahmenfamilie gehoert.

**Wichtig:** die Gewinnpraesentation laeuft **im selben Zustand** — der Freispiel-Hintergrund
bleibt hinter der Karte stehen, nur abgedunkelt. Es ist kein vierter Zustand, sondern eine
Ebene ueber dem dritten.

### 1.11 Was Gates gleich laesst — die Wiedererkennungsliste

Unveraendert: Goldrahmen (ΔY 0.9), Walzenfeld (MAD 0.63), Symbole (Hue-Histogramm deckungsgleich),
Logo, Zeus, Auszahlungstafel, Tumble-Banner, Spaltenanzahl 6×5, Bildschirmaufteilung.
Geaendert: Hintergrundbild (Hue −107°, S teilweise 98 → 9), zwei UI-Ebenen links, Zustand des
Spin-Knopfes, Bannertext.

**Verhaeltnis, grob geschaetzt aus der Flaeche:** rund 30 % der Bildflaeche (der Hintergrund
links, rechts, oben, unten um das Brett) wechselt vollstaendig. Die restlichen 70 % — Brett,
Rahmen, Symbole, Logo, unteres Bedienband — bleiben Pixel fuer Pixel gleich.

---

## 2 — Sugar Rush 1000

Dateien:
`sugar-rush-1000_aufnahme_basegame.mov` (154.805 s, 8888 Frames, avg 57.41 fps)
`sugar-rush-1000_aufnahme_freispiele-lang.mov` (198.220 s, 11406 Frames, avg 57.54 fps)
`sugar-rush-1000_aufnahme_super-bonuskauf-freispiele-multiplikator-spots.mov` (142.531 s)

Raster: **7 Spalten × 7 Reihen**, Cluster-Spiel (Gates: 6 × 5, Linien/Tumble).

### 2.1 Gefundene Zustaende (PTS aus `…freispiele-lang.mov`)

| Zustand | von | bis | Dauer | gezogene Frames |
|---|---|---|---|---|
| BASISSPIEL | 0.00 | 8.20 | | 0.5 s; aus der Basisaufnahme 30.3 s*, 74.3 s* |
| Dunkelblende | 8.2000 | 8.3833 | **183 ms** | 8.28 s, 8.38 s |
| BONUS-INTRO „GRATULATION / IHR GEWINN / 10 FREE SPINS" | 8.4500 | 11.8333 | **3.38 s** | 8.46 s, 8.65 s, 9.50 s |
| Bonbon-Wischer (Uebergang) | 11.8667 | 12.9333 | **1.067 s** | 12.00 / 12.25 / 12.50 / 12.62 / 12.86 s |
| FREISPIELE | 12.9333 | 61.15 | | 24.0 s, 45.0 s, 104.3 s*, 160.3 s* |
| Dunkelblende | 61.1500 | 61.2500 | **100 ms** | |
| GEWINNPRAESENTATION / ABSCHLUSS „GRATULATION $5,50 MIT 10 FREE SPINS" | 61.3667 | 63.5500 | **2.18 s** | 62.5 s |
| Bonbon-Wischer zurueck | 63.6500 | 64.7000 | **1.05 s** | |
| BASISSPIEL | 64.70 | ~71 | | 65–70 s |
| … zweiter und dritter Durchlauf | 72–131 / 141–195 | | | 141.5 s (Intro), 150/165 s (FS), 195.5 s (Abschluss) |

\* Leerfeld-Frames.

### 2.2 Der Unterschied zu Gates, in einem Satz

Gates friert das Spielbrett ein und tauscht nur das Bild dahinter. **Sugar Rush dreht das
ganze Bild — Hintergrund, Gehaeuse UND Walzenfeld — um rund 55 Grad im Farbkreis, und laesst
nur zwei Dinge stehen: das Logo und den weissen Zuckerguss.**

Differenzkarte Basis gegen Freispiele, gleiche Boxen, Kontrollpaar = zwei Basisspiel-Frames:

| Box (x,y,w,h) | was | MAD Kontrolle | MAD Basis↔Freispiele |
|---|---|---|---|
| `1930,170,200,90` | Logo-Wort „RUSH" | 0.75 | **2.39** |
| `1935,285,190,90` | Logo-Ziffern „1000" | 0.71 | **1.70** |
| `1010,58,80,16` | weisser Zuckerguss (reine Flaeche) | 0.20 | 12.52 |
| `700,470,600,180` | Walzenfeld Mitte | 0.17 | **14.48** |
| `360,520,32,300` | Gehaeusesteg links | 0.07 | **16.48** |
| `500,200,180,600` | leere Symbolspalte | 0.05 | **16.85** |
| `2035,500,150,320` | Hintergrund rechts | 0.27 | **23.92** |
| `600,1085,300,35` | Bedienkonsole unten | 0.38 | **58.16** |

Die Kontrollwerte liegen bei 0.05–0.75. Alles ueber 10 ist echte Gestaltung. Beim Zuckerguss
sind die 12.52 **nicht** eine Umfaerbung: die reine weisse Flaeche misst
`255,253,255 · Y 253.8 · S 1` im Basisspiel gegen `254,253,255 · Y 253.0 · S 1` in den
Freispielen — identisch. Die Differenz kommt von den bunten Streuseln darin, die neu gesetzt
und umgefaerbt werden. **Weiss bleibt Weiss, alles Farbige dreht sich.**

### 2.3 HINTERGRUND [GEMESSEN]

| Box | Basisspiel RGB · Y · S · H | Freispiele RGB · Y · S · H | Delta |
|---|---|---|---|
| `430,10,180,30` Himmel ueber dem Gehaeuse | 44,155,249 · Y 133.1 · S 82 · H 215 | 160,4,243 · Y 77.9 · S 98 · H 276 | **ΔH +61° · ΔY −55 · ΔS +16** |
| `15,975,150,170` Boden unten links | 219,131,123 · Y 155.8 · S 51 · H 353 | 220,80,187 · Y 132.6 · S 64 · H 309 | ΔH −44° · ΔY −23 · ΔS +13 |
| `2035,500,150,320` Bonbonhuegel rechts | 225,159,208 · Y 178.7 · S 34 · H 303 | 229,134,229 · Y 165.8 · S 51 · H 297 | ΔH −6° · ΔY −13 · **ΔS +17** |

Es ist **dieselbe Landschaft** — Zuckerwatte-Huegel, Lutscher, Kaugummiautomat, Bonbonglas
rechts, alles an derselben Stelle in derselben Zeichnung [BEOBACHTET]. Nur der Farbraum kippt:
**der Himmel verliert das Blau (H 215 → 276) und der ganze Boden zieht von Lachs-Rosa (H 353)
nach Magenta (H 309), bei durchgehend steigender Saettigung (+13 bis +17 Punkte) und fallender
Helligkeit (−13 bis −55).** Das ist kein Tag/Nacht-Wechsel wie bei Gates, sondern ein
**Filterwechsel auf demselben Bild**.

### 2.4 WALZENFELD — umgefaerbt, aber nur die obere Haelfte [GEMESSEN]

Drei Boxen ueber die Feldhoehe, in beiden Zustaenden auf Leerfeld-Frames:

| Box | Basisspiel | Freispiele | Delta |
|---|---|---|---|
| `700,150,600,140` Feld oben | 127,194,250 · Y 181.0 · S 50 · **H 211** | 173,127,254 · Y 155.3 · S 50 · **H 264** | **ΔH +53°** · ΔY −25.7 · ΔS 0 |
| `700,470,600,180` Feld Mitte | 202,231,254 · Y 225.7 · S 20 · **H 210** | 233,217,254 · Y 226.2 · S 14 · **H 266** | **ΔH +56°** · ΔY +0.5 · ΔS −6 |
| `700,830,600,140` Feld unten | 244,181,250 · Y 205.1 · S 28 · H 288 | 223,180,254 · Y 199.9 · S 28 · H 280 | ΔH −8° · ΔY −5.2 · ΔS 0 |

**Das Feld ist ein Verlauf, kein Flaechenton.** Im Basisspiel: Himmelblau oben (H 211) →
Weiss in der Mitte (H 210, S 20) → Zuckerwatte-Rosa unten (H 288). In den Freispielen:
Violett oben (H 264) → Weiss (H 266, S 14) → **dasselbe Rosa unten (H 280, ΔH nur 8°)**.

Die Regel: **die obere Haelfte des Feldes dreht um +53 bis +56 Grad, der rosa Boden bleibt
liegen.** Das ist die Stelle, an der der Titel seine Wiedererkennbarkeit versteckt — die
Grundfarbe, in der die Symbole stehen (das Rosa, gegen das die roten und orangen Baeren
gelesen werden), aendert sich nicht.

`hf_std` des Feldes: 4.58 (Basis) gegen 4.47 (Freispiele). Auf einer glatten Teilflaeche
`1250,560,100,90`: **0.62 gegen 0.47** — mathematisch glatt in beiden Zustaenden, kein Korn,
wie in `pragmatic.md` fuer alle sechs Titel festgestellt.

Zellenaufteilung: 7 × 7 in beiden Zustaenden, dieselben duennen Spaltentrenner an denselben
x-Positionen.

### 2.5 RAHMEN — umgefaerbt, Weiss ausgenommen [GEMESSEN]

Der Rahmen ist ein Bonbonautomat: weisse Zuckerguss-Krone oben mit Streuseln, seitliche
Glasposten, Bedienkonsole unten.

| Box | Basisspiel | Freispiele | Delta |
|---|---|---|---|
| `1010,58,80,16` reiner Zuckerguss | 255,253,255 · Y 253.8 · **S 1** | 254,253,255 · Y 253.0 · **S 1** | **unveraendert** |
| `300,300,45,600` Gehaeusesaeule links | 200,190,243 · Y 198.8 · S 27 · H 240 | 207,165,250 · Y 186.1 · S 33 · H 266 | ΔH +26° · ΔY −12.7 |
| `40,600,220,200` Glasfenster links | 232,191,230 · Y 207.0 · S 19 · H 302 | 225,170,249 · Y 194.5 · S 30 · H 284 | ΔH −18° · ΔS +11 |
| `600,1085,300,35` Bedienkonsole unten | 79,155,182 · Y 136.8 · S 59 · **H 199** | 128,104,239 · Y 127.1 · S 58 · **H 255** | **ΔH +56°** · ΔY −9.7 · ΔS −1 |
| `1200,95,200,18` Leiste unter dem Guss | 96,57,134 · S 59 · H 269 | 75,51,197 · S 75 · H 249 | ΔS +16 |

Die Bedienkonsole macht dieselbe **+56-Grad-Drehung wie das Feld**, bei praktisch konstanter
Saettigung (59 → 58) und leicht fallender Helligkeit. Tuerkis wird Blauviolett.
Die orangen Beschriftungen „GUTHABEN"/„EINSATZ" und die weissen Betraege darauf bleiben
unveraendert [BEOBACHTET] — nur die Platte darunter dreht.

**Regel fuer den Nachbau:** eine einzige Hue-Rotation von +55° auf alles Farbige, Weiss und
Schriftfarben ausgenommen. Das ist ein Filter, kein zweiter Assetsatz.

### 2.6 SYMBOLPALETTE — unveraendert [GEMESSEN]

Hue-Histogramm aller Pixel mit S ≥ 78 (reine Symbolkoerper) in der Feldbox
`450,150,1250,780`, aggregiert ueber 150 Basisspiel-Frames und 145 Freispiel-Frames:

| Hue-Band | 0–30 | 30–60 | 90–120 | 120–150 | 270–300 | 300–330 | 330–360 |
|---|---|---|---|---|---|---|---|
| Basisspiel | 25.6 % | 9.2 % | 9.1 % | 2.8 % | 23.7 % | 14.1 % | 15.4 % |
| Freispiele | 25.8 % | 10.1 % | 8.5 % | 2.2 % | 23.5 % | 16.0 % | 13.8 % |

S-Median 91.3 → 90.9. Y-Median 99.8 → 99.9. **Deckungsgleich.**

Dieselbe Rechnung fuer Gates (S ≥ 78): 20.0/17.5 · 41.8/43.8 · 14.6/15.6 · 8.1/7.9 · 5.2/4.3 ·
S-Median 88.0/88.1 · Y-Median 103.8/106.2 — ebenfalls deckungsgleich.

**In beiden Titeln bleibt die Symbolpalette exakt stehen.** Das ist die zweite feste Regel
neben dem Logo.

Senkt man die Schwelle auf S ≥ 50, taucht der Zustandswechsel als Loch auf: das Band 180–210°
faellt von 11.6 % auf **0.0 %**, das Band 240–270° steigt von 1.2 % auf **16.6 %**. Das sind
nicht die Symbole, das ist das umgefaerbte Feld, das durch die Schwelle rutscht. Ueber die
gesamte Feldflaeche (alle Pixel): Band 180–240° von **41.2 % auf 0.5 %**, Band 240–300° von
**27.1 % auf 57.5 %**, bei Y-Median 188.1 → 180.1.

### 2.7 ZUSAETZLICHE EBENEN [GEMESSEN + BEOBACHTET]

**Nur im Basisspiel:** eine Kaufplakette links oben, `18,37,293,411`, rosa Bonbonrahmen mit
weisser Zuckerguss-Krone, darin **zwei** gestapelte Knoepfe:

| Knopf | Box | RGB · Y · S · H | Preis |
|---|---|---|---|
| „FREE SPINS KAUFEN" | `60,95,210,100` | 214,86,97 · Y 117.1 · S 60 · **H 0** | $200,00 = 100× Einsatz |
| „FREE Super SPINS KAUFEN" | `60,255,210,120` | 103,176,183 · Y 152.0 · S 42 · **H 184** | $1.000,00 = 500× Einsatz |

**Die beiden Kaufstufen stehen sich im Farbkreis exakt gegenueber: H 0° gegen H 184°.**
Rot fuer die guenstige, Tuerkis fuer die teure Stufe. Preisverhaeltnis 1 : 5.
Beide sitzen in **einer** Plakette, nicht in zwei — die Staffelung ist innerhalb eines Objekts
gebaut. (Gates hat an derselben Stelle nur **einen** Kaufknopf, $200,00 = 80× Einsatz bei
$2,50, plus einen separaten Ante-Schalter „DOPPEL CHANCE AUF SIEG FEATURE".)

**Nur in den Freispielen:**

| Element | Box | Messung |
|---|---|---|
| Plakette „VERBLEIBENDE FREE SPINS ⟨n⟩" | `40,70,270,190` | Magenta-Grund 221,101,240 · Y 149.4 · S 63 · H 320, weisse Zuckerguss-Krone, gestrichelter Bonbonrand, orange Pille mit der Ziffer |
| Multiplikator-Felder (klebend) | z. B. `1440,560,100,90` | **239,217,206 · Y 222.2 · S 14 · H 15 · hf 0.43** |
| Nachbarzelle desselben Feldes | `1250,560,100,90` | 239,225,254 · Y 232.3 · S 11 · **H 270** · hf 0.47 |
| Spin-Knopf deaktiviert | `1620,1080,180,140` | 45,30,83 · Y 42.3 · S 66 (Basis: 38,47,64 · Y 47.0 · S 44) |

Das Multiplikator-Feld ist der einzige interessante Trick in diesem Zustand:
**ein warmes Cremefeld (H 15°, S 14) in einem durchgehend violetten Brett (H 270°, S 11), bei
fast gleicher Helligkeit (Y 222 gegen 232, ΔY 10).** Der Kontrast wird also **ausschliesslich
ueber den Farbton getragen, nicht ueber Helligkeit** — die Felder springen ins Auge, ohne das
Brett aufzureissen. Genau deshalb funktioniert die Hue-Rotation des ganzen Feldes: sie schafft
erst den kuehlen Grund, gegen den ein einziger warmer Ton sofort liest.

Partikel: in den Freispielen fallen dauerhaft kleine Bonbons und Sterne durch den Hintergrund
[BEOBACHTET]. Vignette: keine in beiden Zustaenden.

### 2.8 DER UEBERGANG — 1.07 s, gefilmter Bonbonberg [GEMESSEN]

**Takt 1 — Dunkelblende, 183 ms.**
8.2000 Feldbox Y 153 → 8.2833 Y 63 → 8.3833 Y 53 (Ystd 8.0 → 7.9). Das Spielbrett bleibt
schwach sichtbar, wird aber auf rund ein Drittel abgedunkelt. Laenger und weicher als bei
Gates (dort ein einziges Bild).

**Takt 2 — Bonus-Intro, 3.38 s (8.4500 → 11.8333).**
Karte auf violett-magenta Grund mit konzentrischen Neonringen in Pink und weissen
Vierstrahl-Funkeln. „GRATULATION" als Bonbon-Logotype, **jeder Buchstabe in einer anderen
Farbe** (Orange, Rosa, Violett, Gelb, Blau), oben Zuckerguss-Tropfen. Darunter „IHR GEWINN",
dann eine magenta Pille mit gestricheltem Bonbonrand und Zuckerguss-Krone, darin die Zahl,
dann „FREE SPINS" in gruener Bonbonschrift. Feldbox in dieser Phase konstant
**Y 141–142 · U 156 · V 180**.
Die Karte baut sich in zwei Stufen auf: Text ab 8.38, Ringe und Funkeln ab ca. 9.5 s.
**Nur halb so lang wie die Gates-Karte (3.38 s gegen 5.75 s).**

**Takt 3 — Bonbon-Wischer, 1.067 s (11.8667 → 12.9333).**
Kein Blitz, kein Vorhang: **die Kamera faehrt in einen Haufen Bonbons hinein und wieder heraus.**

| PTS | Feldbox Y·U·V | was zu sehen ist |
|---|---|---|
| 11.8667 | 128 · 158 · 183 | Karte loest sich auf, Basisbrett wird sichtbar |
| 12.0000 | 146 · 135 · 136 | **Basisspiel-Feld noch blau**, erste Riesenbonbons fahren von unten ins Bild |
| 12.0667 | 146 · **109 · 164** | Zuckerstangen und ein oranges Herzbonbon queren die Walzen |
| 12.2500 | 120 · **107 · 190** | oranger Riesenlutscher fuellt die obere Bildhaelfte |
| 12.4833–12.5167 | 162 · **57 · 175** | **Vollbild-Orange** |
| 12.6167 | 161 · 94 · 112 | Nahaufnahme: gruener Sternbonbon, roter Gummibaer, Zuckerstangen |
| 12.7667 | 128 · 72 · 186 | Kamera zieht zurueck |
| 12.9333 | **181 · 137 · 146** | Freispiel-Zustand steht, Feld violett, Gehaeuse violett |

Die Farbausschlaege sind extrem: **U faellt von 156 (Intro) auf 57**, V steigt von 146 auf 190.
Zum Vergleich der ruhende Freispielzustand: U 137, V 146. Der Wischer ist fuer rund eine
halbe Sekunde das mit Abstand saettigungsstaerkste Bild des ganzen Spiels.

**Und hier deckt der Effekt wirklich zu** — anders als bei Gates. Logo-Box
`1930,170,200,90`, weit ausserhalb des Bretts:
Ystd **4.1** von 12.4667 bis 12.5833 (**117 ms**, flaechig 100·83·215 bzw. 132·65·195) und
noch einmal **5.4** von 12.6833 bis 12.7333 (**67 ms**, flaechig 80·97·222).
Dazwischen 33.7, danach 35.6, im Ruhezustand 67.0.
**Zusammen rund 184 ms, in denen das Bild vollstaendig hinter einer Bonbonoberflaeche liegt** —
und in genau dieser Luecke wird umgeschaltet.

Der Unterschied zu Gates ist damit sauber messbar und ist die eigentliche gestalterische
Entscheidung: **Gates ueberstrahlt (Kontrast −55 %, nie zu), Sugar Rush verdeckt
(zweimal flaechig, zusammen 184 ms).**

**Wichtig, wie bei Gates:** bei 12.00 und 12.10 ist das **Basisspiel**-Feld noch blau. Der
Farbwechsel passiert unter der Vollbild-Deckung bei 12.48–12.52. Auch hier reicht ein harter
Schnitt, keine Ueberblendung.

**Der Rueckweg benutzt dieselbe Animation, Bild fuer Bild.**
Feldbox beim Hinweg 12.5500 = **160 · 121 · 151** und 12.6167 = **161 · 94 · 112**.
Feldbox beim Rueckweg 64.2833 = **160 · 121 · 151** und 64.3833 = **161 · 94 · 112**.
Identische Tripel. Ein Asset, zweimal abgespielt, Dauer 1.067 s hin und 1.05 s zurueck.

**Rueckweg komplett:** letztes Freispielbild 61.1500 → Dunkelblende 100 ms (Y 165 → 45 bei
61.2500) → Abschlusskarte 61.3667–63.5500 (**2.18 s**) → Bonbon-Wischer 63.6500–64.7000
(**1.05 s**) → Basisspiel ab 64.70.

### 2.9 GEWINNPRAESENTATION / ABSCHLUSS [BEOBACHTET, Frame 62.5 s]

Sugar Rush trennt nicht zwischen Feature-Abschluss und Gewinnpraesentation — es ist eine Karte.
Aufbau von oben nach unten:
„GRATULATION" (mehrfarbige Bonbon-Logotype mit Zuckergussrand) · „IHR GEWINN" (weiss mit
violettem Schatten) · magenta Pille mit Bonbon-Punktrand und Zuckerguss-Krone, darin der Betrag
in cremegelber Bonbonschrift · „MIT 10 FREE SPINS" in gruener Bonbonschrift · unten klein in
Gelb „AN BELIEBIGER STELLE KLICKEN, UM FORTZUFAHREN".
Grund: violett-magenta mit konzentrischen Pink-Neonringen und weissen Vierstrahl-Funkeln —
**dasselbe Hintergrundmotiv wie die Bonus-Intro-Karte**, nur mit anderem Text. Ein Layout,
zwei Verwendungen.

Waehrenddessen laeuft der Freispiel-Zustand unveraendert dahinter weiter, nur abgedunkelt.
Kein eigener Zustand, eine Ebene.

---

## 3 — Die beiden Titel nebeneinander

| | Gates of Olympus 1000 | Sugar Rush 1000 |
|---|---|---|
| Raster | 6 × 5, Linien/Tumble | 7 × 7, Cluster |
| Hintergrund | **anderes Bild** (Sonnenuntergang → Nacht, Feuerschalen → Mond) | **dasselbe Bild, umgefaerbt** (+61° Himmel, −44° Boden) |
| Rahmen | **unveraendert** (ΔY 0.9 · ΔS 0 · ΔH 6°) | **umgefaerbt** (+56° Konsole, +26° Saeule) |
| Walzenfeld | **pixelidentisch** (MAD 0.63) | **obere Haelfte +53…+56°, unteres Rosa bleibt** |
| Symbolpalette | **unveraendert** | **unveraendert** |
| Logo | **unveraendert** (MAD 4.09) | **unveraendert** (MAD 2.39 / 1.70) |
| Charakterfigur | vorhanden, **nicht neu ausgeleuchtet** | keine |
| Weiss | — | **bleibt Weiss** (Zuckerguss S 1 → S 1) |
| Ebenen weg | 1 Kaufknopf, 1 Ante-Schalter | 2 Kaufknoepfe in 1 Plakette |
| Ebenen dazu | Multiplikator-Kugel, Restspiel-Plakette | Restspiel-Plakette, klebende Multiplikator-Felder |
| Dunkelblende | **33 ms** (ein Bild) | **183 ms** |
| Bonus-Intro | **5.75 s** | **3.38 s** |
| Uebergangseffekt | Blitzsturm, **600 ms**, Ueberstrahlung (Kontrast −55 %, nie ganz zu) | Bonbon-Kamerafahrt, **1.067 s**, echte Volldeckung 117 + 67 ms |
| Effekt rueckwaerts | derselbe, **380 ms** | derselbe, **1.05 s**, Frame fuer Frame identisch |
| Abschlusskarte | 4.48 s | 2.18 s |
| Gesamt Basis → erstes Freispiel | **6.35 s** | **4.73 s** |

### 3.1 Was in beiden Titeln gleich funktioniert

1. **Das Logo ruehrt sich nie.** In beiden Titeln MAD 1.7–4.1 gegen eine Kontrolle von 0.7–1.3.
2. **Die Symbolpalette ruehrt sich nie.** Hue-Histogramme bei S ≥ 78 in beiden Titeln
   deckungsgleich auf 1–2 Prozentpunkte, S-Median-Drift unter 0.5 Punkte.
3. **Der Zustandswechsel geht ueber den Farbton, nicht ueber die Helligkeit.**
   Gates: Himmelbox ΔH −107° bei ΔY +5.9. Sugar Rush: Feldmitte ΔH +56° bei **ΔY +0.5**.
   Wo doch Helligkeit wandert, ist es Beiwerk, nicht das Signal.
4. **Der Wechsel passiert unter einem Deckungsfenster, nicht als Ueberblendung.** Beide Titel
   zeigen kurz vor dem Fenster noch den alten Zustand (Gates 17.2500 noch Basisspiel-Himmel,
   Sugar Rush 12.0000 noch blaues Basisfeld) und danach den neuen. Kein Cross-Fade, kein Morph.
   Zwei Bilder, ein harter Schnitt, ein Effekt darueber. Wie stark gedeckt wird, ist frei:
   Gates faehrt den Kontrast nur um 55 % herunter, Sugar Rush deckt zweimal flaechig zu.
5. **Der Uebergangseffekt wird in beide Richtungen benutzt.** Bei Sugar Rush nachweisbar
   Frame fuer Frame identisch (Y·U·V-Tripel 160·121·151 und 161·94·112 an beiden Enden).
6. **Vor jeder Karte steht eine Dunkelblende.** 33 ms bei Gates, 183 ms bei Sugar Rush,
   100 ms beim Sugar-Rush-Abschluss, 33 ms beim Gates-Abschluss. Immer neutral-dunkel
   (U/V nahe 128), immer mit einbrechender Streuung (Ystd faellt auf 2.5–8).
7. **Die Gewinnpraesentation ist kein Zustand, sondern eine Ebene.** Der laufende Zustand
   bleibt dahinter stehen und wird nur abgedunkelt: Gates −42 % Luma in 333 ms.
8. **Die Kartengrafik gehoert zur Rahmenfamilie, nicht zur Symbolfamilie.** Gates: Goldrahmen
   und Tuerkis-Stein wie am Spielrahmen. Sugar Rush: Zuckerguss-Krone und Bonbonrand wie am
   Gehaeuse. Deckt sich mit dem Befund in `pragmatic.md`.

### 3.2 Was der Kunde daraus bauen kann

Die zwei Titel sind zwei zulaessige Rezepte, nicht ein Rezept und eine Abweichung:

**Rezept A — „Brett einfrieren" (Gates).**
Ein Assetsatz fuer Rahmen, Feld, Symbole, Logo, Figur. **Zwei** Hintergrundgemaelde, gleiche
Komposition, andere Tageszeit, andere Requisiten (Feuer gegen Mond). Zwei UI-Ebenen tauschen.
Fertig. Teuer ist genau ein Bild.

**Rezept B — „alles drehen ausser Weiss und Logo" (Sugar Rush).**
Ein Assetsatz fuer alles. Fuer den zweiten Zustand eine Hue-Rotation von rund +55° auf alle
farbigen Ebenen, Weiss und Schriftfarben ausgenommen, Symbole ausgenommen, Logo ausgenommen,
und der unterste Farbstreifen des Feldes ausgenommen (damit die Symbole ihren gewohnten Grund
behalten). Teuer ist gar nichts — das ist ein Filter.

**In beiden Rezepten gilt dieselbe Verteilung:**
das, worauf der Spieler schaut (Symbole, Feld-Grundton unter den Symbolen, Logo), bleibt.
Das, was er im Augenwinkel hat (Hintergrund, Gehaeusefarbe, Seitenraender), wechselt.
Grob ueber die Bildflaeche: bei Gates aendern sich rund **36 % der Pixel um mehr als 30 Stufen**
(Kontrolle 25 %, also effektiv der ganze Rand); bei Sugar Rush **40 %** (Kontrolle 4 %).

**Und der Uebergang ist die eigentliche Arbeit.** In beiden Titeln liegen zwischen dem letzten
Basisspiel-Bild und dem ersten Freispiel 4.7 bis 6.4 Sekunden, von denen 70–90 % auf eine
Karte entfallen, die das Spielbrett komplett verdeckt. Wer nur einen zweiten Zustand baut und
keinen Uebergang, hat das Ereignis nicht gebaut — er hat nur die Farbe gewechselt.

---

## 4 — Belegverzeichnis

Alle Standbilder sind aus den Originalaufnahmen ueber PTS-Seek gezogen und liegen unter
`…\scratchpad\f\`. Die verwendeten Zeitpunkte:

**Gates of Olympus 1000**
Basisspiel: `basegame.mov` @ 30.0 / 45.0 / **28.3 (Leerfeld)** / 110.5 / 122.0 s;
`freispiele.mov` @ 8.5 / 11.38 / 143.0 s.
Bonus-Intro: `freispiele.mov` @ 11.44 / 11.50 / 12.0 / 13.5 / 15.5 s.
Uebergang: @ 17.20 / 17.26 / 17.30 / 17.47 / 17.53 / 17.62 / 17.70 / 17.80 s.
Freispiele: @ 33.0 / **35.3 (Leerfeld)** / 60.0 / 95.0 s.
Gewinnpraesentation: @ 82.0 / 87.5 / 120.0 s. Abschlusskarte: @ 138.0 s.

**Sugar Rush 1000**
Basisspiel: `basegame.mov` @ **30.3 / 74.3 (Leerfeld)** / 25.0 / 45.5 / 85.0 / 121.0 s;
`freispiele-lang.mov` @ 0.5 s.
Dunkelblende/Intro: `freispiele-lang.mov` @ 8.15 / 8.28 / 8.38 / 8.46 / 8.65 / 9.50 / 11.86 s.
Uebergang: @ 12.00 / 12.10 / 12.25 / 12.42 / 12.50 / 12.62 / 12.72 / 12.86 / 12.95 / 13.10 s.
Freispiele: @ 14.50 / 24.0 / 45.0 / 51.0 / **104.3 / 160.3 (Leerfeld)** / 150.0 / 165.0 s.
Abschluss/Gewinn: @ 62.5 / 63.5 / 195.5 s. Zweites Intro: @ 141.5 s.

Leerfeld-Frames gesucht ueber das Minimum der Luma-Streuung in der Feldbox ueber alle
1-fps-Miniaturen — das ist der zuverlaessigste Weg, in einer VFR-Aufnahme die Frames zu finden,
in denen der Feldgrund selbst messbar ist.

Werkzeuge in `…\_evidence\tools\`: `probe.py`, `hf.py`, `batch.py` (bestehend) sowie fuer diese
Auswertung neu `cmp.py` (Box-Statistik ueber mehrere Zustaende), `mad.py` (Pixel-Differenz mit
Kontrollpaar), `pal.py` (Hue-Histogramm der Symbolpixel ueber viele Frames) und `si.py`
(showinfo-Zeitverlauf mit exakten PTS, ohne Bilder zu schreiben).
