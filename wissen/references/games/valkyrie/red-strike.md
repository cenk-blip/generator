# Red Strike — Valkyrie, 2026-06-15

Stake-exklusiv, Stake Engine. **Nicht bei UKGC-lizenzierten Betreibern verfügbar.**
[BELEGT] slotrover

## Steckbrief

| Feld | Wert | Beleg |
|---|---|---|
| Raster | **5x4** | [BELEGT] bonustiime + slotrover; slotcatalog führt **kein** Raster |
| Auszahlungsmodell | **1.024 Ways** von links, mit **Kaskaden** (Tumble) | [BELEGT] bonustiime + slotrover |
| RTP | **96,70 %** (aus dem auf der Stake-Produktseite genannten Hausvorteil 3,30 % abgeleitet) | [BELEGT] slotrover; eine kursierende 98-%-Angabe widerspricht der offiziellen Quelle [UNSICHER] |
| Volatilität | **hoch** (bonustiime); Valkyrie veröffentlicht keine eigene Stufe; **Volatility Switch** — der Spieler wählt die Risikostufe selbst | [BELEGT] slotrover |
| Max Win | **KONFLIKT: 50.000x** (bonustiime) gegen **500.000x** (slotcatalog, slotrover) | **[UNSICHER]** |
| Hit Rate | unbekannt | — |
| Einsatzspanne | 0,10 – 1.000 € | [BELEGT] bonustiime |
| Demo | `stake.com/casino/games/valkyrie-red-strike` — **keine game-ID** | [BELEGT] |

### Zum Max-Win-Konflikt — eine belegbare Vermutung

bonustiime nennt zwei Zahlen: **Max Win 50.000x** und, getrennt davon, den globalen
Multiplikator, der *"can reach 500,000x"* [BELEGT].

**Die 500.000x-Angabe bei slotcatalog und slotrover ist damit sehr wahrscheinlich die
Multiplikator-Obergrenze, nicht der Höchstgewinn.** Eine Zahl aus dem Regelwerk ist in die
Spec-Tabelle gewandert. [VERMUTET, aber gut begründet]

Das erklärt zugleich, warum der Katalog Valkyrie als Anbieter mit *"extrem streuenden Max Wins
von 2.000x bis 500.000x"* führt — mehrere Valkyrie-Einträge könnten denselben Fehler tragen.
**Im Spiel am Info-Screen zu klären, und das Ergebnis gehört in den Katalog zurück.**

**Bonuskauf-Preise** [BELEGT] bonustiime:

| Kaufpunkt | Preis | Was er kauft |
|---|---|---|
| Bonus Enhancer | **3x** | erhöhte Trigger-Chance |
| **Striker Spin** | **100x** | verstärkter Einzelspin |
| Bonus (direkt) | 100x | Bonusrunde 1 |
| **Mystery Spin** | **500x** | Zufalls-Einzelspin |
| Super Bonus (direkt) | 500x | Bonusrunde 2 |

Eine zweite Quelle nennt abweichend: 100x garantiert **drei Scatter für 8 Freispiele**, 500x
erzwingt **vier Scatter für 10 Freispiele** [BELEGT] Suchergebnis-Zusammenfassung — was mit den
Trigger-Angaben unten übereinstimmt.

## Mechanik

Ways-Slot auf 5x4 mit 1.024 Wegen und Kaskaden.

**Der globale Multiplikator, der sich pro Kaskade verdoppelt — der Kniff, und er ist der
aggressivste seiner Art in dieser ganzen Dossier-Gruppe.** [BELEGT] bonustiime

- Er startet bei **x1**.
- Er **verdoppelt** sich **bei jeder Kaskade**.
- Er **bleibt über die Bonusrunden hinweg bestehen** — kein Reset.
- Obergrenze laut Quelle: **x500.000**.

**Zum Vergleich in dieser Sammlung:**

| Titel | Schrittweite | Obergrenze |
|---|---|---|
| Cod of Thunder (Relax) | **+1** pro Kaskade | x500 |
| Candy Rush (Paperclip) | Verdopplung | x1.024 (= 2^10) |
| Steamrunners (Hacksaw) | Verdopplung im Bonus | x5.000 |
| Soul Rush (Paperclip) | Schrittweite unbekannt, kein Reset | unbekannt |
| **Red Strike (Valkyrie)** | **Verdopplung** | **x500.000** |

x500.000 sind rund **2^19** — also neunzehn Kaskaden in Folge. Das ist praktisch unerreichbar
und funktioniert als **Werbezahl**, nicht als reale Obergrenze. Dieselbe Rolle spielt die
x500-Leiter bei Cod of Thunder, nur ehrlicher dimensioniert.

