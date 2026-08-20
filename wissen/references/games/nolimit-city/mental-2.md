# Mental II — Nolimit City, 2025-03-25

(Demo-Veröffentlichung 2025-03-24, Review 2025-03-16)
Reihe: **Over The Limit (OTL)** — Nolimit Citys Extremlinie

## Steckbrief

| Feld | Wert | Beleg |
|---|---|---|
| Raster | **3-2-3-2-3** (Zickzack, 5 Walzen, 13 Positionen) | [BELEGT] beide Quellen |
| Auszahlungsmodell | **Ways — nur 108** im Grundzustand, wächst massiv durch Splits | [BELEGT] bigwinboard |
| RTP | **fünf Stufen**: 96,06 % / 95,23 % / 94,04 % / 92,02 % / 84,01 % | [BELEGT] bigwinboard |
| Volatilität | **12/10 „Insane"** — NLCs eigene Überskala; Varianzindex **41.54** (höchster im Katalog) | [BELEGT] |
| Max Win | **99.999×** | [BELEGT] NLC-DB |
| Trefferquote | **31,41 %** — höchste im NLC-Katalog; Freispielfrequenz **1 zu 269** | [BELEGT] |
| Einsatzspanne | 0,20 bis 100 | [BELEGT] bigwinboard |
| Mechanikmarken | xWays®, xSplit®, xGOD®, xNudge®, xMental™ | [BELEGT] NLC-DB |
| Demo | `https://nolimitcity.com/demo?game=Mental2` — tableId `Mental2` | [BELEGT] |

**Die Zahlenkombination ist der eigentliche Befund.** Höchste Trefferquote (31,41 %) **und**
höchster Varianzindex (41.54) im selben Spiel. Das klingt widersprüchlich, ist es aber nicht:
sehr viele sehr kleine Treffer, dazu eine extrem lange Ausschlagverteilung nach oben. Bei einer
Paytable, deren bestes Symbol 2,5× zahlt (siehe unten), ist ein Treffer meist ein Verlust —
er trägt weniger als der Einsatz.

**Für die eigene Mathematik ist das die wichtigste Lehre dieses Dossiers:** Trefferquote und
Volatilität sind **unabhängige Stellschrauben**. Eine hohe Trefferquote macht ein Spiel nicht
milder, wenn die Treffer klein genug sind. Sie erzeugt nur das Gefühl, dass ständig etwas
passiert — was für den Spielfluss wertvoll ist und die Volatilität nicht anfasst.

**Kaufmenü — neun Positionen** [BELEGT] bigwinboard

| Name | Preis | Art |
|---|---|---|
| xBet (garantiert Cognitive Scatter) | ×1,4 | Booster |
| Fire Frames Booster | ×6 | Booster |
| xHole-Garantie | ×99 | Einzelfeature |
| **Bloodletting Spins** (8–14 Spins) | **×100** | Bonusrunde 1 |
| **Surgery Spins** (9–17 Spins) | **×250** | Bonusrunde 2 |
| **Lucky Draw** | **×330** | Zufallsvergabe |
| **Experimental Spins** (10–20 Spins) | **×1.800** | Bonusrunde 3 |
| xMental-Garantie | **×3.200** | Einzelfeature |
| **God Mode** | **×6.666** | Spitzenkauf |

**×6.666 ist der höchste Kaufpreis im gesamten erfassten Bestand** — höher als Das xBoot 2weis
Golden Torpedo Booster (×4.500), höher als Hacksaws teuerster Punkt (×2.100). Die Zahl selbst
ist ein Witz (666), also auch ein Positionierungssignal: Nolimit City preist den Spitzenkauf
nicht nach Erwartungswert, sondern nach Wirkung.

## Mechanik

Basisspiel: 3-2-3-2-3 Zickzack, nur **13 Positionen** und **108 Ways** im Grundzustand — sehr
wenig.

**Der eine Kniff — das Feld bleibt gleich groß, die Symbolzahl explodiert.**

Zwei Bauteile [BELEGT `_catalog/nolimit.md` §30]:

| Bauteil | Wirkung |
|---|---|
| **Fire Frames** | 1 bis **13** Positionen, spalten das Symbol darauf in **2** |
| **Fire Reels** | 1 bis **5** ganze Walzen, spalten alle Symbole darauf in **3** |

**Die Feldbreite ändert sich nicht.** Es kommen keine Walzen und keine Reihen hinzu. Was sich
ändert, ist die Anzahl der Symbole **innerhalb** der bestehenden Positionen.

