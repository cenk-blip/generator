# AgroCulture — Relax Gaming, 2026-08-13

## Steckbrief

| Feld | Wert | Beleg |
|---|---|---|
| Raster | **6 Walzen, ungleiche Höhe — Quellen widersprechen sich** (siehe unten) | [UNSICHER] |
| Auszahlungsmodell | **1.024 Ways** | [BELEGT] beide Quellen einig |
| RTP | **96,10 %** Standard, je nach Markt abweichend | [BELEGT] |
| Volatilität | medium-high | [BELEGT] |
| Max Win | 10.000× | [BELEGT] |
| Trefferquote | **unbekannt** | — |
| Einsatzspanne | 0,10 bis 100 | [BELEGT] bigwinboard |
| Demo | `bigwinboard.com/agroculture-relax-gaming-slot-review/` (kein freier Launcher mit ID) | [BELEGT] |

**Der Rasterwiderspruch — ungelöst und wichtig.**

| Quelle | Muster | Ways-Rechnung |
|---|---|---|
| bigwinboard | **2-6-6-6-6-2** | 2·6·6·6·6·2 = **5.184** ≠ 1.024 |
| `_catalog/relax.md` §2 (casinowizard, slotcatalog) | **2-4-4-4-4-2** | 2·4·4·4·4·2 = **1.024** ✓ |

Beide Quellen nennen übereinstimmend **1.024 Ways**. Nur das Muster 2-4-4-4-4-2 geht rechnerisch
auf. **Die wahrscheinlichste Erklärung:** das Grundraster ist 2-4-4-4-4-2, und die inneren
Walzen **wachsen im Bonus auf 6 Positionen** — bigwinboard hätte dann den Ausbauzustand notiert.
Das ist eine plausible Deutung, **kein Befund**. Im Spiel abzuzählen.

**Bonuskauf-Preise** [BELEGT] bigwinboard — **fünf** Plätze, alle bisher unbekannt gewesen

| Name | Preis | Was er kauft |
|---|---|---|
| Bonus Reels | ×10 | erhöhte Bonuschance |
| **Abduction Spins** | ×45 | Bonusrunde direkt |
| **Beam 'N' Bank Spin** | ×50 | die zweite Bonusrunde direkt |
| Regular Bonus | ×70 | Hauptrunde über den Mothership Bonus Decider |
| Super Bonus | ×150 | Hauptrunde in der Super-Fassung |

**Die Preise sind auffallend niedrig.** ×150 für die Spitzenstufe, gegenüber Hacksaws ×250 bis
×1.000, Paperclips ×300 bis ×1.000 und Nolimit Citys ×600 bis ×6.666. Relax verkauft seine
Bonusrunden zu einem Bruchteil.

## Mechanik

Basisspiel: 6 Walzen ungleicher Höhe, 1.024 Ways.

**Der eine Kniff — eine Instanz entscheidet, welche Bonusrunde man bekommt.**

Der Ablauf [BELEGT bigwinboard]:

1. **4 oder mehr Scatter** lösen den **Mothership Bonus Decider** aus.
2. Der Decider vergibt zunächst **8 bis 32 Freispiele** — eine sehr weite Spanne.
3. Danach **wählt er zufällig** zwischen **Abduction Bonus** und **Beam 'N' Bank Bonus**,
   jeweils auch in einer Super-Fassung.

**Warum das strukturell interessant ist.** Es gibt **keine Scatter-Leiter**. Die übliche
Grammatik (3 Scatter = Runde 1, 4 = Runde 2, 5 = Runde 3) ist hier ersetzt durch **einen
Trigger, der in eine Verzweigung führt**. Welche Runde man spielt, entscheidet sich **nach**
dem Auslösen.

Das hat drei Folgen:
- Der Moment des Auslösens ist **nicht** der Moment der Auflösung. Es gibt einen zweiten
  Spannungspunkt.
- Die **Spinzahl** wird ebenfalls erst danach gezogen (8 bis 32 — Faktor 4 Unterschied).
- Beide Runden sind **gleichwertig**, nicht gestaffelt. Es gibt keine „bessere" Runde, sondern
  zwei verschiedene.

