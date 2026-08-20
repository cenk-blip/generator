# Off the Rails — Paperclip Gaming, 2026-03-02

Stake-exklusiv, Stake Engine.

## Steckbrief

| Feld | Wert | Beleg |
|---|---|---|
| Raster | 5x5 | [BELEGT] bonustiime; slotcatalog führt **kein** Layout [UNSICHER] |
| Auszahlungsmodell | **Widerspruch.** bonustiime schreibt an einer Stelle "feste Gewinnlinien, von links, ab 3 gleichen Symbolen", beschreibt die Bonusrunden aber als **Hold-and-Win**. Der Paperclip-Katalog führt den Titel unter Hold-and-Win. | [UNSICHER] |
| RTP | 96,00 % | [BELEGT] bonustiime |
| Volatilität | hoch | [BELEGT] bonustiime |
| Max Win | 10.000x | [BELEGT] bonustiime |
| Hit Rate | unbekannt | — |
| Einsatzspanne | 0,10 – 1.000 € | [BELEGT] bonustiime |
| Demo | `stake.com/casino/games/paperclip-off-the-rails` | [UNSICHER] aus dem Muster abgeleitet |

**Der Modell-Widerspruch ist der wichtigste offene Punkt dieses Dossiers.** Ein Spiel kann
beides sein — Linien im Basisspiel, Hold-and-Win im Bonus —, aber keine Quelle sagt das
ausdrücklich. Im Spiel zu klären.

**Bonuskauf-Preise** [BELEGT] bonustiime:

| Kaufpunkt | Preis | Was er kauft |
|---|---|---|
| Extra Chance | 3x | erhöhte Bonus-Trigger-Chance |
| Train Bonus | 100x | Bonusrunde 1 |
| Conductor Bonus | 300x | Bonusrunde 2 |

Nur drei Zeilen — das schmalste Kaufmenü der acht hier dokumentierten Paperclip-Titel.
Kein Super Chance, keine Mystery-Stufe, keine Einzelspin-Produkte.

## Mechanik

**Hold-and-Win mit einem Multiplikator-Sammler in der Feldmitte — der Kniff.**

Der **Train Conductor** (Zugführer) sitzt im Zentrum des Felds. Über die Runde hinweg sammelt er
Multiplikatorwerte ein. Am **Ende der Runde** wendet er seinen Endwert auf **alle** Preissymbole
auf dem Brett an. [BELEGT] bonustiime

**Zwei Sorten Multiplikator-Zugaben** — und darin liegt die eigentliche Erfindung
[BELEGT] bonustiime:

| Sorte | Verhalten |
|---|---|
| **einfach** | addiert **einmal** auf den Zugführer |
| **persistent** | addiert **in jedem folgenden Spin erneut** |

Ein persistentes x5 auf Spin 1 einer zehnspinnigen Runde ist also x50, ein einfaches x5 bleibt
x5. Für den Spieler heißt das: **wann** ein Symbol landet, ist wichtiger als **welches**.

**Warum das besonders ist:** Die meisten Hold-and-Win-Spiele sammeln Barwerte, die man
zusammenzählt. Hier wird stattdessen **ein einziger Multiplikator** gefüttert, der ganz am Ende
auf alles angewandt wird. Das verschiebt die Dramaturgie: Der Spieler sieht während der ganzen
Runde eine wachsende Zahl in der Mitte und weiß, dass die Abrechnung erst am Schluss kommt.
Bei einer Runde mit 3 Respins ist das ein sehr kompaktes Spannungsmodell.

Die Unterscheidung einfach/persistent ist die **billigste denkbare Zweitmechanik**: zwei
Varianten desselben Symbols, ein Regelunterschied, keine zusätzliche Bonuswelt.

**Herkunft.** bonustiime nennt **Money Train 1 und 2** als Vorbild, in vereinfachter Form. Der
Paperclip-Katalog stuft den Titel als **den einzigen echten Money-Train-Klon im Portfolio** ein.
[BELEGT] Katalog

## Bonusrunden

**Zwei Runden**, mechanisch identisch, unterschieden nur durch den **Startwert des Zugführers**.
[BELEGT] bonustiime

| # | Name | Auslöser | Kaufpreis | Spins | Was sich ändert |
|---|---|---|---|---|---|
| 1 | **Train Bonus** | 3 Bonussymbole | 100x | Respins, Zähler setzt sich bei jedem neuen nicht-leeren Symbol zurück | Zugführer startet bei **x1**. |
| 2 | **Conductor Bonus** | 4 Bonussymbole | 300x | dieselbe Mechanik | Zugführer startet mit einem **zufälligen Wert zwischen x2 und x100**. |

