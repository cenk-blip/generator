# Seamen — Nolimit City, 2025-08-05

(Demo-Veröffentlichung 2025-07-29, Review 2025-07-29)

## Steckbrief

| Feld | Wert | Beleg |
|---|---|---|
| Raster | **4 Walzen, 3-5-5-3** | [BELEGT] beide Quellen |
| Auszahlungsmodell | **Ways — 270** im Grundzustand, faktisch in Millionenhöhe durch Positionsmultiplikatoren | [BELEGT] bigwinboard |
| RTP | **fünf Stufen**: 96,04 % / 95,30 % / 94,06 % / 92,05 % / 84,02 % | [BELEGT] bigwinboard |
| Volatilität | **hoch, 8/10**; Varianzindex 16.20 | [BELEGT] |
| Max Win | 20.000× | [BELEGT] NLC-DB |
| Trefferquote | **20,20 %**; Max-Win-Chance **1 zu ~41 Mio.** | [BELEGT] |
| Einsatzspanne | 0,20 bis 100 | [BELEGT] bigwinboard |
| Mechanikmarken | xWays®, xTra™ | [BELEGT] NLC-DB |
| Demo | `https://nolimitcity.com/demo?game=Seamen` — tableId `Seamen` | [BELEGT] |

**Fünf RTP-Stufen** sind mehr als bei jedem anderen Titel dieser Gruppe (Hacksaw: vier,
Paperclip: eine). Die unterste bei **84,02 %** ist außergewöhnlich niedrig. Das ist eine
Betreiberkonfiguration für Märkte mit anderen Vorgaben, keine Spielervariante.

**Kaufmenü — sieben Positionen** [BELEGT] bigwinboard

| Name | Preis | Art |
|---|---|---|
| Bonus Booster | ×2,5 | Booster |
| Big Load Spins | ×9 | Einzelfeature: ×3 auf allen Positionen |
| Bigger Load Spins | ×80 | Einzelfeature: ×6 auf allen Positionen |
| **Rigged Spins** | **×100** | Bonusrunde 1 |
| **Lucky Draw** | **×220** | Zufallsvergabe |
| **Super Rigged Spins** | **×500** | Bonusrunde 2 |
| Coconut Spins | **×2.000** | Spitzenkauf: Coconuts auf allen Positionen |

## Mechanik

Basisspiel: 4 Walzen in 3-5-5-3, 270 Ways.

**Der eine Kniff — Win Respins, bei denen jede Wiederholung den Wert der Position hebt.**

Der Ablauf [BELEGT `_catalog/nolimit.md` §22]:

1. Ein Gewinn entsteht. Die **gewinnenden Positionen bleiben stehen** und **respinnen**.
2. **Pro Respin steigt der Multiplikator dieser Positionen um +1.**
3. Pro Respin kommt zusätzlich ein **Fire Frame** dazu, das **+1** gibt — landet auf einem Fire
   Frame ein Gewinnsymbol, sind es **+2**.
4. Die Kette läuft, solange neue Gewinne kommen.

**Warum das mechanisch zählt.** Das ist die Umkehrung der üblichen Kaskadenlogik. Bei einer
Kaskade **verschwinden** die Gewinnsymbole und machen Platz. Hier **bleiben** sie und werden
mit jeder Runde wertvoller. Der Spieler sieht nicht ein Feld, das sich leert, sondern eines,
das sich **auflädt**.

Für die Choreografie ist das der bessere Bauplan: eine Kaskade wird mit jedem Schritt leerer und
damit unspektakulärer, eine Aufladekette mit jedem Schritt voller. **Die Spannungskurve läuft
mit der Mechanik statt gegen sie.**

**Weitere Bausteine** [BELEGT `_catalog/nolimit.md` §22]:
- **Coconut** — Bombe, gibt **+5 bis +100** auf den Positionsmultiplikator
- **Cross Bomb** — räumt Reihe und Spalte
- **Naval Mine** — räumt alle Niedrigsymbole
- **Molotov Fire** — wird Wild und setzt Fire Frames auf die **ganze Spalte**

**Wild:** ersetzt jedes Symbol außer Scattern [BELEGT].
**Scatter:** nur **zwei** Stufen, 3 und 4.

