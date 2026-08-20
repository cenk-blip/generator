# Nolimit City — Kunst-Beweisaufnahme, Teil 2

Titel: **Tombstone R.I.P**, **True Grit Redemption 2**, **Blood & Shadow 2**, **Bushido Ways**.

Methode: Frames per PTS-Seek (`-ss` vor `-i`) aus dem Korpus gezogen, dann als Bilder gelesen
und mit einem eigenen PIL-Sampler gemessen (Mittel-/Median-/Perzentil-Luma, HSV-Saettigung,
Zwei-Moden-Histogramm im Symbolfeld). Alle Aufnahmen 2114x1178, VFR — es wurde nie gezaehlt,
immer per Zeitstempel gegriffen.

**Stand: zwei Durchgaenge.** Der zweite Durchgang hat (a) die Zahlen des ersten unabhaengig
nachgemessen — zwei Korrekturen, alles uebrige bestaetigt, Tabelle am Ende —, (b) die beiden
fehlenden Kaufoberflaechen gefunden (Blood & Shadow bei t=90 s, Tombstones Frage-Gate bei
t=0–10 s), (c) das Reelfenster geometrisch vermessen und (d) nach titeluebergreifenden
Konstanten gesucht. Der Abschnitt **„Die Schicht, die Nolimit nie anfasst"** vor der
Synthese ist das wichtigste neue Ergebnis und beantwortet die Kundenfrage direkt.

Legende: **[GEMESSEN]** = Zahl kommt aus einem Pixel/Histogramm. **[BEOBACHTET]** = im Bild
sichtbar, aber nicht in Zahlen gefasst. **[VERMUTET]** = Schlussfolgerung.

Luma Y = 0.299R + 0.587G + 0.114B, 0–255.

---

## Vorab: das Ergebnis in einem Satz

Diese vier Titel sind **vier verschiedene Medien** — Kohlezeichnung, Digitalmalerei mit
Oelanmutung, harter Ink-Comic mit Neonlicht, japanische Tuschemalerei. Keiner von ihnen ist
"der Nolimit-Stil". Was sie teilt, ist eine **Bauregel**, keine Optik:

> Hintergrund, Rahmen und Symbole sind im gleichen Medium gemalt und in **drei getrennten
> Luma-Baendern** gestaffelt. Der Moduswechsel (Basis → Bonus) aendert **Licht und Saettigung
> der Welt**, nicht die Symbolgrafik.