Unterscheidung in einem Satz: **Nur die Startzahl.** Alles andere ist identisch. Das ist die
sparsamste Stufenkonstruktion im ganzen Paperclip-Satz — sie kostet **null zusätzliche Assets**
und rechtfertigt trotzdem den dreifachen Kaufpreis.

Für den Kunden ist das die klarste Lektion des Titels: **eine zweite Bonusstufe muss nichts
Neues können.** Ein anderer Startwert genügt, wenn der Startwert sichtbar und verständlich ist.

Die Respin-Logik ("Zähler setzt zurück, wenn ein neues nicht-leeres Symbol landet") ist die
Paperclip-Standardlösung und stammt aus **Scroll Keeper** (2025-05-26). Sie findet sich auch bei
**Loan Shark**.

## Paytable

**Teilweise belegt** [BELEGT] bonustiime:

| Element | Wert |
|---|---|
| **Preis-Symbole** (Sofortpreise) | **0,1 bis 100,0** (Vielfache des Einsatzes) |
| **Multiplikator-Symbole** (nur im Bonus) | **x2 bis x100**, in Stufen |
| Zugführer-Startwert Runde 1 | x1 |
| Zugführer-Startwert Runde 2 | zufällig **x2 bis x100** |

Die regulären Auszahlsymbole des Basisspiels, ihre Werte und ihre Reihenfolge: **unbekannt**.
Ebenso die genauen Stufen innerhalb der x2–x100-Spanne.

**Rechenkontrolle:** Preissymbole bis 100,0x auf einem 5x5-Feld, multipliziert mit einem
Zugführer, der theoretisch weit über x100 laufen kann — das erklärt den Max Win von 10.000x
plausibel.

## Thema und Welt

**Rangierbahnhof / Eisenbahn.** bonustiime beschreibt eine *"lively station backdrop"* [BELEGT]
— einen belebten Bahnhof als Kulisse.

Der Titel "Off the Rails" ist ein Wortspiel: wörtlich "aus den Schienen", übertragen "aus dem
Ruder gelaufen". Wie bei Loan Shark trägt der Titel den Witz und die Mechanik zugleich.

Figur: der **Train Conductor** (Zugführer/Schaffner) in der Feldmitte. Er ist das
Sammelobjekt und die einzige benannte Figur.

Objekte: Bahnhof, Schienen, Preis-Symbole mit Geldwerten, Multiplikator-Symbole.

Die zwei Bonusnamen folgen demselben Bau wie bei The Frontier: unten das **Fahrzeug**
(Train Bonus), oben die **Figur** (Conductor Bonus). Bei The Frontier war es umgekehrt — unten
die Figur, oben der Ort. Ein einheitliches Benennungsschema gibt es bei Paperclip also nicht.

## Visuell — soweit aus Bildern erkennbar

**Achtung: keine eigene Bildauswertung.** Kein Frame gezogen, keine Farbe gemessen.

Belegt [BELEGT] bonustiime — und diese Beschreibung ist die **präziseste im ganzen
Paperclip-Satz**:

- **Stilregister ausdrücklich benannt:** *"utilitarian, poster like style"* — zweckmäßig,
  plakathaft. Also Plakat, nicht Illustration.
- **Farbaufbau:** *"bold colour blocks"* — kräftige Farbflächen. Keine Verläufe, keine Textur:
  Flächen.
- **Ausdrücklich vermieden:** *"gritty realism"*. Der Ton ist *"playful"*.
- **Helligkeit:** liefert *"brightness"* statt atmosphärischer Tiefe.
- **Kulisse:** *"lively station backdrop"*.
- **Prioritätsentscheidung des Studios, wörtlich:** Fokus auf *"readability"* statt
  *"cinematic flourish"*; die Anmutung ist *"arcade-influenced"*.
- **Bedienoberfläche:** *"clean interface"*.

**Warum das der brauchbarste Visual-Text im ganzen Paperclip-Block ist:**

*"Utilitarian, poster like style"* mit *"bold colour blocks"* ist eine **konkrete, in einen
Prompt übersetzbare Beschreibung** — anders als "clean", "polished" oder "premium". Ein Plakat
hat definierte Eigenschaften: wenige Farben, große Flächen, harte Kanten, keine Textur, starke
Silhouetten, Text als Bildelement.

