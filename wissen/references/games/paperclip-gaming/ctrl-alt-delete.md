# CTRL ALT DELETE — Paperclip Gaming, 2026-05-11

Stake-exklusiv, Stake Engine.

## Steckbrief

| Feld | Wert | Beleg |
|---|---|---|
| Raster | 6×5 | `[BELEGT]` bonustiime, slotcatalog |
| Auszahlung | **Cluster Pays**, ab 5 verbundenen Symbolen, mit Kaskaden | `[BELEGT]` bonustiime |
| RTP | 96,00 % | `[BELEGT]` bonustiime |
| Volatilität | hoch | `[BELEGT]` bonustiime |
| Max Win | 20.000× | `[BELEGT]` bonustiime |
| Trefferquote | unbekannt | |
| Einsatzspanne | 0,10 – 1.000 | `[BELEGT]` bonustiime |
| Demo | `stake.com/casino/games/paperclip-ctrl-alt-delete` | `[UNSICHER]` |

Gehört zu Paperclips **Familie A** — Cluster auf großem Raster, Kaskaden
(`_catalog/paperclip.md` §1.4, 16 Titel).

### Kaufmenü `[BELEGT]` bonustiime

| Position | Preis |
|---|---|
| Extra Chance | 3× |
| Super Chance | 6× |
| CTRL Bonus | 100× |
| Hack Spin | 250× |
| ALT Super | 300× |
| Mystery Bonus | 300× |

Sechs Plätze aus der Hausliste. Der **Mystery Bonus für 300×** ist hier auf 300 statt der
sonst üblichen 500 gesetzt. `_catalog/paperclip.md` §1.3 beschreibt den Mystery-Kauf als
Würfel mit fester Verteilung 50 % nichts / 40 % Super / 10 % Epic — dieselben Prozentzahlen
in *Loan Shark*, *Lazy Thief* und *Cybersaurus*. Ob sie hier auch gelten, ist **unbekannt**.

Die Epic-Stufe ist **nicht kaufbar** — dieselbe Konvention wie Hacksaws Hidden Epic.

## Mechanik

**Der eine Kniff: Cash Collect in Cluster-Form.**

Pro Spin werden zufällige Positionen als inaktive **Backer** markiert. Ein Gewinncluster, der
eine solche Position überdeckt, **aktiviert** sie auf Stufe 0. Jede weitere Kaskade, die
dieselbe Position trifft, **stuft sie hoch**. Aktivierte Backer werfen danach eines von drei
Dingen aus: `[BELEGT]` bonustiime

| Auswurf | Wirkung |
|---|---|
| **Preis-Symbol** | Barwert 0,1× bis 100× |
| **Multiplikator-Symbol** | multipliziert |
| **Collector-Symbol** | zieht **alle** Preiswerte des Bretts in sich zusammen und löst einen Respin aus |

Warum das besonders ist: die Cash-Collect-Mechanik (Preiswerte auf dem Feld, ein Sammler holt
sie ein) ist sonst fest mit **Hold & Win auf Linienrastern** verbunden — Pragmatic, Playtech,
und in dieser Gruppe *Minedrop* und *Le Sortudo*. Sie auf ein **Cluster-Kaskaden-Raster** zu
setzen, ist die eigentliche Idee.

Der Unterschied zu klassischem Cash Collect: dort landen die Preiswerte direkt auf den Walzen.
Hier müssen sie **verdient** werden — erst muss ein Gewinncluster die Position treffen, dann
muss die Position hochgestuft werden, dann erst kommt der Preis. Die Kaskade ist damit nicht
nur Auszahlungsmechanik, sondern **Fortschrittsmechanik**: jede Kaskade baut das Brett auf,
statt es nur zu leeren.

Das ist die verwertbare Idee für den Nachbau. Sie kostet keinen neuen Raster-Typ, nur eine
Zustandsebene je Position (inaktiv / Stufe 0 / Stufe n) und drei Auswurfsymbole.

## Bonusrunden

Alle drei mit **10 Freispielen**. Unterschied liegt in der Startposition, nicht in der Länge —
der Paperclip-Merksatz.

### CTRL Bonus — 3 Bonussymbole, 10 Freispiele, Kauf 100×
Backer-Positionen auf **jedem** Spin. Erneutes Auslösen gibt **+5 Spins**. `[BELEGT]` bonustiime.

### ALT Super — 4 Bonussymbole, 10 Freispiele, Kauf 300×
Aktivierte Backer **und ihre Stufen bleiben über die ganze Runde erhalten**. `[BELEGT]` bonustiime.
Das ist der Sprung: im Basisspiel und in Runde 1 wird das Brett jeden Spin zurückgesetzt, hier
baut es sich über zehn Spins auf. Aus einer Spin-Mechanik wird eine Rundenmechanik.

### Epic Delete Bonus — 5 Bonussymbole, 10 Freispiele, nicht kaufbar
Backer auf **jeder Brettposition**. `[BELEGT]` bonustiime.
Bei 6×5 sind das 30 Positionen — das Brett ist von Anfang an voll besetzt.

### Hack Spin — nur kaufbar, 250×
Ein aufgeladener Einzelspin. Mechanik **unbekannt**.

### Mystery Bonus — nur kaufbar, 300×
Würfelt zwischen den Stufen. Verteilung **unbekannt** für diesen Titel.

## Paytable

**Unbekannt.** Belegt sind nur die Sonderwerte: **Preis-Symbole zahlen 0,1× bis 100×**.
`[BELEGT]` bonustiime. Reguläre Cluster-Symbolwerte sind nicht dokumentiert.