**Tumble Wild — das zweite Element.** Nach jeder Kaskade entstehen **Wilds an genau den
Positionen, an denen die entfernten Symbole saßen**. [BELEGT] bonustiime

Das ist eine sehr saubere Idee: Die Kaskade räumt und **hinterlässt gleichzeitig Wilds**. Der
Spieler sieht das Feld nicht leerer werden, sondern besser. Funktional ist es die Umkehrung von
Purrrminators Reverse Avalanche (dort bleiben die Gewinnsymbole, hier werden ihre Plätze zu
Wilds) — und beide erreichen dasselbe Ziel: **die Kaskade fühlt sich als Aufbau an, nicht als
Abbau.**

**Zwei "Kick"-Features als Einzelereignisse** [BELEGT] bonustiime:

| Feature | Wo | Wirkung |
|---|---|---|
| **Bonus Kick** | nur Basisspiel | **bis zu 5 Schüsse**; 3 bis 5 Scatter lösen den Standardbonus aus |
| **Wild Kick** | Basisspiel **und** Bonus | **bis zu 5 Schüsse**, um **1 bis 5 Wilds** zu setzen |

**Für den Kunden ist die Kick-Mechanik der übertragbarste Teil:** "Bis zu fünf Schüsse" ist eine
**gestaffelte Auflösung** — ein Ereignis wird in fünf Teilereignisse zerlegt, jedes mit eigenem
Ausgang. Statt "du bekommst drei Wilds" heißt es "Schuss eins … Schuss zwei …". Das ist
dieselbe Dramaturgie wie die Revolvertrommel bei Le Cowboy (Hacksaw, 2–6 Schuss) und der
Slayer-Duell bei Shadows Inc.

Und es ist billig: **eine Animation, fünfmal abgespielt**, mit fünf möglichen Ausgängen.

## Bonusrunden

**Drei Freispielstufen plus zwei Einzelspin-Produkte.** [BELEGT] bonustiime

| # | Name | Auslöser | Kaufpreis | Freispiele | Was sich ändert |
|---|---|---|---|---|---|
| 1 | **Bonus** | 3 Scatter | 100x | **8** | Globaler Multiplikator verdoppelt sich pro Kaskade und **setzt nicht zurück**. |
| 2 | **Super Bonus** | 4 Scatter | 500x | **10** | wie oben, stärkerer Startzustand |
| 3 | **Mythic Bonus** | 5 Scatter | nicht kaufbar | **15** | höchste Stufe |
| S1 | **Striker Spin** | nur Kauf | 100x | **1 Spin** | verstärkter Einzelspin |
| S2 | **Mystery Spin** | nur Kauf | 500x | **1 Spin** | Zufalls-Einzelspin |

