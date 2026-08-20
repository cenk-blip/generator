# Golden Shower — Nolimit City, 2026-01-27

> Demo ab 2026-01-20.

## Steckbrief

| Feld | Wert | Beleg |
|---|---|---|
| Raster | 6×5 | [BELEGT] NLC-DB, bigwinboard |
| Auszahlungsmodell | **Cluster Pays** — einer der wenigen Cluster-Titel im NLC-Katalog | [BELEGT] |
| RTP | 96,04 % | [BELEGT] |
| Volatilitaet | **bigwinboard 10/10 „extreme"**; Varianzindex 23.82 | [BELEGT] |
| Max Win | **19.999×** | [BELEGT] NLC-DB |
| Hit Rate | **21,13 %** | [BELEGT] NLC-DB |
| Einsatzspanne | 0,20 bis 100 | [BELEGT] bigwinboard |
| Demo | `https://nolimitcity.com/demo?game=GoldenShower` — tableId `GoldenShower` | [BELEGT] |

**Mechaniken laut Datenbank:** xTra™ (nur eine — ungewoehnlich wenig fuer Nolimit)

**Bonuskauf** `[BELEGT]` bigwinboard, praeziser als der Katalog

| Position | Preis |
|---|---|
| Bonus Hunt | 2× |
| Steamy Spin | 20× |
| Steamier Spin | 80× |
| **6 Gold Spins** | 90× |
| **8 Gold Spins** | 200× |
| Lucky Draw Gold Spins | 257× |
| **10 Gold Spins** | 500× |
| Steamiest Spin | **1.969×** |