**Serienbezug — der wertvollste Punkt für uns.** `_catalog/nolimit.md` §22 stellt fest: *Seamen*
und der Nachfolger *Soaked By Seamen* haben **dasselbe Raster** (3-5-5-3), **fast identischen
Varianzindex** (16.20 gegen 16.19) und **dieselbe Kernmechanik**. Es ist damit **der beste
Paarvergleich im ganzen NLC-Katalog für die Frage „was ändert ein Reskin, was bleibt".**

## Bonusrunden

**Zwei** Runden, **sehr kurz** — 5 und 7 Spins [BELEGT bigwinboard].

### 1. Rigged Spins — 3 Scatter
- **Kaufpreis** ×100
- **Freispiele** **5**
- **Was sich ändert:** Fire Frames und Respin-Multiplikatoren laufen unter Bonusbedingungen.
- **Unterschied:** Einstiegsstufe.

### 2. Super Rigged Spins — 4 Scatter
- **Kaufpreis** ×500
- **Freispiele** **7**
- **Was sich ändert:** **mehr Fire Frames pro Spin** [BELEGT `_catalog/nolimit.md` §22].
- **Unterschied:** wieder eine reine Mengensteigerung — kein neues Bauteil.

**Fünf und sieben Spins sind extrem kurz.** Hacksaw fährt durchgehend 10, Paperclip 4 bis 10.
Der Grund liegt in der Mechanik: durch die Win Respins ist **ein** Freispiel keine Sekunde
lang, sondern eine potenziell lange Kette. Die nominelle Spinzahl sagt hier nichts über die
Rundenlänge aus.

**Das ist ein wichtiger Merkposten für die eigene Mathematik:** Wenn ein Feature Respins
enthält, ist „Anzahl Freispiele" die falsche Kennzahl. Was zählt, ist die erwartete Anzahl
**Auswertungen**.

## Paytable

[BELEGT] bigwinboard — **neun Zahlsymbole**.

| Klasse | Symbole | 4 gleiche |
|---|---|---|
| Alle neun | Kartenwerte 10 bis A, ein **Schiff**, ein **Taucherhelm**, ein **Seemann**, ein **Hai** | **0,05× bis 0,4×** Einsatz |

**Das ist die flachste Paytable im gesamten erfassten Bestand.** Vier gleiche Symbole — bei
einem 4-Walzen-Spiel die volle Länge — bringen zwischen 5 und 40 **Prozent** des Einsatzes.
Ein Volltreffer über alle Walzen zahlt weniger als der Einsatz.

**Warum das trotzdem funktioniert:** Die 270 Ways werden durch Positionsmultiplikatoren
faktisch in Millionenhöhe getrieben, und jede Position trägt ihren eigenen, über die Respins
gewachsenen Multiplikator. Der Symbolwert ist nur der **Startwert einer Multiplikationskette**.

**Für den Kunden ist das die extremste Ausprägung eines Musters, das durch alle 30 Dossiers
läuft:** die Paytable trägt nichts zur Decke bei. Sie ist ein Vorzeichen, kein Betrag. Wer eine
Decke von 20.000× will, baut sie in den Modifikatoren — nicht in den Symbolwerten.

Rangfolge innerhalb der neun Symbole: unbekannt. Wildwert: unbekannt.

## Thema und Welt

Seefahrt, derb und komisch. Der Titel ist ein Wortspiel („Seamen" / „semen"), und die Quelle
beschreibt die Besatzung entsprechend: **„tattooed, bulging crotched sailors"** [BELEGT
wörtlich] — tätowierte Matrosen mit betonter Anatomie. Nolimit City fährt hier den derben
Humor, für den das Studio bekannt ist.

**Ort:** auf See, an Bord eines Schiffs.
**Figuren:** eine Schiffsbesatzung; ein Seemann ist Zahlsymbol.
**Objekte:** Schiff, Taucherhelm, Hai, Kokosnüsse, Seeminen, Molotowcocktails.

## Visuell — soweit aus Bildern erkennbar

> **Achtung: aus der Textbeschreibung einer Reviewseite, nicht aus Screenshots und nicht aus
> dem laufenden Spiel.** Eigene Aufnahmen liegen nicht vor.