**Warum das der interessanteste Rasterkniff im ganzen Bestand ist.** Vergleiche die
Alternativen: ELKs Wild Toro 3 wächst von 5×4 auf 5×7, Relax' World Class Kick Off von 6×4 auf
6×7, Das xBoot 2wei fährt Walze 3 aus. **Alle diese Lösungen brauchen mehr Platz auf dem
Bildschirm** — das Layout muss sich verschieben, das HUD ausweichen, die Symbolgröße sinken.

Mental II löst dasselbe Problem, **ohne einen Pixel mehr Fläche zu brauchen**. Aus 108 Ways
werden bei voller Spaltung Zehntausende, und der Rahmen steht still. Für eine Umsetzung auf dem
Handy — wo Fläche die knappste Ressource ist — ist das der praktischste verfügbare Weg zu
einem sichtbar wachsenden Spiel.

**Weitere Bausteine** [BELEGT `_catalog/nolimit.md` §30]:
- **Dead Patients** — 2 oder mehr Symbole decken ein Patientensymbol auf, Multiplikator
  **×5 bis ×9.999**
- **Enhancer Cells** unter Walze 2, 3 und 4 — schalten Features frei
- **xHole**, **xMental**, **Mental Transform**, **God Mode**

**Scatter: zwei verschiedene Typen.** Das ist ungewöhnlich und macht die Trigger-Leiter
mehrdimensional:
- **Cognitive Scatter** — der Grundauslöser
- **Disembodied Scatter** — hebt die Stufe

## Bonusrunden

Drei Runden. **Die Spinzahl ist eine Spanne, kein fester Wert** [BELEGT bigwinboard] — das ist
in dieser ganzen Spielgruppe einmalig.

### 1. Bloodletting Spins — 3 Cognitive Scatter
- **Kaufpreis** ×100
- **Freispiele** **8**, Kaufmenü nennt die Spanne **8 bis 14**
- **Unterschied:** Einstiegsstufe.

### 2. Surgery Spins — 3 Cognitive **+ 1 Disembodied** Scatter
- **Kaufpreis** ×250
- **Freispiele** **8**, Spanne **9 bis 17**
- **Unterschied:** die zweite Stufe verlangt einen **anderen Scattertyp** zusätzlich, nicht
  mehr vom selben. Das ist eine zweidimensionale Trigger-Bedingung — deutlich seltener als die
  übliche 3/4/5-Leiter und der Grund, warum die Runden sich schärfer voneinander abheben.

### 3. Experimental Spins — 3 Cognitive **+ 2 Disembodied** Scatter
- **Kaufpreis** **×1.800**
- **Freispiele** **10**, Spanne **10 bis 20**
- **Unterschied:** Spitzenstufe.

**Zusatzspins während der Runde** [BELEGT]: **+1** je Fire-Frame-Scatter, **+2** je
Fire-Reel-Scatter. Die Runde verlängert sich also über dieselben Symbole, die auch die
Spaltmechanik antreiben — Länge und Stärke hängen an derselben Quelle.

**Merkposten.** Eine Spinzahl als Spanne (8–14 statt 8) ist ein sehr billiger Kniff: Der
Spieler weiß beim Kauf nicht genau, was er bekommt, und die erste Zahl der Runde ist bereits ein
Ergebnis. Es kostet nichts und erzeugt einen zusätzlichen Spannungsmoment vor dem ersten Spin.

## Paytable

[BELEGT] bigwinboard — **10 Zahlsymbole**.

| Klasse | Symbole | 5 gleiche |
|---|---|---|
| Niedrig | **5 Skelett-Symbole** | **0,5× bis 0,75×** Einsatz |
| Hoch | **5 Patienten-Symbole** | **1× bis 2,5×** Einsatz |

**Zusammen mit Seamen die flachste Paytable im Bestand.** Das beste Symbol zahlt 2,5× für fünf
gleiche — bei einer Decke von 99.999×. Das Verhältnis liegt bei 1 zu 40.000.

Die gesamte Höhe kommt aus:
- der Spaltmechanik (108 Ways werden zu Zehntausenden)
- den Dead Patients (×5 bis **×9.999**)
- den Enhancer Cells und God Mode

**Es gibt keine Kartenwerte.** Die Niedrigsymbole sind Skelette, die Hochsymbole Patienten —
alles thematisiert. Dasselbe Prinzip wie bei Nitro Nights (Startnummern statt Royals) und
Chaos Crew 3 (die Buchstaben C H A O S). **Drei von acht Hacksaw- und NLC-Titeln dieser Gruppe
verzichten auf 10-J-Q-K-A.** Das ist der billigste Ort, an dem ein Set thematisch werden kann,
weil die Werte fixiert bleiben und nur die Bildmarke wechselt.

Rangfolge innerhalb der Klassen: unbekannt. Wildwert: unbekannt.

## Thema und Welt

