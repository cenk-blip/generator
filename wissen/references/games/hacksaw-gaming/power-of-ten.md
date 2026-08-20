# Power of Ten — Hacksaw Gaming, 2026-04-16

`[UNSICHER]` beim Datum: eine Sekundärquelle nennt 2026-03-17. bigwinboard datiert 2026-04-16.

## Steckbrief

| Feld | Wert | Beleg |
|---|---|---|
| Raster | 5×5 | `[BELEGT]` bigwinboard |
| Auszahlung | 19 Gewinnlinien, links nach rechts | `[BELEGT]` bigwinboard |
| RTP | 96,23 % / 94,35 % / 92,19 % / 86,20 % | `[BELEGT]` bigwinboard |
| Volatilität | hoch, 5/5 | `[BELEGT]` bigwinboard |
| Max Win | 10.000× | `[BELEGT]` bigwinboard |
| Trefferquote | 25 % | `[BELEGT]` bigwinboard |
| Einsatzspanne | 0,10 – 100 | `[BELEGT]` bigwinboard |
| gameid | **2234** | `[BELEGT]` bigwinboard-iframe |

### Kaufmenü `[BELEGT]` bigwinboard

| Position | Preis |
|---|---|
| BonusHunt FeatureSpins | 3× |
| Deck of Fortune | 100× |
| Whopping Wheels | 200× |
| Deal the Wheels | 250× |
| High-Roller | 1.000× |

Fünf Plätze. *Deal the Wheels* bei 250× liegt **über** der zweiten Bonusrunde (200×) — ein
Einzelspin, der teurer ist als eine ganze Freispielrunde. Das kommt im Katalog selten vor
und ist ein Preissignal: der Einzelspin trägt hier mehr Erwartungswert als die Runde.

## Mechanik

**Der eine Kniff: feste Beträge statt Multiplikatoren.**

Nach einem Liniengewinn aktivieren sich **Power-Wheel-Symbole**. Sie zahlen keinen Faktor auf
den Gewinn, sondern einen **festen Betrag**: 10×, 100×, 1.000× oder direkt den Max Win.
Landen mehrere Räder gleichzeitig, werden ihre Beträge **addiert**. `[BELEGT]` bigwinboard.

Das ist im Hacksaw-Bestand die Ausnahme. Überall sonst multipliziert ein Sonderobjekt einen
bestehenden Liniengewinn — hier zahlt es unabhängig davon aus. Die Folgen:

- Der Liniengewinn ist nur noch **Auslöser**, nicht Bemessungsgrundlage. Ein 3-Symbol-Treffer
  auf der billigsten Linie kann 1.000× auszahlen.
- Die Auszahlungsverteilung ist **diskret**, nicht kontinuierlich. Es gibt genau vier
  Preisstufen und ihre Summen. Der Spieler lernt vier Zahlen statt einer Skala.
- Die Stufung 10 / 100 / 1.000 / Max Win ist eine reine Zehnerpotenzleiter — daher der Titel.

Für den Nachbau ist das der einfachste Multiplikator-Ersatz, den es gibt: keine Kettenrechnung,
keine Reihenfolgeabhängigkeit, kein globaler Zähler. Nur vier Werte und eine Summe.

Der Titel läuft zusätzlich als **Sweepstake-Fassung** in den US-Märkten
(`_catalog/hacksaw.md` §19) — die diskrete Preislogik passt zu Sweepstake-Regularien besser
als eine Multiplikatorkette.

## Bonusrunden

### Deck of Fortune — 3 Scatter, 10 Freispiele, Kauf 100×
Erhöhte Power-Wheel-Frequenz. `[BELEGT]` bigwinboard.

### Whopping Wheels — 4 Scatter, 3 Startspins, Kauf 200×
**Klebende Power Wheels.** Der Spinzähler startet bei 3 statt 10. `[BELEGT]` bigwinboard.
Das ist eine Hold-&-Win-Struktur im Freispielgewand: ein Rad, das kleben bleibt, setzt den
Zähler faktisch zurück. Der Unterschied zu Runde 1 ist grundsätzlich — dort zahlt jedes Rad
einmal und verschwindet, hier bleiben Räder liegen und summieren sich über die Runde.

### On the House (Hidden Epic) — 5 Scatter, 10 Freispiele, nicht kaufbar
**Ein Power Wheel pro Spin garantiert.** `[BELEGT]` bigwinboard.
Die dritte Stufe des Hausmusters: *häufiger → bleibt kleben → garantiert jeden Spin*.

### High-Roller FeatureSpins — nur kaufbar, 1.000×
`_catalog/hacksaw.md` nennt zusätzlich **Power-Arrow-Symbole**, die nur hier vorkommen.
`[UNSICHER]` — bigwinboard führt den Kaufpreis, aber die Mechanik dieser Runde nicht aus.

## Paytable

`[BELEGT]` bigwinboard, nur 5er-Werte.