**Der Preis 1.969× ist krumm und absichtlich so.** Nolimit setzt bei Einzelspin-Kaeufen
regelmaessig unrunde Zahlen (vgl. Highway to Hell „Lucky Draw 162×", Tanked 3 „Lucky Dip
325×"). Ein krummer Preis liest sich als errechnet, nicht als gesetzt — er signalisiert, dass
hinter dem Menue eine Mathematik steht und kein Marketing.

**Namensschema der Kaufoptionen:** *Steamy* → *Steamier* → *Steamiest*. Komparativ und
Superlativ als Preisstufen. Nolimit nutzt das in mehreren Titeln (*Sweatshop Spins* →
*Sweatiershop Spins* bei Outsourced). **Ein Adjektiv, drei Stufen, keine Erfindungsarbeit.**

## Mechanik

6×5 Cluster Pays.

**Der Kniff: der Multiplikator klebt an der Position, nicht am Symbol — und er verdoppelt
sich selbst.**

1. Nach jeder Aufloesung bekommt **jede geraeumte Position** einen Multiplikator **×2**.
2. Liegt dort schon ein Wert, **verdoppelt** er sich.
3. Deckel: **×999**.
4. Symbole, die zum Gewinncluster **passen, aber nicht Teil davon sind**, werden zu **Wilds**.

Punkt 1 und 2 zusammen ergeben eine Exponentialkurve auf Zellebene: 2, 4, 8, 16, 32, 64, 128,
256, 512, 999. Zehn Raeumungen derselben Zelle reichen bis zum Deckel. Auf einem
Kaskadenfeld ist das erreichbar — und genau deshalb steht die Volatilitaet bei 10/10.

Punkt 4 ist der zweite, weniger offensichtliche Entwurf: **passende Symbole ausserhalb des
Clusters werden bestraft, indem sie zu Wilds werden.** Das klingt wie eine Belohnung, ist aber
eine Raeumung — das Symbol verschwindet als Zahlsymbol und wird zum Joker. Es erhoeht die
Wahrscheinlichkeit kuenftiger Cluster und beschleunigt damit die Positionsmultiplikatoren.

**Vergleich im Bestand:**
- Golden Shower: **×2 pro Raeumung, multiplikativ**, Deckel ×999
- Outsourced (NLC): **+1 pro Print Spin, additiv**
- Grug Make Fire (Hacksaw): **×3 beim zweiten Brand**

Drei Studios, dieselbe Grundidee (Position mit Gedaechtnis), drei verschiedene Wachstums-
funktionen. **Fuer den Kunden ist die Wachstumsfunktion der eigentliche Stellhebel:** additiv
gibt ein ruhiges, planbares Spiel, multiplikativ gibt Extremwerte. Dieselben Assets, voellig
verschiedene Kurven.

Drei Spezialsymbole `[BELEGT]` `_catalog/nolimit.md`:

| Symbol | Wirkung |
|---|---|
| **Steam** | waehlt ein Symbol und wertet **alle** seine Vorkommen auf |
| **Floater** | raeumt bei einer Nullrunde alles **ausser einem** Symbol |
| **Drain** | raeumt bei einer Nullrunde **alles** und wertet die Multiplikatoren auf |

Floater und Drain greifen also **nur, wenn nichts gewonnen wurde** — sie sind
Rettungsmechaniken, die einen toten Spin in einen Fortschritt verwandeln. Das ist bei einem
Spiel mit 21 % Trefferquote entscheidend: vier von fuenf Spins zahlen nichts, und ohne
Floater/Drain waeren das vier tote Spins.

**Uebertragbar:** wer eine niedrige Trefferquote fahren will, braucht einen Mechanismus, der
Nullrunden in Zustandsfortschritt umwandelt. Sonst fuehlt sich das Spiel leer an, egal wie
gut der Bonus ist.

## Bonusrunden

**Drei Stufen derselben Runde**, unterschieden nur durch die Spinzahl — hier laeuft die
Staffelung ausnahmsweise ueber die Laenge.

| Runde | Trigger | Spins | Kauf |
|---|---|---|---|
| **6 Gold Spins** | 3 Scatter | 6 | 90× |
| **8 Gold Spins** | 4 Scatter | 8 | 200× |
| **10 Gold Spins** | 5 Scatter | 10 | 500× |

Ueber alle Stufen:
- **Positionsmultiplikatoren bleiben ueber die ganze Runde erhalten** (im Basisspiel werden
  sie pro Spin zurueckgesetzt) — das ist der eigentliche Unterschied zwischen Basis und Bonus.
- Ein Scatter gibt **+1 Spin**.

Zusaetzlich `[BELEGT]` `_catalog/nolimit.md`:
- **Stufe 2** verschaerft den Floater.
- **Stufe 3** setzt den Drain-Multiplikator **immer auf ×999**.

Stufe 3 ist damit qualitativ anders: jede Nullrunde raeumt das Feld und setzt alle
Multiplikatoren auf den Deckel. Das ist der Grund fuer den Preis von 500× und fuer
19.999× Max Win.

**Die Runden in einem Satz:** die Laenge staffelt den Preis, die Sonderregeln staffeln das
Risiko. Beides zugleich — bei Hacksaw und Paperclip ist meist nur eins davon variabel.

## Paytable

`[BELEGT]` bigwinboard:

| Symbole | Wert bei 14+ gleichen |
|---|---|
| Flaschen, Buersten, Grimmige Gesichter, Papierrollen, Urinalsteine, Gummienten, Seifenstuecke | **1× bis 6×** |

Werte fuer kleinere Cluster: unbekannt. Rangfolge der sieben Symbole: unbekannt.

**14+ gleiche Symbole fuer 1× bis 6×** — das ist extrem flach. Auf einem 6×5-Feld (30 Zellen)
sind 14 gleiche Symbole fast die Haelfte des Feldes, und dafuer gibt es maximal das Sechsfache
des Einsatzes. Die gesamte Auszahlung liegt in den Positionsmultiplikatoren.

**Es gibt keine getrennte Hoch-/Niedrig-Klasse.** Sieben Symbole in einer Spanne von 1× bis
6× — die Hierarchie ist flach und ohne sichtbare Klassengrenze. Das unterscheidet Golden
Shower von praktisch allen anderen Titeln dieser Sammlung, wo Kartenwerte und Premiumsymbole
sauber getrennt sind.

**Symbolvokabular:** Flaschen, Buersten, Papierrollen, Urinalsteine, Gummienten, Seifen. Also
**Sanitaerobjekte** — ein geschlossener Satz aus einem einzigen Ort. Dazu ein „grimmiges
Gesicht" als einziges nicht-gegenstaendliches Symbol.

## Thema und Welt

Eine heruntergekommene Gemeinschaftsdusche. Die Review beschreibt „shared facilities at a
cheap, dingy hostel". [BELEGT] bigwinboard

Objekte: Seife, Buersten, Papierrollen, Urinalsteine, Gummienten, Flaschen, Schaum,
ein **rosa Flamingo**.

Der Titel ist ein Doppelsinn (Goldregen / goldene Dusche), und das ganze Spiel ist auf diesem
Witz gebaut. Die Bonusrunden heissen *Gold Spins*, die Kaufoptionen *Steamy/Steamier/Steamiest*
— alles bleibt im Register.

**Fuer den Kunden ist das ein Grenzfall, aber ein lehrreicher.** Nolimit baut regelmaessig
Titel, die ueber ein Tabu funktionieren (Mental, San Quentin, Outsourced). Das ist eine
Marketingstrategie, die Aufmerksamkeit erzeugt, ohne dass ein Cent mehr in die Assets fliesst
— **die Provokation ist das Thema, und das Thema ist gratis.** Ob der Kunde diesen Weg gehen
will, ist seine Entscheidung; dass er billig ist, ist eine Tatsache.

## Visuell — soweit aus Bildern erkennbar

> **Aus Screenshots und Review-Text, nicht aus dem laufenden Spiel.**

- **Zustand der Oberflaechen** Waende „cracked, faded" und „tagged" (also mit Graffiti
  besprueht). [BELEGT] bigwinboard **Rissig, verblichen, besprueht** — drei Alterungsangaben
  fuer dieselbe Flaeche.
- **Objekte** „dubious" Schaum, ein abgenutzter „pink flamingo". [BELEGT]
- **Gesamthaltung** „seedy visuals", ausdruecklich **absichtlich schmuddelig statt poliert**.
  [BELEGT]

**Das ist der interessanteste visuelle Befund in dieser Gruppe, weil er unserer bisherigen
Arbeitshypothese widerspricht.** In `paperclip-motorways.md` steht: Qualitaetseindruck
entsteht durch Oberflaechenguete und Reduktion. Golden Shower macht das genaue Gegenteil —
Schmutz, Risse, Abnutzung, Verblassung — und ist trotzdem ein erfolgreicher Titel eines
angesehenen Studios.

Die Aufloesung ist vermutlich: **beides ist Konsequenz.** Paperclip zieht „sauber" ohne
Ausnahme durch, Nolimit zieht „schmutzig" ohne Ausnahme durch. Was billig wirkt, ist nicht
Schmutz und nicht Sauberkeit, sondern **Unentschiedenheit** — ein sauberes Symbol auf einem
schmutzigen Hintergrund, oder umgekehrt. Das deckt sich mit dem ersten Signal aus
`kohaesion.md`.

Praktisch heisst das: **Alterung ist ein legitimer Stil, aber sie muss ueber alle Ebenen
laufen** — Hintergrund, Rahmen, Symbole, Zellflaechen, Typografie. Ein verwitterter
Hintergrund unter glatten Symbolen ist der Fehler.

- **Palette, Rahmen, Walzenfeld, Kontur, Logo, Licht** unbekannt.

## QUELLEN

- bigwinboard.com/golden-shower-nolimit-city-slot-review/ (2026-01-19) — Paytable, Einsatzspanne,
  vollstaendige Kaufpreisliste, Beschreibung der Oberflaechen und der Grundhaltung
- `references/games/_catalog/nolimit.md` §12 — Mechanik, Spezialsymbole, Bonusstufen, tableId,
  Varianzindex, Trefferquote
- `references/art/_evidence/paperclip-motorways.md` — Gegenposition zur Oberflaechenfrage
- `references/art/_evidence/kohaesion.md` — Konsequenz als Kohaesionssignal

## OFFEN — was nur im laufenden Spiel zu klaeren ist

Demo: `https://nolimitcity.com/demo?game=GoldenShower`

1. **Wie wird ein Positionsmultiplikator dargestellt?** Er sitzt auf einer **leeren Zelle**,
   nicht auf einem Symbol — das ist der schwierige Teil. Zahl direkt auf dem Zellboden?
   Eigene Kachel? Wie sieht die Zelle aus, bevor sie einen Wert hat? **Diese Frage ist
   uebertragbar auf jedes Spiel mit Zellzustaenden** und aktuell unbeantwortet.
2. **Wie sieht die Verdopplung aus?** ×2 → ×4 → ×8 … Springt die Zahl, zaehlt sie, gibt es
   Farbstufen bei bestimmten Schwellen (etwa ×64, ×256)? Bei einer Exponentialkurve braucht
   es Zwischenmarken, sonst nimmt der Spieler den Fortschritt nicht wahr.
3. **Wie sieht ×999 aus** — der Deckel? Bekommt er eine eigene Behandlung (Gold, Rahmen,
   Animation)?
4. **Floater und Drain in Aktion.** Beides greift **nur bei Nullrunden**. Das ist der Moment,
   in dem das Spiel aus einer Enttaeuschung eine Belohnung macht — dramaturgisch der
   wichtigste Punkt des ganzen Titels. Wie wird der Uebergang von „nichts gewonnen" zu „aber
   dafuer das" inszeniert?
5. **Wie wird ein Cluster bei 14+ Symbolen markiert?** Auf 30 Zellen ist das fast die Haelfte
   des Feldes. Umrandung, Aufleuchten, Verbindungslinien?
6. **Alterung messen.** Laeuft dieselbe Textur ueber Hintergrund, Rahmen **und** Symbole?
   Das ist der Test der These oben. Konkret: Korn, Kratzer, Fleckenmuster auf allen drei
   Ebenen, oder nur auf dem Hintergrund?
7. **Kontur und Walzenfeldhelligkeit** feststellen (Datenpunkt fuer die Regel aus
   `pigeon-mail.md`).
8. **Acht Kaufplaetze ansehen** — Anordnung, Trennung Booster gegen Bonus Buy, Darstellung
   des 1.969×-Preises. Gegenprobe zu Hacksaws Vier-Karten-Menue.
9. **Paytable-Overlay abschreiben** — die vollstaendige Clusterstaffel je Symbol fehlt.
10. **Wie unterscheiden sich die drei Gold-Spins-Stufen visuell?** Sie sind mechanisch fast
    identisch (nur Spinzahl plus eine Sonderregel) — bekommen sie trotzdem eigene Farben und
    Uebergangsbilder?
