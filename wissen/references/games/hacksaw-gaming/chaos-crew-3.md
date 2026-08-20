# Chaos Crew 3 — Hacksaw Gaming, 2025-09-25

## Steckbrief

| Feld | Wert | Beleg |
|---|---|---|
| Raster | **5×5** | [BELEGT] bigwinboard |
| Auszahlungsmodell | 19 Gewinnlinien | [BELEGT] bigwinboard |
| RTP | 96,18 % / 94,17 % / 92,27 % / 86,19 % | [BELEGT] bigwinboard |
| Volatilität | hoch, **5/5** | [BELEGT] bigwinboard |
| Max Win | **30.000×** — zweithöchster Wert im Hacksaw-Katalog | [BELEGT] bigwinboard |
| Trefferquote | **31 %** | [BELEGT] bigwinboard |
| Einsatzspanne | 0,10 bis 100 | [BELEGT] bigwinboard |
| gameid | **1867** | [BELEGT] bigwinboard-iframe |

**Bonuskauf-Preise** [BELEGT] bigwinboard

| Name | Preis | Was er kauft |
|---|---|---|
| BonusHunt FeatureSpins | 5× | erhöhte Scatter-Dichte |
| CTRL + ALT + CHAOS | 100× | Bonusrunde 1 |
| Byte Me Epic Drop FeatureSpins | 200× | Epic-Drop-Zugang im Basisspiel |
| The Korrupted K9 | 200× | Bonusrunde 2 |

Bemerkenswert: zwei Menüpunkte zum selben Preis (200×), aber mit völlig verschiedenem Inhalt —
einer kauft eine Bonusrunde, der andere ein Basisspiel-Ereignis.

**Serieneinordnung.** Dritter Teil. Cranky Cat läuft seit *Chaos Crew* (2020, gameid 1059)
unverändert durch; *Chaos Crew 2* trägt laut `_catalog/hacksaw.md` §44 die gameid 1361, die dort
allerdings als ungeprüft markiert ist [UNSICHER].

## Mechanik

Basisspiel: 5×5, 19 Gewinnlinien.

**Der eine Kniff — Cranky Cat multipliziert Cranky Cat.** Cranky Cat ist ein Wild mit einem
Multiplikator von ×2 bis ×20. Der Kniff steht wörtlich in der Quelle: **liegen mehrere Cranky
Cats in einem Gewinn, multiplizieren sie einander, bevor das Ergebnis angewandt wird** [BELEGT].

Das ist der entscheidende Unterschied zu praktisch allen anderen Multiplikatorsystemen im
Bestand. Bei Hacksaw ist die Regel sonst **additiv**: `_catalog/hacksaw.md` §8 führt neun Titel
mit „expandierendem Wild mit Multiplikator ×2–×200, additiv". Hier wird verkettet:

```
additiv (Normalfall)      ×5 + ×8 + ×20  =  ×33
multiplikativ (hier)      ×5 × ×8 × ×20  =  ×800
```

Drei Katzen zu je ×20 ergeben ×8.000. Das erklärt den 30.000×-Deckel ohne besonders große
Einzelwerte.

**Warum das für uns zählt.** Verkettung erzeugt Zahlen, die ein Spieler **nicht abschätzen
kann** — und genau das ist der Reiz. Sie ist außerdem billiger als ein größerer Einzelwert:
dieselben Assets, dieselbe Animation, nur eine andere Rechenregel. Für die eigene Mathematik ist
das der billigste verfügbare Weg zu einer hohen Decke.

**Zwei weitere Bausteine** [BELEGT `_catalog/hacksaw.md` §44]:
- **Glitch Dogs** springen über das Feld und decken Multiplikatorwerte auf
- **Chaos Upgrades** legen Multiplikatoren ×1 bis ×100 auf **3×3-Bereiche** des Felds