Und es passt genau auf das, was in `references/art/_evidence/paperclip-motorways.md` **gemessen**
wurde: sehr kleine Palette, alles im selben Sättigungsband, zwei Tonwerte pro Objekt, keine
Speculars, texturfreier Hintergrund, alles verrundet.

Damit haben wir jetzt **vier** Paperclip-Titel, deren Beschreibungen in dieselbe Richtung
zeigen: Motor Ways (gemessen), Soul Rush ("almost clinical"), The Frontier ("spacing, timing,
contrast"), Off the Rails ("utilitarian, poster like"). Das ist ein starkes Indiz für ein
Hausrezept — aber gemessen ist bisher nur **einer**.

Nicht belegt: Rahmen vorhanden oder nicht, Helligkeit des Walzenfelds, ob Symbole eine Kontur
tragen, Lichtrichtung, Logo-Behandlung.

## QUELLEN

- `https://bonustiime.com/slots/all-slots/off-the-rails/` — Raster 5x5, RTP 96 %, Volatilität
  hoch, Max Win 10.000x, Einsatzspanne, beide Bonusrunden mit Trigger und Startwerten,
  Respin-Reset-Logik, einfache gegen persistente Multiplikatoren, Preis-Symbole 0,1–100,0,
  Multiplikator-Symbole x2–x100, alle drei Kaufpreise, alle wörtlichen Visual- und Themazitate
- `references/games/_catalog/paperclip.md`, Eintrag 25 — Einstufung als Hold-and-Win, Money-Train
  als benanntes Vorbild, Hinweis auf die Herkunft der Respin-Reset-Logik aus Scroll Keeper
- `references/art/_evidence/paperclip-motorways.md` — das gemessene Paperclip-Rezept

## OFFEN — was nur im laufenden Spiel zu klären ist

1. **Linien oder Hold-and-Win — was ist das Basisspiel?** Der Grundwiderspruch. Öffnen und
   nachsehen: Hat das Basisspiel reguläre Auszahlsymbole und Gewinnlinien, oder ist es von
   Anfang an ein Hold-and-Win-Feld? Wenn beides: wie ist der Übergang gebaut?
2. **"Utilitarian, poster like" nachmessen.** Dieser Titel ist der beste Kandidat, um das
   Paperclip-Rezept an einem **zweiten** Titel zu belegen, weil die Beschreibung so konkret ist.
   Konkret dieselbe Messreihe wie bei Motor Ways:
   - Zahl der Tonwerte pro Symbolkörper (`sepa.py`, innere Wertespanne)
   - Sättigungsband über alle Farben (`sig.py`)
   - Kornmessung auf dem Hintergrund (`light.py`) — Motor Ways hat **keinerlei** Textur
   - Konturprüfung (`outline2.py`) — Motor Ways hat **keine** dunkle Kontur, sondern einen
     hellen Keyline
   - Glanzanteil (Pixel min(R,G,B) ≥ 225) — Motor Ways: Rahmen 10,05 %, Logo 8,00 %,
     Symbole 0,00 %
3. **Wie sieht der Zugführer in der Feldmitte aus?** Er ist die einzige Figur und trägt die
   wichtigste Zahl. Zu klären: Nimmt er eine oder mehrere Positionen ein? Wächst er? Wo steht
   sein Multiplikatorwert? Wie wird er animiert, wenn er einen Wert aufnimmt?
4. **Einfach gegen persistent — wie unterscheidet der Spieler die beiden Symbolsorten?**
   Farbe? Form? Rahmen? Ein Zusatzzeichen? **Das ist die zentrale Lesbarkeitsfrage des Spiels**
   und die interessanteste Antwort, die es liefern kann.
5. **Die Endabrechnung.** Der Zugführer wendet seinen Wert am Rundenende auf alle Preissymbole
   an. Wie wird das gezeigt — läuft etwas über das Brett, werden die Werte einzeln oder
   gleichzeitig hochgezählt, gibt es eine Summenanzeige? Bei Motor Ways wird zur Auszahlung
   **das ganze Brett abgedunkelt** und die Zahl schwebt groß darüber. Prüfen, ob hier dasselbe
   passiert.
6. **Wie sieht ein "lively station backdrop" ohne Textur aus?** Ein belebter Bahnhof legt Details
   nahe, das Paperclip-Rezept verbietet sie. Das ist der Konflikt, den dieser Titel lösen muss.
7. **Vollständige Paytable** des Basisspiels.
8. **Nur drei Kaufzeilen — warum?** Der Titel hat das schmalste Kaufmenü der acht. Prüfen, ob im
   Spiel doch mehr angeboten wird, als die Quelle nennt.
