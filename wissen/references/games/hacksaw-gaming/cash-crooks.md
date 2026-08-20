# Cash Crooks — Hacksaw Gaming, 2026-08-13

## Steckbrief

| Feld | Wert | Beleg |
|---|---|---|
| Raster | 5 Walzen, **Zeilenzahl unbekannt** — Quelle schreibt nur „5 reels" | [BELEGT] bigwinboard |
| Auszahlungsmodell | 14 Gewinnlinien | [BELEGT] bigwinboard |
| RTP | 96,22 % / 94,23 % / 92,11 % / 86,28 % (vier Betreiberstufen) | [BELEGT] bigwinboard |
| Volatilität | mittel, 3/5 | [BELEGT] bigwinboard |
| Max Win | 10.000× | [BELEGT] bigwinboard |
| Trefferquote | **45,89 %** | [BELEGT] bigwinboard |
| Einsatzspanne | 0,10 bis 100 | [BELEGT] bigwinboard |
| gameid | **1834** | [BELEGT] bigwinboard-iframe |

**Bonuskauf-Preise** [BELEGT] bigwinboard

| Name | Preis | Was er kauft |
|---|---|---|
| BonusHunt FeatureSpins | 3× | nur erhöhte Scatter-Dichte, keine Freispiele |
| Safe & Sound FeatureSpins | 50× | garantiert den Kernmodifikator (Vault Dials) ohne Freispiele |
| Grab'n Go | 100× | Bonusrunde 1 direkt |
| Fierce & Fur-ious | 250× | Bonusrunde 2 direkt |

Das ist exakt das Vier-Plätze-Schema aus `_catalog/hacksaw.md` §2: Platz 1 heißt immer
„BonusHunt FeatureSpins", nur Platz 2 ist thematisiert benannt (*Safe & Sound*). Die dritte
Bonusrunde *Vault to Victory* steht **nicht** im Kaufmenü — sie ist der Hidden Epic.

**Anmerkung zur Trefferquote.** 45,89 % ist der höchste Wert, der uns im Hacksaw-Bestand
begegnet ist; `_catalog/hacksaw.md` §7 führt Dusk Princess mit 40,4 % als Spitzenwert. Entweder
ist Cash Crooks der neue Spitzenreiter oder bigwinboard zählt hier anders. [UNSICHER] als
Vergleichswert, [BELEGT] als Quellenangabe.

## Mechanik

Basisspiel: 5 Walzen, 14 feste Gewinnlinien, Auszahlung von links.

