# Greedy Alice 2: Bigger Bites — Peter & Sons, 2026-07-23

## Steckbrief

| Feld | Wert | Beleg |
|---|---|---|
| Raster | **Quellen widersprechen sich:** bigwinboard **6×6**, slotcatalog **6×5** | [UNSICHER] |
| Auszahlungsmodell | **Scatter Pays** — 8 oder mehr gleiche Symbole irgendwo, mit Kaskaden | [BELEGT] beide Quellen |
| RTP | **Quellen widersprechen sich:** bigwinboard **96,10 %**, slotcatalog **96,14 %** (weitere Stufen 94,11 / 91,07), eine Drittquelle **96,6 %** | [UNSICHER] |
| Volatilität | hoch | [BELEGT] beide Quellen |
| Max Win | 20.000× | [BELEGT] beide Quellen |
| Hit Rate | unbekannt | — |
| Einsatzspanne | **0,10 – 500** | [BELEGT] bigwinboard |
| Bonuskauf | **Regular Bonus 100× · Super Free Spins 400×** · dazu **Golden Bet** (1,5× Kosten) | [BELEGT] bigwinboard, slotcatalog |
| Demo | über Peter-&-Sons-Partnerkasinos, u. a. aboutslots.com/casino-slots/greedy-alice-2-bigger-bites; **keine game-ID** | [BELEGT] |

**Die Quellenlage ist bei diesem Titel die schlechteste der ganzen 30er-Gruppe** — Raster und
RTP sind in drei Quellen dreifach verschieden. Nur Auszahlungsmodell, Volatilität, Max Win und
Kaufpreise sind übereinstimmend belegt.

## Mechanik

**Kaskaden mit einem Multiplikator, der sich verdoppelt und dabei springen darf.**

Grundlogik:
1. **Mystery-Blöcke** landen in **2×2- und 3×3-Formationen**, bevor sie sich in Zahlsymbole
   verwandeln. [BELEGT] Das erzeugt oft **mehrere Gewinngruppen auf einmal**. [BELEGT]
2. Gewinnende Symbole zahlen aus und verschwinden, neue fallen nach. [BELEGT]
3. **Jede Auszahlung erhöht einen wachsenden Multiplikator.** Start bei **1×**, **Verdopplung
   nach jeder Kaskade**, dazu **gelegentliche Zufallssprünge die Leiter hinauf**. [BELEGT,
   `_catalog/neue.md` §15]

**Der Zufallssprung ist der Kniff.** Eine reine Verdopplungsleiter (1 → 2 → 4 → 8) ist
vorhersehbar; der Spieler weiß nach der dritten Kaskade genau, wo er steht. Der gelegentliche
Sprung über eine oder mehrere Stufen macht aus derselben Leiter eine Überraschung, ohne die
Struktur zu ändern.

> **Für den eigenen Bau: eine feste Leiter plus eine kleine Sprungwahrscheinlichkeit ist
> billiger als eine variable Kurve und fühlt sich besser an als beides.**

### Barrage — das namensgebende Feature
**2×2- und 3×3-Mystery-Blöcke verwandeln sich in jeweils unterschiedliche Symboltypen.**
[BELEGT] Ausdrücklich: **jeder Block wird zu einem eigenen Symbol, nicht alle zum gleichen.**
[BELEGT, `_catalog/neue.md` §15]

**Auslösung:** nach der Verwandlung von Mystery-Blöcken **oder zufällig auf einem sonst leeren
Spin**. [BELEGT]

**Die zweite Auslösebedingung ist die interessante.** Barrage kann auf einem Spin greifen, der
sonst nichts gebracht hätte — **das Feature rettet leere Spins**. Damit ist es der vierte Fall
in dieser Recherche, in dem der Fehlschlag eine eigene Verwertung bekommt (nach San Quentin 2,
Viva Lock Vegas, Vegas Vault).

**Der Unterschied zu einem normalen Mystery-Symbol:** üblicherweise werden alle Mystery-Felder
zum **selben** Symbol — das ist der ganze Sinn, weil so große Gruppen entstehen. Greedy Alice 2
dreht das um: **verschiedene Symbole pro Block**, dafür mehrere Blöcke gleichzeitig. Bei
Scatter Pays (8+ gleiche irgendwo) funktioniert das, weil ein 3×3-Block allein schon neun
Symbole hat — also über der Schwelle liegt.

