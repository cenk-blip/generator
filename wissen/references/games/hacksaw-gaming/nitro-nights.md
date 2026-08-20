# Nitro Nights — Hacksaw Gaming, 2026-06-23

## Steckbrief

| Feld | Wert | Beleg |
|---|---|---|
| Raster | **5×4** | [BELEGT] bigwinboard |
| Auszahlungsmodell | 14 Gewinnlinien | [BELEGT] bigwinboard |
| RTP | 96,31 % / 94,34 % / 92,22 % / 86,26 % | [BELEGT] bigwinboard |
| Volatilität | hoch, 4/5 | [BELEGT] bigwinboard |
| Max Win | 15.000× | [BELEGT] bigwinboard |
| Trefferquote | **26,78 %** | [BELEGT] bigwinboard |
| Einsatzspanne | 0,10 bis 50 | [BELEGT] bigwinboard |
| gameid | **2328** | [BELEGT] bigwinboard-iframe |

**Bonuskauf-Preise** [BELEGT] bigwinboard

| Name | Preis | Was er kauft |
|---|---|---|
| BonusHunt FeatureSpins | 5× | erhöhte Scatter-Dichte |
| Road Rage FeatureSpins | 50× | Kernmodifikator garantiert, keine Freispiele |
| Seoul | 90× | Bonusrunde 1 |
| Tokyo | 200× | Bonusrunde 2 |

*Fukushima* (Hidden Epic) fehlt im Menü — Hausregel.

## Mechanik

Basisspiel: 5×4, 14 feste Gewinnlinien.

**Der eine Kniff — Burnout Mode.** Nitro-Symbole vergeben **5 bis 10 Nudges**. Ein Nudge
schiebt das gesamte Walzenfeld um eine Position nach unten. Wilds und Multiplikatorsymbole
**bleiben dabei kleben**, während die übrigen Symbole durchlaufen. Es entsteht also mit jedem
Nudge ein neues Board, aber die guten Teile des alten bleiben liegen.

Multiplikatoren liegen bei ×2 bis ×5 [BELEGT] — auffällig niedrig für Hacksaw, wo ×2 bis ×200
der Normalfall ist. Die Höhe kommt hier nicht aus dem Einzelwert, sondern aus der **Anzahl der
Wiederholungen**: 10 Nudges bedeuten zehn Auswertungen desselben Sticky-Stapels.

