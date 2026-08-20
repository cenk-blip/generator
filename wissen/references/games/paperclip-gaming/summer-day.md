# Summer Day — Paperclip Gaming, 2026-03-16

## Steckbrief

| Feld | Wert | Beleg |
|---|---|---|
| Raster | **5×5** | [BELEGT] bonustiime + slotcatalog |
| Auszahlungsmodell | **19** — slotcatalog führt sie als **feste Gewinnlinien**, bonustiime als „ways to win" | [UNSICHER], siehe unten |
| RTP | **96,01 %** | [BELEGT] |
| Volatilität | hoch | [BELEGT] beide Quellen einig |
| Max Win | 10.000× | [BELEGT] |
| Trefferquote | **unbekannt** | — |
| Einsatzspanne | 0,10 bis 1.000 | [BELEGT] bonustiime |
| Demo | `stake.com/casino/games/paperclip-summer-day` | [UNSICHER] |

**Zum Auszahlungsmodell.** Dieselbe Unschärfe wie bei Lazy Knight. `_catalog/paperclip.md` §0
weist nach, dass SlotCatalogs Feld „Betways" bei Paperclip **feste Gewinnlinien** meint (für
Solar Eclipse und Lazy Viking wörtlich belegt). 19 feste Linien ist die wahrscheinlichere
Angabe. Im Spiel zu klären.

**Bonuskauf-Preise** [BELEGT] bonustiime

| Name | Preis | Was er kauft |
|---|---|---|
| Extra Chance | ×3 | erhöhte Bonuschance |
| Twilight Bonus | **×125** | Bonusrunde 1: 10 Spins, Walzenzähler aktiv |
| Summer Bonus | **×300** | Bonusrunde 2: 10 Spins, Walzenzähler auf 1 von 3 |

Nur **drei** Kaufpunkte — deutlich weniger als bei Hex Bloom (sieben) oder Lazy Knight (fünf).
Der Preis ×125 ist zudem ein Ausreißer: Paperclips Einstiegsbonus kostet sonst durchgehend ×100
(`_catalog/paperclip.md`).

## Mechanik

Basisspiel: 5×5.

**Der eine Kniff — ein Zähler pro Walze, gefüllt im Basisspiel, wirksam im Bonus.**

**Builder-Symbole** landen auf dem Feld, **höchstens eines pro Walze**. Jedes erhöht den Zähler
**über seiner Walze** um 1. Dieser Zählerstand bestimmt später den **Multiplikator dieser
Walze** während der Freispiele [BELEGT].

**Warum das mechanisch interessant ist.** Die meisten Sammelmechaniken füllen **einen** Zähler.
Hier gibt es **fünf** — einen je Walze — und sie füllen sich unabhängig voneinander. Das
erzeugt vor dem Bonus einen **ungleichen Startzustand**: Walze 3 kann bei 4 stehen, Walze 1 bei
0. Der Spieler geht also nicht mit einem Wert in die Runde, sondern mit einem **Profil**.

Die Begrenzung „höchstens ein Builder pro Walze" ist der Teil, der das sauber hält: pro Spin
kann jeder Zähler um maximal 1 steigen, nie mehr. Der Aufbau ist damit langsam, gleichmäßig und
jederzeit überschaubar.

**Für den Kunden übertragbar:** Fünf kleine Zähler über den Walzen kosten **ein** wiederholtes
UI-Element und erzeugen räumliche Bedeutung auf einem Raster, das sonst gleichförmig wäre.
Verglichen mit Hex Bloom (ein Zähler, bestimmt die Rundenlänge) ist das die aufwendigere, aber
lesbarere Variante — man sieht auf einen Blick, **wo** man stark ist.

**Wild:** ersetzt alle Symbole außer den Bonussymbolen. **Fünf Wilds zahlen 20×** [BELEGT] —
ein sehr hoher Symbolwert, siehe Paytable.

