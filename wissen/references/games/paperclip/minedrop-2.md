# Minedrop 2 — Paperclip Gaming, 2026-07-28

Stake-exklusiv, gebaut auf der Stake Engine. Demo: `stake.com/casino/games/paperclip-minedrop-2`
`[UNSICHER]` — keine game-ID auffindbar, Paperclip veröffentlicht keine Launcher-IDs.

Nachfolger von *Minedrop* (2025-09). `[BELEGT]`

---

## Steckbrief

| | |
|---|---|
| Raster | 5×3 Zuführung über ein **Blockfeld** `[BELEGT]` — kein Walzenfeld im üblichen Sinn |
| Auszahlungsmodell | **Blockzerstörung** — weder Linien noch Cluster noch Ways `[BELEGT]` |
| RTP | 96 % `[BELEGT, bonustiime]` · SlotCatalog nennt 96,7 % `[UNSICHER]` — Widerspruch |
| Volatilität | mittel `[SlotCatalog]` gegen hoch `[bonustiime]` — **Widerspruch** `[UNSICHER]` |
| Max Win | **50.000×** `[BELEGT]` — höchster Wert im gesamten Paperclip-Portfolio |
| Hit Rate | unbekannt `[OFFEN]` |
| Einsatzspanne | 0,10 bis **1.000 €** `[BELEGT, bonustiime]` — Paperclip-Hausstandard |
| Bonuskauf | Extra Chance ×3 · Super Chance ×6 · Block Bonus ×100 · Diamond Spin ×250 · Super Block Bonus ×300 · Mystery Spin ×500 · Obsidian Spin ×1000 `[BELEGT]` |

**Sieben Kaufstufen** — das ist die volle Paperclip-Leiter. Sie ist über das ganze Portfolio
gleich aufgebaut: zwei billige Chance-Erhöhungen (×3, ×6), dann die Bonusrunden aufsteigend,
dazwischen einzelne aufgeladene Spins. Siehe `_evidence/kaufmenue-korpus.md`.

## Mechanik

Kein Slot im engeren Sinn. Das Spiel arbeitet mit einem **Blockfeld**, in das über ein
5×3-Raster Werkzeuge zugeführt werden `[BELEGT]`:

1. **Spitzhacken fallen in ihre Spalte** und schlagen Blöcke nach unten weg. Jeder Treffer
   verursacht Schadenspunkte.
2. **TNT fällt danach** und explodiert in einem **3×3-Feld** mit **doppeltem Schaden**
   `[BELEGT]`.
3. Blöcke haben Widerstand; sie brechen erst, wenn genug Schaden angesammelt ist.

Die Spitzhacken kommen in fünf Stufen mit unterschiedlicher Durchschlagskraft `[BELEGT, bonustiime]`:

| Stufe | Durchschlagskraft |
|---|---|
| Bronze | 1 |
| Eisen | 2 |
| Gold | 3 |
| Diamant | 5 |
| Obsidian | 7 |

Dazu Spezialobjekte: **TNT**, **Ender Eye** (Bonus-Auslöser), **Enhance Book**,
**MAX Enhance Book** `[BELEGT]`.

**Was das besonders macht.** Die Zahlenreihe 1 / 2 / 3 / 5 / 7 ist der ganze Kern. Sie ist
**nicht** geometrisch (1-2-4-8-16) und nicht linear (1-2-3-4-5), sondern beschleunigt sanft.
Damit ist jede Aufwertung spürbar, ohne dass die oberste Stufe die unteren wertlos macht — der
Sprung Diamant→Obsidian ist +40 %, nicht +100 %.

Zweitens: der Schaden ist **kumulativ über Spins**, jedenfalls in der Bonusrunde. Damit hat das
Spiel ein Gedächtnis, und das ist der Unterschied zu jedem Linienslot. Ein Block, den man drei
Runden lang bearbeitet hat, ist eine sichtbare Investition.

Für den Kunden ist dieser Titel der Beweis, dass auf der Stake Engine **Auszahlungsmodelle
jenseits von Linien, Ways und Clustern** produzierbar und vermarktbar sind — und dass ausgerechnet
so ein Format den höchsten Max Win des Hauses trägt.

