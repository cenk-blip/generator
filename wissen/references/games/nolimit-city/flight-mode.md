# Flight Mode — Nolimit City, 2025-06-17

Demo seit 2025-06-16. [BELEGT, NLC-Datenbank]

## Steckbrief

| Feld | Wert | Beleg |
|---|---|---|
| Raster | 6×4 — **die vierte Reihe ist gesperrt und enthält Max-Win-Symbole** | [BELEGT] beide Quellen |
| Auszahlungsmodell | **729 Ways** | [BELEGT] bigwinboard |
| RTP | 96,07 % · Betreiberstufen **95,32 / 94,06 / 92,05 / 84,06** — fünf Stufen | [BELEGT] bigwinboard |
| Volatilität | 8/10 · Varianzindex **8.68** — **niedrigster aller 45 erfassten NLC-Titel** | [BELEGT] |
| Max Win | **5.051×** — niedrigster im NLC-Katalog · Wahrscheinlichkeit 1 zu ~2,9 Mio. | [BELEGT] |
| Hit Rate | 20,17 % · Freispielfrequenz 1 zu 209 | [BELEGT] |
| Einsatzspanne | 0,20 – 280 | [BELEGT] bigwinboard |
| Bonuskauf | fünf Booster, fünf Käufe — siehe unten | [BELEGT] bigwinboard |
| Mechaniken | xGOD®, xHole™, xTra™ | [BELEGT] NLC-DB |
| tableId | `FlightMode` | [BELEGT] NLC-DB |
| Demo | `https://nolimitcity.com/demo?game=FlightMode` | [BELEGT] |

**Fünf RTP-Stufen** statt der üblichen drei, mit einem Ausreißer nach unten auf 84,06 %.
Das ist der breiteste RTP-Korridor der ganzen 30er-Gruppe.

**Der niedrigste Max Win und der niedrigste Varianzindex des NLC-Katalogs** — für ein Studio,
das seinen Ruf auf Extremvolatilität baut, ist das die bewusst zahme Ausnahme. Für den Kunden
ein Hinweis: **selbst ein Studio mit klarem Profil braucht Titel, die aus dem Profil fallen.**

## Mechanik

**Next Multiplier** — ein Multiplikator, der **nicht an einer Position klebt**, sondern
**auf das gelegt wird, was als Nächstes hereinfällt.**

Ablauf:
1. Jeder Gewinn erhöht den „next multiplier value" um **+1**. [BELEGT]
2. Dieser Wert wird auf die **neu einfallenden Symbole** gelegt — nicht auf die Positionen,
   auf denen gewonnen wurde. [BELEGT]
3. **Symbolmultiplikatoren sind additiv.** [BELEGT]

**Das ist der Gegenentwurf zu Outsourced 2 und Duck Hunters, die beide Positions­multiplikatoren
verwenden.** Nolimit City hat damit im selben Portfolio zwei entgegengesetzte Träger:

| Titel | Träger des Multiplikators | Folge für den Spieler |
|---|---|---|
| Outsourced 2, Duck Hunters | **Position** | man merkt sich Stellen im Feld |
| Flight Mode | **das nächste Symbol** | man merkt sich einen Wert, keine Karte |

Die Positionsvariante erzeugt eine sichtbare Landkarte auf dem Feld. Die Next-Multiplier-
Variante erzeugt **eine einzige Zahl**, die überall gleichzeitig gilt. Sie ist deutlich
einfacher zu lesen und deutlich billiger darzustellen — und passt damit zum zahmsten Titel des
Katalogs.

### Die weiteren Bausteine

- **Bomb** — explodiert, **wenn keine Gewinnkombinationen mehr da sind**. Entfernt alle
  regulären Zahlsymbole **aus ihrer Reihe und ihrer Walze** (ein Kreuz) und **schaltet das
  Max-Win-Symbol ihrer Walze frei**. [BELEGT]
- **xHole™** — aktiviert sich, **wenn keine Gewinne, keine Bomben und keine Multiplier
  Increaser mehr übrig sind**. Saugt alle Symbole ein und **speit sie mit dem aktuellen
  Next-Multiplier-Wert auf zufällige Positionen aus**. [BELEGT]
