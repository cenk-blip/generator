# Highway to Hell — Nolimit City, 2025-04-22

> Demo ab 2025-04-21.

## Steckbrief

| Feld | Wert | Beleg |
|---|---|---|
| Raster | **6×4 plus eine Reihe „Enhancer Cells"** | [BELEGT] NLC-DB |
| Auszahlungsmodell | **Ways** — 1.296 im Grundzustand, steigt beim Freischalten der Enhancer Cells und bei Splits | [BELEGT] |
| RTP | 96,03 % (vier Varianten) | [BELEGT] |
| Volatilitaet | bigwinboard „high"; Varianzindex 16.91 | [BELEGT] |
| Max Win | **20.066×** | [BELEGT] NLC-DB |
| Hit Rate | **27,74 %** — hoechster Wert der NLC-Auswahl | [BELEGT] NLC-DB |
| Einsatzspanne | 0,20 bis 100 | [BELEGT] bigwinboard |
| Demo | `https://nolimitcity.com/demo?game=HighwayToHell` — tableId `HighwayToHell` | [BELEGT] |

**Mechaniken laut Datenbank:** xBet®, xNudge®, xSplit®, xWays®, xTra™ — **fuenf Stueck**,
das dichteste Mechanikpaket der NLC-Auswahl.

**Bonuskauf** `[BELEGT]` bigwinboard

| Ebene | Position | Preis |
|---|---|---|
| Booster | xBet | **2,4×** |
| Booster | Bonus Hunt | **15×** |
| Buy | Hell Spins (3 Scatter) | **60×** |
| Buy | Hell Spins + 1 Hellevator Booster | **100×** |
| Buy | Hell Spins + 2 Hellevator Boosters | **180×** |
| Buy | Hell Spins + 3 Hellevator Boosters | **350×** |
| Buy | Lucky Draw | **162×** |
| Buy | God Mode | **3.800×** |

**Der interessanteste Teil ist die Vierer-Reihe 60× / 100× / 180× / 350×.** Es ist **eine**
Bonusrunde, viermal verkauft — der Unterschied ist die Zahl der mitgelieferten Hellevator
Boosters (0, 1, 2, 3).

**Fuer den Kunden ist das die guenstigste Produktlinie in dieser ganzen Sammlung.** Vier
Kaufmenue-Eintraege mit Preisspanne Faktor 5,8, und dahinter steht **ein einziger
Rundenablauf mit einem Startparameter**. Kein zweites Regelwerk, keine zweite Szene, kein
zweites Emblem-Set — nur eine Zahl zwischen 0 und 3.

Vergleiche das mit Hacksaw, das fuer drei Kaufoptionen drei verschiedene Bonusrunden mit drei
Welten baut (`zustand-hacksaw-live.md`). **Zwei entgegengesetzte Strategien, beide erfolgreich.**
Die Nolimit-Variante kostet weniger Assets, die Hacksaw-Variante mehr Wiederspielwert.

## Mechanik

6×4 mit einer zusaetzlichen Reihe „Enhancer Cells", Ways-Auszahlung ab 1.296.

**Der Kniff: der Avasplit-Effekt — Explosionen machen die Ueberlebenden groesser.**

1. Gewinnsymbole **explodieren** (statt zu kaskadieren).
2. Dabei werden **zufaellig einige der verbleibenden Symbole ausgewaehlt**.
3. Deren **Symbolgroesse steigt um +1** — sie werden also zu Mehrfachsymbolen.
4. Mehr Mehrfachsymbole heisst **mehr Ways**.

Das ist eine Umkehrung der ueblichen Kaskadenlogik. Normalerweise verbessert eine Kaskade das
Feld dadurch, dass **Neues nachfaellt**. Hier verbessert sie das Feld dadurch, dass **das
Bleibende waechst**. Der Gewinn belohnt also nicht die naechste Ziehung, sondern die
gegenwaertige Aufstellung.

Dazu die **Enhancer Cells**: eine eigene Zellenreihe, die sich **mit jedem Gewinn von links
nach rechts oeffnet**. Jede geoeffnete Zelle erhoeht die Ways-Zahl. Damit gibt es einen
zweiten, langsameren Fortschrittsbalken neben dem Avasplit — einen, der ueber mehrere Spins
laeuft.

**Zwei Fortschrittssysteme mit verschiedener Geschwindigkeit** ist eine Bauform, die man
kopieren kann: das schnelle System (Avasplit) liefert die Spannung im einzelnen Spin, das
langsame (Enhancer Cells) die Spannung ueber die Sitzung. Ohne das langsame System wuerde sich
jeder Spin gleich anfuehlen.