Die Spanne 0,1× bis 100× ist bemerkenswert weit für ein Preis-Symbol und deckt drei
Größenordnungen ab. Bei 20.000× Decke bedeutet das: der Max Win kommt aus **Collector mal
Multiplikator**, nicht aus einem einzelnen Preiswert.

## Thema und Welt

Hacking, Retro-Computer, Cyberpunk. Der Titel ist die Tastenkombination für den Neustart —
und die drei Bonusrunden heißen nach den drei Tasten: **CTRL**, **ALT**, **DELETE**.

Das ist die eleganteste Namenslösung im ganzen Bestand. Der Titel liefert die Namen der
Bonusrunden mit, in der richtigen Reihenfolge, mit eingebauter Steigerung (die Delete-Taste
ist die letzte). Nichts musste erfunden werden.

**Übertragbar:** ein Titel, der aus drei Teilen besteht, gibt drei Bonusnamen umsonst her.
Für einen Themengenerator ist das eine Regel: **Titel mit drei Bestandteilen bevorzugen.**

Objekte: Monitore, Terminals, Tastatur-Elemente, digitale Energie. Ort: ein Rechner-Innenraum.

## Visuell — soweit aus Bildern erkennbar

**Quelle: Beschreibungstext von bonustiime, nicht aus dem laufenden Spiel.**

- **Palette** `[BELEGT]` **Neongrün, Neonblau, Violett auf dunklem Terminal-Hintergrund.**
  Vier Farben, davon drei Neon-Akzente auf einem dunklen Grund. Das deckt sich mit der
  Fünf-Farben-Regel aus `paperclip-motorways.md` §3, aber **nicht** mit dem dortigen Befund
  „alle etwa gleich gesättigt und gleich hell" — Neon auf Schwarz ist ein hoher Kontrast.
  Das ist ein Widerspruch, der live zu klären ist.
- **Register** `[BELEGT]` **„polished, minimal interface imitating software rather than
  traditional slot machines"** — die Bedienoberfläche ahmt Software nach, nicht einen Automaten.

  Das ist der interessanteste Satz im ganzen Dossier. Nach `hacksaw-live.md` §1 und
  `_catalog/paperclip.md` §1.3 sind Bedien-Assets normalerweise **neutral und über alle Spiele
  identisch**. Hier fällt das Thema **mit** dem Bedien-Register zusammen: ein Software-Thema
  darf das HUD thematisieren, ohne die Trennung zu verletzen, weil ein neutrales HUD ohnehin
  wie Software aussieht.

  **Das ist ein Gratiseffekt, den nur bestimmte Themen hergeben.** Computer, Bürokratie,
  Raumfahrt-Cockpit, Militär-Display — bei diesen Themen ist das Bedien-Layer schon Teil der
  Welt. Bei Piraten oder Wikingern nicht.
- **Hintergrund** dunkler Terminal-Hintergrund, Monitor-Grafik. `[BELEGT]`
- **Medium, Linie, Textur, Rahmen, Walzenfeld, Logo** unbekannt.

## QUELLEN

- bonustiime.com/slots/all-slots/ctrl-alt-delete/ — Raster, Cluster, RTP, Volatilität,
  Max Win, Einsatzspanne, alle drei Bonusrunden, alle sechs Kaufpreise, Backer-System,
  Preisspanne 0,1×–100×, Palette und Interface-Beschreibung
- `references/games/_catalog/paperclip.md` §14, §1.2, §1.3, §1.4 — Portfolio-Einordnung,
  Mystery-Verteilung, Familie A
- `references/art/_evidence/paperclip-motorways.md` — Prüfrahmen

## OFFEN — was nur im laufenden Spiel zu klären ist

1. **Das thematisierte HUD.** Wie weit geht es? Sind Spin-Button und Einsatz-Stepper hier
   anders als in *King of Gods* und *Candy Party*, oder ist nur der Rahmen um das gleiche
   neutrale HUD gebaut? Wenn Paperclip hier vom Hausstandard abweicht, ist das die Ausnahme,
   die die Zwei-Register-Regel schärft.
2. **Backer-Zustände als Assets.** Inaktiv, Stufe 0, Stufe 1, Stufe 2, … — wie viele Stufen
   gibt es überhaupt, und wie werden sie unterschieden? Das ist die zentrale Asset-Frage.
3. **Collector-Auflösung.** Wenn der Collector alle Preiswerte einzieht: fliegen die Zahlen
   zu ihm? Wie lange dauert das bei 30 möglichen Positionen? Das ist die teuerste Animation
   des Spiels.
4. **Neon auf Schwarz gegen das Reduktionsrezept.** `paperclip-motorways.md` beschreibt matte
   Plastik-Optik mit weichem Schatten und ohne Glanz. Neon-Cyberpunk verlangt das Gegenteil
   (Leuchten, Bloom, harte Speculars). Welchen Weg geht Paperclip hier? Das entscheidet, ob
   das Motor-Ways-Rezept Hausregel oder Titelmerkmal ist.
5. **Paytable** der regulären Cluster-Symbole aus der In-Game-Infoseite.
6. **Mystery-Bonus-Verteilung** — steht meist in der Kaufmenü-Beschreibung.
7. **Hack Spin** — Mechanik völlig unbekannt.
8. Farbdramaturgie der drei Runden: CTRL, ALT, DELETE — je eine Farbe? Bei drei Neonfarben
   im Basisspiel wäre die Zuordnung naheliegend und leicht prüfbar.