**Scatter:** Bonussymbole, 3 für Twilight, 4 für Summer.

**Gamble-Funktion.** Nach einem Gewinn kann der Spieler ihn riskieren, indem er **Farbe oder
Symbol einer Karte** rät — richtige Farbe verdoppelt, richtiges Symbol vervierfacht [BELEGT].
Ein Kartengamble ist ein altes Automatenbauteil und bei modernen Titeln selten. Für die
Asset-Planung ist es ein separater Bildschirm mit eigenem Bildsystem.

## Bonusrunden

**Zwei** Runden, beide mit **10 Freispielen**, beide mit Retrigger über weitere Scatter [BELEGT].

### 1. Twilight Bonus — 3 Scatter
- **Kaufpreis** ×125
- **Freispiele** 10, Retrigger möglich
- **Was sich ändert:** Die Walzenzähler sind aktiv und wirken als Multiplikatoren.
- **Unterschied:** Die Runde startet mit dem Zählerstand, den der Spieler im Basisspiel
  erarbeitet hat.

### 2. Summer Bonus — 4 Scatter
- **Kaufpreis** ×300
- **Freispiele** 10, Retrigger möglich
- **Was sich ändert:** Die Zähler starten **auf 1 von 3** [BELEGT bonustiime] — also mit einem
  garantierten Grundstand statt bei null.
- **Unterschied:** wieder nur ein **Startwert**, kein neues Bauteil. Dasselbe Sparprinzip wie
  bei Lazy Knight (Zähler bei 1 gegen 3 gegen 6).

**Kein Hidden Epic, keine dritte Stufe.** Das ist bei Paperclip nicht ungewöhnlich —
`_catalog/paperclip.md` führt zahlreiche Titel mit nur ein oder zwei Runden.

**Merkposten.** Zwei Runden, die sich durch **eine Zahl** unterscheiden, plus ein Gamble-Screen.
Der gesamte Bonusumfang dieses Titels kostet an Assets: ein Übergangsbild, eventuell einen
zweiten Hintergrund, den Gamble-Screen. Das ist der Grund, warum Paperclip alle 7,9 Tage ein
Spiel ausliefert.

## Paytable

**Fast vollständig unbekannt.** Belegt ist ein einziger Wert:

| Symbol | 5 gleiche |
|---|---|
| **Wild** | **20×** Einsatz |

Alle übrigen Symbolwerte, die Symbolliste und die Rangfolge: **unbekannt.**

**Der eine belegte Wert ist trotzdem aussagekräftig.** 20× für fünf Wilds ist im Vergleich sehr
hoch — bei Hacksaw liegen die besten Symbolwerte bei 5× bis 10× (Chaos Crew 3: Premium 10×,
Fighter Pit: Wild 10×, Cash Crooks: Premium 5×). Ein Wild, das allein 20× zahlt, bedeutet, dass
die Paytable hier **steiler** ist und mehr Gewicht auf den Symbolen selbst liegt statt
ausschließlich auf Modifikatoren. Bei einer 10.000×-Decke (die niedrigste in dieser
Paperclip-Gruppe) ist das schlüssig.

## Thema und Welt

Ländlicher Sommer, ruhig und warm. bonustiime nennt ausdrücklich **Ghibli** als Bezug [BELEGT];
`_catalog/paperclip.md` §23 nennt zusätzlich Paperclips eigenen *Afternoon Nap* und Hacksaws
*Aiko and the Wind Spirit* als Verwandte.