- **Multiplier Increaser** — legt **×2 bis ×10** auf den Next Multiplier. [BELEGT]
- **Golden Multiplier Increaser** — verdoppelt ihn. [BELEGT, `_catalog/nolimit.md`]

**Bemerkenswert ist die Auslösereihenfolge.** Bombe und xHole warten ausdrücklich darauf, dass
nichts mehr passiert. Das Spiel hat also eine **festgelegte Abarbeitungskette**:

```
Gewinne  →  Multiplier Increaser  →  Bomben  →  xHole
```

Jede Stufe greift erst, wenn die vorherige leer ist. Für den Spieler heißt das: **ein Spin, der
zu Ende scheint, ist nicht zu Ende.** Das ist ein sehr wirksamer Spannungstrick und kostet nur
eine Reihenfolge im Code — kein einziges zusätzliches Asset.

### Die gesperrte vierte Reihe
Sie enthält **Max-Win-Symbole**, die einzeln über Bomben freigeschaltet werden. [BELEGT]
Einmal freigeschaltete Symbole **bleiben in der Bonusrunde offen**. [BELEGT,
`_catalog/nolimit.md`]

Damit hat das Spiel ein **sichtbares Fernziel am Bildrand** — sechs verschlossene Felder, die
man nach und nach öffnet. Der Max Win ist nicht eine abstrakte Zahl im Regelwerk, sondern ein
Fortschrittsbalken im Feld.

## Bonusrunden

**Eine** Runde, dreistufig über die Scatterzahl.

### Flee Spins
| Scatter | Freispiele | Kaufpreis |
|---|---|---|
| 3 | **6** | 90× |
| 4 | **9** | 220× |
| 5 | **12** | 500× |

[BELEGT] **Der Fortschritt des Next Multiplier bleibt über die ganze Runde erhalten.**
[BELEGT] Freigeschaltete Max-Win-Symbole bleiben offen. [BELEGT]

**Kaufmenü und Booster, vollständig** [BELEGT]:

| Name | Preis | Wirkung |
|---|---|---|
| Scatter Booster | 3,3× | Scatter-Garantie |
| xHole Booster | 6× | xHole-Garantie |
| Print Spins | 11× | Startmultiplikator ×30 |
| Printier Spins | 90× | Startmultiplikator ×268 |
| 6 Freispiele | 90× | Bonus, Stufe 1 |
| Random Spins | 211× | Zufallskauf |
| 9 Freispiele | 220× | Bonus, Stufe 2 |
| Printiest Spins | 270× | Startmultiplikator ×911 |
| 12 Freispiele | 500× | Bonus, Stufe 3 |
| God Mode | **911×** | schaltet **alle Max-Win-Symbole** frei |

**Die Zahl 911 taucht zweimal auf** — als Startmultiplikator der teuersten Print-Stufe und als
Preis des God Mode. Bei einem Flugzeugthema ist das eine Anspielung, die man kennen muss; sie
ist offenbar bewusst gesetzt (dieselbe Kosmetik wie 11.111× / 1.111× bei Outsourced 2).

**Print Spins ×30 / ×268 / ×911 für 11× / 90× / 270×** ist die dritte Preisleiter dieser Art in
der Nolimit-Gruppe (vgl. Outsourced 2, Catfish Hunters). Das Muster ist stabil:
**drei Stufen, Preis etwa mal 8 und mal 3, Nutzen mal 9 und mal 3,4.**

## Paytable

| Klasse | Symbole | Wert bei 6 gleichen | Beleg |
|---|---|---|---|
| Niedrig | Kartenwerte J–A | 0,2× – 0,4× | [BELEGT] |
| Hoch | **Feuerzeuge, Handys, Bowlingkugeln, Hummer, Schwimmwesten** | 0,5× – 1× | [BELEGT] |
| Wild | auf allen Walzen, ersetzt reguläre Zahlsymbole | — | [BELEGT] |