**Für den Kunden übertragbar:** Eine Auslosung zwischen gleichwertigen Runden ist billiger als
eine Leiter, weil sie **keine Balancing-Treppe** braucht. Und sie erzeugt einen zusätzlichen
Moment, für den kein neues Bauteil nötig ist — der Decider ist ein Bildschirm.

**Die beiden Runden im Detail** [BELEGT bigwinboard]:

**Abduction Bonus** — garantierte **volle Wild-Walzen**. Genudgte Reihen bauen einen
**progressiven Multiplikator** auf, der auf Gewinne mit Wild angewandt wird; in der
Super-Fassung auf **alle** Gewinne.

**Beam 'N' Bank Bonus** — die **mittleren Walzen** lassen Münzen fallen (**1× bis 100×**), die
**äußeren Walzen** tragen Multiplikatoren und **Persistent Collectors**, die die Münzen während
sogenannter **Stepper-Sequenzen** einsammeln.

**Der zweite Kniff steckt hier: räumliche Arbeitsteilung.** Mitte = Preise, außen = Sammler.
Das ist bei einem 6-Walzen-Raster mit ungleicher Höhe naheliegend (die äußeren Walzen sind nur
2 Positionen hoch und taugen kaum für Symbolkombinationen) — und es gibt den schmalen
Außenwalzen eine eigene Funktion, statt sie nur mitlaufen zu lassen. **Ein sehr sauberer Weg,
ein asymmetrisches Raster zu rechtfertigen.**

**Wild:** volle Wild-Walzen im Abduction Bonus.
**Scatter:** ab 4.

## Bonusrunden

Zwei gleichwertige Runden plus die Super-Fassungen, alle über den Decider erreichbar.

| Runde | Kaufpreis | Freispiele | Was sich ändert |
|---|---|---|---|
| **Mothership Bonus Decider** | ×70 (Regular) / ×150 (Super) | **8 bis 32** | vergibt Spins, wählt dann eine der beiden Runden |
| **Abduction Bonus** | ×45 direkt | aus dem Decider | volle Wild-Walzen garantiert; Nudges bauen progressiven Multiplikator |
| **Beam 'N' Bank Bonus** | ×50 direkt | aus dem Decider | Münzen 1×–100× in der Mitte, Sammler außen |
| Super-Fassungen | über ×150 | — | Abduction Super: Multiplikator gilt für **alle** Gewinne |

**Die Freispielspanne 8 bis 32 ist die weiteste im ganzen Bestand** (Mental II: 8–14, 9–17,
10–20). Ein Faktor 4 zwischen bestem und schlechtestem Ausgang bedeutet: die Rundenlänge ist
selbst ein Preis.

## Paytable

[BELEGT] bigwinboard.

| Klasse | Symbole | 6 gleiche |
|---|---|---|
| Niedrig | Kartenwerte **Q bis A** (also nur vier, nicht fünf) | **0,5×** Einsatz |
| Hoch | **Hühner, Kühe, Schafe, Hunde, Aliens** | **2,5× bis 5×** Einsatz |

**Bemerkenswert:** nur **Q, K, A** plus vermutlich J als Royals — die Quelle schreibt „Q-A".
Vier Niedrigsymbole statt der üblichen fünf. [UNSICHER] ob die 10 fehlt.

**Der Alien ist ein Premiumsymbol**, steht also im selben Register wie die Nutztiere. Damit
trägt die Paytable die Themenkollision (Bauernhof trifft Ufo) selbst mit.

Rangfolge innerhalb der Premiums: unbekannt. Werte für kürzere Kombinationen: unbekannt.

Auch hier: 5× für sechs gleiche gegen eine Decke von 10.000×. Die Paytable trägt nichts zur
Höhe bei.

## Thema und Welt

**Alien-Entführung auf dem Bauernhof.** Zwei Welten, die das Spiel gegeneinander schneidet:
Hof unten, Raumschiff oben.

**Orte** [BELEGT]:
- **Basisspiel:** „Traditional red wood barn sitting in the countryside, surrounded by
  sunflowers, a windmill" — rote Holzscheune, Sonnenblumen, Windmühle.
