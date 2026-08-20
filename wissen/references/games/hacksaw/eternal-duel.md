# Eternal Duel — Hacksaw Gaming, 2026-03-12

## Steckbrief

| Feld | Wert | Beleg |
|---|---|---|
| Raster | 5×5 | [BELEGT] bigwinboard |
| Auszahlungsmodell | 19 Gewinnlinien, links nach rechts | [BELEGT] bigwinboard |
| RTP | **96,42 %** — höchster Wert der 45 erfassten Hacksaw-Titel · Stufen 94,24 / 92,39 / 86,31 | [BELEGT] bigwinboard |
| Volatilität | hoch, 4/5 | [BELEGT] bigwinboard |
| Max Win | 15.000× | [BELEGT] bigwinboard |
| Hit Rate | 30,6 % | [BELEGT] bigwinboard |
| Einsatzspanne | 0,10 – 50 | [BELEGT] bigwinboard |
| Bonuskauf | BonusHunt 3× · Godly FeatureSpins 50× · Deadly FeatureSpins 1.000× · Hades Havoc 80× · Zeus Fury 300× | [BELEGT] bigwinboard |
| gameid | **2148** | [BELEGT] iframe der Reviewseite |

5×5 mit 19 Linien ist der zweite Hacksaw-Hausstandard. Der RTP-Spitzenwert von 96,42 % ist
das einzige echte Alleinstellungsmerkmal in den Zahlen.

## Mechanik

**DuelReels** ist die meistgenutzte Hacksaw-Mechanik überhaupt (Shadows Inc, Death Becomes You,
Epic Bullets & Bounty, Dynasty of Death, Slayers Inc, Wanted Dead or a Wild). Eternal Duel ist
die Ausbaustufe mit dem **doppelten Duell**.

**Im Basisspiel:** Ein **VS-Symbol** landet. Ist es Teil einer Gewinnkombination, **expandiert es
über die ganze Walze zu einem Wild-DuelReel** und trägt einen Multiplikator von **×2 bis ×100**,
der für die gesamte Walze gilt. [BELEGT]

**Der Kniff — FS-DuelReels:** Landen drei oder mehr FS-Scatter, expandieren auch **sie** zu
DuelReels. Und dann passiert das, was diesen Titel von allen anderen DuelReels-Spielen trennt:
**die Scatter treten gegeneinander an.** Jedes Scatter-Symbol trägt einen Freispielwert von
**2 bis 10**, und die Werte aus dem Duell **addieren sich**. [BELEGT]