**Der Zweittrigger — CHAOS buchstabieren.** Die Niedrigsymbole sind die Buchstaben **C, H, A,
O, S** [BELEGT]. Werden sie im Basisspiel zum Wort CHAOS zusammengesetzt, löst der **Epic Drop**
aus. Das ist ein zweiter Auslöseweg **ohne eigenen Symboltyp** — die Niedrigsymbole, die sonst
reine Füllung sind, bekommen eine zweite Funktion.

**Das ist der übertragbarste Einzelbefund dieses Dossiers.** Royals sind in jedem Slot totes
Gewicht. Hier tragen sie (a) ein thematisches Motiv statt 10-J-Q-K-A und (b) einen eigenen
Trigger. Dieselbe Idee taucht bei Cash Crooks nicht auf, aber `_catalog/hacksaw.md` §11 vermerkt
sie als wiederkehrendes Hacksaw-Muster.

## Bonusrunden

Drei Runden plus ein Basisspiel-Ereignis.

### 1. CTRL + ALT + CHAOS — 3 Scatter
- **Kaufpreis** 100×
- **Freispiele** **3 — dargestellt als „Leben", nicht als Spins** [BELEGT]
- **Was sich ändert:** Cranky Cats und Glitch Dogs treten häufiger auf.
- **Unterschied:** die Zählweise. Drei Leben statt zehn Freispiele ist eine
  **Videospiel-Metapher**, kein Slot-Zähler. Sie passt zum Thema und ändert das Gefühl der
  Runde grundlegend: jeder Spin ohne Gewinn kostet sichtbar etwas.

### 2. The Korrupted K9 — 4 Scatter
- **Kaufpreis** 200×
- **Freispiele** dieselbe Mechanik wie Runde 1, mit **garantierten Startsymbolen** [BELEGT]
- **Was sich ändert:** zusätzlich sind die **Chaos Upgrades** aktiv (3×3-Multiplikatorfelder).
- **Unterschied:** Runde 2 fügt ein Bauteil hinzu, das Runde 1 nicht hat — nicht nur bessere
  Zahlen. Benannt nach dem Glitch Dog.

### 3. An Epic Glitch — 5 Scatter (Hidden Epic)
- **Kaufpreis** nicht im Menü
- **Freispiele** unbekannt
- **Was sich ändert:** **das volle Feld ist zu Rundenbeginn garantiert** [BELEGT].
- **Unterschied:** die dritte Stufe garantiert nicht ein Symbol pro Spin, sondern einen
  Startzustand. Damit ist der Ausgang nach dem ersten Spin bereits weitgehend festgelegt — eine
  sehr kurze, sehr steile Runde.

### Zusätzlich: Epic Drop (Basisspiel)
- **Kaufpreis** 200× (als *Byte Me Epic Drop FeatureSpins*)
- **Trigger** CHAOS mit den Niedrigsymbolen buchstabieren
- Keine Freispielrunde, sondern ein Sofortereignis im Basisspiel.

## Paytable

[BELEGT] bigwinboard.