- **Bonus:** an Bord eines **Mutterschiffs**, bemannt mit **Tieren in Raumanzügen** („a
  mothership crewed by animals in space suits").

**Figuren:** Hühner, Kühe, Schafe, Hunde, Aliens — und dieselben Tiere im Raumanzug.

**Objekte:** Scheune, Sonnenblumen, Windmühle, Traktorstrahl („Beam"), Raumschiff, Münzen.

**Das ist ein sehr sauber gebauter Themenzuschnitt, und der Grund gehört ins Protokoll:** Die
Bonuswelt ist nicht ein beliebiger zweiter Schauplatz, sie ist der **kausale Gegenort** zum
ersten. Das Mutterschiff entführt die Tiere vom Hof — die zweite Welt entsteht aus der
Handlung der ersten. Für einen Themengenerator ist das die beste verfügbare Regel zur
Erzeugung einer Bonuswelt: **nicht „ein anderer Ort", sondern „wohin die Handlung führt".**

## Visuell — soweit aus Bildern erkennbar

> **Achtung: aus der Textbeschreibung einer Reviewseite, nicht aus Screenshots und nicht aus
> dem laufenden Spiel.** Eigene Aufnahmen liegen nicht vor.

Belegt [BELEGT bigwinboard]:
- **Ausführung:** „**glossy good looks**" — glänzend, hochglanzgerendert.
- **Handschrift:** „nicely drawn touches and light-hearted moments" — zeichnerische Details,
  humorvolle Momente.
- **Basisspielszene:** rote Holzscheune, Landschaft, Sonnenblumen, Windmühle.
- **Bonusszene:** Raumschiffinneres mit Tieren in Raumanzügen.

**„Glossy" ist die wichtigste Angabe, weil sie eine Gegenposition markiert.** Paperclip arbeitet
belegt **matt** (`paperclip-motorways.md` §2: „mattes Spritzguss-Plastik, keine harten weißen
Speculars"). Relax geht hier ausdrücklich in die andere Richtung.

**Das ist keine Qualitätsfrage, sondern eine Familienfrage.** `paperclip-motorways.md` hält
bereits fest, dass die Outline-Regel familienabhängig ist und nicht universell. Der
Glanz-Befund hier ist der zweite Beleg derselben Art: **es gibt kein Hausrezept, das für alle
Studios gilt.** Was es gibt, ist die Forderung, dass ein Set **eine** Entscheidung konsequent
durchhält. Ein glänzendes Set ist kohärent, wenn **alles** glänzt.

Nicht belegt: Palette und Hex-Werte, Konturbehandlung, Anzahl der Tonwerte, Textur, Rahmen
ja/nein, Helligkeit des Walzenfelds, Logo-Behandlung.

## QUELLEN

- `https://www.bigwinboard.com/agroculture-relax-gaming-slot-review/` — Raster 2-6-6-6-6-2 (im
  Widerspruch zur Ways-Zahl), 1.024 Ways, RTP 96,1 %, Volatilität, Max Win, Einsatzspanne,
  **alle fünf Kaufpreise**, **Paytable mit Royals 0,5× und Premiums 2,5–5× für 6 gleiche**,
  **Mothership Bonus Decider mit 8–32 Freispielen und Zufallsauswahl**, Abduction Bonus und
  Beam 'N' Bank Bonus im Detail inkl. Münzwerten 1×–100× und Persistent Collectors,
  Szenenbeschreibungen für Hof und Raumschiff wörtlich, „glossy good looks"
- `references/games/_catalog/relax.md` §2 — Kurzeintrag, Raster 2-4-4-4-4-2 mit der ausdrücklichen
  Rechnung 2·4·4·4·4·2 = 1.024, Quellen casinowizard/slotcatalog/bigwinboard, 2 Bonusrunden,
  RTP marktabhängig
- `references/art/_evidence/paperclip-motorways.md` §2 — matte Oberfläche als Gegenposition zum
  Glanz-Befund

## OFFEN — was nur im laufenden Spiel zu klären ist

Demo: über `bigwinboard.com/agroculture-relax-gaming-slot-review/` oder
`slotcatalog.com/en/slots/agroculture`. **Relax hat keinen offenen Launcher mit tauschbarer
game-ID** wie Hacksaw — der Zugang läuft über eingebettete Demos auf Reviewseiten.

**Der Rasterwiderspruch — zuerst zu klären**
1. **Positionen abzählen.** Ist das Grundraster 2-4-4-4-4-2 oder 2-6-6-6-6-2?
2. **Wachsen die Walzen im Bonus?** Wenn ja, von welchem auf welchen Zustand, und in welcher
   Runde? Das würde beide Quellen versöhnen.
3. Wie viele Ways zeigt der Infoscreen an, und ändert sich die Zahl während des Bonus?

**Der Mothership Bonus Decider — der Grund, diesen Titel zu spielen**
4. **Wie sieht der Decider aus?** Ein eigener Bildschirm, ein Overlay, ein Rad, eine Sequenz?
   Das ist ein zusätzliches Bildsystem und die Frage, wie teuer es ist.
5. **Wie werden die 8 bis 32 Freispiele gezogen?** Zählt eine Zahl hoch, dreht ein Rad, fällt
   etwas? Zeit per PTS messen. **Eine Spanne mit Faktor 4 verlangt einen guten Ziehmoment** —
   sonst ist die Enttäuschung bei 8 zu groß.
6. **Wie wird die Rundenwahl inszeniert?** Es ist die zweite Ziehung im selben Moment. Laufen
   beide nacheinander oder gleichzeitig?
7. Sieht der Spieler vorher, welche Runden zur Wahl stehen?
8. **Wie oft fällt die Super-Fassung?** Über 20 bis 30 Auslösungen mitzählen.

**Die beiden Bonusrunden**
9. Beide direkt kaufen (×45 und ×50) und aufnehmen. **Sind es wirklich zwei gleichwertige
   Runden**, oder ist eine spürbar stärker?
10. **Abduction Bonus:** Wie sieht eine volle Wild-Walze aus? Wie wird der progressive
    Multiplikator über die Nudges aufgebaut und angezeigt?
11. **Beam 'N' Bank Bonus:** Wie ist die räumliche Arbeitsteilung sichtbar gemacht — sehen die
    mittleren Walzen anders aus als die äußeren? **Das ist der interessanteste Layoutpunkt des
    Spiels:** vier Walzen mit Preisen, zwei mit Sammlern, alle im selben Rahmen. Wie werden sie
    optisch getrennt?
12. Was ist eine **Stepper-Sequenz**? Aus der Quelle geht nur der Name hervor.
13. Wie sehen die **Persistent Collectors** aus, und wie wandern die Münzen zu ihnen? Zeit
    messen.

**Der Weltenwechsel Hof zu Raumschiff**
14. **Beide Szenen aufnehmen und nebeneinanderlegen.** Zentrale Frage: Wie viel ist wirklich
    neu? Neuer Hintergrund ist sicher — aber auch neuer Rahmen? Neues Walzenfeld? Neue Symbole?
15. **Bekommen die Tiersymbole im Bonus Raumanzüge?** Die Quelle sagt, das Mutterschiff sei
    „crewed by animals in space suits". Wenn die **Zahlsymbole** umgezogen werden, ist das eine
    Abweichung von der Regel aus `zustand-hacksaw-live.md` (Symbolvokabular bleibt konstant) —
    und dieselbe Abweichung, die Le Fisherman mit Smokeys Meerjungfrauenkostüm zeigt.
    **Zwei unabhängige Belege würden diese Regel aufweichen. Genau prüfen.**
16. Hat jede der beiden Runden eine eigene Leitfarbe?

**Visuelle Grundaufnahme**
17. **Den Glanz vermessen.** Wo sitzen die Speculars, wie hart sind sie, wie viele pro Symbol?
    Das ist die Gegenmessung zur matten Paperclip-Oberfläche und für die Familienfrage wichtig.
18. Palette in Hex, für beide Szenen getrennt.
19. **Ein Schattenton für die ganze Szene** (Signal 1, `kohaesion.md`) — bei glänzenden
    Oberflächen und Tageslicht besonders leicht zu verletzen.
20. Konturbehandlung: dunkle Outline oder Keyline?
21. Rahmen vorhanden? Wenn ja, welches Bauteil (Scheunentor? Zaun? Schleusenring)?
22. Walzenfeld hell oder dunkel, über welche Dimension abgesetzt?
23. Logo-Behandlung.

**Datenlücken**
24. **Trefferquote** — in keiner Quelle.
25. Rangfolge der fünf Premiums, Werte für kürzere Kombinationen.
26. Fehlt die 10 unter den Royals, oder schreibt die Quelle nur ungenau „Q-A"?
27. Multiplikatorspanne im Abduction Bonus.