Belegt [BELEGT bigwinboard], wörtlich: „The base game occurs during the **day**, while free
spins take place when the sun's going down or at **night**, where **purple lighting** provides
a minor party effect."

**Das ist der wertvollste Satz in diesem Dossier.** Er belegt für Nolimit City exakt die Regel,
die `art/_evidence/zustand-hacksaw-live.md` an Hacksaw gemessen hat:

> Jede Bonusrunde hat eine eigene Farbe, die vom Emblem über das Übergangsbild bis in den
> Spielhintergrund durchgezogen wird.

Hier ist es **Violett**, und der Zustandswechsel ist als **Tageszeitwechsel** umgesetzt:
Basisspiel bei Tag, Bonus bei Sonnenuntergang oder Nacht.

**Warum das die billigste Bonuswelt überhaupt ist.** Es braucht **keine neue Kulisse**. Dasselbe
Schiff, dasselbe Meer, dieselben Figuren — nur eine andere Beleuchtung. Ein Farbstich, ein
anderer Himmel, veränderte Schattenrichtung. Das ist:

- **ein** zusätzliches Hintergrundbild statt einer ganzen Welt
- eine Umfärbung, die sich technisch auch als Grading über die bestehende Szene lösen lässt
- ein Wechsel, den der Spieler **sofort** bemerkt, weil Tageszeit die am leichtesten lesbare
  Bildveränderung ist

Dieselbe Lösung deutet sich bei drei weiteren Titeln dieser Gruppe an, jeweils über den
Rundennamen: Paperclips **Twilight** Bonus (Summer Day), Paperclips **Nocturne** Bonus (Manor
Gray), ELKs **Sonne/Mond-Schalter** (Wild Toro 3). **Vier Studios, dieselbe Idee.** Wenn sich
das in der Live-Analyse bestätigt, ist es das am besten belegte, billigste und am leichtesten
promptbare Bonuswelt-Rezept, das diese Recherche liefert.

Nicht belegt: Palette und Hex-Werte des Basisspiels, Konturbehandlung, Schattierung, Textur,
Rahmen ja/nein, Helligkeit des Walzenfelds, Logo-Behandlung.

## QUELLEN

- `https://www.bigwinboard.com/seamen-nolimit-city-slot-review/` — Raster 3-5-5-3, 270 Ways,
  **fünf RTP-Stufen**, Volatilität 8/10, Trefferquote 20,20 %, Max Win, Max-Win-Chance
  1 zu ~41 Mio., Einsatzspanne, **alle sieben Kaufpreise**, **neun Zahlsymbole mit Werten
  0,05×–0,4× für 4 OAK**, Wildverhalten, Freispielzahlen 5 und 7 mit Triggern,
  **Tageszeitwechsel und violettes Licht im Bonus wörtlich**
- `references/games/_catalog/nolimit.md` §22 — Kurzeintrag, Win-Respin-Mechanik mit Fire Frames,
  Bombentypen (Coconut +5 bis +100, Cross Bomb, Naval Mine), Molotov Fire, Varianzindex 16.20,
  Mechanikmarken, tableId, **Paarvergleich mit Soaked By Seamen**
- `references/art/_evidence/zustand-hacksaw-live.md` — Zustandsregel, die dieser Titel für ein
  zweites Studio bestätigt

## OFFEN — was nur im laufenden Spiel zu klären ist

Demo: `https://nolimitcity.com/demo?game=Seamen`

**Der Tageszeitwechsel — der Hauptgrund, diesen Titel zu spielen**
1. **Basisspiel und beide Bonusrunden aufnehmen und die Bilder nebeneinanderlegen.** Zentrale
   Frage: **Ist der Nachtzustand ein neues Bild oder dieselbe Szene mit anderer Beleuchtung?**
   Konkret zu prüfen:
   - Sind die **Objekte identisch** (Schiff, Horizont, Wolken) und nur umgefärbt?
   - Oder sind Elemente ausgetauscht, hinzugefügt, entfernt?
   - Wandert die **Schattenrichtung** mit der Sonne, oder bleibt sie fest?