Psychiatrische Anstalt, Gewalt, Wahnsinn. Fortsetzung von *Mental* (2021), einem der bekanntesten
und umstrittensten Titel des Studios.

bigwinboard nennt die Handlung ausdrücklich: **„a murderous, deranged daughter who butchered her
parents"** [BELEGT wörtlich] — eine mordende Tochter, die ihre Eltern getötet hat. Die
Reviewseite führt eine **Inhaltswarnung**: „violence, blood, and unsettling visuals".

**Ort:** eine Anstalt („asylum").
**Figuren:** die Tochter, Patienten (fünf als Zahlsymbole).
**Objekte:** Skelette, chirurgische Motive (die Rundennamen *Bloodletting*, *Surgery*,
*Experimental* sind medizinische Begriffe), Enhancer Cells als Zellen im Wortsinn.

**Die Rundennamen sind wieder ein geschlossenes Sachfeld** — hier: medizinische Eingriffe von
harmlos zu extrem (Aderlass → Operation → Experiment). Dieselbe Methode wie bei Das xBoot 2wei
(U-Boot-Taktiken) und Tombstone Begins (Revolverheldentypen). **Bei Nolimit City ist das
Systematik, nicht Zufall.**

## Visuell — soweit aus Bildern erkennbar

> **Achtung: aus der Textbeschreibung einer Reviewseite, nicht aus Screenshots und nicht aus
> dem laufenden Spiel.** Eigene Aufnahmen liegen nicht vor.

Belegt [BELEGT bigwinboard], teils wörtlich:

| Aspekt | Befund |
|---|---|
| **Farbbehandlung** | **„sepia-stained"** — sepiagetönt |
| **Wirkung** | „heavy duty visuals", zusammen mit dem Ton ein **„sensory assault"** |
| **Abgrenzung** | ausdrücklich weit entfernt von der üblichen „bright and cheerful"-Ästhetik |
| **Inhalt** | Gewalt, Blut, verstörende Bilder |

**Der Sepia-Befund ist der verwertbarste Punkt.** Ein durchgezogener Sepiaton über die ganze
Szene ist **genau das, was `kohaesion.md` als Kohäsionssignal beschreibt** — nur nicht über den
Schatten, sondern über die gesamte Farbstimmung. Es ist außerdem das, was bonustiime bei
Paperclips Manor Gray „controlled colour grading" nennt.

**Zwei Studios, zwei völlig verschiedene Häuser, dieselbe Technik:** ein einheitlicher Farbstich
über alles. Das ist der billigste Kohäsionstrick überhaupt, er ist im Nachbearbeiten trivial,
und er ist mit einem Bildprompt allein **nicht** zuverlässig zu erzeugen. **Für den Kunden ist
das kein Prompt-Thema, sondern ein Werkzeug-Thema** — und damit einer der wenigen Punkte in
dieser ganzen Recherche, an dem eine einzelne Nachbearbeitungsstufe mehr bringt als bessere
Prompts.

Nicht belegt: Hex-Werte, Konturbehandlung, Schattierung, Texturbehandlung im Detail, Rahmen
ja/nein, Helligkeit des Walzenfelds, Logo-Behandlung.

## QUELLEN

- `https://www.bigwinboard.com/mental-2-nolimit-city-slot-review/` — Raster 3-2-3-2-3, 108 Ways,
  **fünf RTP-Stufen**, Volatilität 12/10, Max Win 99.999×, Freispielfrequenz 1 zu 269,
  Einsatzspanne, **alle neun Kaufpreise inkl. God Mode ×6.666**, **Paytable mit 10 Symbolen und
  Werten (Skelette 0,5–0,75×, Patienten 1–2,5×)**, **beide Scattertypen und die kombinierten
  Trigger**, Freispielzahlen und -spannen aller drei Runden, Zusatzspins +1/+2,
  Optikbeschreibung wörtlich inkl. „sepia-stained" und Inhaltswarnung
- `references/games/_catalog/nolimit.md` §30 — Kurzeintrag, Fire Frames (1–13 Positionen,
  Split in 2) und Fire Reels (1–5 Walzen, Split in 3), Dead Patients ×5–×9.999, Enhancer Cells,
  Varianzindex 41.54, Trefferquote 31,41 %, OTL-Zugehörigkeit, tableId
- `references/art/_evidence/kohaesion.md` — Kohäsionssignale, gegen die der Sepiaton gelesen wird

## OFFEN — was nur im laufenden Spiel zu klären ist

Demo: `https://nolimitcity.com/demo?game=Mental2`

**Die Spaltmechanik — der Grund, diesen Titel zu spielen**
1. **Wie sieht ein gespaltenes Symbol aus?** Ein Symbol, das in einer Zelle in 2 oder 3 Teile
   zerfällt, ist die zentrale Darstellungsaufgabe. Bei einer Zelle, die durch 3 geteilt wird,
   sind die Einzelsymbole nur noch ein Drittel so hoch. **Wie hält NLC das lesbar?** Ändert
   sich die Symbolgrafik, oder wird dasselbe Bild gestaucht?
2. **Wie sieht das Feld bei maximaler Spaltung aus** — 13 Fire Frames plus 5 Fire Reels? Das ist
   der Extremzustand. Screenshot festhalten. Ist er noch lesbar oder bewusst chaotisch?
3. **Wie läuft die Spaltung ab?** Zeit per PTS messen. Springt sie, oder gibt es eine
   Trennbewegung?
4. **Fire Frame gegen Fire Reel optisch unterscheiden** — beide spalten, aber unterschiedlich
   stark. Ist der Unterschied auf einen Blick erkennbar?
5. Wie wird die Ways-Zahl angezeigt, wenn sie von 108 auf fünfstellige Werte springt? Gibt es
   überhaupt eine Anzeige?

**Der Sepia-Farbstich — der wichtigste visuelle Auftrag**
6. **Hex-Werte über die ganze Szene abgreifen** und prüfen, ob wirklich ein einheitlicher
   Farbstich über allem liegt. Konkret: Haben Hintergrund, Symbole, Walzenfeld, Rahmen und HUD
   denselben Hue-Versatz?
7. **Bekommt auch das HUD den Stich ab?** Das ist die entscheidende Frage. Nach der
   Zwei-Register-Regel (`hacksaw-live.md` §1) sind Bedien-Assets neutral und über alle Spiele
   identisch — ein Farbstich, der auch das HUD erfasst, würde diese Regel für NLC widerlegen.
8. **Ein Schattenton für die ganze Szene** (Signal 1, `kohaesion.md`). Bei einer sepiagetönten
   Szene ist die Wahrscheinlichkeit hoch, dass er stimmt — gerade deshalb als Positivbeispiel
   sichern.
9. Wie stark ist die Entsättigung? Sepia heißt nicht schwarzweiß — wie viel Restfarbe bleibt?

**Die zwei Scattertypen**
10. **Wie unterscheiden sich Cognitive und Disembodied Scatter optisch?** Zwei Scattertypen auf
    einem 13-Positionen-Feld müssen sofort auseinanderzuhalten sein. Das ist ein sehr konkreter
    Lesbarkeitstest.
11. Wie wird der kombinierte Trigger (3 + 1, 3 + 2) angezeigt? Gibt es zwei Zähler?

**Die Bonusrunden**
12. Alle drei kaufen (×100, ×250, ×1.800) und aufnehmen. Wechselt die Szene je Runde? Bei einer
    sepiagetönten Anstalt ist der Spielraum eng — **worüber unterscheidet NLC die drei Runden,
    wenn die Palette festliegt?** Dieselbe Frage wie bei Das xBoot 2wei.
13. **Wie wird die Spinzahl-Spanne aufgelöst?** Der Spieler kauft „8 bis 14 Spins" — wie wird
    ihm die tatsächliche Zahl mitgeteilt? Gibt es eine Ziehung, eine Animation, einen Moment?
    **Das ist ein sehr billiger Zusatz-Spannungsmoment und direkt kopierbar** — genau
    aufnehmen.
14. Enhancer Cells unter Walze 2, 3 und 4: wie sind sie ins Layout eingebunden? Verdrängen sie
    Fläche unterhalb des Felds?

**God Mode für ×6.666**
15. **Einmal auslösen und vollständig aufnehmen.** Es ist der teuerste Kaufpunkt im gesamten
    Bestand. Zu klären: Gibt es dafür eine eigene Inszenierung, einen eigenen Zustand, ein
    eigenes Bildsystem — oder ist es dieselbe Runde mit besseren Startwerten? Die Antwort sagt
    viel darüber, wofür Spieler tatsächlich zahlen.

**Datenlücken**
16. **Rangfolge** der fünf Skelette und fünf Patienten, Werte für 3 und 4 gleiche.
17. **Wildwert** — nicht belegt.
18. Was tun *xHole* (×99) und die *xMental*-Garantie (×3.200) genau?
19. Trefferquote 31,41 % im Infoscreen gegenprüfen.

**Reihenvergleich**
20. **Mental (2021) gegen Mental II** — falls der Vorgänger als Demo erreichbar ist. Vier Jahre
    Abstand innerhalb derselben Extremlinie. Dieselben Fragen wie bei Chaos Crew 1 gegen 3:
    Was ist am Medium gleich geblieben, was am Asset-Aufwand gewachsen, was an den
    Bedien-Assets unverändert?