**Die Staffelung 8 / 10 / 15 ist ungewöhnlich:** Die dritte Stufe springt um fünf Spins statt
um zwei. Im übrigen Bestand sind die Sprünge gleichmäßig (8/10/12 bei Heist Guys 2 und
10 Santa's Reindeers, 6/8/10 bei Punk Rocker 3 und Cod of Thunder).

**Striker Spin (100x) kostet genauso viel wie die ganze Bonusrunde (100x)**, und
Mystery Spin (500x) genauso viel wie der Super Bonus. **Das ist exakt dieselbe Preislogik wie
bei The Frontier (Paperclip)**, wo Cowboy Spin und The Frontier beide 500x kosten.

Zwei Stake-exklusive Studios auf derselben Engine mit derselben Preisidee: **ein verdichteter
Einzelspin wird zum Preis einer kompletten Runde verkauft.** Das ist offenbar ein
Stake-Engine-Marktstandard und für den Kunden, der genau auf dieser Plattform baut, eine
direkt anwendbare Preisvorlage.

**Der Volatility Switch** [BELEGT] slotrover ist die zweite plattformtypische Zutat: Der Spieler
wählt die Risikostufe selbst. Der Katalog führt dieselbe Eigenschaft bei mehreren Colorful-Play-
und Titan-Gaming-Titeln ("Volatilität einstellbar") — **es ist ein Merkmal der
Stake-Engine-Studios, nicht dieses Titels.**

## Paytable

**Unbekannt.** Weder bonustiime noch slotrover noch slotcatalog nennen Symbolwerte.

Belegt ist nur:

| Element | Wert |
|---|---|
| globaler Multiplikator | Start **x1**, **Verdopplung** pro Kaskade, Obergrenze **x500.000** |
| Tumble Wild | entsteht an den Positionen entfernter Symbole |
| Wild Kick | setzt **1 bis 5** Wilds |

Anzahl der Auszahlsymbole, ihre Reihenfolge und Werte: **unbekannt**. Wildwert: **unbekannt**.

## Thema und Welt

**Fußballstadion mit Cartoon-Tieren.**

bonustiime beschreibt ein *"bright football-stadium setting, with cartoonish animal characters"*
und eine **blau-rote** Palette [BELEGT]. Das Maskottchen ist ein **roter Panda**.

Der Titel ist ein Wortspiel: **Strike** = Schuss im Fußball und zugleich Schlag. **Red** greift
sowohl die Palette als auch den roten Panda auf.

Figuren: **roter Panda** als Maskottchen, dazu weitere Cartoon-Tiere. Objekte: Stadion, Ball,
**Pokal** (Trophäenbilder werden ausdrücklich genannt), Tore.

Die Feature-Namen sind konsequent Fußballbegriffe: **Bonus Kick**, **Wild Kick**,
**Striker Spin**. Nur *Mythic Bonus* fällt heraus — der Begriff gehört zum Anbieternamen
Valkyrie, nicht zum Thema. **Ein Bruch in der Benennungslogik**, und ein Hinweis darauf, dass
"Mythic" bei Valkyrie ein studioweiter Stufenname ist, kein titelspezifischer.

**Bemerkenswert für den Kunden:** Fußball ist ein Thema mit riesigem Publikum und sehr wenig
Konkurrenz im Slotbereich — anders als Ägypten, Wikinger, Süßigkeiten oder Wilder Westen, die in
dieser Sammlung mehrfach vorkommen. Valkyrie besetzt es mit **Cartoon-Tieren statt echten
Spielern**, was Lizenzfragen umgeht und den Ton leicht hält.

## Visuell — soweit aus Bildern erkennbar

**Achtung: keine eigene Bildauswertung.** Kein Frame gezogen, keine Farbe gemessen.

Belegt [BELEGT] bonustiime:

- **Palette ausdrücklich benannt: blau und rot**, dazu *"bright"* und *"lively"*.
- **Register:** *"cartoonish animal characters"* — Cartoon, keine realistische Sportsimulation.
  Der Rezensent stellt das ausdrücklich gegenüber: *"playful, energetic feel"* statt
  *"realistic sports simulation"*.
- **Gestaltungsprinzip, wörtlich:** *"mascot driven storytelling"* mit *"bold colours and trophy
  imagery"* — die Erzählung läuft über das Maskottchen, die Bildsprache über kräftige Farben
  und Pokale.
- **Maskottchen:** ein **roter Panda**.
- **Ort:** ein helles Fußballstadion.

slotrover liefert ausdrücklich **keine** Angaben zu Stil, Farben, Hintergrund, Symbolen oder
Animationen. [BELEGT]

**"Mascot driven storytelling" ist der brauchbarste Begriff.** Er benennt genau das Modell, das
in dieser ganzen Dossier-Gruppe immer wieder auftaucht: **eine Figur trägt die Wiedererkennung,
nicht die Kulisse.** Vergleichbar: Boss Don Shark (Loan Shark), der Cowboy (The Frontier),
Smokey Le Bandit (Le Zeus), die vier Enten (Quackers), die vier Vögel (Pirots 5), die drei
Adler (3 Liberty Eagles).

Und der Gegenfall steht ebenfalls in dieser Sammlung: **Masked Treasures** (Relax) hat keine
Figur und wird als *"serviceable but forgettable"* eingeordnet; **Round Robin** (Paperclip) hat
keine Figur und keine Welt.

**Blau und rot als Zweifarbenpalette** passt außerdem exakt auf `kohaesion.md` §4 (genau zwei
Farbfamilien mit fester Rollenverteilung). Die offene Frage ist, welche der beiden die
**Objektrolle** trägt und welche das **Feld** — bei einem Stadion mit Rasen wäre Grün eine
naheliegende dritte Familie, die die Quelle aber nicht nennt. **Messpunkt.**

Nicht belegt: Medium, Linienführung, ob Symbole eine Kontur tragen, Schattierung, Textur,
Lichtrichtung, Rahmen, Helligkeit des Walzenfelds, Logo-Behandlung.

## QUELLEN

- `https://bonustiime.com/slots/all-slots/red-strike/` — Raster 5x4, Win Ways mit Tumble,
  RTP 96,7 %, Volatilität hoch, **Max Win 50.000x**, Einsatzspanne 0,10–1.000 €, Datum
  2026-06-15, alle fünf Bonusrunden/Features mit Triggern und Spinzahlen 8/10/15, Bonus Kick und
  Wild Kick mit je bis zu 5 Schüssen, Tumble Wild, globaler Multiplikator (Start x1, Verdopplung
  pro Tumble, kein Reset, **Obergrenze x500.000**), alle fünf Kaufpreise, alle wörtlichen
  Thema- und Visual-Zitate
- `https://slotrover.com/slots/red-strike/` — RTP 96,70 % aus dem Hausvorteil 3,30 % der
  Stake-Produktseite abgeleitet, Hinweis auf die widersprüchliche 98-%-Angabe,
  **Volatility Switch**, Max Win 500.000x aus Sekundärquellen, Stake-Exklusivität und
  Nichtverfügbarkeit bei UKGC-Betreibern, ausdrücklicher Hinweis, dass **keine** Visual- oder
  Paytable-Angaben vorliegen
- Suchergebnis-Zusammenfassung (u. a. slotcatalog, Stake-Produktseite) — 1.024 Ways,
  Kaufoptionen 100x für 3 Scatter/8 Freispiele und 500x für 4 Scatter/10 Freispiele
- `references/games/_catalog/neue.md`, Eintrag 30 — Datum, 1.024 Betways, RTP 96,7 %,
  Max Win 500.000x, Raster und Bonusrunden als unbekannt geführt; dazu das Anbieterprofil
  Valkyrie (Mythologie/Fantasy/Horror, RTP 96,7–98 %, Max Wins von 2.000x bis 500.000x)
- Demo: `https://stake.com/casino/games/valkyrie-red-strike`

## OFFEN — was nur im laufenden Spiel zu klären ist

1. **Max Win klären — 50.000x oder 500.000x.** Der wichtigste Punkt, und er betrifft nicht nur
   diesen Titel. Die Vermutung: **500.000x ist die Multiplikator-Obergrenze, nicht der
   Höchstgewinn**, und die Zahl ist in die Spec-Tabellen von slotcatalog gewandert. Info-Screen
   öffnen. **Falls die Vermutung stimmt, müssen die Valkyrie-Einträge im Katalog
   `references/games/_catalog/neue.md` durchgesehen werden** — dort steht bei mehreren Titeln
   ein Max Win von 100.000x bis 500.000x, der denselben Fehler tragen könnte.
2. **Vollständige Paytable.** Keine einzige Quelle nennt Symbolwerte. Der Info-Screen ist die
   einzige Möglichkeit.
3. **Der Volatility Switch.** Wie viele Stufen? Wie wird er dem Spieler angeboten — vor dem
   Start, jederzeit, im Kaufmenü? **Ändert sich mit der Stufe auch der RTP?** Das ist die
   entscheidende Frage; bei mehreren Stake-Engine-Studios ist "Volatilität einstellbar" als
   Merkmal geführt, aber nirgends im Bestand ist geklärt, was es mathematisch bedeutet.
4. **Die zwei Kick-Features.** Bis zu fünf Schüsse pro Ereignis. Aufzeichnen:
   - Wie sieht ein Schuss aus? Schießt das Maskottchen?
   - Wird jeder Schuss einzeln aufgelöst, mit Pause dazwischen?
   - Was passiert bei einem Fehlschuss?
   **Eine gestaffelte Auflösung in fünf Teilereignissen aus einer einzigen Animation ist genau
   die Art von billiger Dramaturgie, die der Kunde braucht.**
5. **Tumble Wild.** Wilds entstehen an den Positionen der entfernten Symbole. Wie wird das
   gezeigt? Erscheint das Wild sofort oder mit Verzögerung? Ist der Zusammenhang zur geräumten
   Position sichtbar? **Direkt gegen Purrrminators Reverse Avalanche (Relax) stellen** — beide
   lösen dasselbe Problem, die Kaskade als Aufbau statt Abbau erlebbar zu machen.
6. **Wie sieht ein Multiplikator von x500.000 aus — und wie einer von x8?** Eine Anzeige, die
   sechs Größenordnungen abdecken muss, ist ein Typografieproblem.
7. **Palette messen.** Blau und rot sind belegt. Frame ziehen, `sig.py`: Sind es wirklich nur
   zwei Familien? Wo bleibt der Rasen? Welche Familie trägt die Objektrolle, welche das Feld
   (nach `kohaesion.md` §4)?
8. **Der rote Panda.** Ein Maskottchen, das die ganze Wiedererkennung tragen soll. Wo steht es?
   Reagiert es auf Gewinne? Ist es an den Kicks beteiligt?
9. **Striker Spin (100x) gegen Bonus (100x).** Gleicher Preis, völlig verschiedenes Produkt.
   Beide kaufen und vergleichen. **Dieselbe Gegenüberstellung wie bei The Frontier
   (Paperclip, Cowboy Spin 500x gegen The Frontier 500x)** — zwei Stake-Engine-Studios,
   dieselbe Preisidee.
10. **Warum heißt die dritte Stufe "Mythic Bonus"?** Der Begriff passt nicht zum Fußballthema.
    Prüfen, ob "Mythic" bei Valkyrie ein studioweiter Stufenname ist — wenn ja, gehört das als
    Anbietermerkmal in den Katalog.