**Demon-Symbol** `[BELEGT]` `_catalog/nolimit.md`: raeumt zufaellig Symbole und **wird danach
selbst zu einem Zahlsymbol mit einem Multiplikator in Hoehe der geraeumten Symbolzahl.**
Also: je mehr es zerstoert, desto mehr ist es wert. Wieder dieselbe Idee — Zerstoerung als
Wertquelle.

Die hohe Trefferquote (27,74 %) erklaert sich aus 1.296 Ways plus wachsenden Symbolgroessen:
das Feld trifft oft, aber niedrig (siehe Paytable).

## Bonusrunden

**Nur eine Runde** — und das ist bei Nolimit im Zeitraum die Ausnahme (dort sind drei
Scatter-Stufen Standard).

### Hell Spins — 3 Scatter oder Hellevator Boosters, **8 Freispiele**

Was sich aendert:

- **Hellevator Booster bleiben die ganze Runde auf den Walzen** und tragen einen
  Multiplikator, **der ueber die Runde weiterlaeuft**.
- **Scattermeter**: 3 gesammelte Scatter geben **+2 Spins und einen zusaetzlichen Hellevator
  Booster**.

Die Staffelung passiert also **nicht ueber verschiedene Runden**, sondern ueber die
**Startzahl der Hellevator Boosters** (0 bis 3, ueber das Kaufmenue) und ueber das
Scattermeter (Zuwachs waehrend der Runde).

**Das ist die konsequenteste Umsetzung von „ein Regelwerk, viele Produkte" in dieser
Sammlung.** Eine Runde, ein Ablauf, ein Satz Assets — und trotzdem vier Preispunkte plus ein
Wachstumssystem.

## Paytable

`[BELEGT]` bigwinboard, **6-of-a-kind** (6 Walzen):

| Rang | Symbol | 6 gleiche |
|---|---|---|
| Hoch | fuenf Skelettfiguren | **1× bis 2×** |
| Niedrig | brennende Wuerfel, brennende Spielkarte, **Pik-13**, brennender Schaedel, Daemonengesicht | **0,3× bis 0,6×** |

Werte fuer kleinere Kombinationen: unbekannt. Rangfolge innerhalb der Klassen: unbekannt.

**Extrem flach** — Faktor rund 6,7 zwischen unterstem und oberstem, und selbst das beste
Symbol zahlt nur das Doppelte des Einsatzes bei sechs Gleichen. Das ist die notwendige Folge
von 1.296+ Ways: bei so vielen gleichzeitig zaehlenden Kombinationen muessen die Einzelwerte
minimal sein.

**Merkposten fuer die Kalibrierung:** vergleiche Bash Bros (1.024 Ways, Hacksaw): dort
0,3× niedrig und 1×–2× hoch. **Praktisch identische Zahlen bei praktisch identischer
Ways-Zahl, in zwei verschiedenen Studios.** Das ist keine Stilfrage, sondern Arithmetik —
und damit eine belastbare Faustregel fuer eigene Ways-Spiele.

**Symbolvokabular-Befund:** die niedrigen Symbole sind **keine reinen Kartenwerte**, sondern
Kartenwerte **in Flammen**, plus ein Schaedel und ein Daemonengesicht. „**Pik-13**" ist ein
Detail, das es so nicht gibt (Karten gehen bis 13 = Koenig) — also eine bewusste Verfremdung.
Nolimit thematisiert die Fuellsymbole, statt sie neutral zu lassen. Dasselbe wie Bash Bros
(Graffiti-Kartenwerte), anders als Wanted Dead or a Wild (Papierkarten ohne Kachel).

## Thema und Welt

Skelett-Motorradgang auf der Landstrasse. Die Review nennt eine „**MC Hellbound** motorcycle
gang" „on the open road in a back-of-nowhere USA-type setting". [BELEGT] bigwinboard

Figuren: fuenf Skelette (als Premiumsymbole), auf Motorraedern. Die Review vergleicht die
Anmutung ausdruecklich mit **Ghost Rider** (Marvel). [BELEGT]

Objekte: brennende Wuerfel, brennende Spielkarten, Schaedel, Daemonengesichter, Motorraeder,
Landstrasse.

Der Titel zitiert den AC/DC-Song von 1979. Bonusname *Hell Spins*, Modifikator *Hellevator*
(Hell + Elevator — ein Fahrstuhl in die Hoelle, passend zu einer Zellenreihe, die sich von
links nach rechts oeffnet).

**„Hellevator" ist ein gutes Beispiel fuer Nolimits Namensarbeit:** ein Kofferwort, das
zugleich den Ort (Hoelle) und die Mechanik (Aufwaertsbewegung, Stufen) benennt. Es braucht
keinen Erklaertext.

## Visuell — soweit aus Bildern erkennbar