**Das ist die eigentliche Designleistung des Titels und nur bei Scatter Pays möglich.**

## Bonusrunden

Zwei Runden, **keine davon nachtriggerbar**. [BELEGT]

### Free Spins — 3 Scatter, **8 Freispiele**, Kauf 100×
**Der Multiplikator setzt zwischen den Gewinnen nicht zurück.** [BELEGT] Er läuft über die
ganze Runde durch — dieselbe Gedächtnis-Logik wie bei Disorder (Nolimit City), hier aber als
Grundausstattung statt als Stufenmerkmal.

### Super Free Spins — 4 Scatter, **8 Freispiele**, Kauf 400×
**Barrage ist in jedem Spin garantiert.** [BELEGT]

**Beide Runden haben dieselbe Länge.** Gestaffelt wird ausschließlich die Garantie — dieselbe
Hacksaw-Logik („häufiger → garantiert"), hier auf zwei Stufen verkürzt.

**Golden Bet** — eine Zusatzeinsatzstufe zu **1,5-fachen Kosten**, die die Chance auf einen
natürlichen Freispiel-Trigger leicht erhöht. [BELEGT] Peter & Sons führt Golden Bet und
Power Bet als Hausstandard über das ganze Portfolio. [BELEGT, `_catalog/neue.md`
Anbieterprofil]

**Das Preisverhältnis 100× zu 400× für zwei gleich lange Runden** ist bemerkenswert: die
vierfache Zahlung kauft ausschließlich die Barrage-Garantie. Zum Vergleich: bei Hacksaw und
Paperclip liegt der Faktor zwischen Stufe 1 und 2 meist bei 3.

## Paytable

**Zwei widersprüchliche Fassungen.** [UNSICHER]

### Fassung A — Drittquelle (slotcatalog-Umfeld)

| Klasse | Symbole | Wert | Beleg |
|---|---|---|---|
| Niedrig | Kartenwerte 10, J, Q, K, A | 0,6× – 1,5× bei **12 oder mehr** gleichen | [UNSICHER] |
| Hoch | **Fantasy-Königin, Roter Drache, Goldener Kelch, Sanduhr, Lyra** | 0,20× – 10× | [UNSICHER] |
| Scatter | — | 5× – 50×, löst zugleich Freispiele aus | [UNSICHER] |

### Fassung B — bigwinboard
Nennt keine Symbolwerte.

**Die Symbolliste aus Fassung A passt schlecht zum Thema.** Fantasy-Königin, Drache, Kelch,
Sanduhr und Lyra sind generische Fantasy-Objekte — in einem Wunderland-Thema erwartet man
Teekannen, Karten, Uhren, Pilze, Grinsekatzen. **Die Sanduhr passt (Zeit), der Rest nicht.**

Möglich ist, dass diese Werte von einem anderen Spiel stammen und falsch zugeordnet wurden.
**Die Paytable ist damit faktisch unbelegt** und gehört vollständig auf die Live-Liste.

Sicher belegt ist nur: **Scatter Pays ab 8 gleichen Symbolen.** [BELEGT]

## Thema und Welt

**Verdrehtes Wunderland.** [BELEGT] Fortsetzung von Greedy Alice.

**Ort:** die Quelle nennt es „the twisted Wonderland setting". [BELEGT] Also Alice im
Wunderland in einer verzerrten Fassung.

**Figuren:** Alice. Weitere unbekannt — die belegte Symbolliste ist zweifelhaft (siehe oben).

**Der Titelzusatz „Bigger Bites"** knüpft an Alices Größenwechsel durch Essen und Trinken an
(„Eat me", „Drink me") und passt zugleich zur Mechanik: die Mystery-Blöcke sind 2×2 und 3×3 —
**größere Bissen**. **Der Untertitel beschreibt die Mechanik.** Das ist eine sehr saubere
Benennung und für den Kunden ein direkt anwendbares Verfahren:

> **Bei einer Fortsetzung soll der Untertitel die neue Mechanik benennen, nicht das neue Thema.**

## Visuell — soweit aus Bildern erkennbar

**Quellenlage: nur Textbeschreibung der Reviewseite. Keine eigenen Screenshots ausgewertet.**
Alles hier ist [UNSICHER] — und die Beschreibung ist die dünnste der ganzen 30er-Gruppe.

- **Register:** die Quelle nennt „expressive animations", „polished artwork and sound design"
  und einen „distinctive soundtrack". [BELEGT als Textaussage] Mehr Konkretes steht nicht da.
- **Studioprofil:** Peter & Sons arbeitet laut Katalog mit **handgezeichnetem Comic mit
  sichtbarer Linienführung**. [BELEGT, `_catalog/neue.md` Anbieterprofil]

  **Das ist die interessanteste Eigenschaft dieses Studios für den Kunden.** Sichtbare
  Linienführung heißt: man sieht den Strich, die Linie ist ungleichmäßig, die Hand ist
  erkennbar. **Das ist der direkteste denkbare Gegensatz zu einem generierten Bild**, weil
  Bildmodelle gleichmäßige, saubere Konturen liefern.

  Wenn der Kunde will, dass seine Spiele nicht nach KI aussehen, ist Peter & Sons das Studio,
  das man dafür ansieht — nicht Paperclip (glatt), nicht Push (poliert), nicht Hacksaw
  (gerendert).
- **Palette, Rahmen, Walzenfeld, Logo:** unbekannt.

## QUELLEN

- bigwinboard.com/greedy-alice-2-bigger-bites-peter-sons-slot-review/ — Raster 6×6
  (widersprüchlich), Scatter Pays ab 8, RTP 96,10 % (widersprüchlich), Volatilität,
  Max Win 20.000×, Einsatzspanne 0,10–500, Mystery-Blöcke 2×2 und 3×3, Barrage mit beiden
  Auslösebedingungen, beide Freispielrunden mit 8 Spins und Nicht-Retriggerbarkeit,
  Kaufpreise 100× und 400×, Golden Bet, Optikbeschreibung
- `references/games/_catalog/neue.md` §15 und Anbieterprofil — Raster 6×5 (widersprüchlich),
  RTP-Stufen 96,14 / 94,11 / 91,07, Multiplikatorverdopplung mit Zufallssprüngen,
  Barrage-Detail „jeder Block ein eigenes Symbol", Golden Bet 1,5×, Studioprofil
  handgezeichneter Comic
- slotcatalog.com/en/slots/greedy-alice-2-bigger-bites — Erscheinungsdatum, Rasterangabe
- Drittquelle (Suchtrefferzusammenfassung) — Symbolliste und Paytable-Werte, **nicht
  verlässlich**

## OFFEN — was nur im laufenden Spiel zu klären ist

1. **Raster feststellen: 6×5 oder 6×6?** Reihen zählen. Bei Scatter Pays macht der
   Unterschied 30 gegen 36 Positionen aus und verändert die ganze Mathematik.
2. **RTP im Spielmenü ablesen.** Drei Quellen, drei Werte.
3. **Die komplette Paytable fotografieren.** Die vorliegenden Werte sind vermutlich falsch
   zugeordnet.
4. **Die tatsächliche Symbolliste.** Sind es Wunderland-Objekte oder generische Fantasy-Objekte?
   **Wenn ein Wunderland-Spiel mit Drachen und Lyren bebildert ist, wäre das ein bemerkenswerter
   Themenbruch und für den Korpus als Negativbeispiel wertvoll.**
5. **Die sichtbare Linienführung prüfen.** Ein Symbol stark heranzoomen. **Ist die Kontur
   wirklich handgezeichnet ungleichmäßig, oder nur eine gleichmäßige Vektorlinie?** Das ist der
   wichtigste Auftrag dieses Dossiers, weil es die einzige belegte Anti-KI-Eigenschaft im
   ganzen Korpus betrifft.
6. **Barrage auslösen** und filmen: wie werden mehrere Blöcke gleichzeitig zu verschiedenen
   Symbolen? Läuft es nacheinander oder auf einmal?
7. **Der wachsende Multiplikator:** wo steht er, wie wird die Verdopplung gezeigt, und **wie
   wird ein Zufallssprung von einer normalen Verdopplung unterschieden?**
8. **Mystery-Blöcke 2×2 und 3×3** — wie sehen sie vor der Verwandlung aus? Ein großes Feld oder
   vier/neun einzelne Felder mit gemeinsamer Markierung?
9. **Golden Bet** im Menü ansehen: wie wird der Aufpreis erklärt?
10. **Vergleich mit Greedy Alice 1**: derselbe Grundaufbau? **Was hat „Bigger Bites"
    tatsächlich hinzugefügt außer Barrage?**