**Der eine Kniff — Vault Dials.** Tresorsymbole landen auf dem Feld und drehen jeweils eine
Scheibe (ein „Dial"). Was die Scheibe stehenbleibt, ist einer von drei Preistypen [BELEGT]:

1. **Max Win** direkt — der Dial kann den 10.000×-Deckel in einem Zug vergeben
2. **additiver Multiplikator** 2× bis 250×
3. **multiplikativer Multiplikator** ×2 bis ×20

Liegen mehrere Tresore gleichzeitig auf dem Feld, werden die Werte **über das Feld kombiniert**:
die additiven werden aufsummiert, die multiplikativen wirken auf diese Summe. Das ist der
Unterschied zu den üblichen Hacksaw-Multiplikator-Wilds, die nur addieren.

**Warum das mechanisch interessant ist.** Zwei Rechenarten am selben Symboltyp bedeuten, dass
ein Spieler den Wert eines Boards nicht mehr im Kopf abschätzen kann, ohne zu wissen, welcher
Dial welchen Typ trägt. Der Spannungsbogen liegt damit nicht im Landen des Symbols, sondern im
**Drehen der Scheibe** — die Mechanik verlegt den Belohnungsmoment vom Walzenstopp weg auf ein
zweites, nachgelagertes Ereignis. Das ist die gleiche Verschiebung, die bei einem Rad-Feature
passiert, hier aber mehrfach pro Spin und ohne Szenenwechsel.

**Wilds:** laut bigwinboard **keine Wildsymbole im Spiel** [BELEGT]. Das ist für einen
Linienslot ungewöhnlich und bedeutet, dass die gesamte Varianz aus den Vault Dials und den
Scattern kommt, nicht aus Linienhilfen.

**Scatter:** klassische Drei-Stufen-Leiter 3/4/5, siehe unten.

## Bonusrunden

Drei Runden, alle über Scatterzahl gestaffelt — das Standardgerüst aus `_catalog/hacksaw.md` §1.

### 1. Grab'n Go — 3 Scatter
- **Kaufpreis** 100×
- **Freispiele** 10
- **Was sich ändert:** Vault Dials treten häufiger auf. Zusätzlich läuft ein **Gamble-Rad**,
  über das der Spieler zwischen Zusatzspins und einem Upgrade auf die nächste Runde wählen bzw.
  riskieren kann.
- **Unterschied zu den anderen:** die einzige Runde mit Spielerentscheidung. Sie ist die
  Einstiegsstufe und gleichzeitig der Aufstiegsweg in Runde 2.

### 2. Fierce & Fur-ious — 4 Scatter
- **Kaufpreis** 250×
- **Freispiele** 10
- **Was sich ändert:** höhere Multiplikatorwerte auf den Dials.
- **Unterschied:** keine Wahlmöglichkeit mehr, dafür eine nach oben verschobene Werteverteilung.
  Die Runde ist die klassische zweite Stufe: dieselbe Struktur, bessere Zahlen.

### 3. Vault to Victory — 5 Scatter (Hidden Epic)
- **Kaufpreis** nicht im Menü — nur über 5 Scatter erreichbar [BELEGT]
- **Freispiele** 10
- **Was sich ändert:** **ein Vault Dial je Spin garantiert.** Der Kernmodifikator ist damit
  nicht mehr Zufall, sondern Taktgeber.
- **Unterschied:** die Runde folgt der Hausregel *häufiger → besser → garantiert jeden Spin*.

Die Namen sind über die Bonusrunden hinweg als Ortsfolge angelegt: bigwinboard beschreibt die
Runden als Fortschritt durch verschiedene Tresorräume, darunter „einer voller Gold" und „einer
leer bis auf den schreckhaften Wachmann" [BELEGT]. Jede Runde hat also einen eigenen Schauplatz
— genau das Muster aus `art/_evidence/zustand-hacksaw-live.md`, wonach der Hintergrund pro
Bonusrunde frei ist.

## Paytable

Nur grob belegt. bigwinboard nennt keine Einzelwerte je Symbol, sondern Spannen [BELEGT]:

| Klasse | Symbole | 5 gleiche |
|---|---|---|
| Niedrig (Royals) | 10, J, Q, K, A | **1×** Einsatz |
| Hoch (Premium) | Ringe, Ohrringe, Diamantbeutel, Geldscheine, Geldsäcke | **2× bis 5×** Einsatz |

**Reihenfolge der Wertigkeit** innerhalb der Premiums ist unbekannt; die Aufzählung der Quelle
(Ringe → Ohrringe → Diamantbeutel → Geldscheine → Geldsäcke) legt eine Steigerung von Schmuck
zu Bargeld nahe, ist aber nicht als Rangfolge ausgewiesen. [UNSICHER]

Werte für 3 und 4 gleiche: **unbekannt**.

**Was daran bemerkenswert ist:** 5 Premiums zahlen maximal 5× Einsatz. Der komplette Abstand
zwischen 5× und 10.000× wird von den Vault Dials überbrückt. Die Symbolwerte sind hier praktisch
Beiwerk — ein Muster, das für die eigene Mathematik direkt übernehmbar ist: **flache Paytable,
alle Höhe im Modifikator.**

## Thema und Welt

Zwei Katzen als Bankräuber: **Betty und Clyve** — ein Wortspiel auf Bonnie und Clyde [BELEGT].
bigwinboard beschreibt die Haltung als „a swinging, 30s, devil may care attitude" — also
Prohibitions- bzw. Depressionszeit-Amerika, Gangsterromantik, nicht Realismus.

**Orte:** Banken und Tresorräume. Die Bonusrunden spielen in verschiedenen Vault-Räumen —
einer voller Gold, einer leer bis auf einen schreckhaften Wachmann.

**Figuren:** Betty und Clyve (Katzen), ein Wachmann.

**Objekte** aus der Paytable: Ringe, Ohrringe, Diamantbeutel, Geldbündel, Geldsäcke, Tresore,
Tresorscheiben (die Dials selbst sind wörtlich Zahlenschlösser).

## Visuell — soweit aus Bildern erkennbar

> **Achtung: dieser Abschnitt beruht auf Textbeschreibungen einer Reviewseite, nicht auf
> Screenshots und nicht auf dem laufenden Spiel.** Es liegen für diesen Titel keine eigenen
> Aufnahmen vor. Alles hier ist [UNSICHER] bis zur Live-Analyse.

Belegbar ist nur die Themenrichtung: anthropomorphe Katzen, 30er-Jahre-Gangsterstoff,
„naughty cats on the run from the law" [BELEGT bigwinboard].

Nicht belegt und deshalb **nicht** hier behauptet: Medium, Linienführung, Schattierungsart,
Palette, Textur, Lichtführung, ob ein Rahmen existiert, ob das Walzenfeld hell oder dunkel ist,
Logo-Behandlung.

Was sich aus dem Hausmuster **erwarten** ließe (ausdrücklich Hypothese, nicht Befund):
Nach `art/_evidence/hacksaw-live.md` §1 sind Buy-Menü und HUD bei Hacksaw über alle Titel
identisch — weiße Karte, schwarze Systemschrift, grüner BUY-Balken, dunkle HUD-Leiste mit
weißem Kreis-Spin-Button. Dass Cash Crooks davon abweicht, wäre die Überraschung, nicht die
Regel. Ebenso zu erwarten: eine Intro-Karte je Feature aus einem Material der Welt
(hier plausibel: Tresortür, Steckbrief, Geldschein) statt einer neutralen Systemkarte.

## QUELLEN

- `https://www.bigwinboard.com/cash-crooks-hacksaw-gaming-slot-review/` — Raster, Linien, alle
  vier RTP-Stufen, Volatilität, Max Win, Trefferquote 45,89 %, Einsatzspanne, alle vier
  Kaufpreise, Symbolklassen und deren Auszahlungsspannen, Wild-Abwesenheit, Thema, Figurennamen
- `references/games/_catalog/hacksaw.md` §4 — Mechanikbeschreibung Vault Dials, Bonusrundennamen
  und Trigger, gameid 1834
- `references/games/_catalog/hacksaw.md` §1, §2 — Einordnung in das Drei-Stufen- und
  Vier-Plätze-Schema
- `references/art/_evidence/hacksaw-live.md` — Hausregeln zu Bedien-Assets, nur als Erwartung
  herangezogen, nicht als Befund für diesen Titel

## OFFEN — was nur im laufenden Spiel zu klären ist

Demo: `https://static-live.hacksawgaming.com/launcher/static-launcher.html?gameid=1834&channel=desktop&language=en&partner=bigwinboard&mode=demo&token=123`

**Zuerst zu klären, weil es die Datenlage schließt**
1. **Wie viele Zeilen hat das Raster?** Die einzige harte Lücke im Steckbrief. 14 Linien auf
   5 Walzen deutet nach Hausstandard (`_catalog/hacksaw.md` §3) auf 5×4 — im Spiel abzählen.
2. **Vollständige Paytable** aus dem Infoscreen: alle Symbole mit 3/4/5-Werten und die
   tatsächliche Rangfolge der fünf Premiums.
3. **Stimmt „keine Wilds"?** Im Infoscreen gegenprüfen. Ein Linienslot ohne Wild wäre für
   Hacksaw eine Besonderheit, die dokumentiert gehört.

**Visuelle Grundaufnahme — nichts davon ist bisher belegt**
4. Medium und Linie: Cartoon mit dunkler Kontur, oder Keyline-Trennung wie bei Paperclip?
   Halbton oder glatter Verlauf?
5. Palette zählen: wie viele Farben trägt die Szene wirklich? Hex-Werte der drei bis fünf
   Hauptfarben abgreifen.
6. **Ein Schattenton für die ganze Szene** (Signal 1 aus `kohaesion.md`) — prüfen, ob die
   Schatten unter Symbolen, Rahmen und HUD dieselbe Farbe haben.
7. Rahmen: vorhanden oder nicht? Wenn ja, welches Bauteil der Welt ist er (Tresortür?
   Bankschalter?). Bricht das Logo die obere Kante wie bei Wanted und Cash Quest?
8. Walzenfeld hell oder dunkel, und über welche Dimension setzt es sich vom Hintergrund ab —
   Wert, Sättigung oder Textur? (Regel aus `hacksaw-live.md` §6.2)
9. Logo-Behandlung: Type, Kontur, ob dieselbe Type bei den Kartenwerten oder der Gewinnzahl
   wiederkehrt.

**Zustandsvergleich — der eigentliche Ertrag für den Kunden**
10. Basisspiel gegen alle drei Bonusrunden aufnehmen. Laut `zustand-hacksaw-live.md` sind nur
    Logo, Typografie und Symbolvokabular konstant; Hintergrund, Rahmen und Walzenfeld dürfen
    pro Runde wechseln. Cash Crooks ist dafür ein **besonders guter Prüffall**, weil die Quelle
    bereits verschiedene Tresorräume je Runde nennt. Zu klären: hat jede Runde eine eigene
    Leitfarbe, und wird sie vom Kaufmenü-Emblem über das Übergangsbild bis in den
    Spielhintergrund durchgezogen?
11. Vault Dial in Aktion filmen: Wie wird die Scheibe dargestellt? Dreht sie im Symbol oder in
    einem Overlay? Wie lange dauert der Vorgang, und wie wird zwischen additiv und multiplikativ
    optisch unterschieden — Farbe, Form, Rahmen?
12. Wie werden mehrere gleichzeitige Dials aufgelöst — nacheinander oder zugleich? Das ist die
    Frage, an der die Choreografie der ganzen Mechanik hängt.
13. Gamble-Rad in Grab'n Go: eigenes Vollbild oder Overlay? Bleibt das Walzenfeld sichtbar?
14. Kaufmenü aufnehmen und gegen Wanted / Cash Quest halten — hält die Behauptung „über alle
    Titel identisch" auch bei einem Titel von 2026, oder hat Hacksaw das Bauteil inzwischen
    überarbeitet? Bisher ist sie nur an zwei Titeln geprüft.