2. **Hex-Werte beider Zustände abgreifen** und die Differenz beschreiben: Ist es ein
   Farbstich (gleicher Hue-Shift über alles), eine Helligkeitsabsenkung, oder beides? **Diese
   Differenz ist ein direkt promptbares Rezept** — und der konkreteste Ertrag, den dieser Titel
   liefern kann.
3. **Bekommen auch die Symbole das violette Licht ab**, oder bleiben sie unverändert? Nach
   `zustand-hacksaw-live.md` sind Symbole normalerweise konstant. Wenn NLC sie mit umfärbt,
   ist das eine Abweichung und ein wichtiger Befund.
4. Bekommt das **Walzenfeld** das Licht ab?
5. Unterscheiden sich *Rigged* und *Super Rigged* optisch überhaupt, oder teilen sich beide den
   Nachtzustand? Bei zwei Runden mit derselben Mechanik wäre das die sparsame Lösung.

**Die Win-Respin-Kette**
6. **Wie lange dauert ein Respin-Schritt?** Zeit per PTS messen. Bei einer Kette von zehn
   Schritten summiert sich das — und bei nur 5 Freispielen ist die Kettenlänge die eigentliche
   Rundenlänge.
7. **Beschleunigt die Kette nach hinten?** Ein gut gebautes Respin-Feature wird schneller, je
   länger es läuft. Prüfen.
8. **Wie wird der wachsende Positionsmultiplikator dargestellt?** Zahl auf der Zelle, Färbung,
   Rahmen? Bei bis zu 20 Positionen mit je eigenem Wert ist die Lesbarkeit die zentrale
   Gestaltungsaufgabe. **Wie hält NLC das übersichtlich?**
9. Wie sieht ein **Fire Frame** aus, und wie unterscheidet sich ein Fire Frame mit +1 von einem
   mit +2?
10. Wie sehen die drei Bombentypen aus (Coconut, Cross Bomb, Naval Mine), und wie unterscheiden
    sich ihre Auflösungen?

**Der Reskin-Vergleich — der wichtigste Auftrag**
11. **Seamen und Soaked By Seamen direkt hintereinander spielen.** Dasselbe Raster, praktisch
    identischer Varianzindex, dieselbe Kernmechanik. Punkt für Punkt zu dokumentieren:
    - Welche **Bedien-Assets** sind identisch?
    - Welche **Weltassets** sind neu gezeichnet?
    - Ist die **Symbolgeometrie** identisch — sitzen die neuen Motive in denselben Umrissen?
    - Sind die **Animationskurven** identisch?
    - Wie verhält sich der **Tageszeitwechsel** im Nachfolger — dieselbe Lösung, andere Farbe?
    Das ist bei Nolimit City derselbe Test wie Le Santa gegen Le Bunny bei Hacksaw. **Zwei
    Studios, dieselbe Frage: was genau muss pro Reskin neu entstehen?**

**Das Kaufmenü**
12. Sieben Positionen aufnehmen. *Coconut Spins* für ×2.000 einmal auslösen und vollständig
    festhalten — Coconuts auf **allen** Positionen ist der Extremzustand des Spiels.
13. Embleme thematisiert oder neutral? In `_evidence/kaufmenue-korpus.md` nachtragen.

**Visuelle Grundaufnahme**
14. Palette in Hex für den Tageszustand. Wie viele Farben?
15. **Ein Schattenton für die ganze Szene** (Signal 1, `kohaesion.md`) — und die Anschlussfrage,
    ob dieser Ton beim Wechsel in die Nacht **mitwandert** oder gleich bleibt. Bei einem
    Tageszeitwechsel ist das die entscheidende handwerkliche Frage.
16. Konturbehandlung und Schattierung der Figuren. Der derbe Humor legt eine kräftige
    Karikaturlinie nahe — prüfen.
17. Rahmen vorhanden? Walzenfeld hell oder dunkel, über welche Dimension abgesetzt?
18. Logo-Behandlung.

**Datenlücken**
19. **Rangfolge der neun Symbole** und Werte für kürzere Kombinationen.
20. **Wildwert** — nicht belegt.
21. Was tun *Big Load Spins* (×9) und *Bigger Load Spins* (×80) genau? Belegt ist nur ×3 bzw.
    ×6 auf allen Positionen.