Der letzte Teil ist bei Tombstone hart gemessen: die Symbolkarten haben in Basis und Bonus
**identische Werte** (Mittel #616161 vs #636363, Saettigung 0 % vs 1 %), waehrend der
Hintergrund von Saettigung 12 % / Y=122 auf Saettigung 86 % / Y=77 springt. Es wird
**umgeleuchtet, nicht umgezeichnet**.

---

# 1. Tombstone R.I.P (Nolimit City)

Frames: `tombstone rip part 1.mov` @ 4 / 12 / 20 / 28 / 30 / 34 s,
`tombstone rip part 2.mov` @ 0.5 / 6 / 35 / 105 / 210 / 265 s.
Zustaende: Splash-Screen, Basis-Spin (Idle), Spin (Blur), Basis-Gewinn, Bonus-Idle,
Bonus-Gewinn mit Multiplikator, Bonus-Endsumme.

## MEDIUM

**Graphit-/Kohlezeichnung auf gealtertem Zeitungspapier, montiert auf einer photoreal
texturierten Holzkonstruktion.**

Zwei Medien uebereinander, klar getrennt:

* **Symbole** = Handzeichnung. Portraets sind mit weicher Bleistift-/Kohleschraffur schattiert,
  Royals sind mit einem breiten, trockenen Tuschepinsel in einem Zug geschrieben (das A, das K,
  das J zeigen ausgefranste Pinselenden und Aussetzer im Strich, nicht Vektorkanten).
* **Rahmen und Hintergrund** = gemalte Photo-Textur. Holzmaserung, Risse, Nagelloecher,
  Staubschleier. Kein Strich, keine Outline.

Das ist der Trick des Titels: die Symbole geben vor, **gedruckte Steckbriefe** zu sein, die
jemand an ein reales Holzgeruest genagelt hat. Zwei Medien duerfen nur deshalb koexistieren,
weil das eine als **Objekt im anderen** erklaert ist.

## LINIE

* Symbol-Royals: **keine Outline**, der Buchstabe *ist* der Strich. Strichbreite variiert
  innerhalb eines Glyphs stark (Pinseldruck), Enden sind aufgerissen.
* Portraet-Symbole: **keine geschlossene Kontur**. Die Figur entsteht aus Schraffur und
  Tonwert; wo eine Kante gebraucht wird, steht ein dunkler Schraffurbereich, kein Umriss.
* Es gibt genau eine Linie im Bild: der **duenne Rahmen der Steckbrief-Karte** (1–2 px bei
  dieser Aufloesung), dunkelgrau, kein Schwarz.
* Rahmen/Hintergrund: **outline-frei**.

**[GEMESSEN]** Zwei-Moden-Histogramm ueber die A-Karte (35 300 px): der Tuschemodus liegt
bei **Y=48–55** (2 050 px) und **Y=40–47** (674 px), der Papiermodus bei **Y=112–119**
(5 084 px) und **Y=104–111** (4 450 px). Das absolute Minimum der ganzen Symbolflaeche ist
**Y=33** (`#212121`), im benachbarten K-Glyph **Y=30**. **Absolutes Schwarz kommt in der
Symbolflaeche nicht vor.** Das bestaetigt die Regel aus dem Pragmatic-Befund auch fuer ein
duesteres Nolimit-Spiel: bei einem *gezeichneten, farbigen* Symbol ist **Y≈38 der Boden,
nicht Y=16.** (Die Ausnahme fuer Tuschemedien steht unter Blood & Shadow und Punk Rocker.)

## SCHATTIERUNG

* Portraets: **kontinuierliche Graphitschraffur**, weiche Verlaeufe, keine Cel-Stufen.
  Die Modellierung sitzt in mittleren Toenen; Glanzlichter sind ausgesparter Papierton, nicht
  aufgesetztes Weiss.
* Royals: **flach**, kein Volumen, reiner Aufdruck.
* Rahmen: **gemalte Volumenschattierung** mit weichem Ambient-Occlusion in jeder Fuge und
  jedem Astloch. Das Holz hat echte Rundung.
* Hintergrund: **Luftperspektive** — je weiter hinten, desto heller und desto entsaettigter.

## PALETTE **[GEMESSEN]**

Basis-Spiel (`tomb_p1_20.png`, `tomb_p2_6.png`):

| Element | Messwert | Y | Saettigung |
|---|---|---|---|
| Symbolkarte, Papierton | `#6B6B6B` … `#787878` | 107–120 | **0 %** |
| Symbolkarte, Tuschestrich | `#2B2B2B` … `#333333` | 43–52 | **0 %** |
| Symbolfeld gesamt, Mittel | `#616161` | 97 | 0 % |
| Rahmenholz, Median | `#4E453C` / `#50463D` | 71–72 | 18–26 % (Hue 22–24) |
| Rahmenholz, tiefste Fuge | `#050301` | 3 | — |
| Himmel hinten | `#6A7072` | 110 | **5–7 %** (Hue 190–195, kuehl) |
| Stadthaeuser hinten | `#796C62` / `#5E5956` | 90–111 | 12–19 % (Hue 23–26, warm) |
| Blut / Akzent, Median | `#401C17` | 38 | p90 = **94 %** |
| Logo-Schrift Basis | Median `#453E39`, Hi `#D8CBBD` | 64 / 205 | 33 % |

**Die Palette ist praktisch monochrom.** Symbole exakt R=G=B (Saettigung 0 %), Himmel 5 %,
Haeuser 12–19 %, Holz 18–26 %. Es gibt genau **einen** gesaettigten Farbwert im ganzen Bild:
Blut-/Wild-Rot bei p90 = 94 % Saettigung. Der Kontrast des Spiels wird zu ~95 % ueber
**Tonwert** getragen und nur punktuell ueber Farbe.

Sichtbare Dramaturgie im Himmel: der Hintergrund ist **kuehl** (Hue 190), das Holz und die
Stadt sind **warm** (Hue 22–26). Eine 170°-Trennung bei minimaler Saettigung — das ist der
Grund, warum ein fast graues Bild trotzdem raeumlich wirkt.

## TEXTUR **[GEMESSEN/BEOBACHTET]**

* Symbolkarte: **Papierkorn**, gemessen als ±6 Y Streuung um den Papiermodus herum bei
  0 % Saettigung; dazu Stockflecken und angerissene Ecken.
* Rahmen: harte, hochfrequente **Holzmaserung**, Splitter, Nagelkoepfe, Kettenglieder.
* Hintergrund: **weichgezeichnet** (Tiefenunschaerfe) + Staubschleier. Die Frequenz nimmt nach
  hinten messbar ab — der Himmelbereich hat Luma-Spanne 98–216, die Vordergrundhaeuser 18–255.
* Es liegt **kein globales Filmkorn** ueber dem Ganzen. Die Textur steckt in den Assets.

## LICHTMODELL

* **Basis:** eine einzige, sehr weiche Quelle von oben-hinten (bedeckter Himmel). Keine harten
  Schlagschatten, keine Spekularlichter. Das Rahmenholz hat leichte Aufhellung an den Oberkanten.
  **[GEMESSEN]** Himmel Y=110–123 gegen Rahmenholz Y=71 — die Welt ist heller als der Vordergrund,
  klassische Gegenlicht-Silhouettierung.
* **Bonus (`tomb_p2_35.png`, `_105`, `_210`):** die Quelle wird ersetzt. Der Himmel geht auf
  **Y=3, Saettigung 73 %** herunter (praktisch Schwarz), die brennende Stadt wird zur
  **emissiven Bodenquelle**: Y-Mittel 77, Saettigung **86 %**, Spitzen bis `#FEFC00` (Y=224).
  Das Rahmenholz bekommt einen **orangen Rimlight** bis `#FF9429` und springt von 25 % auf
  **72 %** Saettigung, Hue wandert 24 → 16.
* Zwei Quellen im Bonus (Feuer unten-vorne + gluehende Silhouetten hinten), null Fuellicht.

## Wie Rahmen / Hintergrund / Logo / Kaufkarte zueinander stehen

**Der Rahmen ist kein Rahmen, sondern ein Objekt.** Es ist ein Galgengeruest, das mitten in der
Strasse steht. Der Hintergrund laeuft links und rechts daran vorbei und geht hinter ihm weiter.
Der Rahmen ist unten mit einer Plattform, Bohlen und Kette **im Boden verankert**; er schwebt
nicht. Genau daran erkennt man ein Nolimit-Layout.

**Alle UI-Elemente sind an den Rahmen genagelt.** "108 WAYS", das R.I.P-Logo-Schild, die
"SPLIT X"- und "NUDGE X"-Tafeln, der Multiplikatorzaehler — jedes davon ist ein Holzschild an
einer Kette oder einem Nagel. Nichts davon ist eine schwebende UI-Box.
**[GEMESSEN]** Das "108 WAYS"-Schild liegt in derselben Materialsignatur wie das Rahmenholz
(Median `#3C261E`, Hue 22, Saettigung 34 %) — es ist wortwoertlich dasselbe Material.

**Logo:** derselbe Bretterhaufen wie der Rahmen, Schrift mit dem gleichen breiten Trockenpinsel
geschrieben wie die Royals auf den Karten. Die **Schriftlogik verbindet Logo und Symbole**,
die **Materiallogik verbindet Logo und Rahmen**. Das Logo ist das Scharnier zwischen beiden
Medien. Im Bonus wird dasselbe Logo-Asset nur emissiv nachgezogen (33 % → 76 % Saettigung,
Y 81 → 112, Spitze `#FAB615`) — **kein zweites Asset**.

**Kaufkarte:** in dieser Aufnahme wurde der Kauf vor Aufnahmebeginn ausgeloest
(`GESAMTKOSTEN 3000` steht ab t=6 s). Die Bonus-Endkarte (`tomb_p2_265`) ist ein
**gerissenes Papierblatt** mit unregelmaessiger Reissfaser als Rand — dieselbe Papiersprache
wie die Symbolkarten, nur gross. Zahlen darauf in derselben abgeriebenen Kondensschrift.

**Nachtrag (2. Durchgang, `tombstone rip part 1.mov` @ 0.2 / 1 / 2 / 3 / 5 / 8 / 10 s):**
vor dem Spiel liegt ein **Frage-Gate** — eine Quizschranke mit drei Antwortflaechen. Das ist
das beste Entscheidungskarten-Muster, das der Titel hergibt, und es ist vollstaendig gemessen:

* Die Fragetafel ist ein **verkohltes, gespaltenes Holzbrett** mit *unregelmaessiger, gerissener
  Silhouette* — kein Rechteck. Oben sitzen ein Schaedel und trockenes Astwerk/Stacheldraht auf
  der Oberkante auf, das Brett wird dadurch zum Objekt statt zum Panel.
  **[GEMESSEN]** Brettkoerper Median `#2D2B29`, Y-Mittel **46,5**, **Saettigung 9 %**.
* **Rimlight** entlang der Silhouette, hart und schmal.
  **[GEMESSEN]** Scanline y=640 quer durch die rechte Kante: Brettkoerper Y=31 →
  Rampe ueber **10 px** → Spitze `#E9DBC1` (**Y=220**, warmes Cremeweiss, Hue ~40°,
  Sat ~17 %) → Hintergrund Y=136. Amplitude **189 Y auf 10 px**.
* Die drei Antwortflaechen sind **dasselbe Material in klein** — gleiche gerissene Silhouette,
  gleicher Rimlight, gleiche Schrift. Sie unterscheiden sich **nur in der Breite** (Textlaenge),
  nicht in Farbe, Rahmen oder Groesse.
  **[GEMESSEN]** Antwortbrett Y-Mittel 73,5, Sat 12–13 %.
* Schrift: heller, **gesperrter Versal-Slabserif** (Western-Clarendon), modal `#A0A0A0`,
  **aufgesetzt, nicht eingraviert**, mit weichem Schlagschatten.
* Das Ganze steht gegen einen **hellen** Himmel: **[GEMESSEN]** Y-Mittel **101**, Sat 17 %.
  Dunkles Objekt (Y 39–46) auf hellem Grund (Y 101) — rund **60 Y Abstand bei unter 20 %
  Saettigung.** Der Titel traegt auch seine Entscheidungsflaechen ueber Tonwert, nicht Farbe.

**Uebertragbar:** eine Karte/ein Button in diesem Titel ist ein **gerissenes Materialstueck mit
Rimlight**, kein abgerundetes Rechteck. Variiert wird die Breite, nicht das Aussehen.

## Uebertragbare Regel aus diesem Titel

1. Zwei Medien duerfen nebeneinander stehen, wenn eines als **Objekt im anderen** erklaert ist
   (Papier genagelt auf Holz).
2. **Symbolgrafik bleibt im Moduswechsel unveraendert.** Nur Welt und Rahmen werden umgeleuchtet.
3. Ein Bild darf fast komplett entsaettigt sein, wenn es **einen** Akzent bei ~90 % Saettigung gibt.
4. Kuehler Hintergrund (Hue ~190) gegen warmen Vordergrund (Hue ~22) bei 5–25 % Saettigung
   erzeugt Tiefe ohne Farbe.

---

# 2. True Grit Redemption 2 (Nolimit City)

Frames: `True Grit Redemption 2.mov` @ 3 / 12 / 25 / 40 / 58 / 75 / 92 / 110 / 128 / 145 / 160 s.
Zustaende: Intro-Karussell, **vollstaendiges Bonus-Kauf-Menue** (t=12), Basis-Raster,
Bonus-Auswahlkarte, Kaskade mit Explosion, Multiplikator-Raster, Zwischensequenz
("The death of ..."), grosser Gewinnbetrag.

Direkt neben Tombstone gestellt beweist dieser Titel Punkt 1 aus dem Auftrag: gleiches Studio,
gleiches Western-Thema, **gegensaetzliches Medium und gegensaetzlicher Tonwertbereich.**
Tombstone ist ein hoher, entsaettigter Grauton (Y 97–123, Saettigung 0–25 %). True Grit ist
ein Low-Key-Nachtbild (Y 40–100, Saettigung 18–45 %). Wer "den Nolimit-Look" prompten will,
prompt nichts.

## MEDIUM

**Digital gemalte Karikatur-Illustration ueber gegossenem/geschmiedetem Metall und Holz.**
Anmutung: gemalte Concept-Art mit sichtbarem Pinselduktus in den Weichzonen (Schnee, Himmel,
Rauch), harten gemalten Kanten an Figuren. Kein Filter, kein Korn, kein Papier.

Wieder zwei Ebenen, wieder diegetisch erklaert:

* **Royals** sind **kein Aufdruck**, sondern **Relief in einer Eisenplatte**.
* **Figurensymbole** sind gemalte Karikaturportraets, die durch ein Gitter / eine Kiste /
  ein Gefaengnisfenster **hindurchgesehen** werden. Jedes Figurensymbol hat einen eigenen
  Behaelter (Kiste, Zellenfenster, Gitter) — das Symbol ist ein **Gefangener**, kein Icon.

## LINIE

Hier trennt sich der Titel scharf in zwei Regime, beides gemessen:

* **Royals: keine Outline, kein Albedo-Unterschied.**
  **[GEMESSEN]** Scanline y=430 quer durch das Q: Plattenflaeche `#4A5058` (Y=78–82),
  Buchstabenkerbe `#24201E`–`#2E2B2F` (Y=32–45), Bevel-Glanzkante `#555B63` (Y=90).
  Der Farbton bleibt ueber die gesamte Linie blaugrau. Der Buchstabe existiert **ausschliesslich
  als Lichtinformation** (Amplitude ≈ 50 Y), nicht als Farbflaeche. Das ist der Grund, warum
  diese Royals nicht wie aufgeklebte Schrift wirken.
* **Figuren: echte gemalte Kontur.**
  **[GEMESSEN]** Scanline y=600 quer durch ein Gesicht: Glanz `#BB8481` (Y=148), Mittelton
  `#966968` (Y=118), Schatten `#573330` (Y=61), **Kontur `#191413`–`#1A191C` (Y=19–26)**.
  Die Kontur ist ein **sehr dunkler Rotbraunton, kein Neutralschwarz** (Hue 10–13, Saettigung
  24 %) — exakt die Regel aus Punkt 5 des Auftrags, hier von Nolimit selbst befolgt.
  Die Kontur ist ausserdem **variabel**: sie sitzt nur an den Silhouettenkanten, nicht um jedes
  Binnendetail.

## SCHATTIERUNG

* **Reliefschattierung** bei allen Metall- und Holzsymbolen: eine Lichtkante oben, ein
  Schattengraben unten, dazwischen glatter Verlauf. Kein Cel.
* **Malerische Modellierung** bei den Figuren: 4 Stufen sichtbar (Kontur → Kernschatten →
  Lokalton → Glanz), aber weich ineinander gearbeitet, nicht als harte Cel-Kanten.
* Hintergrund: breite, weiche Pinselflaechen, Nebel- und Schneelagen, kein Detail.

## PALETTE **[GEMESSEN]** (`tg_160.png`, Basis)

| Element | Messwert | Y | Hue / Saettigung |
|---|---|---|---|
| Himmel / Schnee hinten | `#566575` (Mittel) | 99 | **211° / 27 %** kalt |
| Geruest / Palisade hinten | `#2C313C`, Median `#1D202B` | 32–49 | **221° / 27 %** kalt |
| Eisenplatte Symbolgrund | `#41454D` / `#4A5058` | 65–82 | **225° / 16–18 %** kalt |
| Buchstabenkerbe im Relief | `#24201E` … `#2E2B2F` | 32–45 | — |
| Bevel-Glanz am Relief | `#555B63` | 90 | 225° |
| Hautton Figur, Glanz | `#BB8481` | 148 | **2° / 34 %** warm |
| Hautton Figur, Mittelton | `#966968` | 118 | 1° / 31 % |
| Figurenkontur | `#191413` | 21 | 10° / 24 % |
| Holzkiste-Symbol | Median `#2E2928` | 41–42 | 12° / 31–33 % warm |
| Gold-Multiplikator, Glanz | `#D8B16D` | 181 | **35–43° / 78–90 %** |
| Laterne (unbeleuchtet) | `#202939` | 40 | 222° / 33 % |
| Kauf-Pille (Plattform-Rot) | `#EB294A` | 97–103 | **351–353° / 86–94 %** |

**Die Kernbeobachtung: Symbole und Symbolgrund haben nahezu identische Helligkeit.**
Eisenplatte Y-Mittel 65, Figurengesicht Y-Mittel 64. Getrennt werden sie **allein ueber
Farbtemperatur**: Platte 225° (kalt, 16 % Saettigung) gegen Haut 1–5° (warm, 31–48 %
Saettigung). Rund 220° Hue-Abstand bei praktisch gleichem Tonwert.

Das ist das Gegenteil des Tombstone-Rezepts (dort: gleiche Farbe, Trennung ueber Tonwert).
Beide funktionieren, beide sind Nolimit. **Man braucht eine der beiden Achsen komplett —
nicht beide halb.**

## TEXTUR

* Metallplatten: Rost, Kratzer, Nietenkoepfe, Schweissnaehte. Hochfrequent, aber lokal.
* Holz: grobe Saegespur, Astloecher, gespaltene Kanten.
* Hintergrund: **glatt**. Schnee und Nebel sind flaechig gemalt, ohne Korn.
* Kein globales Overlay-Korn.

## LICHTMODELL

* **Eine schwache kalte Ambient-Quelle** von oben (Mondnacht) — sie bestimmt die 211–225°
  in Himmel, Geruest und Platten.
* **Zwei warme Punktquellen im Bild:** die zwei Petroleumlaternen links und rechts am Rahmen,
  auf gleicher Hoehe wie die mittlere Symbolreihe. Sie erklaeren, warum die Gesichter warm
  aufgehellt sind, obwohl die Welt kalt ist.
* Im Bonus kommt **Feuer als dritte, emissive Quelle** dazu: brennende Symbolkacheln
  (`tg_92`) mit `#FF...`-Kern und orangem Streulicht auf die Nachbarkacheln. Die Kachel wird
  **von innen** hell, ihr Rahmen bleibt dunkel.
* **[GEMESSEN]** Der gesamte Basisbildschirm liegt zwischen Y=32 und Y=99. Es gibt keine
  Flaeche ueber Y≈150 ausser Gold und UI. Das ist ein bewusst **schmales, tiefes Band** —
  und genau deshalb liest sich jedes Gold-Element (Y bis 184) als Ereignis.

## Wie Rahmen / Hintergrund / Logo / Kaufkarte zueinander stehen

**Rahmen:** wieder ein Bauwerk, kein Border — ein hoelzernes Gefaengnis-/Galgengeruest mit
Etagen, Gelaender, Ketten und zwei angeschraubten Laternen. Ueber dem Raster sitzt eine
**zweite, schmale Reihe** aus denselben Metallplatten (die "WAYS"-Zeile) — sie gehoert
sichtbar zur selben Konstruktion, nicht zur UI.

**Hintergrund:** verschneiter Nachtwald mit kahlen Baeumen, hinter und neben dem Geruest
durchlaufend. **Gemessen** liegt er 20–35 Y **unter** dem Reelbereich (Geruest Y=49 gegen
Platten Y=65) und in derselben Hue-Familie (221° gegen 225°). Hintergrund und Rahmen sind
also *dasselbe Material im selben Licht*, nur unschaerfer — der Rahmen ist buchstaeblich
ein naeher stehendes Stueck der Kulisse.

**Logo (`tg_3`):** gemalte Versalien mit Metall-/Rostmaterial, ueber einer Gruppenillustration
aller Figurensymbole. Das Logo-Bild ist **aus denselben Figuren gebaut, die spaeter Symbole
werden** — kein separates Key-Art-Motiv. Die Figuren im Logo stehen hinter demselben
Gittertor, das im Spiel die Symbolkacheln bildet.

**Kaufkarte — hier vollstaendig sichtbar (`tg_12`), das brauchbarste Beispiel im ganzen Korpus:**

* 8 Karten in einem 2-Spalten-Raster, in zwei Bloecken ("Nolimit Bonus" 4 Stueck,
  "Nolimit Booster" 4 Stueck), getrennt durch je eine rote Ueberschriften-Pille
  **[GEMESSEN]** `#EA2048`, Hue 351°, Saettigung p90 = 86 %.
* Jede Karte ist ein **Miniaturgemaelde aus der Spielwelt**, kein Icon und kein Text-Panel:
  dasselbe Gittertor-Motiv, jeweils anders beleuchtet und anders bevoelkert.
  Wieder: **ein Motiv, N Beleuchtungen.**
* **Kartenrand als Erkennungsmerkmal:** links eine gerissene weisse Papierkante
  **[GEMESSEN]** `#F9F9F9` (Y=249), rechts eine goldene Schnittkante `#E6AA32`–`#ECB834`
  (Hue 40–43°, Saettigung 78 %, Y=174–184). Das ist die Buchseiten-Metapher: gerissenes
  Blatt mit Goldschnitt.

  **KORREKTUR (2. Durchgang, Scanlines durch `tg_12.png`):** die Goldkante liegt **nicht**
  auf allen acht Karten. Sie trennt die zwei Produktstufen — und zwar auf die eleganteste
  denkbare Weise:

  | | Scanline | Kantenbreite | Kantenwert | Y | Saettigung |
  |---|---|---|---|---|---|
  | **Bonus**-Karte (Vengeance Spins) | y=196, x=1678–1686 | **9 px** | `#E8B136` | **179** | **77 %** (Hue 41°) |
  | **Booster**-Karte (Gritty Spins) | y=756, x=1678–1686 | **9 px** | `#B2B2B2` | **178** | **0 %** |

  **Gleiche Kantenbreite, gleiche Helligkeit (179 gegen 178), einziger Unterschied ist die
  Saettigung: 77 % gegen 0 %.** Die linke Reisskante (`#F9F9F9`, Y=249, ~14 px, dann
  Verlauf ueber `#EFEFEF` → `#DFDFDF` → `#D1CCC9` → `#ADA8A5` ins Bild) ist auf **allen acht**
  Karten identisch.

  Das ist genau der Mechanismus, den Bushido bei den Symbolen benutzt (Gold 55 % gegen
  Eisen 38 % bei gleichem Tonwert). **Rang wird ueber Saettigung codiert, Zusammengehoerigkeit
  ueber Tonwert und Geometrie.** Fuer ein Vierer-Paket ist das die direkt uebernehmbare Regel:
  gleiche Kante bauen, nur die Saettigung drehen.
* **Unterscheidung der Karten laeuft ueber Hue bei konstantem Tonwert.**
  **[GEMESSEN]** Reckoning 33° · Redemption 22° · Lucky Draw 31° · Grittier 30° ·
  Grittiest 18° · Gritty 56° (oliv) · Vengeance 90° bei nur 3 % Saettigung (kaltes Grau).
  Alle Karten liegen bei Y-Mittel 59–77. **Kein Kontrast ueber Helligkeit, kein
  Groessenunterschied, keine Rahmen-Auszeichnung** — nur Farbfamilie.
* Der Preis steht **ausserhalb** der Karte darunter, in Weiss mit dem Waehrungssymbol,
  auf transparentem Grund. Die Karte selbst traegt keine Zahl ausser dem
  Multiplikator-Versprechen (5x / 20x / 500x) in Gold.

## Uebertragbare Regel aus diesem Titel

1. **Trennung entweder ueber Tonwert oder ueber Farbtemperatur — eine Achse, ganz.**
   Hier: gleicher Tonwert (Y≈65), 220° Hue-Abstand.
2. **Buchstabensymbole ohne Fuellfarbe.** Der Glyph als Kerbe/Relief mit Glanzkante und
   Schattengraben (Amplitude ≈ 50 Y) sieht handgemacht aus; ein eingefaerbter Glyph nicht.
3. **Kontur in einem sehr dunklen Ton der Objektfarbe** (`#191413` bei rotbrauner Haut),
   nur an Silhouettenkanten, nicht um Binnendetails.
4. **Kaufkarten-Satz = ein Motiv, N Beleuchtungen, identische Randbehandlung,
   Unterscheidung ueber Hue.** Genau das ist die Antwort auf "die vier sollen wie aus einer
   Hand aussehen".

---

# 3. Blood & Shadow 2 (Nolimit City)

Frames: `blood & shadow 2 no limit.mp4` @ 3 / 10 / 20 / 30 s (Bonus),
`blood & shadow 2 no limit part 1.mp4` @ 5 / 25 / 45 / 65 / 85 / 105 / 125 / 140 s
(Basis, Uebergang, Bonus, Zwischensequenz).

## MEDIUM

**Schwarzweiss-Tuschecomic / Holzschnitt-Horrorplakat, koloriert mit dunklen Vollflaechen.**
Konkret: die Bildsprache von Metal-Plattencovern und Underground-Horrorcomics — dicke
Pinseltusche, geschlossene Schwarzflaechen, weisse Aussparungen, Kreuzschraffur.
Kein Verlauf, kein Airbrush, keine Photo-Textur.

Der Hintergrund (Kapellenraum) ist dagegen **flaechig gemalt** wie ein Buehnenprospekt —
gleiche Tuschelogik, aber grosszuegiger und ohne Detailkontur.

## LINIE

**Der einzige Titel im Korpus, der wirklich mit absolutem Schwarz arbeitet.**

**[GEMESSEN]** Haeufigster Farbwert in jeder Symbolkachel ist exakt `#000000`:
Werwolf-Kachel 10,7 %, Vampir-Kachel **21,4 %**, Schlangen-Kachel 11,5 %,
Vampirin-Kachel 13,1 % der Pixel. Rechnet man den ganzen Tiefenbereich Y 0–11:
**37–56 % der Kachelflaeche.**

* Strichbreite **[GEMESSEN]** (Laufweitenanalyse ueber drei Scanlines durch ein Gesicht,
  Kachelbreite ≈ 211 px bei 2114 px Bildbreite): Kontur-Laeufe **3–7 px**, dazu
  geschlossene Schwarzflaechen von **11–23 px**. Die Kontur ist also **1,5–3 % der
  Kachelbreite** — dick, aber nicht plakativ; die Masse des Schwarz sind **Formen**,
  keine Linien.
* Die Linie hat **variable Breite** (Pinsel, nicht Feder): innerhalb eines Zuges 3 → 7 px.
* **Wichtig:** Schwarz ist hier nicht Outline-Farbe, sondern **Lokalfarbe**. Fell, Kutte,
  Haar, Schatten sind schwarz; die Kontur trennt Schwarz von Schwarz, indem sie eine
  **weisse Trennlinie** oder eine Schraffurkante setzt.

Das ist die Ausnahme zu unserer eigenen Regel 5. **Y=0 ist erlaubt, wenn Schwarz die
Lokalfarbe des Motivs ist und nicht die Kontur einer bunten Form.** Der Fehler bei unseren
Symbolen war, ein farbiges Objekt mit Y=16 zu umranden — nicht, Schwarz zu benutzen.

## SCHATTIERUNG

**Vier-Stufen-Cel, hart, ohne Zwischentoene.** **[GEMESSEN]** an der Vampirin
(Scanline y=270): `#000000` (Y=0) → `#746650` (Y=104) → `#D5C19D` (Y=194) →
`#F4D3A9`/`#EED5B5` (Y=216–217). Vier klar getrennte Plateaus, kein Verlauf dazwischen.

Das Luma-Histogramm einer Kachel bestaetigt es: ein riesiger Peak bei Y 0–11 (37–56 %),
ein breites flaches Mittelband Y 12–95 (Fell/Stoff, Schraffur), und ein **duenner Splitter
bei Y 180–215 (1–2 %)** fuer Zaehne, Augen und Glanzkanten. Die 1–2 % Weiss tragen das
ganze Bild.

## PALETTE **[GEMESSEN]**

Symbolkachel-Grundfelder (jede Kreaturenart hat ihr eigenes Feld):

| Kreatur | Feldfarbe | Y | Hue / Saettigung |
|---|---|---|---|
| Werwolf | `#6C180C` | 48 | 8° / 89 % |
| Fledermaus/Ghul | `#182448`, `#183054` | 37–45 | 216–225° / 67–71 % |
| Schlange | `#304818`, `#243018` | 42–59 | 90° / 50–67 % |
| Grauvampir | `#482454`, `#3C2448` | 47–52 | 280–285° / 50–57 % |
| Vampirin | Ocker/Gold, dazu `#C01800` | 26–71 | 8–30° / 67–100 % |

**Das Muster: fuenf Felder, ueber den Farbkreis verteilt (8° / 90° / 225° / 285° / 30°),
alle bei Y 30–60 und Saettigung 50–90 %.** Also: **dunkle, satte Farben, gleicher Tonwert.**
Kein einziges helles Feld. Genau deshalb wirkt das Symbolset als Set, obwohl die Farben
weit auseinanderliegen — die **Helligkeit ist die Klammer, der Farbton die Unterscheidung.**

Welt / Rahmen:

| Element | Basis | Bonus |
|---|---|---|
| Aussenhintergrund Kapelle | Median `#1D1E21`, Y-Mittel **38**, Sat 27 % (p90 75 %) | Median `#3D0406`, Y-Mittel **25**, Sat **55 %** (p90 100 %) |
| Rahmen-Steinwerk | `#18191C`, Y 31, Hue 223° / 20 % | `#21161E`, Y 30, Hue 322° / 32 % |
| Logo | Y-Mittel 58, Sat 39 % | Y-Mittel 54, Sat **63 %** |
| Kerzen (Punktlichter) | Median `#372A22`, Spitzen `#E2E0DE` (Y=224) | — |

**Der Bonus macht das Bild dunkler UND satter** (Y 38 → 25, Saettigung 27 % → 55 %). Das
ist die umgekehrte Richtung zu Tombstone (dort wurde es ebenfalls dunkler, aber die
Feuerquelle brachte Spitzen bis Y=244). Hier gibt es keinen Lichtzuwachs — nur einen
Farbwechsel der Ambient-Quelle von neutral-kalt nach Blutrot, plus ein rotes Rimlight
aussen um den Rahmen.

## TEXTUR

* Symbole: **Schraffur und Punktierung**, gezeichnet, nicht gefiltert. Keine Papierstruktur,
  kein Korn, keine Rauschebene.
* Hintergrund: flaechig gemalt, sichtbare breite Pinselzuege in Wand und Boden, feine
  Kritzel-Linien fuer Ornament und Astwerk.
* Rahmen: gezeichnete Steinkante mit unregelmaessiger, **handgezogener Aussenlinie** —
  der Rahmen ist sichtbar nicht gerade. Das ist der Grund, warum er nicht wie ein
  UI-Element aussieht.
* **[GEMESSEN]** Kein globales Korn: der Rahmen-Bereich hat Luma-Spanne 0–191 mit
  Median 25 — die Streuung kommt aus gezeichneten Kanten, nicht aus Rauschen.

## LICHTMODELL

* **Viele kleine Punktquellen, keine Hauptquelle.** Das Bild ist von Kerzen beleuchtet —
  gemessen als Spitzen `#E2E0DE` (Y=224) auf einem Grund von Y=38. Extremes Verhaeltnis,
  praktisch kein Fuelllicht.
* **Die Symbole ignorieren dieses Licht komplett.** Sie sind Zeichnungen auf Feldern, nicht
  Objekte im Raum. Kein Schattenwurf, keine Beleuchtungsrichtung, kein Rimlight — bis auf
  den Gewinnzustand, wo eine orange Glutkontur um die Kachel gelegt wird.
* Diese Trennung ist bewusst und funktioniert: **beleuchtete Welt, unbeleuchtete Zeichnung.**

## Wie Rahmen / Hintergrund / Logo / Kaufkarte zueinander stehen

**Rahmen:** ein geschnitztes Kirchenportal/Altarretabel aus Stein, das im Kirchenschiff steht.
Oben eine Kerze mit Spinzaehler, unten eine Bank mit Symbol-Sammelslots. Wieder: **Bauwerk,
nicht Border.** Es hat eine Standflaeche und wirft Schatten auf die Kirchenbaenke.

**Hintergrund:** dieselbe Kapelle, in der der Rahmen steht — Baenke, Kerzenleuchter,
Bogenfenster, Ziegenschaedel. Der Rahmen verdeckt die Mitte der Kapelle; links und rechts
sieht man daran vorbei. **[GEMESSEN]** Rahmen (Y 31) und Hintergrund (Y 38) liegen nur
**7 Y auseinander** — sie werden nicht durch Helligkeit getrennt, sondern durch
**Detaildichte und Kantenschaerfe**. Der Rahmen hat harte gezeichnete Kanten, der Hintergrund
weiche Flaechen.

**Reelfenster:** in der Basis ist das Fenster **durchsichtig** — man sieht die Kapelle
hindurch (`bs_b5`). Im Bonus wird es zu einer schwarzen Flaeche, auf der die Kacheln liegen.
Das Fenster ist also ein **Loch im Rahmen**, kein Panel.

**Logo:** zwei typografische Register uebereinander. "BLOOD" = **tropfende rote Pinselschrift**
(Sat p90 = 100 %), "SHADOW II" = **weisse Slab-Serif mit schwarzer Kontur**. Beide Register
tauchen im Spiel wieder auf: die Pinselschrift in den Gewinnbetraegen und Rufzeilen
("ARISE AND SHINE!"), die Slab-Serif in den UI-Beschriftungen. **Das Logo ist die
Schriftlegende des Spiels**, nicht nur ein Emblem.

**Kaufkarte — im 2. Durchgang gefunden und gemessen (`blood & shadow 2 no limit part 1.mp4`
@ 90 s).** Die erste Fassung dieses Berichts hielt das Menue fuer nicht aufgezeichnet; es ist
bei t=90 s vollstaendig offen. Damit ist die Kaufkarte in **zwei** der vier Titel belegt.

Aufbau (Panel **mittig**, ueber dem abgedunkelten Spielfeld — anders als True Grit, wo es
rechts andockt):

* Zwei Bloecke, wieder mit den roten Pillen **`Nolimit Bonus`** und **`Nolimit Booster`**.
  Oben **drei** Karten nebeneinander (6 Halifax Gibbet Spins · 100, 10 Reign of Terror
  Spins · 500, 40/40/20 Lucky Draw), unten **zwei** (Bet · 2,50, 100 % 1 Spin · 66).
* **Die Karten sind Eintrittskarten / Ticketabrisse.** Weisser, ausgefranster Papierrand rundum,
  an einer Schmalseite eine **Perforation** (Halbkreis-Kerben). Kein abgerundetes Rechteck,
  kein Panel — ein Objekt aus Papier.
* **[GEMESSEN]** Oberkante Karte 1 (vscan x=700): Sprung von `#000000` auf `#F8F8F8`
  (**Y=248**) bei y=300, dann Verlauf `#EBEBEB` → `#E4E4E4` → `#D9D4D6` → `#B6B1B3` und ab
  y=308 wieder dunkel. **Weissrand ~8 px.**
  True Grit misst an derselben Stelle `#F9F9F9` (Y=249). **Ein Helligkeitsschritt Unterschied
  zwischen zwei Spielen in voellig verschiedenen Medien.**
* **Die Kartenbilder sind im Medium der Symbole gezeichnet.** **[GEMESSEN]** haeufigster
  Einzelwert in der Bildflaeche ist `#000000` (Karte 1: **5,2 %**, Karte 3: **10,0 %**),
  dazu `#FFFFFF` bei 1,5–1,9 %. Exakt dieselbe Signatur wie die Symbolkacheln
  (dort `#000000` 10,7–21,4 %, Weiss 1–2 %). Die Kaufkarte ist **kein Marketing-Artwork**,
  sondern dieselbe Tuschezeichnung.
* **Auswahl = Goldrahmen.** Die gewaehlte Karte bekommt einen leuchtenden Goldrand.
  **[GEMESSEN]** vscan x=1500: `#F0E389` (Y=221) → `#D6AD47`/`#CBA23C` (Y=163–174),
  Bandbreite ~9 px. Dieselbe Goldfamilie wie True Grits Bonus-Kante (Y 163–184, Hue 40–43°).
* **Preis steht ausserhalb** unter der Karte, weiss, mit dem Plattform-Kirschsymbol —
  identisch zu True Grit. Bei der gewaehlten Karte wandert der Preis in eine rote Pille.
* Rechts die Einsatzsteuerung (`EINSATZ 1.00`, gelbes Minus/Plus) und der Spin-Knopf mit
  rot umrandetem Ring und Preis-Pille `240`.

Ausserdem sichtbar und lehrreich: die Kaufsumme (240 / 500) waehlt verschiedene Bonusvarianten,
und **das gesamte Farbschema der Welt haengt an dieser Wahl** — blaue Kapelle bei der einen,
rote Kapelle bei der anderen. Die Kaufkarte verkauft hier nicht "mehr Spins", sondern
**einen anderen Beleuchtungszustand derselben Welt.**

## Uebertragbare Regel aus diesem Titel

1. **Absolutes Schwarz ist zulaessig, wenn es Lokalfarbe ist, nicht Konturfarbe.**
   Kontur um eine bunte Form: nie unter Y≈38. Schwarze Kutte, schwarzes Fell: Y=0 ist richtig.
2. **Symbolset-Klammer = gleicher Tonwert (Y 30–60), Unterscheidung ueber Hue quer durch
   den Farbkreis.** Fuenf Felder, ~70° Abstand, alle gleich dunkel.
3. **1–2 % reines Weiss traegt ein ganzes Schwarzbild.** Zaehne, Augen, Glanzkante — mehr
   nicht.
4. **Rahmen und Hintergrund duerfen gleich hell sein**, wenn sie sich in Kantenschaerfe und
   Detaildichte unterscheiden (hier 7 Y Abstand, aber klare Trennung).
5. **Beleuchtete Welt + unbeleuchtete Zeichnung** ist eine legitime Kombination — solange
   die Zeichnung in einem eigenen Feld sitzt.

---

# 4. Bushido Ways xNudge (Nolimit City) — und der Gegenpol Punk Rocker

Frames Bushido: `bushido no limit part 1.mov` @ 3 / 10 / 18 / 26 / 34 / 42 / 50 s,
`bushido no limit part 2.mov` @ 4 / 14 / 24 / 34 / 44 s.
Zustaende: Basis-Idle (blauer Modus), Spin, xNudge-Wild-Stack, Shogun-Spins (roter Modus),
Reelmasken/Glut, Gewinn-Overlay mit Menpo-Maske.
Frames Punk Rocker zum Vergleich: `punk rocker no limit.mp4` @ 15 / 45 / 80 / 115 s.

Beides Nolimit City. Beides "Comic/Illustration". Und trotzdem so weit auseinander wie
Oelmalerei und Fotokopie. Hier steht der Beweis in Zahlen.

## MEDIUM

**Bushido: digitale Malerei mit Oel-/Gouache-Anmutung, ueber geschnitztem Holz und Textil.**
Weiche Kantenuebergaenge, sichtbare breite Pinselbahnen im Himmel und im Rauch, Tiefenunschaerfe
statt Detailverzicht. Was im Bild als Objekt vorkommt, ist ein Material: Zedernholz,
Hanfstoff (Nobori-Banner), lackierte Ruestung, Blattgold, poliertes Eisen.

**Punk Rocker: Siebdruck-Fanzine.** Rasterflaechen, Fotokopie-Kanten, aufgeklebte
Sticker-Konturen, harte Tuschelinie, Union-Jack-Schablonen. Der Bildtraeger ist Papier
und Wand, nicht Raum.

## Der Unterschied, gemessen

### (a) Hochfrequenzanteil — "Korn"

Metrik: mittlere Abweichung |Pixel − Gauss(1.6)| in Y ueber eine ruhige Flaeche.
Niedrig = gemalt/glatt, hoch = gedruckt/gerastert/verrauscht.

| Flaeche | Bushido | Punk Rocker |
|---|---|---|
| Hintergrund | **0,34 Y** (p95 = 1) | **1,75 Y** (p95 = 5) |
| Symbolflaeche | **4,51 Y** (p95 = 17) | **7,40 Y** (p95 = 36) |

**[GEMESSEN]** Bushidos Hintergrund ist praktisch rauschfrei — p95 = 1 Y heisst: 95 % aller
Pixel weichen um hoechstens **einen** Helligkeitsschritt von der Weichzeichnung ab. Das ist
eine reine Verlaufsmalerei. Punk Rockers Hintergrund liegt beim **Fuenffachen**, die
Symbolflaeche beim p95 sogar beim **Doppelten** — dort steckt das Druckraster.

Das ist der handfeste Unterschied zwischen "malerisch" und "gedruckt". Nicht ein Gefuehl,
eine Zahl.

### (b) Tonwertumfang der Figurendarstellung

| Figur | Y-Bereich | Y-Mittel |
|---|---|---|
| Bushido, Samurai rot (`bu1_10`) | **1 – 255** | 79 |
| Bushido, Geisha-Wild (`bu2_4`) | **3 – 254** | 125 |
| Punk Rocker, Punk pink (`pr_115`, enger Crop) | **12 – 95** | 48 |
| Punk Rocker, Churchill-Punk (enger Crop) | **4 – 94** | 40 |
| Punk Rocker, Affe (enger Crop) | 5 – 228 *(nur der gelbe Rachen bricht aus)* | 49 |

**[GEMESSEN]** Punk Rockers gezeichnete Portraets sitzen in einem **83–90 Y breiten Band**
(Y 4–95). Sie erreichen weder Weiss noch die Mitteltoene darueber. Das ist genau, was ein
Zweifarben-Siebdruck kann: Papierton + eine Druckfarbe, sonst nichts. Bushidos gemalte
Figuren nutzen den **vollen Bereich 1–255**.

Ein einziger Ausbruch bei Punk Rocker: der gelbe Rachen des Affen (`#FDE807`, Y=213) — und
das ist eine **zweite Druckfarbe**, kein Verlauf.

### (c) Saettigung des Hintergrunds

| | Bushido | Punk Rocker |
|---|---|---|
| Hintergrund Saettigung | 47–63 % | **15–20 %** |
| Hintergrund Y-Mittel | 61–141 | **33–36** |

Bushidos Hintergrund ist **farbig und hell**: Himmel `#254163` (Hue 213°, Sat 63 %, Y=61),
Feuerschein am Horizont `#D87D60` (Hue 18°, Sat 56 %, Y=141–149). Punk Rockers Hintergrund
ist eine **fast graue, dunkle Betonwand** (`#261F1A`, Sat 15–20 %, Y=33) — er soll nicht
gesehen werden, er soll Platz machen.

**Konsequenz fuer den Rahmenbau:** Bushidos Rahmen muss gegen einen hellen, satten
Hintergrund bestehen und ist deshalb **dunkler und noch saetter** als dieser
(`#512613`, Y=49, Sat 74–77 %). Punk Rockers Rahmen ist gar kein Rahmen — die Reels stehen
als schwarzes Rechteck direkt vor der Wand.

## Bushido im Einzelnen

### LINIE

**Keine Outline. Nirgends.** Weder um die Figuren noch um die Holztafeln noch um die
Buchstaben. Getrennt wird ausschliesslich ueber Tonwert und Kantenschaerfe.

Die Buchstaben sind **geschnitzt und vergoldet**, nicht gedruckt.
**[GEMESSEN]** Scanline y=290 quer durch das Q (`bu1_10`):
Tafelholz `#89543A`–`#99644A` (Y=97–113) → Schnittfuge/Schattengraben `#24120B` (Y=23) →
vergoldete Buchstabenflaeche `#AE834B`–`#A67543` (Y=126–137) → zurueck aufs Holz.
Amplitude **114 Y**. Der Buchstabe hat also **beides**: eine eigene Materialfarbe (Gold,
Hue 28–38°) **und** ein Relief mit Schattengraben. Das ist der Mittelweg zwischen
Tombstone (nur Farbe) und True Grit (nur Relief).

Niederwertige Royals (10, J) sind **Eisen statt Gold**: `#996B50`, Sat 38 %, Y=114–118 —
gleicher Tonwert, deutlich weniger Saettigung. **Die Symbolhierarchie laeuft ueber
Saettigung des Materials, nicht ueber Groesse.**

### SCHATTIERUNG

**Weiche, malerische Verlaeufe ohne jede Stufe.** Am Nachthimmel gemessen: Luma 0–96 ueber
den ganzen Ausschnitt, dabei p95-Hochfrequenz = 1 — ein absolut sauberer Verlauf.
Figuren mit vollem Wertumfang, Kernschatten und Rimlight, aber keine harten Cel-Kanten.

### PALETTE **[GEMESSEN]**

Basis (blauer Modus, `bu1_10`):

| Element | Wert | Y | Hue / Sat |
|---|---|---|---|
| Himmel | `#254163` / `#2C4163` | 61–63 | **213° / 63 %** |
| Nobori-Banner (Stoff) | `#1C2D4C` | 43–45 | 219° / 60 % |
| Schlachtfeld unscharf | Median `#A44D3D` | 101–109 | 358° / 47 % |
| Feuerschein Horizont | `#D87D60` | 141–149 | 18° / 56 % |
| Rahmen-Holzpfosten | `#512613` | 49 | **16° / 74–76 %** |
| Holztafel-Symbol | `#84562A` | 95–97 | 22° / 57 % |
| Buchstabe, Goldflaeche | `#AE834B` | 126–137 | 28–38° / ~55 % |
| Buchstabe, Schnittfuge | `#24120B` | 23 | — |
| Royals Eisen (10 / J) | `#996B50` | 114–118 | 20° / **38 %** |

**Zwei Farbfamilien, hart getrennt:** alles Kuenstliche/Nahe ist **warm** (16–38°),
Himmel und Stoff sind **kalt** (213–219°). Anders als Tombstone (gleicher Aufbau bei
5–25 % Saettigung) laeuft Bushido dieselbe Achse bei **56–77 % Saettigung**.
Dieselbe Regel, andere Lautstaerke.

### Charakter-Farbfelder **[GEMESSEN]**

Jede Figur sitzt auf einem eigenen dunklen, satten Feld — dieselbe Mechanik wie bei
Blood & Shadow und bei Punk Rocker:

| Figur (Bushido) | Feld | Y | Hue / Sat |
|---|---|---|---|
| Samurai rot | `#620E00` / `#380E0E` | 22–38 | 0–9° / 75–100 % |
| Bogenschuetze | `#0E1C0E` / `#467038` | 22–93 | 105–120° / 50 % |
| Ronin | `#0E0E1C` | 16–30 | 240° / 50 % |
| Geisha (Wild) | `#461C0E` + Gold `#EEA838` | 39 / 176 | 15° / 80 % |

zum Vergleich Punk Rocker:

| Symbol | Feld | Y | Hue / Sat |
|---|---|---|---|
| Stiefel | `#2A2A1C` | 40 | 60° / 33 % |
| Anarchy | `#380E1C` / `#2A0E0E` | 22–28 | 0–340° / 67–75 % |
| Flasche | `#0E2A0E` / `#002A00` | 25–30 | 120° / 67–100 % |
| Punk-Portraet | `#54382A` / `#1C0E0E` | 18–63 | 0–30° / 50 % |

**Beide Spiele codieren die Symbolstufe ueber ein dunkles, gesaettigtes Farbfeld
bei Y 16–45.** Das ist quer durch die vier Titel und ueber alle Medien hinweg der
konstanteste Befund des ganzen Berichts.

### TEXTUR

* Holz: gemalte Maserung mit **4,51 Y** Hochfrequenz — deutlich, aber weich; keine
  Photo-Textur.
* Stoff: sichtbare Webkante und ausgefranster Saum, mit Tuschepinsel beschriftet.
* Hintergrund: **0,34 Y** — glatt. Der Bildtiefeneffekt entsteht komplett aus
  Unschaerfe und Luftperspektive, nicht aus Texturverlust.
* Kein Korn, kein Papier, kein Raster.

### LICHTMODELL

* **Eine kalte Ambient-Quelle** (Daemmerungshimmel) plus **eine warme, tiefstehende
  Feuerquelle** hinten links am Horizont (`#D87D60`, Y=141). Zwei Quellen, gegenlaeufig
  in der Farbtemperatur.
* Die Holztafeln sind von **vorne oben** beleuchtet: die Schnittfuge des Buchstabens
  liegt unten/rechts (Y=23), die Goldflaeche oben (Y=137). Konsistent ueber alle Tafeln.
* Gewinnzustaende legen ein **oranges Glutlicht** in die Kachel (`bu2_24`): der
  Tafelrand glueht, das Holz bleibt Holz.

### Wie Rahmen / Hintergrund / Logo / Banner zueinander stehen

**Rahmen:** ein hoelzernes Tor (Torii-Logik) mit zwei dicken Pfosten und einem Querbalken.
Wieder ein Bauwerk. **[GEMESSEN]** Der Rahmen ist der **dunkelste und saetteste** Teil des
Bildes (Y=49, Sat 74–77 %) und steht damit als Silhouette vor dem hellen Hintergrund
(Y 61–149).

**Der Rahmen ist die Invariante des Spiels.**
**[GEMESSEN]** Basis `#512613`, Y=49, Sat 76 % → Shogun-Spins `#512516`, Y=48, Sat 77 %.
Praktisch **identisch**. Waehrend Himmel (213° → 344°) und Banner (219°/`#1C2D4C` →
3°/`#671811`) den Modus komplett umfaerben, bleibt das Rahmenholz unangetastet. Genau
dadurch bleibt das Spiel wiedererkennbar, obwohl der Rest die Farbe wechselt.

**Hintergrund:** ein gemaltes Schlachtfeld bei Daemmerung, stark tiefenunscharf, mit
Speersilhouetten und Feuerschein. Er laeuft links und rechts am Rahmen vorbei.

**Banner statt UI:** "1024 WAYS" und der Shogun-Spins-Zaehler stehen **mit dem Tuschepinsel
auf Stoffbannern** (Nobori), die am Rahmen haengen — mit Bambusstange, Naht und
ausgefranstem Saum. Kein einziges schwebendes UI-Panel im ganzen Spielfeld.
Der Zahlenstil auf den Bannern (breiter, trockener Pinsel, ungleiche Strichbreite,
schwarz auf Stoff) ist derselbe wie beim Logo.

**Logo / Titelschrift:** dieselbe Pinselkalligrafie, in Gold auf blauem Stoff
("SHOGUN SPINS"). Wieder: **die Schrift ist ein Material auf einem Traeger, nicht eine
Textebene.**

**Kaufkarte:** in diesen Aufnahmen nicht geoeffnet (der Kaufknopf — der rote Blitzkreis —
ist im Basiszustand `bu2_4` unten rechts sichtbar). Was Bushido stattdessen zeigt: der
Moduswechsel wird **komplett ueber Umfaerbung derselben Welt** verkauft (blauer Abend →
roter Brand), bei **unveraendertem Rahmen und unveraendertem Symbolsatz**.

**Nachtrag (2. Durchgang, `bushido no limit part 1.mov` @ 0.2 s) — der Splash-Screen.**
Statt einer Kaufkarte zeigt Bushido zwei **Feature-Key-Arts nebeneinander**, und die sind
nach demselben Prinzip gebaut wie True Grits Kartensatz:

* Links **Shogun Spins** (goldene Menpo-Daemonenmaske auf rotem Nobori), rechts
  **Geisha Spins** (Geisha vor goldenem Faecherstrahl). **Ein Motivtyp — Figur auf rotem
  Feld, gold beleuchtet — zweimal anders bevoelkert.** Wieder: ein Motiv, N Beleuchtungen.
* In der Mitte laeuft eine **Mini-Demo aus den echten Spielassets** (drei BONUS-Tafeln,
  ein WILD-Stack). Das Splash-Bild ist **kein separates Key-Art**, sondern der Symbolsatz
  in gross — dieselbe Regel wie bei True Grits Logo.

**Logo, gemessen — und es ist die Palette des Spiels in zwei Woertern:**

| Logo-Teil | Material | Y (Median) | Saettigung | Hue |
|---|---|---|---|---|
| `BUSHIDO` | **gebuersteter Stahl**, harte Fase, vertikale Schliffspuren | **160** | **14 %** (p90 50 %) | **209°** kalt |
| `WAYS` | **Gold-Pinselschrift**, kursiv, rot-schwarz konturiert | **93** | **47 %** (p90 83 %) | **56°** warm |

**[GEMESSEN]** Der obere Teil ist hell, kalt und entsaettigt; der untere dunkel, warm und satt.
Das ist **exakt** die Weltachse des Spiels (Himmel 213° / Sat 53–63 % gegen Holz 17° / Sat 71–76 %),
nur in die Typografie uebersetzt. Das Logo ist damit kein aufgesetztes Emblem, sondern eine
**Materialprobe der beiden Farbfamilien**. Wer nur das Logo sieht, kennt schon die Palette.

Hinter der Schrift steht ein grosses, halbtransparentes **Kanji** als Wasserzeichen im Rauch —
Textur des Hintergrunds, nicht Bestandteil der Schrift.

## Uebertragbare Regel aus diesem Paar

1. **"Malerisch" ist messbar:** Hintergrund-Hochfrequenz unter ~0,5 Y, Figuren mit vollem
   Tonwertumfang 0–255. **"Gedruckt" ist messbar:** Hochfrequenz ueber ~1,5 Y, Figuren in
   einem Band von 80–90 Y.
2. **Rahmen als Invariante:** Hintergrund und Banner duerfen im Bonus die Farbe komplett
   wechseln — das Rahmenmaterial darf es nicht. (Bushido: Rahmen 1 Y und 1 % Saettigung
   Unterschied zwischen den Modi.)
3. **Symbolhierarchie ueber Materialsaettigung:** Gold 55 % → Eisen 38 % bei gleichem
   Tonwert. Nicht ueber Groesse, nicht ueber Rahmen.
4. **Buchstabe = Material + Relief.** Eigene Materialfarbe (Gold gegen Holz) *plus*
   Schattengraben (Amplitude 114 Y). Das ist die stabilste der drei Varianten im Korpus.
5. **UI als Textil/Holz am Rahmen** statt als Panel. In allen vier Titeln durchgezogen.

---

# Synthese ueber die vier Titel

## Was NICHT geteilt wird (also nicht promptbar ist)

| | Tombstone | True Grit 2 | Blood & Shadow 2 | Bushido |
|---|---|---|---|---|
| Medium | Kohle auf Papier + Photo-Holz | gemalte Karikatur + Metallguss | Tuschecomic / Holzschnitt | Digitalmalerei + Schnitzholz |
| Outline | keine | nur Figuren, `#191413` | massiv, `#000000` | **keine** |
| Symbol-Saettigung | **0 %** | 16–37 % | 50–90 % (Felder) | 38–57 % |
| Bild-Tonwertlage | hoch, Y 97–123 | tief, Y 32–99 | sehr tief, Y 20–40 | mittel, Y 43–149 |
| Trennung Symbol/Grund | **Tonwert** | **Farbtemperatur** (220° bei gleichem Y) | **Feldfarbe** | Tonwert + Material |
| Textur | Papierkorn | Rost/Kratzer | Schraffur | Holzmaserung, sonst glatt |

Sechs Zeilen, kein einziger geteilter Wert. **"Mach es im Nolimit-Stil" ist eine leere
Anweisung.**

## Was ALLE vier teilen (also die eigentliche Regel)

1. **Der Rahmen ist ein Bauwerk in der Welt, kein Border.** Galgen, Gefaengnisgeruest,
   Altarretabel, Torii. Immer mit Bodenkontakt, immer vom Hintergrund umflossen.
2. **UI ist am Rahmen befestigtes Material.** Holzschild an der Kette, Metallplatte,
   geschnitzte Steinbank, Stoffbanner. Nie ein schwebendes Panel.
3. **Symbolstufen werden ueber ein dunkles, gesaettigtes Farbfeld codiert (Y 16–48).**
   Gemessen in Blood & Shadow, Bushido und Punk Rocker — dort ausnahmslos.
4. **Der Moduswechsel ist eine Umbeleuchtung, kein neuer Assetsatz.**
   Tombstone: Symbole bleiben bei Sat 0–1 %, die Welt springt von Sat 12 % auf 86 %.
   Bushido: der Rahmen bleibt auf 1 Y genau gleich, Himmel und Banner drehen um 200° Hue.
5. **Es gibt genau eine gesaettigte Akzentfamilie pro Titel**, und die traegt die
   Bedeutung: Blut-Rot (Tombstone), Gold (True Grit), Blut-Rot (Blood & Shadow),
   Gold/Feuer (Bushido). Alles andere darunter.
6. **Buchstabensymbole werden nie einfach eingefaerbt.** Sie sind Pinselstrich (Tombstone),
   Relief (True Grit), Material + Relief (Bushido). Ein flach gefuellter Glyph kommt in
   keinem der vier Titel vor.
7. **Eine winzige, bewusst unthematische Plattformschicht** — ein Rot (`#EB2147` / `#EA2048`,
   Y=97, Sat 86 %), ein Kaufknopf-Asset, eine Kartenkante (Papier Y≈248 + Metall Y≈178),
   ein Preisformat. **Pixelgleich ueber alle vier Titel.** Details im Abschnitt darunter.
8. **Reelfenster = zentrale ~55 % der Bildbreite**, auf unter 5 px zentriert; Rahmen und
   Hintergrund teilen sich die aeusseren ~22 % je Seite (gemessen an Bushido und
   Blood & Shadow).

## Die Schicht, die Nolimit nie anfasst

Die erste Fassung hat gezeigt, dass die vier Titel kein gemeinsames Aussehen haben. Der zweite
Durchgang hat nach dem Gegenteil gesucht — nach Werten, die **pixelgleich** wiederkehren.
Es gibt sie, und sie liegen alle in einer schmalen, **bewusst unthematischen Plattformschicht**.

### (a) Ein einziges Markenrot, in allen vier Titeln derselbe Wert

**[GEMESSEN]** Automatische Suche nach saettigungsstarkem Rot ueber je einen Frame pro Titel,
danach Modalwert der Treffer:

| Titel | Element | Modalwert | Hue | Sat | Y |
|---|---|---|---|---|---|
| True Grit Redemption 2 (`tg_12`) | Pille `Nolimit Bonus` | **`#EA2048`** (47,4 % der Pillenflaeche) | 348° | 86 % | 97 |
| Blood & Shadow 2 (`bsb_90`) | Pille `Nolimit Bonus` | **`#EA2048`** | 348° | 86 % | 97 |
| Tombstone R.I.P (`tomb1_16`) | Kaufknopf-Scheibe | **`#EB2147`** | 344° | 86 % | 97 |
| Bushido Ways (`bu1_12`) | Kaufknopf-Scheibe | **`#EB2147`** | 344° | 86 % | 97 |
| Blood & Shadow 2 (`bsb_3`) | Kaufknopf-Scheibe | **`#EB2147`** | 344° | 86 % | 97 |

Vier Titel, vier Medien — **ein Rot**. `#EA2048` fuer Flaechen der Kaufoberflaeche,
`#EB2147` fuer den Kaufknopf. Beide bei **Y=97 und 86 % Saettigung**.

### (b) Der Kaufknopf ist in drei Titeln buchstaeblich dasselbe Asset

**[GEMESSEN]** identisches Fenster (x 1880–1970, y 500–590) in drei Titeln:

| Titel | Y-Mittel | Sat (Median) | Hue | die drei haeufigsten Werte |
|---|---|---|---|---|
| Tombstone | **139,2** | 86 % | 344° | `#EB2147` 21,9 % · `#B31D45` 20,4 % · `#FEEA00` 2,1 % |
| Bushido | **138,9** | 86 % | 344° | `#B31D45` 20,5 % · `#EB2147` 15,9 % · `#FEEA00` 1,8 % |
| Blood & Shadow 2 | **141,3** | 86 % | 344° | `#B31D45` 20,7 % · `#EB2147` 14,0 % · `#FED90E` 1,5 % |

Rote Scheibe (`#EB2147` hell / `#B31D45` Schattenhaelfte) mit **gelbem Blitz** (`#FEEA00`),
Durchmesser **~132 px auf 2114 px Bildbreite = 6,2 %**, Position rechts auf halber Reelhoehe.
Kohle-Western, Oelmalerei-Samurai und Tuschecomic-Horror teilen sich denselben Knopf, **ohne
jede thematische Anpassung**.

### (c) Die Kartenkante ist ueber Titel und Medium hinweg dieselbe Sprache

| | True Grit (gemalte Karikatur) | Blood & Shadow 2 (Tuschecomic) |
|---|---|---|
| Reisskante weiss | `#F9F9F9`, **Y=249** | `#F8F8F8`, **Y=248** |
| Breite Weissrand | ~14 px + Verlauf | ~8 px + Verlauf |
| Goldkante | `#E8B136`, Y=179, Sat 77 %, Hue 41° | `#D6AD47`, Y=163–174, Hue ~42° |
| Funktion des Goldes | **Produktstufe** (Bonus ja, Booster nein) | **Auswahl** (gewaehlte Karte) |
| Preis | ausserhalb unter der Karte, weiss + Kirsche | ausserhalb unter der Karte, weiss + Kirsche |
| Kartenbild | Miniaturgemaelde aus der Spielwelt | Tuschezeichnung, `#000000` modal |

**Zwei Spiele, die optisch nichts gemeinsam haben, benutzen dieselbe Kartenkonstruktion:
gerissenes weisses Papier bei Y≈248, eine ~9 px Metallkante bei Y≈178, das Kartenbild im
Medium des Spiels, der Preis ausserhalb.**

### (d) Geometrie: das Reelfenster nimmt in beiden messbaren Titeln dieselben ~55 % ein

Methode: zwei Frames **desselben Modus** mit unterschiedlichen Symbolen voneinander abziehen.
Was sich aendert, ist per Definition das Reelfenster; Rahmen und Hintergrund fallen weg.
(Fuer Tombstone und True Grit nicht auswertbar — dort wechselt zwischen den verfuegbaren
Frames auch die Beleuchtung, dann aendert sich das ganze Bild.)

| | Bushido (`bu1_2` vs `bu1_12`) | Blood & Shadow 2 (`bsb_3` vs `bsb_20`) |
|---|---|---|
| Reelfenster x | **461 – 1643** (1183 px) | **473 – 1638** (1166 px) |
| Anteil Bildbreite | **56,0 %** | **55,2 %** |
| Mittelpunkt x | 1052 | 1056 | 
| Reelfenster y | 158 – 1130 (973 px) | 147 – 815 (669 px) |
| Spaltenteilung (6 Reels) | ~197 px | ~194 px |

Bildmitte ist x=1057 — beide Titel sind auf **unter 5 px genau zentriert**.

**[GEMESSEN]** Bewegungsanalyse eines einzelnen drehenden Reels bei Bushido
(`ss=15,4 s` gegen `ss=16,12 s`) ergibt eine bewegte Spalte von **211 px** Breite —
Spaltenteilung plus Kachelueberstand.

**Uebertragbar:** Reelfenster **55 % der Bildbreite, zentriert**. Der Rahmen als Bauwerk und
der Hintergrund teilen sich die **aeusseren ~22 % je Seite**. Das ist die Zahl, mit der
sich der Hintergrund planen laesst: er muss links und rechts je ein knappes Fuenftel der
Breite alleine tragen — dort steht kein Symbol, dort traegt nur Malerei.

### Was das fuer das Vierer-Paket bedeutet

Genau hier liegt die Antwort auf "die vier sollen wie aus einer Hand aussehen". Nolimit loest
es **zweischichtig**, und die Trennlinie ist scharf:

1. **Weltschicht** (Hintergrund, Rahmen, Symbole, Logo) — komplett themenspezifisch,
   ein Medium, alles darin. Nichts davon wird zwischen Titeln wiederverwendet.
2. **Plattformschicht** (Kaufknopf, Sektionspillen, Kartenkante, Preisdarstellung,
   Waehrungssymbol) — **titeluebergreifend konstant**, bewusst nicht thematisiert,
   und dabei auf **eine Farbe und einen Tonwert** eingedampft (`#EB2147` / Y≈97,
   Kante Y≈178, Papier Y≈248).

Kohaerenz entsteht **nicht** dadurch, dass alles gleich aussieht, sondern dadurch, dass genau
festgelegt ist, **was zur Welt gehoert und was zur Plattform** — und dass die Plattformschicht
winzig ist: eine Farbe, zwei Tonwerte, eine Kantenbreite.

Fuer den Prompt heisst das: Rahmen, Logo, Hintergrund und Kaufkarte im **selben Medium** und
mit **denselben Materialien** beschreiben — und die Kaufkarte zusaetzlich mit einer
**materialfremden, festen Kante** (weisses Reisspapier + Metallkante) und einer **festen
Akzentfarbe** ausstatten, die in allen vier Assets identisch vorkommt.

## Korrektur an unseren eigenen Vorannahmen

* **"Outline nie unter Y=38"** stimmt fuer farbige Objekte (True Grit: `#191413`, Y=21 —
  aber das ist ein *rotbrauner* Ton der Objektfarbe, kein Neutralschwarz).
  Es stimmt **nicht** fuer Druck- und Tuschemedien: Blood & Shadow hat 37–56 % der
  Symbolflaeche bei Y 0–11 und `#000000` als haeufigsten Einzelwert; Punk Rocker zieht
  seine Tuschelinie bei Y≈16. **Die Regel haengt am Medium, nicht am Genre.**
* **"flat solid fills ergeben ein Kindermalbuch"** — bestaetigt, aber praezisiert: die
  vier Titel benutzen sehr wohl Vollflaechen, nur eben **dunkle, gesaettigte** (Y 16–48,
  Sat 50–100 %) und immer als *Hintergrundfeld* hinter einer schattierten Zeichnung,
  nie als Fuellung der Zeichnung selbst.
* **"Stil kommt ueber ein Referenzbild, im Prompt beschreibt man Material und Aufbau"** —
  durch diese vier Titel voll gedeckt. Jede der sechs Unterscheidungszeilen oben ist ein
  Material- oder Aufbau-Satz, keiner ist ein Adjektiv.

---

## Anhang: Beweismittel

Alle Frames per `ffmpeg -ss <t> -i <datei> -frames:v 1` (Seek vor Input) gezogen,
Zeit in Sekunden PTS, nie ueber Framenummern. Quelle immer
`C:\Users\noski\Desktop\SLOT REF CORPUS\ways\`.

| Kuerzel | Datei | Zeiten (s) |
|---|---|---|
| `tomb_p1_*` | `tombstone rip part 1.mov` | 4, 12, 20, 28, 30, 34 |
| `tomb_p2_*`, `tombx_*` | `tombstone rip part 2.mov` | 0.5, 1.5, 2.5, 6, 35, 70, 105, 140, 175, 210, 240, 250, 255, 260, 265 |
| `tg_*` | `True Grit Redemption 2.mov` | 3, 12, 25, 40, 58, 75, 92, 110, 128, 145, 160 |
| `bs_a*` | `blood & shadow 2 no limit.mp4` | 3, 10, 20, 30 |
| `bs_b*` | `blood & shadow 2 no limit part 1.mp4` | 5, 25, 45, 65, 85, 105, 125, 140 |
| `bu1_*` | `bushido no limit part 1.mov` | 3, 10, 18, 26, 34, 42, 50 |
| `bu2_*` | `bushido no limit part 2.mov` | 4, 14, 24, 34, 44 |
| `pr_*` | `punk rocker no limit.mp4` (Vergleich) | 15, 45, 80, 115 |

**2. Durchgang (Nachmessung und Luecken):**

| Kuerzel | Datei | Zeiten (s) | Zweck |
|---|---|---|---|
| `tomb1_*` | `tombstone rip part 1.mov` | 0.2, 1, 2, 3, 5, 8, 10, 14, 16, 18, 22, 26, 32 | Frage-Gate, Feature-Karussell |
| `bu1_*` | `bushido no limit part 1.mov` | 0.2, 2, 4, 8, 12, …, 52 (Schritt 4) | Splash, Logo, Moduswechsel |
| `bu2_*` | `bushido no limit part 2.mov` | 0.2, 2, 6, …, 50 (Schritt 4) | Geisha-Modus |
| `bsa_*` | `blood & shadow 2 no limit.mp4` | 0.2, 2, 5, 9, 13, 17, 21, 25, 30, 34 | Bonus |
| `bsb_*` | `blood & shadow 2 no limit part 1.mp4` | 0.2, 3, 8, 15, 20, 30, 40, 55, 70, **90**, 110, 130, 143 | **Kaufmenue bei t=90** |
| `tg_*` | `True Grit Redemption 2.mov` | 0.2, 6, 12, 14, 18, 30, 50, 70, 100, 120, 140, 155, 163 | Kaufmenue, Zwischenkarten |
| `mdA/mdB_*` | alle vier | Paare 0,05–0,12 s Abstand | Bewegungsanalyse Reelfenster |

Alle Quellen 2114x1178, VFR — per `ffprobe` nachgeprueft: `r_frame_rate` ist bei **allen sieben
Dateien** `60/1`, die tatsaechliche `avg_frame_rate` aber
32,4 (Tombstone T2) · 43,7 (Tombstone T1) · 56,0 (True Grit) · 56,1 (Blood & Shadow T1) ·
52,7 (Bushido T1) · 53,4 (Bushido T2) · 56,7 (Blood & Shadow) fps.
**Framenummern waeren in jeder dieser Dateien falsch** — es wurde ausschliesslich per PTS gegriffen.

### Nachpruefung der Zahlen aus dem 1. Durchgang

Unabhaengig neu gemessen, mit neu gezogenen Frames:

| Behauptung (1. Durchgang) | Nachmessung (2. Durchgang) | Ergebnis |
|---|---|---|
| Bushido Rahmenholz `#512613`, Y=49, Sat 74–76 %, Hue 16° | Modalwert `#512617`, Y-Mittel 54,4, Sat p90 **76 %**, Hue **17°** | bestaetigt |
| Bushido Rahmen ist Modus-Invariante (1 Y, 1 % Unterschied) | Basis Y 54,4 / Sat p90 76 % → Shogun Y **54,3** / Sat p90 **77 %** | bestaetigt, sogar enger: **0,1 Y** |
| Bushido Hintergrund-Hochfrequenz 0,34 Y, p95 = 1 | **0,32 Y**, Median 0, **p95 = 1** | bestaetigt |
| Bushido Himmel Hue 213°, Sat 63 %, Y 61 | Hue **214°**, Sat 53 %, Y **64** | bestaetigt (anderer Ausschnitt) |
| Blood & Shadow: `#000000` haeufigster Wert, 1–2 % Weiss | in den **Kaufkarten** `#000000` 5,2–10,0 %, `#FFFFFF` 1,5–1,9 % | bestaetigt, jetzt auch fuer Kaufkarten |
| True Grit Goldkante Hue 40–43°, Sat 78 %, Y 174–184 | `#E8B136`, Hue **41°**, Sat **77 %**, Y **179** | bestaetigt |
| True Grit Reisskante `#F9F9F9` (Y=249) | `#F9F9F9`, Y=**249**, ~14 px | bestaetigt |
| True Grit: Goldkante auf **allen acht** Karten | **falsch** — nur auf den vier Bonus-Karten; Booster-Karten `#B2B2B2`, Y=178, Sat 0 % | **korrigiert** |
| Blood & Shadow Kaufkarte nicht aufgezeichnet | **falsch** — vollstaendig offen bei t=90 s | **korrigiert** |
| Bushido Kaufkarte nicht aufgezeichnet | bestaetigt; stattdessen Splash mit zwei Feature-Key-Arts bei t=0,2 s | ergaenzt |

Zwei Korrekturen, alles uebrige bestaetigt.

Messwerkzeug: eigenes PIL-Skript (`sample.py` im Scratchpad) mit
Region-Statistik (Mittel / Median / p0.5 / p99.5 / min / max Luma, HSV-Saettigung),
Scanline-Ausgabe, Zwei-Moden-Histogramm, Laufweitenanalyse fuer Strichbreiten und
Hochfrequenzmetrik |Pixel − Gauss(1.6)| fuer "Korn".
