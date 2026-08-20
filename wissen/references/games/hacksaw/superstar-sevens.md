# Superstar Sevens — Hacksaw Gaming, 2026-02-19

## Steckbrief

| Feld | Wert | Beleg |
|---|---|---|
| Raster | **6 Walzen, Zeilenzahl unbekannt** | [BELEGT] bigwinboard nennt nur die Walzenzahl |
| Auszahlungsmodell | Cluster Pays | [BELEGT] bigwinboard |
| RTP | 96,37 % — Varianten 94,27 / 92,38 / 86,21 | [BELEGT] bigwinboard |
| Volatilitaet | mittel, 3/5 | [BELEGT] bigwinboard |
| Max Win | 10.000× | [BELEGT] bigwinboard |
| Hit Rate | unbekannt | — |
| Einsatzspanne | 0,10 bis 100 | [BELEGT] bigwinboard |
| gameid | **2138** | [BELEGT] iframe der Review-Seite |

**Bonuskauf**

| Position | Preis |
|---|---|
| BonusHunt FeatureSpins | 3× |
| Juiced! FeatureSpins | 50× |
| Reel Charge | 100× |
| Lucky Strike | 250× |

Die Zeilenzahl fehlt in allen erfassten Quellen. Bei Cluster Pays mit 6 Walzen sind 5 Zeilen
das Hacksaw-Hausmass (Le-Reihe, Pray for Six, Epic Ze Zeus alle 6×5) `[UNSICHER]`.

## Mechanik

Cluster Pays. Die Auszahlung braucht laut Paytable **13 oder mehr** gleiche Symbole fuer den
Hoechstwert — das ist eine ungewoehnlich hohe Clusterschwelle. Zum Vergleich: die Le-Reihe
zahlt ab 5 verbundenen Symbolen.

**Der Kniff: der Multiplikator ist ein Zaehler, kein Objekt.**

Ablauf:

1. Gewinnsymbole verschwinden (Kaskade).
2. Jede Kaskade fuellt einen **Cascade Counter**.
3. Der Zaehlerstand multipliziert am Ende der Kette die **Gesamtauszahlung**.
4. **Blitzsymbole** loesen zusaetzliche Kaskaden aus und treiben damit den Zaehler, ohne
   dass ein Gewinn noetig waere.

Das ist die **sparsamste Multiplikator-Umsetzung im ganzen Hacksaw-Katalog** — sie braucht
kein einziges zusaetzliches Symbol-Asset. Ein Zaehler am Rand, eine Zahl, fertig. Alle
anderen Titel im Katalog haengen den Multiplikator an ein Objekt: Muenze, Wild, Walze,
Feldposition. Hier gibt es nur einen Zustand ausserhalb des Feldes.

Fuer den Kunden ist genau das interessant: **maximale Mechanik-Wirkung bei minimalem
Asset-Aufwand.** Wenn Zeit pro Spiel der Engpass ist, ist das die Bauform mit dem besten
Verhaeltnis.

Wild: substituiert alle Symbole. [BELEGT] bigwinboard

## Bonusrunden

Drei Runden, 3/4/5 Scatter, **alle drei mit 10 Freispielen**. Die Staffelung laeuft also
nicht ueber die Laenge.

### Reel Charge — 3 Scatter, Kauf 100×
10 Freispiele. Grundstufe.

### Lucky Strike — 4 Scatter, Kauf 250×
10 Freispiele. Zweite Stufe.

### Juicy Joltz — 5 Scatter, Hidden Epic
10 Freispiele. Nicht kaufbar.

**Was sich zwischen den Runden mechanisch aendert, ist in den erfassten Quellen nicht
genannt** `[UNSICHER]`. Nach Hausmuster (siehe `_catalog/hacksaw.md`) wird bei Hacksaw in
solchen Faellen gestaffelt ueber: mehr Blitzsymbole, ein nicht zurueckgesetzter Cascade
Counter, oder ein garantiertes Blitzsymbol je Spin. Welche der drei Varianten hier greift,
ist offen und muss im Spiel geklaert werden.

Die Namen geben einen Hinweis: *Reel Charge* (Aufladung), *Lucky Strike* (Blitzschlag),
*Juicy Joltz* (Stromstoss) — alle drei sind Elektrizitaetsbegriffe, was zum Blitzsymbol
passt. „Juiced!" heisst auch der Sonderspin im Kaufmenue.

## Paytable

`[BELEGT]` bigwinboard, ab 13 gleichen Symbolen:

| Rang | Symbol | Wert |
|---|---|---|
| Hoch | Kronen, Diamanten | bis 100× |
| Niedrig | 10–A, Limetten, Wuerfel, Kirschen | ab 15× |

Die Quelle fasst die Spanne als „15× bis 100× bei 13+ Symbolen" zusammen; die Zuordnung
einzelner Symbole zu Werten ist nicht belegt `[UNSICHER]`.

Werte fuer kleinere Cluster: unbekannt. Bei Cluster Pays ist die Staffel nach Clustergroesse
der eigentliche Kern der Paytable — die fehlt hier vollstaendig.

**Bemerkenswert:** die niedrigen Symbole sind gemischt — Kartenwerte **und** Fruechte
**und** Wuerfel. Das ist ungewoehnlich. Normalerweise bildet eine Klasse einen geschlossenen
Satz. Hier laufen zwei Vokabulare (Spielkarten, Spielautomaten-Klassik) im selben Rang.
Passt zum Retro-Arcade-Thema, das beides zitiert.

## Thema und Welt

Retro-Arcade und klassischer Spielautomat. Die Review nennt es „a timeless arcade-style game
that brings the retro age of casinos back to life." [BELEGT]

