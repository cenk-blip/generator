# Candy Rush — Paperclip Gaming, 2025-10-16

Stake-exklusiv, Stake Engine.

## Steckbrief

| Feld | Wert | Beleg |
|---|---|---|
| Raster | 7x7 | [BELEGT] slotcatalog + bonustiime |
| Auszahlungsmodell | Cluster Pays **ab 5 Symbolen**, mit Tumble | [BELEGT] bonustiime |
| RTP | 96,00 % | [BELEGT] bonustiime |
| Volatilität | mittel | [BELEGT] bonustiime |
| Max Win | **Konflikt: 5.000x im Fließtext und bei slotcatalog, 1.000x im Spezifikationsfeld von bonustiime** | [UNSICHER] |
| Hit Rate | unbekannt | — |
| Einsatzspanne | 0,10 – 1.000 € | [BELEGT] bonustiime |
| Demo | `stake.com/casino/games/paperclip-candy-rush` | [UNSICHER] aus dem Muster abgeleitet |

**Bonuskauf-Preise** [BELEGT] bonustiime — der Paperclip-Katalog führte diese Preise noch als
"nicht angegeben":

| Kaufpunkt | Preis | Was er kauft |
|---|---|---|
| Extra Chance | 3x | erhöhte Trigger-Chance |
| Party Bonus | 100x | Bonusrunde 1 |
| Candy Bonus | 250x | Bonusrunde 2 |

## Mechanik

Cluster-Slot auf 7x7. Gewinne entstehen aus **5 oder mehr** gleichen Symbolen; die Gewinnsymbole
verschwinden, neue fallen nach (**Tumble**), was Folgegewinne aus derselben Drehung ermöglicht.

**Der Kniff ist ausdrücklich nicht neu — und genau das ist der Befund.** bonustiime nennt
**Sugar Rush** und **Sugar Rush 1000** (Pragmatic Play) als offensichtliche Vorbilder
[BELEGT, Katalog]. Die Mechanik ist:

- **Klebende Multiplikatoren im Bonus.** Sie bleiben auf ihrer Position und wachsen bei
  erneutem Treffer. [BELEGT] bonustiime
- **Im Spitzenmodus füllt sich das Brett mit Zufallsmultiplikatoren bis 1.024x.**
  [BELEGT] bonustiime