**Ort:** Landschaft („countryside").
**Figuren:** Tiere.
**Objekte:** Essensmotive, Tiere, Landschaftselemente.

## Visuell — soweit aus Bildern erkennbar

> **Achtung: aus Textbeschreibungen einer Reviewseite, nicht aus Screenshots und nicht aus dem
> laufenden Spiel.** Eigene Aufnahmen liegen nicht vor.

Belegt [BELEGT bonustiime]:
- **Palette:** „pastel fantasy tones" — pastellig, also **entsättigt und hell**.
- **Formensprache:** „soft, rounded shapes" — weiche, **runde** Formen.
- **Grundhaltung:** „cosy, almost storybook feel", „warm and serene".
- **Bezug:** Ghibli-Landschaft mit Tieren und Essensmotiven.

**Warum `_catalog/paperclip.md` §23 diesen Titel für den Kunden hervorhebt:** *„Für den Kunden
interessant, weil hier eine weiche, entsättigte Palette gefahren wird."*

Das ist der Punkt. Zwei Befunde greifen ineinander:

1. **Runde Formen ohne scharfe Ecke** ist genau das, was an Motor Ways gemessen wurde
   (`paperclip-motorways.md` §2: „Alle Kanten sind großzügig verrundet. Es gibt im ganzen Bild
   keine scharfe Ecke."). **Zweiter Titel, gleiche Regel** — das spricht für Hausstil, nicht
   für Einzelfall.
2. **Eine entsättigte Palette ist der schwierigste Fall für Lesbarkeit.** Bei gesättigten
   Farben trennt die Farbe selbst; bei Pastell muss die Trennung über Wert und Kontur laufen.
   Wenn Paperclip das hinbekommt — und die Quelle bewertet es positiv —, dann liegt dort ein
   Rezept, das wir noch nicht haben.

**Die entscheidende Frage** ist damit: Wie sieht das **Walzenfeld** bei einer pastelligen Szene
aus? Bei Lazy Knight ist es belegt dunkel; bei Motor Ways gemessen dunkelanthrazit. Wenn Summer
Day ebenfalls ein dunkles Feld unter eine Pastellwelt legt, ist das die härteste Bestätigung
der Wertestruktur, die wir bekommen können — dunkles Feld **auch dann**, wenn alles andere hell
ist.

Nicht belegt: Konturbehandlung, Tonwerte pro Symbol, Hex-Werte, Textur, Rahmen ja/nein,
Helligkeit des Walzenfelds, Logo-Behandlung.

## QUELLEN

- `https://bonustiime.com/slots/all-slots/summer-day/` — Raster 5×5, 19, RTP 96,01 %,
  Volatilität hoch, Max Win, Einsatzspanne, Kaufpreise ×3 / ×125 / ×300, Builder-Mechanik
  (max. einer pro Walze, +1 auf den Walzenzähler), beide Bonusrunden mit je 10 Freispielen und
  Retrigger, Startzustand „1 von 3" im Summer Bonus, Wildverhalten und Wildwert 20×,
  Gamble-Funktion (Farbe verdoppelt, Symbol vervierfacht), komplette Optikbeschreibung
- `references/games/_catalog/paperclip.md` §23 — Kurzeintrag, Ghibli-/Afternoon-Nap-Verwandtschaft,
  Hinweis auf die weiche entsättigte Palette
- `references/games/_catalog/paperclip.md` §0 — Warnung zur SlotCatalog-Spalte „Betways"
- `references/art/_evidence/paperclip-motorways.md` §2 — eigene Messung: verrundete Formen,
  keine scharfe Ecke im ganzen Bild

## OFFEN — was nur im laufenden Spiel zu klären ist

Demo: `stake.com/casino/games/paperclip-summer-day`

**Die Pastellfrage — der Grund, ausgerechnet diesen Titel zu spielen**
1. **Wie ist das Walzenfeld gefärbt?** Dunkel wie bei Lazy Knight und Motor Ways, oder hell
   passend zur Pastellwelt? **Das ist die wichtigste Einzelmessung des Dossiers.** Ein dunkles
   Feld unter einer pastelligen Szene wäre der stärkste Beleg dafür, dass die Regel
   „Walzenfeld koppelt den Hintergrund ab" bei Paperclip ausnahmslos gilt.
2. **Wie werden Symbole in Pastell voneinander getrennt?** Motor Ways trennt über hellen Keyline
   plus weichen Schlagschatten auf sehr dunklem Grund. Bei entsättigten Symbolen ist das
   schwieriger. Zu prüfen: Wird die Kontur stärker? Wird der Schatten dunkler? Oder sind die
   Symbole **doch** gesättigter als die Szene?
3. **Sättigungsabstand messen.** Hintergrund, Walzenfeld und Symbole in Hex abgreifen und die
   Sättigungswerte vergleichen. Das ist die Zahl, die dieses Dossier liefern soll.
4. Tonwerte pro Symbol zählen (Motor Ways: zwei, matt, keine Speculars). Bei „soft, rounded
   shapes" ist die Erwartung, dass es hier genauso ist.
5. **Ein Schattenton für die ganze Szene** (Signal 1, `kohaesion.md`) — bei warmem, diffusem
   Sommerlicht der Fall, in dem ein Bildmodell am ehesten farbige Schatten produziert. Prüfen,
   ob Paperclip einen einzigen Ton durchhält.
6. Textur: hat die Landschaft Korn, Pinselstruktur, Papier? Motor Ways hat **keinerlei** Textur.
   Bei einem Ghibli-Bezug wäre eine Aquarell- oder Gouachestruktur naheliegend — wenn Paperclip
   darauf verzichtet, ist das eine bewusste Entscheidung und für uns wichtig.

**Die fünf Walzenzähler**
7. **Wo genau sitzen sie** — über den Walzen, im Rahmen, im Feld? Verdrängen sie Fläche?
8. Wie sind sie gestaltet — thematisiert (Blumen, Früchte, Tiere) oder neutrale Zahlen?
9. Wie wird das Erhöhen animiert, wenn ein Builder landet? Zeit per PTS messen.
10. **Wie sieht ein ungleiches Profil aus** (z. B. 4 / 0 / 2 / 0 / 5)? Ist auf einen Blick
    lesbar, welche Walze stark ist?
11. Wie wirkt der Multiplikator im Bonus — färbt sich die ganze Walze ein?

**Der Gamble-Screen**
12. **Vollständig aufnehmen.** Ein Kartengamble ist ein eigenes Bildsystem. Zu klären: Ist er
    thematisiert (Karten im Sommerstil) oder ein neutrales Standardbauteil? Wenn neutral, wäre
    das ein weiterer Beleg für die Zwei-Register-Regel (`hacksaw-live.md` §1) — diesmal bei
    einem anderen Studio, was sie deutlich stärker machen würde.
13. Wo taucht der Gamble-Zugang auf, und wie oft?

**Zustandsvergleich**
14. Drei Zustände aufnehmen: Basisspiel, Twilight Bonus, Summer Bonus. Der Name *Twilight*
    deutet auf einen Tageszeitwechsel — prüfen, ob der Hintergrund tatsächlich in die Dämmerung
    wechselt. Das wäre die billigste denkbare Bonuswelt: **derselbe Hintergrund, andere
    Beleuchtung.**
15. Wenn ja: Wird nur die Farbe umgelegt, oder werden Elemente ausgetauscht? Hex-Werte beider
    Zustände abgreifen und die Differenz beschreiben. Das ist ein direkt promptbares Rezept.
16. Hat jede Runde eine eigene Leitfarbe, durchgezogen vom Kaufmenü-Emblem bis in den
    Hintergrund?

**Datenlücken**
17. **Vollständige Paytable** — bisher ist ein einziger Wert belegt (Wild 20×). Symbolliste,
    3/4/5-Werte, Rangfolge.
18. **Auszahlungsmodell klären** — 19 feste Linien oder Ways?
19. **Trefferquote** — in keiner Quelle.
20. Retrigger-Bedingung: wie viele Scatter im Bonus, wie viele Zusatzspins?