**Warum das mechanisch interessant ist.** Die üblichen Sammelmechaniken (`_catalog/hacksaw.md`
§8 „Sammler-Leiste über mehrere Spins") sammeln über *Spins* — hier wird innerhalb **eines**
Spins gesammelt, indem das Feld unter den klebenden Symbolen hindurchgezogen wird. Das erzeugt
eine lange, ununterbrochene Spannungskurve ohne Spinbutton-Unterbrechung. Für die
Choreografie ist das der interessanteste Punkt des Titels: ein einzelnes Spinergebnis dauert
plötzlich zehnmal so lange, und der Spieler drückt in dieser Zeit nichts.

**Wild:** existiert und zahlt selbst — 5 gleiche Wilds bringen **5× Einsatz** [BELEGT], also
denselben Wert wie das beste Premium.

**Scatter:** Drei-Stufen-Leiter 3/4/5.

## Bonusrunden

Drei Runden, benannt nach **Städten**. `_catalog/hacksaw.md` §12 nennt das „die einfachste
denkbare Namensmatrix" — für einen Themengenerator direkt übertragbar: Bonusstufe = Ort.

### 1. Seoul — 3 Scatter
- **Kaufpreis** 90×
- **Freispiele** **8** [BELEGT]
- **Was sich ändert:** Nitro-Symbole treten häufiger auf, Nudges laufen durch die Runde.
- **Unterschied:** Einstiegsstufe, keine globale Zutat.

### 2. Tokyo — 4 Scatter
- **Kaufpreis** 200×
- **Freispiele** **8** [BELEGT]
- **Was sich ändert:** ein **globaler Multiplikator ab ×2** liegt über der ganzen Runde. Ein
  Epic-Nitro-Symbol erhöht ihn **je Nudge um +1**.
- **Unterschied:** hier koppelt Hacksaw die beiden Systeme aneinander — der Nudge, der bisher
  nur neue Boards erzeugte, füttert jetzt zusätzlich einen Zähler, der über die gesamte Runde
  wirkt. Das ist die eigentliche Steigerung, nicht die Freispielzahl (die bleibt bei 8).

### 3. Fukushima — 5 Scatter (Hidden Epic)
- **Kaufpreis** nicht im Menü
- **Freispiele** **ein einziger Spin** [BELEGT]
- **Was sich ändert:** Nitro-Symbol garantiert, **10 bis 20 Nudges**, kein Speicherlimit für
  klebende Werte.
- **Unterschied:** die radikalste Form der dritten Stufe im ganzen Hacksaw-Bestand. Statt mehr
  Spins gibt es **weniger** — einen — dafür wird die Nudge-Kette verdoppelt. Ein Spin, der
  minutenlang laufen kann. Für die Präsentation ist das ein Sonderfall: es gibt keinen
  Spinzähler, der herunterläuft, sondern nur einen Nudge-Zähler.

**Merkposten für den Bau eigener Spiele.** Die drei Runden steigern sich nicht über
Freispielzahlen (8 / 8 / 1), sondern über **Struktur**: mehr Trigger → globaler Zähler →
verlängerte Kette. Wer Bonusrunden nur über „mehr Spins" staffelt, verschenkt genau das.

## Paytable

[BELEGT] bigwinboard, allerdings nur als Spannen:

| Klasse | Symbole | 5 gleiche |
|---|---|---|
| Niedrig | **Startnummern 1, 6, 8, 12, 43** | 1× Einsatz |
| Hoch | fünf Auto-Motive | 2× bis 5× Einsatz |
| Wild | — | 5× Einsatz |

Die niedrigen Symbole sind **keine Spielkartenwerte**, sondern Rennwagen-Startnummern. Das ist
für den Kunden der wichtigste Einzelbefund dieses Abschnitts: Hacksaw ersetzt die Royals hier
durch Zahlen aus der Welt des Themas, ohne die Wertstruktur zu ändern (weiterhin fünf
Niedrigsymbole zu je 1×). **Ein Themengenerator kann genau an dieser Stelle ansetzen** — die
Royals sind der billigste Ort, an dem ein Set thematisch werden kann, weil ihre Werte fixiert
sind und nur die Bildmarke wechselt.

Werte für 3 und 4 gleiche: unbekannt. Rangfolge der fünf Auto-Symbole: unbekannt.

## Thema und Welt

Straßenrennen bei Nacht in Ostasien. bigwinboard nennt ausdrücklich **„Fast and Furious: Tokyo
Drift"** als Bezug [BELEGT].

**Orte:** Basisspiel plus **drei asiatische Rennorte** — Seoul, Tokyo, Fukushima. Jede
Bonusrunde ist ein eigener Schauplatz.

**Objekte:** Autos (fünf verschiedene als Premiumsymbole), Startnummern, Nitro-Kanister,
Stadtsilhouetten.

**Figuren:** keine benannt.

## Visuell — soweit aus Bildern erkennbar

> **Achtung: aus der Textbeschreibung einer Reviewseite, nicht aus Screenshots und nicht aus
> dem laufenden Spiel.** Eigene Aufnahmen liegen nicht vor.

Belegt [BELEGT bigwinboard]:
- **Palette:** „neon paint" auf **Schwarz, Weiß und Grautönen**. Also eine entsättigte,
  achromatische Grundfläche mit gesättigten Neonakzenten darauf — eine sehr kleine Palette im
  Sinne von `kohaesion.md`, weil alles Nichtbunte zusammenfällt und nur die Neonfarben zählen.
- **Hintergrund:** Stadtsilhouetten, **animierte Hintergründe**, driftende Autos. Der
  Hintergrund ist also bewegt, nicht statisch.
- **Ortswechsel:** Basisspiel plus drei Rennorte — das heißt vier Hintergrundzustände.

Nicht belegt: Medium (gerendert oder illustriert), Konturbehandlung, Schattierungsart, Textur,
ob ein Rahmen existiert, Helligkeit des Walzenfelds, Logo-Behandlung. Hex-Werte fehlen.

**Warum dieser Titel für die Live-Analyse besonders lohnt:** Ein Neon-auf-Achromatisch-Schema
ist der billigste Weg zu sichtbarer Kohäsion — die unbunte Grundfläche kann nicht mit sich
selbst in Konflikt geraten, und jede Neonfarbe ist automatisch ein Akzent. Wenn sich das im
Spiel bestätigt, ist es ein direkt kopierbares Palettenrezept.

## QUELLEN

- `https://www.bigwinboard.com/nitro-nights-hacksaw-gaming-slot-review/` — Raster 5×4, 14
  Linien, vier RTP-Stufen, Volatilität, Max Win, Trefferquote 26,78 %, Einsatzspanne, alle vier
  Kaufpreise, Symbolklassen und Werte, Wildwert, Freispielzahlen 8 / 8 / 1, Palette
  „neon paint / black, whites, greys", Tokyo-Drift-Bezug, animierte Hintergründe
- `references/games/_catalog/hacksaw.md` §12 — Mechanikbeschreibung Burnout Mode, Nudge-Zahlen
  5–10 und 10–20, Multiplikatorspanne ×2–×5, globaler Multiplikator in Tokyo, gameid 2328
- `references/games/_catalog/hacksaw.md` §1, §2, §8 — Einordnung Drei-Stufen-Schema,
  Kaufmenü-Plätze, Sammler-Bausteine

## OFFEN — was nur im laufenden Spiel zu klären ist

Demo: `https://static-live.hacksawgaming.com/launcher/static-launcher.html?gameid=2328&channel=desktop&language=en&partner=bigwinboard&mode=demo&token=123`

**Die Choreografie des Nudge — der eigentliche Grund, diesen Titel zu spielen**
1. **Wie lange dauert ein Nudge?** Zeit pro Nudge messen (per PTS, nicht per Frame — siehe
   Memory-Notiz zum VFR-Korpus). Bei 10 bis 20 Nudges in Fukushima entscheidet diese eine Zahl
   über die gesamte Rundenlänge.
2. Beschleunigt die Kette? Ein gut gebautes Nudge-Feature wird nach hinten schneller. Prüfen,
   ob Nudge 1 und Nudge 10 gleich lang sind.
3. Bewegt sich das Feld **kontinuierlich** oder in harten Sprüngen? Gibt es ein Easing?
4. Wie werden klebende Wilds während der Bewegung dargestellt — bleiben sie visuell stehen,
   während alles andere wandert? Bekommen sie eine Zusatzmarkierung (Rahmen, Glühen)?
5. Was passiert am unteren Rand mit den herausgeschobenen Symbolen?

**Visuelle Grundaufnahme**
6. Medium und Kontur: dunkle Outline oder Keyline-Trennung? Neon impliziert oft Eigenleuchten —
   prüfen, ob Symbole ein Glow-Element haben und ob das auch im HUD auftaucht.
7. **Ein Schattenton für die ganze Szene** (Signal 1 aus `kohaesion.md`) — bei Neonpaletten
   besonders leicht zu verletzen, weil farbige Lichtquellen zu farbigen Schatten verleiten.
   Direkt prüfen.
8. Palette in Hex abgreifen: wie viele Neontöne wirklich? Zwei, drei, fünf?
9. Rahmen vorhanden? Wenn ja, welches Bauteil (Leitplanke, Reifen, Chassis)?
10. Walzenfeld: dunkel wie bei Wanted/Cash Quest, oder hell wie bei Harvest Wilds? Über welche
    Dimension setzt es sich ab?
11. Logo: Type, Kontur, kehrt sie bei den Startnummern oder der Gewinnzahl wieder?

**Zustandsvergleich — hier ist der Titel ein Musterfall**
12. **Vier Hintergrundzustände aufnehmen:** Basisspiel, Seoul, Tokyo, Fukushima. Laut
    `zustand-hacksaw-live.md` hat jede Bonusrunde eine eigene Farbe, die vom Emblem über das
    Übergangsbild bis in den Spielhintergrund durchgezogen wird. Nitro Nights ist mit drei
    benannten Städten der sauberste Prüffall im ganzen Katalog. Zu klären: **welche Farbe
    gehört zu welcher Stadt**, und wird sie im Kaufmenü-Emblem, im Übergangsbild und im
    Hintergrund tatsächlich dieselbe sein?
13. Ändern sich Rahmen und Walzenfeld je Stadt mit, oder nur der Hintergrund?
14. Bleiben die Symbole über alle vier Zustände identisch?

**Mechanik gegenprüfen**
15. Volle Paytable aus dem Infoscreen (3/4/5-Werte, Rangfolge der fünf Autos).
16. Fukushima kaufen ist nicht möglich (kein Menüpunkt) — über BonusHunt jagen oder über
    wiederholte Käufe von Tokyo prüfen, ob ein Aufstieg möglich ist.
17. Zählt der globale Multiplikator in Tokyo sichtbar außerhalb des Felds mit? Wo liegt die
    Anzeige, und wie ist sie gestaltet — thematisiert oder neutral?