Objektvokabular: Siebenen (im Titel), Kronen, Diamanten, Limetten, Kirschen, Wuerfel,
Kartenwerte, Blitze. Das ist bewusst das Standard-Inventar des Fruechte-Slots.

**Kein erzaehlender Stoff, keine Figuren.** Das trennt Superstar Sevens von fast allen anderen
Titeln der Auswahl. Es gibt keinen Grug, keinen Mike, keinen Hades. Das Thema ist eine
Epoche, kein Ort und keine Person.

Der Zusatz „Superstar" und der Hinweis der Review auf Musik legen ein Disco-Register nahe
(1970er), waehrend „Arcade" eher auf die 1980er zeigt. Die Quelle relativiert das selbst: die
Musik sei „a bit unusual" statt ausgepraegt Disco. `[UNSICHER]`

## Visuell — soweit aus Bildern erkennbar

> **Aus Screenshots und Review-Text, nicht aus dem laufenden Spiel.**

Die Review ist hier ungewoehnlich karg und sagt im Kern: das Spiel sieht absichtlich alt aus.

- **Hintergrund** „plain", typisch fuer Retro-Slots. [BELEGT] Also **keine Szene** — eine
  Flaeche. Das ist der Gegenentwurf zu Jaws of Justice (Weltraum) oder Dynasty of Death
  (Thronsaal), beide aus demselben Studio und demselben Halbjahr.
- **Symbole** „classic yet jagged slot symbols". [BELEGT] „Jagged" — kantig, gezackt. Das
  spricht gegen die grosszuegig verrundeten Formen, die Paperclip nutzt
  (`paperclip-motorways.md` §2), und gegen die weichen Cartoon-Formen bei Grug.
- **Grundhaltung** „an old-fashioned-ish looking game" mit „a lightly modernised spin", damit
  es nicht „characterless" wirkt. [BELEGT] Das ist eine explizite Gratwanderung: das Studio
  wollte alt aussehen, aber nicht leer.
- **Palette, Rahmen, Walzenfeld, Logo, Textur, Licht** unbekannt.

**Fuer uns der wichtigste Punkt an diesem Titel:** er zeigt, dass Hacksaw auch die Variante
„flacher Hintergrund, klassische Symbole, kein erzaehlter Ort" fuehrt. Wenn wir Zeit sparen
muessen, ist das die Bauform, die am wenigsten Hintergrundarbeit verlangt — und laut Review
funktioniert sie, solange die Symbole selbst Charakter haben. Genau umgekehrt zu unserem
bisherigen Reflex, Qualitaet ueber Hintergrunddetail zu erzeugen (vgl.
`paperclip-motorways.md` §4).

## QUELLEN

- bigwinboard.com/superstar-sevens-hacksaw-gaming-slot-review/ — Paytable-Spanne,
  Einsatzspanne, Kaufpreise, RTP-Stufen, Beschreibung der Optik
- `references/games/_catalog/hacksaw.md` §26 — Mechanik, Bonusrunden, gameid, Bewertung der
  Multiplikatorloesung
- `references/art/_evidence/paperclip-motorways.md` §2, §4 — Gegenprobe Form und Hintergrund

## OFFEN — was nur im laufenden Spiel zu klaeren ist

Launcher: `https://static-live.hacksawgaming.com/launcher/static-launcher.html?gameid=2138&channel=desktop&language=en&partner=bigwinboard&mode=demo&token=123`

1. **Zeilenzahl feststellen.** Steht in keiner Quelle. Einfach abzaehlen.
2. **Cluster-Staffel aus der Paytable abschreiben** — ab wie vielen Symbolen wird gezahlt,
   welche Stufen gibt es, wo sitzt der Sprung. Das ist die wichtigste fehlende Zahl.
3. **Wo sitzt der Cascade Counter und wie sieht er aus?** Das ist der Kern des Spiels und
   zugleich das billigste denkbare Asset. Wenn Hacksaw es schafft, damit Spannung zu
   erzeugen, ist die Loesung fuer uns direkt kopierbar. Konkret: Rand oder Mitte, Zahl oder
   Balken oder Leiste, animiert bei jedem Schritt oder nur beim Sprung, Farbwechsel bei
   Schwellen.
4. **Wie unterscheiden sich die drei Bonusrunden?** Die Quelle sagt es nicht. Live pruefen:
   Startzaehler, Blitzhaeufigkeit, Reset-Verhalten des Counters.
5. **„Plain" pruefen.** Ist der Hintergrund wirklich eine Flaeche, oder eine sehr reduzierte
   Szene? Verlauf, Textur, Vignette? Und aendert er sich in den Bonusrunden — bei einem
   flachen Basishintergrund waere das der billigste moegliche Zustandswechsel.
6. **„Jagged" konkretisieren.** Kantenwinkel, Konturstaerke, ob es ueberhaupt Konturen gibt.
   Fuer den Prompt-Baukasten braucht es Merkmale, nicht das Adjektiv.
7. **Gibt es einen Rahmen?** Bei „Retro-Arcade" waere ein Automatengehaeuse naheliegend —
   das waere zugleich der Rahmen und die ganze Szene.
8. **Logo-Behandlung** und ob es die Rahmensilhouette bricht (Hausmuster laut
   `hacksaw-live.md` §2).
9. **Blitzsymbol** — Aussehen, Einschlag-Animation, wie es die Zusatzkaskade ausloest.
10. **Bedien-Assets** gegen Wanted (1067) pruefen. Bei einem Retro-Thema waere die
    Versuchung gross, auch das HUD alt aussehen zu lassen — die These aus `hacksaw-live.md`
    sagt, dass Hacksaw das nicht tut. Guter Testfall.