Sehr flache Paytable (max 1×), konsistent mit der Multiplikatorregel aus Outsourced 2.

**Die Hochsymbole sind der interessante Teil.** Feuerzeug, Handy, Bowlingkugel, Hummer,
Schwimmweste — das sind **die Dinge, die man im Flugzeug nicht mitnehmen darf**, plus die
Schwimmweste. Die Symbolauswahl ist ein Witz über Handgepäckvorschriften. Kartenwerte bleiben
hier neutral (J–A), anders als bei Catfish Hunters und Disorder.

Für den Kunden ist das ein sehr billiges Verfahren:

> **Statt Objekte zu suchen, die zum Ort passen, Objekte suchen, die am Ort verboten sind.**
> Das Ergebnis ist automatisch witzig und automatisch thematisch.

## Thema und Welt

**Flugzeug — Kabine, Absturz, Hai.** Satire auf Billigfliegerei.

**Ort im Basisspiel:** die **Rückenlehne eines Vordersitzes**. Das Spielfeld ist buchstäblich
**auf die Rücklehne montiert** — daneben **der Kleiderhaken zum Herausziehen** und **die Haare
des Vordermanns**, die über die Lehne hängen. [BELEGT]

**Das ist der beste Bühnenaufbau der ganzen 30er-Gruppe und der wichtigste einzelne Befund
dieses Dossiers.** Das Walzenfeld ist nicht in eine Szene *gestellt*, es ist **ein Gegenstand
in der Szene** — der Unterhaltungsbildschirm im Flugzeugsitz. Der Rahmen ist damit
selbstverständlich begründet, die Umgebung braucht keine Erklärung, und die Perspektive ist
die des Spielers selbst.

Nach `00-DATENBANK.md` gilt: *ein Rahmen ist entweder ein reales Bauteil oder gar keiner*.
Flight Mode geht einen Schritt weiter — **das ganze Spielfeld ist ein reales Bauteil.**
Für den Kunden ist das ein direkt übertragbares Rezept: einen Gegenstand suchen, der von Haus
aus ein rechteckiger Bildschirm oder ein Raster ist (Sitzbildschirm, Anzeigetafel,
Registrierkasse, Fahrkartenautomat, Fensterfront, Regalwand), und das Spielfeld darin
verankern.

**Ort in der Bonusrunde:** das **Flugzeug ist ins Meer gestürzt**, Überlebende werden von einem
**Hai** bedroht. [BELEGT] Also ein echter Szenenwechsel, nicht nur ein Lichtwechsel.

**Objekte:** Feuerzeug, Handy, Bowlingkugel, Hummer, Schwimmweste, Bombe, Kleiderhaken.