Das heißt: das Spiel benutzt dieselbe Mechanik zweimal auf zwei verschiedenen Größen — einmal
für Multiplikatoren (Basisspiel), einmal für Freispielzahlen (Trigger). Deshalb ist die
Freispielzahl **nach unten offen variabel** („mindestens 6", „mindestens 8", „mindestens 10")
statt fest. Das ist der einzige Titel im Katalog mit dieser Eigenschaft. [BELEGT,
`_catalog/hacksaw.md` §23]

Das Thema fällt mit der Mechanik zusammen: das Spiel heißt „ewiges Duell", und das Duell ist
buchstäblich das Auswertungsverfahren. Zeus gegen Hades im Bild, Symbol gegen Symbol im Code.
**Das ist die sauberste Thema-Mechanik-Kopplung in der ganzen Gruppe.**

Weitere Symbole: **Relikt** und **Zyklop** [BELEGT], deren Funktion in der Quelle nicht
ausgeführt ist — sie sind aber Teil der Garantie in der Epic-Runde, also Modifikatoren.
[UNSICHER]

## Bonusrunden

Ausgelöst nicht über die Zahl der Scatter, sondern über die **Zahl der FS-DuelReels**.
Progressive Leiter, drei Stufen.

### Hades Havoc — 3 FS-DuelReels, mindestens 6 Freispiele, Kauf 80×
**Progressive Walzenmultiplikatoren ×2 bis ×50, gedeckelt bei ×999.** [BELEGT] Die
Multiplikatoren wachsen über die Runde. Der Deckel von ×999 sagt, dass sie sich addieren oder
multiplizieren und theoretisch weiter steigen könnten.

### Zeus Fury — 4 FS-DuelReels, mindestens 8 Freispiele, Kauf 300×
**Wilds übernehmen den Walzenmultiplikator.** [BELEGT] Der Unterschied zur ersten Stufe ist
nicht mehr Länge, sondern **Übertragbarkeit**: der Multiplikator einer Walze springt auf die
Wilds darin über und wirkt damit über mehr Gewinnlinien.

### Eternal Destruction — 5 FS-DuelReels, mindestens 10 Freispiele
**Je ein Wild, ein Relikt oder Zyklop und ein DuelReel sind pro Spin garantiert.** [BELEGT]
Die klassische dritte Hacksaw-Stufe: alles, was vorher zufällig war, ist jetzt sicher.

**Kaufmenü, vollständig** [BELEGT]:

| Platz | Name | Preis | Wirkung |
|---|---|---|---|
| 1 | BonusHunt FeatureSpins | 3× | höhere Scatter-Dichte |
| 2 | Godly FeatureSpins | 50× | Kernmodifikator garantiert, keine Freispiele |
| 3 | Hades Havoc | 80× | Bonus 1 direkt |
| 4 | Zeus Fury | 300× | Bonus 2 direkt |
| 5 | Deadly FeatureSpins | **1.000×** | Zugang zur Epic-Stufe |

1.000× ist der zweitteuerste Kaufpreis im Hacksaw-Katalog. Die dritte Stufe (Eternal
Destruction) steht nicht als eigener Direktkauf im Menü — sie ist über Deadly FeatureSpins
erreichbar. [UNSICHER, ob garantiert oder nur wahrscheinlich]

## Paytable

| Klasse | Symbole | Wert bei 5 gleichen | Beleg |
|---|---|---|---|
| Niedrig | Kartenwerte 10–A | 1× (alle gleich) | [BELEGT] |
| Hoch | Kelche, Schädel, Kerberos, Hades, Zeus | 7,5× – 15× | [BELEGT] |
| Wild | — | 20× | [BELEGT] |

Reihenfolge: Kartenwerte → Kelch → Schädel → Kerberos → Hades → Zeus → Wild.
(Die Reihenfolge der fünf Hochsymbole untereinander ist aus der Aufzählung abgeleitet,
nicht einzeln belegt. [UNSICHER])

**Die Hochsymbole zahlen hier 7,5× bis 15×** — das ist ein ganz anderes Niveau als bei Supreme
Zeus (0,5×–0,8×) oder Rise of Fortuna (1,5×–6×). Der Grund: Eternal Duel hat keine zweite
zahlende Symbolklasse (keine Münzen), der Ertrag muss über die reguläre Paytable mal
Walzenmultiplikator laufen. **Wer eine Münz- oder Reveal-Ebene einbaut, muss die Paytable
abflachen; wer nur Multiplikatoren hat, muss sie hochhalten.** Das ist an diesen drei
Hacksaw-Titeln direkt ablesbar und für die eigene Mathe-Auslegung brauchbar.

Fünf Premiumsymbole, davon **drei Figuren** (Kerberos, Hades, Zeus) und zwei Gegenstände
(Kelch, Schädel).

## Thema und Welt

Griechische Mythologie als **Zweikampf zweier Sphären**: Zeus (Himmel) gegen Hades
(Unterwelt).

**Figuren:** Zeus, Hades, Kerberos (dreiköpfiger Höllenhund), Zyklop.
**Objekte:** Kelche, Schädel, Relikte, gebrochener Stein.

**Räumliche Anordnung:** Zeus ist **oben**, in kühles Himmelblau gehüllt. Hades **schaut von
unten herauf**, in Rot und gebrochenem Stein. [BELEGT] Das Feld liegt zwischen ihnen — die
vertikale Bildachse ist die Achse des Konflikts. Das ist eine sehr direkte Übersetzung von
Thema in Bühnenaufbau und für den Nachbau leicht kopierbar: **zwei Antagonisten, einer oben,
einer unten, das Feld dazwischen.**

Namensfeld: *Hades Havoc*, *Zeus Fury*, *Eternal Destruction*, *Godly FeatureSpins*,
*Deadly FeatureSpins*. Die Kaufnamen tragen dieselbe Zweiteilung wie die Bonusrunden — *Godly*
zieht zu Zeus, *Deadly* zu Hades.

## Visuell — soweit aus Bildern erkennbar

**Quellenlage: nur Textbeschreibung der Reviewseite. Keine eigenen Screenshots ausgewertet.**
Alles hier ist [UNSICHER].

- **Farbschema als Konfliktachse.** Zeus = kühle Blautöne, Hades = Rot plus gebrochener Stein.
  [BELEGT als Textaussage] Das ist eine **Zwei-Farben-Opposition**, die vermutlich bis in die
  Bonusrunden durchgezogen wird: Hades Havoc rot, Zeus Fury blau. Genau die Regel aus
  `zustand-hacksaw-live.md` — jede Bonusrunde eine eigene Farbe, durchgezogen vom Emblem bis
  in den Hintergrund. **Hier ist die Farbwahl aber nicht frei, sondern durch die Figuren
  vorgegeben.** Das ist der bessere Weg: die Rundenfarben stehen fest, bevor die Runden
  entworfen werden.
- **Tonfall:** die Quelle spricht von „sweeping grandeur", „ethereal majesty" und „real
  gravitas". Übersetzt: großformatig, pathetisch, ernst. Kein Comic-Register wie bei den
  „Ze"-Zeus-Titeln.
- **Rahmen:** unbekannt.
- **Walzenfeld** hell oder dunkel: unbekannt. Bei blau oben und rot unten muss das Feld
  farblich neutral bleiben, sonst kippt es auf eine Seite. [UNSICHER]
- **Logo:** unbekannt.

## QUELLEN

- bigwinboard.com/eternal-duel-hacksaw-gaming-slot-review/ — Raster, 19 Linien, RTP-Stufen,
  Volatilität, Hit Rate 30,6 %, Einsatzspanne, Max Win, komplette Paytable, DuelReels-Mechanik
  mit Multiplikatorspanne, FS-DuelReels mit Werten 2–10, alle drei Bonusrunden mit
  Mindestspinzahlen, alle fünf Kaufpreise, gameid 2148, Figurenbeschreibung und Farbachse
- `references/games/_catalog/hacksaw.md` §23, §7, §8 — Katalogeinordnung, DuelReels-Familie
- `references/art/_evidence/zustand-hacksaw-live.md` — Farbe pro Bonusrunde
- Demo: `https://static-live.hacksawgaming.com/launcher/static-launcher.html?gameid=2148&channel=desktop&language=en&partner=bigwinboard&mode=demo&token=123`

## OFFEN — was nur im laufenden Spiel zu klären ist

1. **Wie sieht ein VS-Symbol aus** und wie sieht die Expansion aus? Wächst es, oder wird die
   Walze ausgetauscht? Wie lange dauert die Animation?
2. **Wie wird das Duell gezeigt?** Zwei Walzen treten gegeneinander an — läuft eine Animation
   zwischen ihnen? Blitz, Stoß, Zahlenvergleich? Das ist der Kern des Spiels und muss live
   dokumentiert werden.
3. **Farbachse prüfen:** ist Hades Havoc tatsächlich rot und Zeus Fury blau? Und welche Farbe
   hat Eternal Destruction, wenn beide besetzt sind? (Kandidat: Violett/Gold als Mischung — das
   wäre ein direkt übertragbares Rezept für eine dritte Stufe.)
4. **Zustandsvergleich** nach `zustand-hacksaw-live.md`: vier Zustände fotografieren, jeweils
   Hintergrund, Rahmen, Walzenfeld.
5. **Relikt und Zyklop** — was tun sie? Die Quelle nennt sie nur als Garantieinhalt.
6. **Walzenmultiplikator-Anzeige:** wo steht die Zahl? Über der Walze, auf der Walze, an der
   Seite? Wie wird das Wachsen bis ×999 gezeigt?
7. **Deadly FeatureSpins (1.000×)** kaufen: führt er wirklich zu Eternal Destruction, oder ist
   es ein aufgeladener Einzelspin?
8. **Position von Zeus und Hades** im laufenden Spiel — sind sie dauerhaft sichtbar oder nur
   im Intro? Reagieren sie auf Gewinne?
9. **Fünf Hochsymbole** fotografieren und die Wertreihenfolge aus der Paytable bestätigen.
10. **Der 96,42-%-RTP** ist der höchste im Katalog. Ob sich das im Spielgefühl bemerkbar macht
    (mehr kleine Treffer), lässt sich nur über eine längere Spinreihe beurteilen.