## Bonusrunden

Sechs Feature-Zustände, drei davon Bonusrunden im engeren Sinn `[BELEGT]`:

| Runde | Auslöser | Kaufpreis | Spins | Was sich ändert | Unterschied |
|---|---|---|---|---|---|
| Block Bonus | 3 Ender Eyes | **×100** | 4 | **Blockschaden bleibt über die Runden erhalten**, jedes weitere Ender Eye gibt +1 Spin | Grundfassung; die Persistenz ist hier schon eingebaut, nicht erst in Stufe 2 |
| Super Block Bonus | 4 Ender Eyes | **×300** | unbekannt | **Bronze-Hacken sind aus dem Vorrat entfernt** | Entfernung der schwächsten Stufe |
| Epic Block Bonus | 5 Ender Eyes | nicht als Kauf gelistet | unbekannt | **nur Gold, Diamant und Obsidian** | Entfernung der zwei schwächsten Stufen |
| Diamond Spin | — | **×250** | 1 | einzelner Spin mit Diamant-Garantie `[UNSICHER]` | Einzelspin, kein Freispielpaket |
| Mystery Spin | — | **×500** | 1 | Inhalt unbekannt `[OFFEN]` | |
| Obsidian Spin | — | **×1000** | 1 | einzelner Spin mit Obsidian-Garantie `[UNSICHER]` | teuerste Option im Menü |

`[BELEGT]` Namen, Auslöser und Preise; Spinzahlen nur für Block Bonus belegt.

**Die Eskalationslogik ist bemerkenswert sauber und identisch mit Hacksaws Spitzenrunden**: man
entfernt die schwächste Stufe aus dem Zufallstopf. Bei Hacksaw sind es die Bronzemünzen
(Le Bandit, Epic Ze Zeus), hier die Bronze-Hacken. Zwei unabhängige Studios, dasselbe Verfahren.

**Das ist der billigste Bonusstufen-Hebel, den es gibt.** Er braucht kein neues Asset, keine neue
Animation, keine neue Regel — nur einen anderen Eintrag in der Gewichtungstabelle. Der Spieler
merkt den Unterschied sofort, weil das Ärgersymbol verschwindet.

Bemerkenswert: **drei der sieben Kaufstufen sind Einzelspins** (Diamond ×250, Mystery ×500,
Obsidian ×1000), keine Freispielpakete. Ein einzelner Spin für das Tausendfache des Einsatzes
ist eine Vermarktungsform, die Hacksaw so nicht anbietet — Paperclip verkauft den **Moment**,
nicht die Runde.

## Paytable

Es gibt keine Symbol-Paytable im üblichen Sinn. Statt Symbolwerten gibt es
**Werkzeug-Durchschlagskraft** (siehe oben: 1 / 2 / 3 / 5 / 7) und Blockwerte.

Die Blockwerte selbst — was ein zerstörter Block auszahlt, ob nach Blocktyp gestaffelt — sind
nicht auffindbar. `[OFFEN]` Das ist die größte Datenlücke dieses Dossiers und nur im Spiel zu
schließen.

## Thema und Welt

Minecraft-Anleihe, offen und ohne Umschweife `[BELEGT, bonustiime]`.

- **Ort**: Tagebau und Untertagebau. Heller Himmel oben, Erdreich unten.
- **Objekte**: Erzblöcke, Truhenblöcke, TNT, Spitzhacken in fünf Materialstufen, Ender Eye
- **Materialleiter**: Bronze → Eisen → Gold → Diamant → Obsidian — dieselbe Reihenfolge wie im
  Vorbild, inklusive Obsidian als Spitze

