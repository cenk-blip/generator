# Lazy Pirate — Paperclip Gaming, 2026-03-23

Stake-exklusiv, Stake Engine. Dritter Titel der **Lazy-Reihe**
(Lazy Viking 01/26, Lazy Pirate 03/26, Lazy Knight 05/26, Lazy Thief 08/26).

## Steckbrief

| Feld | Wert | Beleg |
|---|---|---|
| Raster | 6×5 | `[BELEGT]` bonustiime, slotcatalog |
| Auszahlung | 19 feste Gewinnlinien | `[UNSICHER]` — slotcatalog führt „19 Betways"; bonustiime schreibt nur „multiple ways to win" |
| RTP | 96,01 % | `[BELEGT]` bonustiime |
| Volatilität | hoch | `[BELEGT]` bonustiime |
| Max Win | 10.000× | `[BELEGT]` bonustiime |
| Trefferquote | unbekannt | |
| Einsatzspanne | 0,10 – 1.000 | `[BELEGT]` bonustiime |
| Demo | `stake.com/casino/games/paperclip-lazy-pirate` | `[BELEGT]` |

Familie B — feste Gewinnlinien auf kleinem Raster (`_catalog/paperclip.md` §1.4).

### Kaufmenü `[BELEGT]` bonustiime

| Position | Preis |
|---|---|
| Pirate Bonus | **125×** |
| Lazy Bonus | 300× |

**Nur zwei Plätze — und 125× statt 100×.** Beides weicht vom Hausstandard ab. Die
Extra-Chance-Seitenwette (3×) und die Super Chance (6×), die in fast jedem Paperclip-Titel
stehen, fehlen hier laut bonustiime. `[UNSICHER]`, ob die Quelle unvollständig ist.

125× ist der einzige krumme Preis im ganzen Paperclip-Katalog
(`_catalog/paperclip.md` §22 hält das ausdrücklich fest).

## Mechanik

**Der eine Kniff: das Symbol schießt.**

Ein **Kanonen-Symbol feuert nach oben**, sobald es landet, und erzeugt **über sich** Wilds.
Deren Multiplikator leitet sich aus dem Kanonenwert ab, Spanne **×2 bis ×10**.
`[BELEGT]` bonustiime.

Der Unterschied zu einem expandierenden Wild: das expandierende Wild füllt seine **eigene**
Walze in beide Richtungen. Die Kanone füllt **nur nach oben**, ab ihrer eigenen Position.
Damit hängt der Ertrag davon ab, **wo auf der Walze** die Kanone landet — unten viel, oben
wenig. Das ist dieselbe Familie räumlicher Auswertung wie Hacksaws 2×2-Cursed-Cluster, nur
eindimensional.

Für den Spieler heißt das: die Position auf der Walze ist ablesbar und bewertbar, bevor die
Wirkung eintritt. Das erzeugt einen Moment der Erwartung, den ein normales Wild nicht hat.

Für den Nachbau: sehr billig. Ein Symbol, eine Richtung, ein Multiplikator. Kein neues Layout,
keine Zusatzfläche, keine Zustandsebene.