| Rang | Symbol | 5 gleiche |
|---|---|---|
| Wild | Wild | 50× |
| Premium | Würfel, Chips, Karten, Kronen, Diamanten | 10× bis 50× |
| Low | Karo, Kreuz, Pik, Herz (Kartenfarben) | 3× |

Auffällig im Vergleich zu den anderen Hacksaw-Titeln dieser Gruppe: die Werte sind **deutlich
höher**. 50× für fünf Wilds, 10–50× für Premiums, 3× für Lows — gegen 1×/2–6×/10× bei
*Death Becomes You*. Das ist die logische Folge der Mechanik: weil die Power Wheels
**unabhängig** vom Liniengewinn auszahlen, muss die Paytable selbst mehr tragen. Bei einer
Multiplikatormechanik darf sie klein bleiben, hier nicht.

**Das ist die verwertbare Kalibrierungsregel**: Paytable-Höhe und Multiplikatortyp hängen
zusammen. Multiplikativ → Paytable klein. Additiv/fest → Paytable groß.

## Thema und Welt

Casino und Kartentisch, gehobene Ausstattung. Kein Punk, kein Neon. `[BELEGT]` bigwinboard
beschreibt „glamour, finesse and grace", „dim light and dark chic interiors".

Objekte: Würfel, Jetons, Spielkarten, Kronen, Diamanten, Roulette-artige Räder. Ort: ein
gedämpft beleuchteter Salon. Die Bonusnamen bestätigen es: *Deck of Fortune*, *Deal the
Wheels*, *On the House*, *High-Roller* — alles Croupier- und Spielervokabular.

Bemerkenswert: der Slot thematisiert **das Casino selbst**. Das ist ein Sonderfall, weil
Symbolvokabular und Thema zusammenfallen — Karten und Chips sind ohnehin die üblichen
Low-Symbole. Für einen Themengenerator ist das die Gratislösung: bei Casino-Thema entfällt
die Suche nach passenden Lows.

## Visuell — soweit aus Bildern erkennbar

**Quelle: Review-Text von bigwinboard, nicht aus dem laufenden Spiel.**

- **Register** `[BELEGT]` bigwinboard stellt es ausdrücklich **gegen** Hacksaws übliches
  Punk-und-Neon-Register. Das Haus kann also auch zurückgenommen — ein Beleg mehr für den
  Befund aus `hacksaw-live.md` §5, dass „Hacksaw-Stil" keine Kategorie ist.
- **Licht** gedämpft, dunkle Innenräume. `[BELEGT]`
- **Palette** `[UNSICHER]` — aus dem Text nicht zu rekonstruieren. Bei „dark chic" wahrscheinlich
  Tiefschwarz, Gold, ein gesättigter Akzent. Nicht gemessen.
- **Medium, Linie, Textur, Rahmen, Walzenfeld, Logo** unbekannt.
- **Zusatzflächen** Die Power Wheels sind Symbole **auf** dem Raster, keine Randfläche —
  anders als die Kammern bei *Dead by Noon*. `[BELEGT]` bigwinboard.

## QUELLEN

- bigwinboard.com/power-of-ten-hacksaw-gaming-slot-review/ — alle Zahlen, Bonusrunden,
  Kaufpreise, Paytable, Themen- und Lichtbeschreibung
- `references/games/_catalog/hacksaw.md` §19 — gameid 2234, Datumskonflikt, Power-Arrow-Hinweis,
  Sweepstake-Fassung

## OFFEN — was nur im laufenden Spiel zu klären ist

1. **Wie sieht ein Power Wheel aus, das 10× zahlt, gegen eines, das Max Win zahlt?** Vier
   Preisstufen brauchen vier unterscheidbare Zustände desselben Objekts. Farbe? Größe?
   Materialwechsel? Das ist die zentrale Asset-Frage des Titels.
2. **Wie wird die Addition mehrerer Räder gezeigt?** Fliegen die Beträge zusammen? Läuft ein
   Zähler hoch? Dauer messen.
3. **Palette und Licht messen.** „Dark chic" ist keine Anweisung. Hex-Werte aus Screenshot.
4. **Kohäsionsprüfung nach `kohaesion.md`:** trägt ein Casino-Thema, dessen Symbole ohnehin
   glänzende Objekte sind, einen einheitlichen Schattenton? Oder zerfällt es in Einzelglanz?
   Das ist der härteste Testfall im Bestand für das Schattenton-Signal.
5. **Farbdramaturgie der drei Bonusrunden** nach `zustand-hacksaw-live.md`.
6. **High-Roller FeatureSpins** — Mechanik komplett unbekannt. Power-Arrow-Symbole prüfen.
7. **Rahmen vorhanden oder nicht?** Bei einem Interieur-Thema wäre ein Rahmen als Möbelstück
   naheliegend (Spieltischkante, Wandöffnung) — prüfen, ob Hacksaw das so löst.