Die **Namensgebung ist direkt entliehen** („Ender Eye", „Obsidian", „TNT"). Das ist rechtlich
Paperclips Problem, aber gestalterisch die Lehre: **ein Materialbegriff, den der Spieler schon
kennt, spart die gesamte Einführung.** Niemand muss erklärt bekommen, dass Diamant besser ist
als Bronze.

Für unsere eigenen Spiele: eine Materialleiter (Holz → Stein → Bronze → Silber → Gold) ist der
billigste Wertigkeitsträger überhaupt, weil sie ohne Text funktioniert und sich mit einem
Farbwechsel pro Stufe herstellen lässt.

## Visuell — soweit aus Reviewtext erkennbar

**Achtung: aus Reviewtext, nicht aus Screenshots und nicht aus dem laufenden Spiel.**

- **Medium** **Voxel** — würfelbasierte Blockgrafik nach Minecraft-Vorbild `[BELEGT]`
- **Palette** heller Himmel oben gegen erdige Untertagetöne unten `[BELEGT]`
- **Haltung** „clean, organized", Lesbarkeit über Schauwert gestellt `[BELEGT]` — dieselbe
  Reduktionshaltung wie bei Motor Ways (`_evidence/paperclip-motorways.md`)
- **Rahmen** unbekannt
- **Feld hell oder dunkel** — das Blockfeld ist erdfarben, der Hintergrund hell `[BELEGT]`,
  also **umgekehrt zur Hacksaw-Logik**: hier ist das Spielfeld dunkler als der Hintergrund,
  aber nicht durch eine gesetzte dunkle Fläche, sondern weil das Erdreich nun mal braun ist
- **Logo-Behandlung** unbekannt

Der Voxel-Stil löst ein Problem, das uns direkt betrifft: **er ist praktisch fehlerfrei
generierbar.** Würfel mit flachen Flächen und einer Textur pro Materialtyp haben keine
Anatomie, keine Perspektivfehler, keine inkonsistenten Konturstärken. Für ein Team, das mit
Bildmodellen arbeitet, ist ein Voxel-Thema der risikoärmste Weg zu einem konsistenten Set.

## QUELLEN

- `references/games/_catalog/paperclip.md` §3 — Raster, Mechanik, Bonusrunden, Kaufmenü, Max Win,
  RTP-Konflikt, Optik
- bonustiime.com/slots/all-slots/minedrop-2/ — Hackenstufen mit Durchschlagskraft 1/2/3/5/7,
  Einsatzspanne, RTP 96 %, alle sieben Kaufpreise, Voxel-Optik
- `references/art/_evidence/paperclip-motorways.md` — Paperclip-Reduktionshaltung
- `references/art/_evidence/kaufmenue-korpus.md` — Struktur des Paperclip-Kaufmenüs

## OFFEN — was nur im laufenden Spiel zu klären ist

1. **Wie zahlt das Spiel überhaupt aus?** Die zentrale Lücke. Zerstörte Blöcke geben Geld —
   nach welcher Staffelung? Steht ein Wert auf dem Block? Wird nach Blocktyp unterschieden?
   Ohne diese Antwort ist das Spiel mathematisch nicht rekonstruierbar.
2. **Schadenanzeige.** Ein Block mit 3 von 7 Schaden — wie wird das gezeigt? Risse, Farbwechsel,
   Zahl? Das ist die wichtigste Zustandsdarstellung des Spiels.
3. **Die 3×3-TNT-Explosion.** Wie sieht sie aus, wie lange dauert sie, kettet sie mit anderem
   TNT?
4. **Fallanimation der Spitzhacken.** Fallen sie gleichzeitig oder nacheinander? Gibt es eine
   Anticipation, wenn eine Obsidian-Hacke kommt?
5. **RTP-Widerspruch klären**: 96 % oder 96,7 %? Steht im Info-Overlay.
6. **Volatilität** klären: mittel oder hoch?
7. **Spinzahlen** von Super Block Bonus und Epic Block Bonus.
8. **Was ist der Mystery Spin (×500)?** Völlig ungeklärt.
9. **Enhance Book und MAX Enhance Book** — Funktion unbekannt.
10. **Das Kaufmenü mit sieben Stufen.** Wie ordnet Paperclip sieben Karten an? Bei Hacksaw waren
    es drei bis fünf. Layout, Reihenfolge, Hervorhebung — das ist unser wichtigster
    Vergleichspunkt zur Kaufmenü-Konvention.
11. **Voxel-Konsistenz messen**: Kantenlänge der Würfel, Zahl der Materialtexturen, ob die
    Symbole dieselbe Würfelgröße teilen wie die Blöcke.