**Was der Titel für den Kunden wert ist, liegt nicht in der Erfindung, sondern im Vergleich.**
Sugar Rush ist im Korpus bereits vollständig vermessen (`kohaesion.md`, Frames aus
`pragmatic-08-08\sugar rush 1000\`). Candy Rush ist derselbe Aufbau von einem Studio mit einem
völlig anderen Optikrezept. Das ergibt einen **direkten A/B-Vergleich derselben Mechanik in zwei
Bildsprachen** — Pragmatic (Hochglanz-Gelee, Schalen-Stack-Typografie, Schlagschatten in kaltem
Violett-Navy) gegen Paperclip (matt, zweitonig, heller Keyline, texturfreier Hintergrund).

Für die Frage des Kunden — "wie sieht handgemacht aus statt KI-generiert" — ist ein solcher
A/B-Fall wertvoller als ein Titel mit einzigartiger Mechanik.

**Die Zahl 1.024x** ist bemerkenswert: das ist 2^10, also zehn Verdopplungen. Der Spitzenmodus
arbeitet damit sehr wahrscheinlich mit einer reinen Verdopplungsleiter (x1 → x2 → x4 → … →
x1.024), nicht mit freien Zufallswerten. [VERMUTET, aus der Zahl abgeleitet]

## Bonusrunden

**Zwei Runden**, beide mit **10 Freispielen**. Der Trigger liegt **höher als üblich**: nicht 3
und 4 Bonussymbole, sondern **4 und 5**. [BELEGT] bonustiime

| # | Name | Auslöser | Kaufpreis | Freispiele | Was sich ändert |
|---|---|---|---|---|---|
| 1 | **Party Bonus** | **4** Bonussymbole | 100x | 10 | Multiplikatoren werden **klebend** — sie bleiben auf ihrer Position und wachsen. |
| 2 | **Candy Bonus** | **5** Bonussymbole | 250x | 10 | **Das Brett füllt sich mit Zufallsmultiplikatoren**, bis 1.024x. |

Unterscheidung in einem Satz: Stufe 1 macht Multiplikatoren **persistent**, Stufe 2
**vorbelegt das ganze Brett**. Dasselbe Muster wie bei Motor Ways (Engine → Nitro) und
Off the Rails (Train → Conductor): die zweite Stufe ist eine **Startbelegung**, keine neue Regel.

**Bei drei von acht Paperclip-Titeln dieser Gruppe ist die obere Bonusstufe eine reine
Vorbelegung des Ausgangszustands.** Das ist keine Beobachtung mehr, das ist ein Bauprinzip:
*Stufe 1 schaltet die Persistenz ein, Stufe 2 gibt einen Vorsprung.*

## Paytable

**Unbekannt.** bonustiime nennt keine Symbolwerte.

Belegt:

| Element | Wert |
|---|---|
| Clustergröße für einen Gewinn | ab **5** verbundenen Symbolen |
| Multiplikator-Obergrenze im Candy Bonus | **1.024x** |

Anzahl der Auszahlsymbole, ihre Werte und die Clustergrößen-Staffelung: **unbekannt**.
Genannt werden als Symbole: **Gummibärchen, Cupcakes, Süßigkeiten** [BELEGT] bonustiime — also
mindestens drei Objektklassen.

**Zum Abgleich, aus dem gemessenen Korpus:** Sugar Rush (Pragmatic) benutzt Gummibärchen (rot,
violett), Lollis, Sterne und Herzen als Symbole. Die Objektliste ist damit fast identisch.
Ob auch die Werte übereinstimmen, ist offen.

## Thema und Welt

**Süßigkeitenwelt.** bonustiime: *"a tantalizing world brimming with sugary treats"*, eine
*"sugar-coated wonderland"* [BELEGT].

Objekte ausdrücklich genannt: **Gummibärchen, Cupcakes, Süßigkeiten** auf einem
*"vibrant grid"* [BELEGT].

Keine Figuren, kein Charakter, kein Ort im engeren Sinn — die Welt **ist** das Material.
Das ist bei Süßigkeitsthemen der Normalfall und für den Kunden ein Hinweis: Ein Thema, das aus
einer Materialfamilie besteht (Zucker, Gelee, Schokolade), braucht keine Figur und keine
Erzählung, sondern nur eine konsequente Oberfläche.

Die zwei Bonusnamen sind **Party Bonus** und **Candy Bonus** — beides generische Namen ohne
Wortspiel, anders als bei Loan Shark (*Knock at the Door*, *Family Visit*) oder Off the Rails.
Bei diesem Titel investiert Paperclip nirgends in Eigenständigkeit.

Serienzusammenhang: Candy Rush gehört zu einer dreiteiligen Linie —
**Candy Party** (07/2025), **Candy Rush** (10/2025), **Candy Dream** (03/2026), alle 7x7 Cluster
mit Tumble und klebenden Multiplikator-Wilds. [BELEGT] Paperclip-Katalog

## Visuell — soweit aus Bildern erkennbar

**Achtung: keine eigene Bildauswertung.** Kein Frame gezogen, keine Farbe gemessen.

Belegt [BELEGT] bonustiime — und das ist die **schwächste Visual-Quelle der acht
Paperclip-Titel**:

- *"colorful graphics"*
- *"vibrant"* und *"visually delightful"*
- ein *"vibrant grid"*
- *"sugar-coated wonderland"*

Das sind ausschließlich Werturteile ohne technischen Gehalt. Nichts davon ist in einen Prompt
übersetzbar, nichts davon ist messbar.

**Und das ist bemerkenswert.** Bei den anderen Paperclip-Titeln liefert dieselbe Quelle
brauchbare Beschreibungen: *"utilitarian, poster like style"* mit *"bold colour blocks"*
(Off the Rails), *"sun faded and dust covered"* (The Frontier), *"almost clinical"* (Soul Rush),
*"steel greys, warning accents"* (Motor Ways). Bei Candy Rush fällt der Rezensent in generisches
Lob zurück.

Der Paperclip-Katalog notiert dazu für einen Nachbartitel derselben Machart, bonustiime nenne
die Optik selbst *"modern und lesbar, aber nicht besonders unterscheidbar"*. [BELEGT]

**[VERMUTET]:** Ein Süßigkeitsthema in einem Studio, dessen Rezept auf Reduktion und Mattheit
beruht, ist ein Widerspruch. Zucker liest sich über **Glanz** — durchscheinendes Gelee,
Hochglanz-Bonbon, Zuckerguss. Genau das misst `kohaesion.md` bei Sugar Rush: Glanzanteil
Rahmen **14,70 %**, Logo 8,19 %, Feld 2,37 % — die höchsten Werte im ganzen Korpus. Motor Ways
dagegen hat auf den Symbolen **0,00 %**.

**Kann ein mattes, glanzfreies Rezept ein Zuckerthema tragen?** Das ist die Frage, die dieser
Titel beantwortet, und der einzige Grund, ihn live zu spielen.

Nicht belegt: Palette in Zahlen, Rahmen, Helligkeit des Walzenfelds, Kontur oder Keyline,
Schattierung, Textur, Lichtrichtung, Logo-Behandlung.

## QUELLEN

- `https://bonustiime.com/slots/all-slots/candy-rush/` — Raster 7x7, Cluster ab 5, Tumble,
  RTP 96 %, Volatilität mittel, Max Win (mit dem 5.000x/1.000x-Konflikt), Einsatzspanne,
  beide Bonusrunden mit Trigger 4 und 5, je 10 Freispiele, Multiplikator-Obergrenze 1.024x,
  alle drei Kaufpreise, Symbolnennung (Gummibärchen, Cupcakes, Süßigkeiten), alle
  Visual-Formulierungen
- `references/games/_catalog/paperclip.md`, Eintrag 41 — Max-Win-Konflikt dokumentiert,
  Sugar Rush und Sugar Rush 1000 als benannte Vorbilder, Zuordnung zur Candy-Serie
- `references/art/_evidence/kohaesion.md` — die Sugar-Rush-Messwerte für den A/B-Vergleich
  (Glanzanteile §7b, Schlagschatten §2, Schalen-Stack-Typografie §6 Rezept C)
- `references/art/_evidence/paperclip-motorways.md` — das gemessene Paperclip-Rezept

## OFFEN — was nur im laufenden Spiel zu klären ist

1. **Der A/B-Vergleich mit Sugar Rush 1000 ist der Auftrag dieses Titels.** Beide Spiele
   nebeneinander öffnen, Frames aus beiden ziehen, und dieselben Messungen ansetzen:
   - **Glanzanteil** (Pixel mit min(R,G,B) ≥ 225) auf Feld, Rahmen, zwei Symbolen, Logo,
     Kaufkarte, Hintergrund. Sugar Rush liegt bei 2,37 / 14,70 / 0,54 / 2,19 / 8,19 / 3,46 /
     2,63 %. Wo liegt Candy Rush?
   - **Schattenton** (`darktone.py`, dunkelstes Dezil). Sugar Rush: `126, 31, 91`, Hue 287°,
     S 79 — also ein **farbiges** Dunkel. Motor Ways: `24, 24, 26`, S **0**. Welchen Weg geht
     Candy Rush?
   - **Innere Wertespanne pro Symbol** (`sepa.py`). Sugar Rush: 116–142 Luma-Stufen.
     Motor Ways: zwei Tonwerte pro Objekt.
   - **Kantenrezept** (`outline2.py`). Sugar Rush: keinerlei Keyline auf Symbolen, Trennung über
     119 Luma Abstand plus Schlagschatten. Motor Ways: 7–8 px weißer Stanzrand.
   **Das Ergebnis dieser Messreihe ist der wertvollste Einzelbefund, den Candy Rush liefern
   kann** — er beantwortet, ob ein Optikrezept themenunabhängig trägt.
2. **Max Win klären.** 5.000x oder 1.000x. Im Info-Screen ablesen.
3. **Vollständige Paytable** und die Clustergrößen-Staffelung.
4. **Ist die 1.024x-Leiter eine Verdopplungsleiter?** Candy Bonus für 250x kaufen und die
   auftretenden Werte protokollieren. Wenn nur Zweierpotenzen vorkommen, ist die Vermutung
   bestätigt.
5. **Wie sieht ein Brett voller Multiplikatoren aus?** 49 Positionen auf 7x7, jede potenziell
   mit einer bis zu vierstelligen Zahl. Das ist ein härteres Lesbarkeitsproblem als bei
   Motor Ways (16 Positionen). Wie ist es gelöst?
6. **Klebende Multiplikatoren — wie werden sie markiert?** Unterscheidet sich ein klebender von
   einem einmaligen Multiplikator optisch?
7. **Wie ist der Hintergrund gebaut?** Motor Ways hat **keinerlei Textur** — ein reines
   Bühnenbild. Prüfen, ob eine Zuckerwelt genauso leer gebaut ist oder ob hier Detail zugelassen
   wird. Falls ja: das wäre der erste Bruch im Paperclip-Rezept.
8. **Serienvergleich Candy Party → Candy Rush → Candy Dream.** Drei Titel derselben Linie in
   acht Monaten. Was ist konstant, was wird neu gezeichnet? Dieselbe Frage wie beim
   "Le"-Serienvergleich bei Hacksaw.