Der Rundenname *Flee Spins* („Fliehen") ist ein Wortspiel auf „free". Der Titel *Flight Mode*
ist der Flugmodus des Handys — und ein Handy ist zugleich Hochsymbol.

## Visuell — soweit aus Bildern erkennbar

**Quellenlage: nur Textbeschreibung der Reviewseite. Keine eigenen Screenshots ausgewertet.**
Alles hier ist [UNSICHER].

- **Register: „scrappy 1990s, Beavis-and-Butthead-type look".** [BELEGT als Textaussage]
  Also **bewusst schludrig gezeichneter Fernsehcartoon der Neunziger** — grobe Linien, flache
  Farben, hässliche Figuren mit Absicht.

  Das ist eine vierte Registerlage neben Hacksaws „cute and friendly", Paperclips
  „light, gamey" und Nolimits sonstiger Karikatur. **Und es ist die interessanteste für den
  Kunden**, weil sie technisch am billigsten ist: ein absichtlich grober Stil verzeiht
  Ungenauigkeit, während ein glatter Stil jede Schwäche zeigt.
- **Bühnenaufbau:** Spielfeld auf der Sitzlehne, Kleiderhaken daneben, Haare von oben.
  Der Bildausschnitt ist also **sehr eng** — kein Panorama, sondern eine Nahaufnahme aus
  Sitzabstand.
- **Zustandswechsel in der Bonusrunde:** vom Kabineninneren zum Meer mit Hai. Vollständiger
  Szenenwechsel, kein Farbwechsel. Damit deckt Flight Mode den teuren Pol ab, während Tiger
  Legends (Tag/Nacht) und Catfish Hunters (Wasser wird golden) den billigen abdecken.
- **Palette:** unbekannt. Flugzeugkabine legt Grau/Beige/Blau nahe; die Absturzszene Blau
  und Rot.
- **Rahmen:** die Sitzlehne. Reales Bauteil im stärksten Sinn.
- **Walzenfeld:** unbekannt, aber als Bildschirm gedacht — vermutlich dunkel mit leichter
  Eigenleuchtkraft.
- **Logo:** unbekannt.

## QUELLEN

- bigwinboard.com/flight-mode-nolimit-city-slot-review/ (2025-06-09) — Raster 6×4 mit
  gesperrter vierter Reihe, 729 Ways, **fünf RTP-Stufen**, Volatilität 8/10, Einsatzspanne
  0,20–280, Max Win 5.051× mit Wahrscheinlichkeit, Freispielfrequenz 1 zu 209, komplette
  Paytable mit allen Hochsymbolen, Next-Multiplier-Regel, Bomben- und xHole-Verhalten
  einschließlich Auslösereihenfolge, Multiplier Increaser ×2–×10, Flee Spins mit 6/9/12,
  **alle fünf Booster- und fünf Kaufpreise**, Beschreibung der Sitzlehnen-Bühne und der
  Absturzszene
- Offizielle NLC-Datenbank — Datum, tableId, Varianzindex 8.68, Hit 20,17 %, xMechanics
- `references/games/_catalog/nolimit.md` §25 — Katalogeinordnung, Golden Multiplier Increaser
- `references/games/00-DATENBANK.md` — Rahmenregel
- Demo: `https://nolimitcity.com/demo?game=FlightMode`

## OFFEN — was nur im laufenden Spiel zu klären ist

1. **Die Sitzlehnen-Bühne fotografieren.** Der wichtigste Auftrag. Wie viel vom Sitz ist zu
   sehen? Wie weit reicht der Bildausschnitt? Wo sitzt der Kleiderhaken relativ zum Feld?
   **Ist das Feld wirklich als Bildschirm gestaltet (Rand, Spiegelung, Pixelraster), oder ist
   die Sitzlehne nur Hintergrund?** Davon hängt ab, ob das Rezept trägt.
2. **Die Haare des Vordermanns** — ein Detail, das über die Feldkante ragt. Nach
   `kohaesion.md` ist ein Element, das die Feldsilhouette bricht, ein starkes Kohäsionssignal.
   **Bricht es hier wirklich die Silhouette, und wie weit?**
3. **Die gesperrte vierte Reihe** fotografieren: geschlossen und geöffnet. Wie sehen die
   Max-Win-Symbole aus? Wie wird „gesperrt" gezeigt — dunkel, vergittert, verdeckt?
4. **Die Abarbeitungskette** filmen: Gewinne → Increaser → Bomben → xHole. Wie lang ist ein
   voll durchlaufender Spin? Gibt es Pausen dazwischen, die die Kette lesbar machen?
5. **xHole** ansehen: wie sieht das Einsaugen und Ausspeien aus?
6. **Der Next-Multiplier-Wert:** wo steht er? Bei einem Wert, der überall gilt, muss er
   prominent sitzen — anders als bei Positionsmultiplikatoren.
7. **Der Absturz-Zustandswechsel:** wie wird der Übergang inszeniert? Gibt es eine
   Zwischensequenz?
8. **Das 90er-Cartoon-Register** an einem Symbol prüfen: Linienstärke, Farbanzahl,
   Schattierung. **Wenn es wirklich zwei Farben pro Objekt und eine grobe Kontur sind, ist
   das der billigste Stil im ganzen Korpus** und für einen schnellen Titelbau interessant.
9. **God Mode (911×)** kaufen und sehen, wie sechs freigeschaltete Max-Win-Symbole aussehen.
10. **Palette messen** (Hex-Werte Kabine und Absturzszene).