**Gamble-Funktion** vorhanden — Gewinn verdoppeln oder vervierfachen. `[BELEGT]` bonustiime.
Das ist im Paperclip-Portfolio selten (`_catalog/paperclip.md` §22: „eine der wenigen im
Portfolio") und bei Hacksaw und Nolimit gar nicht vorhanden.

## Bonusrunden

**Nur zwei** — statt der sonst dreistufigen Paperclip-Leiter.

### Pirate Bonus — 3 Bonussymbole, Kauf 125×
Freispiele mit **erhöhter Kanonenchance**. Weitere Bonussymbole verlängern die Runde
(Retrigger). `[BELEGT]` bonustiime. Spinzahl **unbekannt**.

### Lazy Bonus — 4 Bonussymbole, Kauf 300×
Walzen, die einmal von einer Kanone aktiviert wurden, **garantieren danach auf jedem Spin ein
Kanonensymbol**. `[BELEGT]` bonustiime.

Das ist die Lazy-Reihen-Signatur: die dritte (hier zweite) Stufe heißt immer *Lazy Bonus* und
arbeitet immer mit **aktivierten Walzen als persistentem Zustand** (`_catalog/paperclip.md`
§1.4-Reihen-Tabelle). *Lazy Viking* macht dasselbe mit Zählern und aktiven Walzen.

Der Unterschied zu Runde 1 ist damit dieselbe Achse wie überall bei Paperclip: Runde 1 macht
das Kernsymbol **häufiger**, Runde 2 macht seinen Effekt **persistent**.

## Paytable

**Unbekannt.** bonustiime nennt nur die Multiplikatorspanne der Kanonen-Wilds (×2 bis ×10).
Reguläre Symbolwerte sind nicht dokumentiert.

Wild ersetzt alles außer dem Bonussymbol. `[BELEGT]` bonustiime.

## Thema und Welt

Piraten, tropische Insel, Komödie. Der „lazy" Held der Reihe ist hier ein Pirat, der sich nicht
anstrengt — die Kanone macht die Arbeit.

`_catalog/paperclip.md` §22 hält fest: **direkter Reskin von Lazy Viking.** Dasselbe Raster,
dieselbe Linienzahl, dieselbe RTP (96,01 %), derselbe Max Win (10.000×), dieselbe
Zwei-Stufen-Struktur mit *Lazy Bonus* an letzter Stelle. Nur das Kernsymbol wechselt: beim
Wikinger ein Multiplikator-Wild, beim Piraten eine Kanone.

**Das ist der wichtigste Befund für den Kunden.** Zwei Monate Abstand, ein Kunstpaket
ausgetauscht, ein Symbolverhalten geändert, fertig ist der zweite Titel. Die Lazy-Reihe hat
vier Einträge in acht Monaten. Wenn der Kunde „neues Thema, Richtung X" sagen will und sofort
ein Paket bekommen möchte, ist das genau die Struktur, die er braucht — eine benannte Reihe
mit festem Gerüst und tauschbarem Kernsymbol.

Objekte: Kanone, Schiff, Insel, Schatz. Ort: sonnige Inselwelt.

## Visuell — soweit aus Bildern erkennbar

**Quelle: Beschreibungstext von bonustiime, nicht aus dem laufenden Spiel.**

- **Medium** `[BELEGT]` **Cartoon.** Ausdrücklich „cartoon-style", „bright, colourful",
  „humorous animations", „lively, tropical atmosphere".
- **Palette** hell und bunt, tropisch. Keine Hex-Werte. `[BELEGT]` nur qualitativ.
- **Figuren** charaktergetrieben („playful character-driven aesthetics"). `[BELEGT]`
- **Verhältnis zu Lazy Viking** ausdrücklich als optisch verwandt beschrieben. `[BELEGT]`
- **Rahmen, Walzenfeld, Logo, Textur, Linie** unbekannt.

Wichtig für die Kohäsionsarbeit: ein **helles, buntes** Cartoon-Spiel bei Paperclip ist der
Gegenpol zu *CTRL ALT DELETE* (Neon auf Schwarz) und *King of Gods* (Gold auf Dunkel).
Zusammen mit *Motor Ways* (matte Primärfarben, entsättigter Hintergrund) sind das vier
verschiedene Register in einem Haus — dasselbe Bild wie bei Hacksaw
(`hacksaw-live.md` §5 und §6).

## QUELLEN

- bonustiime.com/slots/all-slots/lazy-pirate/ — Raster, RTP, Volatilität, Max Win,
  Einsatzspanne, beide Bonusrunden, beide Kaufpreise, Kanonenmechanik mit ×2–×10,
  Gamble-Funktion, Stilbeschreibung
- `references/games/_catalog/paperclip.md` §22, §1.4 — Reskin-Verhältnis zu Lazy Viking,
  Lazy-Reihen-Tabelle, Hinweis auf den krummen Preis 125×
- `references/art/_evidence/paperclip-motorways.md` — Prüfrahmen

## OFFEN — was nur im laufenden Spiel zu klären ist

1. **Direktvergleich Lazy Pirate gegen Lazy Viking.** Zwei Monate Abstand, erklärter Reskin.
   Was genau wurde ausgetauscht? Hintergrund, Symbole, Rahmen, Logo, HUD, Sound — Position für
   Position durchgehen. **Das ist die wertvollste Messung, die dieser Titel hergibt**, weil sie
   die Reskin-Kosten in Assets beziffert. Beide Demos sind über Stake erreichbar.
2. **Kanonen-Animation.** Schuss nach oben, Wilds erscheinen — wie lang, wie laut, wie wird der
   Multiplikator gezeigt? Die Mechanik lebt ganz von diesem einen Moment.
3. **Spielt die Position der Kanone auf der Walze sichtbar eine Rolle?** Zeigt das Spiel vorher
   an, wie viele Felder darüber liegen?
4. **Auszahlungsmodell klären.** slotcatalog sagt 19 Linien, bonustiime sagt „ways". Auf der
   In-Game-Infoseite eindeutig ablesbar.
5. **Fehlt die Extra Chance wirklich?** Kaufmenü aufrufen und die Plätze zählen. Wenn nur zwei
   Plätze existieren, ist das die einzige Ausnahme vom Paperclip-Hausstandard.
6. **Gamble-Funktion** — wie sieht sie aus, wo sitzt der Knopf? Sie ist im modernen Slotbau
   fast verschwunden; ihr Layout ist deshalb nicht selbstverständlich.
7. **Paytable** aus der In-Game-Infoseite.
8. **Reduktionsrezept prüfen** (`paperclip-motorways.md`): trägt es auch ein helles,
   buntes Cartoon-Spiel? Konkret: heller Keyline statt dunkler Kontur, zwei Tonwerte pro
   Objekt, texturfreier Hintergrund.