| Klasse | Symbole | 5 gleiche |
|---|---|---|
| Niedrig | **C, H, A, O, S** (Buchstaben) | **2×** Einsatz |
| Hoch | Shaka-Hände („hang loose"), Gehirne, Stoppschilder, Pizzastücke, Bomben | **5× bis 10×** Einsatz |
| Wild | Cranky Cat | Multiplikator ×2 bis ×20, verkettend |

Rangfolge innerhalb der Hochsymbole: **unbekannt**. Werte für 3 und 4 gleiche: unbekannt.

**Einordnung.** 2× für fünf Niedrigsymbole ist doppelt so viel wie bei Cash Crooks und Nitro
Nights (je 1×); 10× für das beste Premium ist doppelt so viel wie dort (5×). Die Paytable ist
also insgesamt gestreckt — passend zu 5/5 Volatilität. Trotzdem gilt auch hier: **der Abstand
von 10× zu 30.000× kommt vollständig aus den Multiplikatoren.**

## Thema und Welt

Digitales Chaos, Anarchie, Internetkultur. bigwinboard nennt es einen **„neon-soaked, unhinged
descent into anarchy"** [BELEGT wörtlich].

**Figuren** [BELEGT]:
- **Cranky Cat** — die Serienfigur, läuft seit 2020 durch alle drei Teile
- **Sketchy Skull** — Rückkehrer
- **Glitch Dog (Milo)** — neu in Teil 3

**Objekte:** Shaka-Hände, Gehirne, Stoppschilder, Pizzastücke, Bomben, die Buchstaben C H A O S.

**Ort:** nicht klar benannt. Die Vorgänger spielen laut `art/_evidence/hacksaw-live.md` §6 auf
verwittertem Beton mit Graffiti — Straßenraum, kein Innenraum.

## Visuell — soweit aus Bildern erkennbar

> **Achtung: gemischte Quellenlage.** Die Beschreibung von *Chaos Crew* (Teil 1, gameid 1059)
> stammt aus einer eigenen Live-Runde und ist [GEMESSEN]. Alles zu **Teil 3** stammt aus einer
> Reviewseite und ist [UNSICHER] bis zur Live-Analyse.

**Zu Teil 3 belegt** [BELEGT bigwinboard]: „neon-soaked", „bold, distinctive style". Also
Neonpalette und eine ausdrücklich als unterscheidbar bewertete Handschrift — die Quelle hebt
das positiv hervor, was sie bei anderen Titeln nicht tut (vgl. Epic Bullets & Bounty: „not
groundbreaking").

**Zur Serie belegt** [GEMESSEN, `art/_evidence/hacksaw-live.md` §6]: *Chaos Crew* (Teil 1) ist
**Graffiti auf Beton** — Sprühschablone, Marker, Neon-Pink und Giftgrün auf verwittertem Putz,
gerissene Ränder. Die Feature-Intro-Karten sind **gerissene, sprühlackierte Schablonenrahmen**,
also ein Material aus der eigenen Welt — wie bei allen vier live gespielten Hacksaw-Titeln.

Ob Teil 3 dieses Medium fortführt, ist **nicht belegt.** „Neon-soaked" passt dazu, „glitch" als
Motiv deutet aber eher auf digitale Artefakte (Scanlines, Chromatic Aberration, Pixelversatz)
als auf Sprühfarbe. **Das ist die zentrale offene Frage dieses Titels.**

Nicht belegt für Teil 3: Konturbehandlung, Schattierung, Hex-Palette, Textur, Rahmen ja/nein,
Helligkeit des Walzenfelds, Logo-Behandlung.

## QUELLEN

- `https://www.bigwinboard.com/chaos-crew-3-hacksaw-gaming-slot-review/` — Raster 5×5, 19
  Linien, vier RTP-Stufen, Volatilität 5/5, Max Win 30.000×, Trefferquote 31 %, Einsatzspanne,
  alle vier Kaufpreise, komplette Symbolklassen mit Werten (Niedrig C H A O S = 2×, Hoch 5–10×),
  Verkettungsregel der Cranky Cats, Freispielzahl 3 als „Leben", Figurennamen, Optikzitate
- `references/games/_catalog/hacksaw.md` §44 — Kurzeintrag, gameid 1867, Glitch Dogs, Chaos
  Upgrades ×1–×100 auf 3×3, Epic Drop über CHAOS-Buchstabieren, Serienhinweis 1059 → 1361 → 1867
- `references/games/_catalog/hacksaw.md` §5, §8 — Max-Win-Einordnung, additiv als Hausnorm
- `references/art/_evidence/hacksaw-live.md` §6 — Live-Befund zu *Chaos Crew* Teil 1 (Graffiti
  auf Beton, gerissene Schablonen-Intro-Karten)

## OFFEN — was nur im laufenden Spiel zu klären ist

Demo: `https://static-live.hacksawgaming.com/launcher/static-launcher.html?gameid=1867&channel=desktop&language=en&partner=bigwinboard&mode=demo&token=123`

**Der Serienvergleich über fünf Jahre — der Hauptgrund, diesen Titel zu spielen**
1. **1059 → 1867 direkt hintereinander.** Chaos Crew (2020) und Chaos Crew 3 (2025), dieselbe
   Figur, dasselbe Thema, fünf Jahre Abstand. Zu dokumentieren:
   - Hat sich das **Medium** geändert? Ist Teil 3 noch Sprühfarbe auf Beton, oder ist die
     Graffiti-Idee zugunsten digitaler Glitch-Artefakte aufgegeben worden?
   - Wie hat sich **Cranky Cat** selbst verändert — Proportionen, Kontur, Schattierung?
   - Wie viel **mehr** Assets trägt Teil 3? Zählen: Anzahl Symbole, Anzahl Bonusrunden,
     Anzahl zusätzlicher UI-Ebenen.
   - Sind die **Bedien-Assets** (HUD, Kaufkarte, Spin-Button) über fünf Jahre gleich geblieben?
     Das prüft die Kernbehauptung aus `hacksaw-live.md` §1 auf ihre Haltbarkeit über Zeit.
2. Falls gameid 1361 (Chaos Crew 2) erreichbar ist, als Mittelstück dazwischenlegen.

**Die Verkettungs-Choreografie**
3. **Wie wird gezeigt, dass Katzen einander multiplizieren?** Das ist der Kern des Spiels und
   die schwerste Darstellungsaufgabe: eine Rechenregel muss sichtbar werden. Läuft eine
   Verbindungslinie zwischen den Katzen? Werden die Werte nacheinander eingeblendet? Zeit per
   PTS messen.
4. Bei drei oder vier Katzen — läuft die Auflösung länger? Steigert sie sich?
5. Wie sieht ein Cranky Cat mit ×2 gegenüber einem mit ×20 aus? Nur Zahl, oder auch Farbe,
   Größe, Rahmen?

**Die Buchstaben-Niedrigsymbole**
6. **Wie sind C H A O S gestaltet?** Das ist der praktisch wichtigste visuelle Punkt: Hacksaw
   ersetzt hier die Royals durch Buchstaben mit Zweitfunktion. Zu klären: Type, Kontur, ob
   dieselbe Type wie im Logo verwendet wird (bei Wanted teilen Logo und Kartenwerte die
   Letterpress-Type — siehe `hacksaw-live.md` §4.3).
7. Wie wird der Fortschritt beim Buchstabieren angezeigt? Leuchten gefundene Buchstaben auf?
   Gibt es eine Leiste außerhalb des Felds?

**Chaos Upgrades und Glitch Dogs**
8. Wie wird ein 3×3-Multiplikatorbereich dargestellt — als Überlagerung, als Rahmen, als
   eingefärbte Zellen? Verdeckt er die Symbole darunter?
9. Wie bewegt sich ein Glitch Dog über das Feld? Sprungbahn, Geschwindigkeit, was bleibt zurück?

**Die „Leben"-Anzeige**
10. **Wie sehen die drei Leben aus?** Herzen, Pixel-Icons, etwas anderes? Wo liegen sie? Das ist
    eine thematisierte Zählmetapher statt eines neutralen Spin-Zählers — direkter Test der
    Zwei-Register-Regel aus `hacksaw-live.md` §1, und ein sehr billiger Kniff, den der Kunde
    direkt übernehmen könnte.

**Visuelle Grundaufnahme**
11. Palette in Hex. „Neon-soaked" präzisieren: wie viele Neontöne, auf welchem Grund?
12. **Ein Schattenton für die ganze Szene** (Signal 1, `kohaesion.md`) — bei Neon besonders
    riskant. Prüfen.
13. Rahmen vorhanden? Wenn ja, welches Bauteil?
14. Walzenfeld hell oder dunkel, und über welche Dimension abgesetzt?
15. Zustandsvergleich Basisspiel gegen alle drei Bonusrunden plus Epic Drop: eigene Leitfarbe je
    Runde? Durchgezogen vom Emblem bis in den Hintergrund?