> **Aus Screenshots und Review-Text, nicht aus dem laufenden Spiel.**

- **Hauptmotiv** Skelettfiguren. [BELEGT] bigwinboard
- **Ort** offene Landstrasse, „back-of-nowhere USA". [BELEGT] Also: Wueste oder Praerie,
  Horizont, Asphalt.
- **Stilreferenz** Ghost Rider — brennende Schaedel, Feuer als Lichtquelle, harte Kontraste.
  [BELEGT]
- **Grundton** „dark, outlaw-themed environment with supernatural elements". [BELEGT]
- **Feuer** durchzieht den Symbolsatz (brennende Wuerfel, brennende Karte, brennender
  Schaedel) — Feuer ist also nicht nur Dekor, sondern das **verbindende Material ueber alle
  niedrigen Symbole hinweg.**

  Das ist ein billiger und wirksamer Kohaesionsgriff: **statt fuenf zusammenhanglose
  Fuellsymbole zu zeichnen, nimmt man fuenf beliebige Objekte und setzt sie alle in Brand.**
  Die gemeinsame Behandlung erzeugt die Zugehoerigkeit, nicht die gemeinsame Kategorie.
  Vergleiche Jaws of Justice, wo fuenf zusammenhanglose Tiere durch den gemeinsamen Kontext
  (Weltraum) zusammengehalten werden — dieselbe Loesung, andere Ebene.

- **Palette, Rahmen, Walzenfeld, Kontur, Logo, Textur** unbekannt.

## QUELLEN

- bigwinboard.com/highway-to-hell-nolimit-city-slot-review/ (2025-04-14) — Paytable getrennt
  nach Klassen, Einsatzspanne, vollstaendige Kaufpreisliste, Beschreibung von Figuren, Ort
  und Stilreferenz
- `references/games/_catalog/nolimit.md` §28 — Avasplit, Enhancer Cells, Demon-Symbol,
  Scattermeter, tableId, Varianzindex, Trefferquote
- `references/games/hacksaw/bash-bros.md` — Paytable-Vergleich bei aehnlicher Ways-Zahl
- `references/art/_evidence/zustand-hacksaw-live.md` — Gegenstrategie bei Bonusrunden

## OFFEN — was nur im laufenden Spiel zu klaeren ist

Demo: `https://nolimitcity.com/demo?game=HighwayToHell`

1. **Wo sitzt die Enhancer-Cell-Reihe** und wie sieht eine geschlossene gegen eine geoeffnete
   Zelle aus? Eine Zusatzreihe ausserhalb des Rasters ist ein Layoutproblem — sie muss
   dazugehoeren, ohne das Feld zu verwirren. **Loesung direkt uebertragbar** auf jedes Spiel
   mit einer Fortschrittsleiste am Feldrand.
2. **Avasplit ansehen.** Wie wird gezeigt, dass ein Symbol um +1 gewachsen ist? Wird die
   Zelle groesser, erscheint eine Zahl, teilt sich das Symbol sichtbar? Bei einem
   Mehrfachsymbol im Ways-Modell muss der Spieler sofort erkennen, wie oft es zaehlt.
3. **Explosion gegen Kaskade.** Nolimit nennt es ausdruecklich Explosion. Ist es wirklich ein
   anderer Effekt als das uebliche Wegfallen, und wie lange dauert er?
4. **Hellevator Booster** — Aussehen, Position, wie der weiterlaufende Multiplikator angezeigt
   wird. Und ob 1, 2 oder 3 Booster visuell voneinander unterscheidbar sind (wichtig, weil
   das die vier Kaufoptionen trennt).
5. **Das Scattermeter.** Wo sitzt es, wie fuellt es sich, wie wird „+2 Spins und ein Booster"
   ausgeloest?
6. **Die vier Kaufstufen im Menue vergleichen.** Bekommt jede ein eigenes Emblem, oder
   unterscheiden sie sich nur durch eine Zahl? **Das ist die Kernfrage** — sie sagt, wie viel
   Asset-Arbeit ein zusaetzlicher Kaufpreispunkt kostet.
7. **Feuer als gemeinsames Material pruefen.** Brennen wirklich alle niedrigen Symbole, und
   ist es dieselbe Flamme (also ein wiederverwendetes Asset) oder je eine eigene?
8. **Bekommt Hell Spins eine eigene Welt?** Bei nur einer Bonusrunde ist das die einzige
   Gelegenheit fuer einen Zustandswechsel.
9. **Paytable-Overlay abschreiben** — Rangfolge der fuenf Skelette und die Werte fuer 3, 4
   und 5 Gleiche.
10. **Bedien-Assets** und Kaufmenue-Aufbau; Gegenprobe zu Hacksaw und Paperclip.
