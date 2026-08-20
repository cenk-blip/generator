# Das xBoot 2wei! — Nolimit City, 2025-12-16

(Demo-Veröffentlichung 2025-12-15, Review 2025-12-08)

## Steckbrief

| Feld | Wert | Beleg |
|---|---|---|
| Raster | **6 Walzen, 2-3-4-4-3-2** im Startzustand, expandierbar bis **2-4-8-5-4-2** (Walze 3 wächst auf 8 Positionen) | [BELEGT] beide Quellen |
| Auszahlungsmodell | **576 Ways** im Startzustand | [BELEGT] bigwinboard |
| RTP | **95,94 %** / 94,02 % / 92,03 % — ungewöhnlich niedrig für NLC | [BELEGT] |
| Volatilität | **Extreme, 10/10**; Varianzindex **25.53** | [BELEGT] |
| Max Win | **59.999×** | [BELEGT] NLC-DB |
| Trefferquote | **21,75 %**; Freispielfrequenz **1 zu 273**; Max-Win-Chance **1 zu ~25,3 Mio.** | [BELEGT] |
| Einsatzspanne | 0,20 bis 100 | [BELEGT] bigwinboard |
| Mechanikmarken | xBomb®, xWays®, xNudge®, xTra™ | [BELEGT] NLC-DB |
| Demo | `https://nolimitcity.com/demo?game=DasxBoot2` — tableId `DasxBoot2` | [BELEGT] |

**Kaufmenü — acht Positionen** [BELEGT] bigwinboard

| Name | Preis | Art |
|---|---|---|
| Bonus Booster | ×1,5 | Booster |
| Periscope Booster | ×8 | Booster |
| Torpedo Booster | ×20 | Booster |
| **Silent Hunter Spins** | **×80** | Bonusrunde 1 |
| **Wolf Pack Spins** | **×250** | Bonusrunde 2 |
| **Lucky Draw** | **×290** | Zufallsvergabe |
| **Battle of the Atlantic Spins** | **×750** | Bonusrunde 3 |
| **Golden Torpedo Booster** | **×4.500** | Spitzenkauf |

**×4.500 ist der zweithöchste Kaufpreis im gesamten erfassten Bestand** — nur Mental IIs
*God Mode* (×6.666) liegt darüber. Zum Vergleich: Hacksaws teuerster Punkt liegt bei ×2.100
(Max Win Machine), Paperclips bei ×1.000 (Hex Bloom), Tombstone Begins bei ×999. Bei einem
Höchsteinsatz von 100 wäre ×4.500 ein Einzelbetrag von 450.000.

**Die beiden Spitzenwerte gehören beide zu Nolimit City.** Das ist kein Zufall, sondern
Positionierung: NLC verkauft nicht nur Bonusrunden, sondern Zugänge zu Extremzuständen — und
preist sie so, dass klar ist, dass sie nicht für jeden gedacht sind.

Das ist ein Positionierungssignal: **Nolimit City verkauft nicht nur Bonusrunden, sondern
Zugänge zu Extremzuständen** — und preist sie so, dass klar ist, dass sie nicht für jeden
gedacht sind.

## Mechanik

Basisspiel: 6 Walzen in wechselnder Höhe, 576 Ways.

**Der eine Kniff — Periscope Up!, eine Torpedosequenz mit Treffer oder Fehlschuss.**

Der Ablauf [BELEGT `_catalog/nolimit.md` §14]:

1. **Walze 3 fährt aus** — sie wächst von 4 auf bis zu 8 Positionen.
2. Ein **Periscope Wild** landet darauf.
3. Eine **Torpedosequenz** spielt: ein Ziel erscheint, ein Torpedo wird abgefeuert.
4. **Bei Treffer** expandiert das Wild nach oben und **nudged nach unten** — jeder Nudge gibt
   **+1 auf den Multiplikator**.
5. **Bei Fehlschuss** bleibt es ein gewöhnliches 1×1-Wild.

**Warum das mechanisch das Interessanteste in dieser Gruppe ist.** Es gibt einen expliziten
**Fehlschlag-Ausgang**. Fast alle Slotfeatures kennen nur „gut" und „sehr gut" — der
Modifikator landet und wirkt, die Frage ist nur wie stark. Hier kann er **danebengehen**.

Das erzeugt echte Spannung, weil ein Ausgang tatsächlich schlecht sein kann. Und es kostet
nichts: dieselbe Animation, zwei Endzustände. Für einen Kunden, der Bonusrunden spürbar machen
will, ist **ein möglicher Fehlschlag** eines der wirksamsten und billigsten Mittel überhaupt —
vorausgesetzt, die Mathematik ist entsprechend kompensiert.

Der zweite Punkt: **das Raster verändert seine Form**. Walze 3 fährt aus wie ein Periskop. Die
Mechanik und das Thema sind dieselbe Bewegung — genau die Kopplung, die auch Harvest Wilds
auszeichnet (säen, gießen, düngen, ernten).

**Zweistufiger Sammelmechanismus** [BELEGT `_catalog/nolimit.md` §14]:
- **Torpedo Builder** — ein voll besetztes 2-Symbol-Boot im „Ocular" über Walze 5–6 löst aus:
  **3 Spins**, um **4 Torpedoteile** zu sammeln. Bei Erfolg feuert der Torpedo und deckt xWays
  dahinter auf.
- **Golden Torpedo Builder** — goldenes Boot, höherwertige Teile.

Auch hier: ein Sammelvorgang mit **Zeitlimit und möglichem Scheitern**.

**Wild:** Periscope Wild, expandiert und nudged bei Treffer.
**Scatter:** Drei-Stufen-Leiter 3/4/5.

## Bonusrunden

Drei Runden mit **8, 9 und 10 Freispielen** [BELEGT bigwinboard — diese Zahlen waren im Katalog
noch als [UNSICHER] markiert und sind hiermit belegt]. Zusätzliche Scatter geben in **allen**
Runden **+2 Spins**.

### 1. Silent Hunter Spins — 3 Scatter
- **Kaufpreis** ×80
- **Freispiele** **8**
- **Was sich ändert:** **Periscope Up! ist dauerhaft aktiv** [BELEGT].
- **Unterschied:** die Kernmechanik läuft ohne Unterbrechung.

### 2. Wolf Pack Spins — 4 Scatter
- **Kaufpreis** ×250
- **Freispiele** **9**
- **Was sich ändert:** Periscope Up! läuft hier **nur zufällig** statt dauerhaft [BELEGT
  `_catalog/nolimit.md` §14].
- **Unterschied — und das ist ungewöhnlich:** die **teurere** Runde hat die **seltenere**
  Kernmechanik. Der Ausgleich muss aus etwas anderem kommen (der Name deutet auf mehrere
  gleichzeitige U-Boote bzw. mehrere Wilds). **Was genau, ist nicht belegt** und gehört auf die
  Live-Liste. Eine zweite Bonusstufe, die die Hauptmechanik *reduziert*, ist im gesamten
  Bestand ein Einzelfall.

### 3. Battle of the Atlantic Spins — 5 Scatter
- **Kaufpreis** ×750
- **Freispiele** **10**
- **Was sich ändert:** **Periscope Up! wieder dauerhaft aktiv**.
- **Unterschied:** die Spitzenstufe, mit dem längsten Lauf und der durchgehenden Kernmechanik.

## Paytable

[BELEGT] bigwinboard — **10 reguläre Symbole**.

| Klasse | Symbole | Auszahlung |
|---|---|---|
| Niedrig | Kartenwerte 10 bis A (5 Stück) | **0,6× bis 0,9×** für **6 gleiche** |
| Hoch | **5 Figurensymbole** | **1× bis 5×** |
| Wild | Periscope Wild | Wert unbekannt |

**Achtung bei der Lesart:** die Quelle nennt die Niedrigwerte ausdrücklich für **6 gleiche**
(6 OAK), nicht für 5. Bei einem 6-Walzen-Ways-Spiel ist das die volle Länge. 0,6× bis 0,9× für
sechs gleiche ist damit **sehr niedrig** — deutlich niedriger als bei Hacksaw (1× für fünf
gleiche auf fünf Walzen).

Auch die Premiums sind mit maximal 5× niedrig. **Bei einer Decke von 59.999× bedeutet das:
praktisch die gesamte Höhe kommt aus Multiplikatoren und Ways-Explosion, nichts aus der
Paytable.** Das ist die stärkste Ausprägung dieses Musters im ganzen Bestand.

Rangfolge innerhalb der fünf Figuren: unbekannt. Werte für kürzere Kombinationen: unbekannt.

## Thema und Welt

U-Boot-Krieg im Atlantik, Zweiter Weltkrieg. Der Titel ist ein Wortspiel auf den Film
*Das Boot* und die NLC-Mechanikmarke xBomb — Teil zwei einer Reihe.

**Ort:** unter Wasser, **graue trübe Gewässer** [BELEGT], das Innere und Äußere eines U-Boots.
**Figuren:** fünf Besatzungsmitglieder als Premiumsymbole, darunter ein **Kapitän** [BELEGT].
**Objekte:** Periskop, Torpedos, Seeminen, das Boot selbst, das „Ocular" über Walze 5–6.

Die Bonusrundennamen sind militärhistorisch: *Silent Hunter* (U-Boot-Taktik), *Wolf Pack*
(Rudeltaktik), *Battle of the Atlantic* (die Seeschlacht). Drei Begriffe aus einem
geschlossenen Sachfeld — dieselbe Namensmethode wie Nitro Nights (Städte) und Tombstone Begins
(Revolverheldentypen). **Für einen Themengenerator ist das die einfachste verwertbare Regel:
drei Bonusnamen aus einem einzigen Sachfeld ziehen.**

## Visuell — soweit aus Bildern erkennbar

> **Achtung: aus der Textbeschreibung einer Reviewseite, nicht aus Screenshots und nicht aus
> dem laufenden Spiel.** Eigene Aufnahmen liegen nicht vor.

Belegt [BELEGT bigwinboard], teils wörtlich:

| Aspekt | Befund |
|---|---|
| **Palette** | **grau, trüb** — „grey, murky waters" |
| **Wirkung** | „feelings of **claustrophobia** tinged with fear" |
| **Hintergrund** | ein U-Boot in der Tiefe, an dem **Seeminen vorbeitreiben** — „mines drift past an onscreen sub deep" |
| **Figuren** | die Besatzung wirkt „**more frazzled**" als im Vorgänger — nur der Kapitän bleibt „as unshakable as ever" |

**Drei verwertbare Punkte:**

**1. Der Hintergrund ist bewegt und erzählt.** Vorbeitreibende Minen sind kein Dekor, sie sind
eine **Bedrohung im Bild**. Das ist ein sehr billiger Weg, Atmosphäre zu erzeugen: ein paar
Objekte, die langsam durchs Bild ziehen. Vergleiche Nitro Nights (driftende Autos im
Hintergrund) — zwei Studios, dieselbe Lösung.

**2. Eine graue, trübe Palette ist eine bewusste Entscheidung gegen Sättigung.** Das ist im
Slotgeschäft ungewöhnlich, weil Farbe verkauft. Es funktioniert hier, weil das Thema es trägt.
**Für den Kunden ist das die Erlaubnis, entsättigt zu arbeiten** — die Kohäsion ist bei einer
kleinen, entsättigten Palette leichter zu halten als bei einer bunten.

**3. Die Figuren tragen einen sichtbaren Zustandswandel über die Serie.** „More frazzled" —
zermürbter als im ersten Teil. Das ist Figurenentwicklung als Reskin-Begründung: **derselbe
Charakter, sichtbar abgenutzter.** Für eine Fortsetzung ist das der billigste denkbare
Neuheitsgrund. Vergleiche Le Santa (Smokey im Weihnachtskostüm) — dort wechselt das Kostüm,
hier der Zustand.

Nicht belegt: Konturbehandlung, Schattierung, Hex-Werte, Texturbehandlung, Rahmen ja/nein,
Helligkeit des Walzenfelds, Logo-Behandlung.

## QUELLEN

- `https://www.bigwinboard.com/das-xboot-zwei-nolimit-city-slot-review/` — Raster 2-3-4-4-3-2,
  576 Ways, drei RTP-Stufen, Volatilität 10/10, Max Win 59.999×, Freispielfrequenz 1 zu 273,
  Max-Win-Chance 1 zu ~25,3 Mio., Einsatzspanne, **alle acht Kaufpreise inkl. Golden Torpedo
  Booster ×4.500**, **Freispielzahlen 8/9/10 mit Triggern** (im Katalog noch unbelegt),
  +2 Spins durch Zusatzscatter, Paytable mit 10 regulären Symbolen und Werten für 6 OAK,
  Optikbeschreibung wörtlich
- `references/games/_catalog/nolimit.md` §14 — Kurzeintrag, Periscope-Up!-Ablauf, Torpedo
  Builder und Golden Torpedo Builder, Expansion auf 2-4-8-5-4-2, Varianzindex 25.53,
  Trefferquote 21,75 %, Mechanikmarken, tableId
- `references/games/_catalog/nolimit.md` §Muster — Einordnung der Bonusstufen-Namensmatrix

## OFFEN — was nur im laufenden Spiel zu klären ist

Demo: `https://nolimitcity.com/demo?game=DasxBoot2`

**Die Torpedosequenz — der Grund, diesen Titel zu spielen**
1. **Wie lange dauert eine Torpedosequenz?** Ziel erscheint, Torpedo feuert, Treffer oder
   Fehlschuss. Zeit per PTS messen. Das ist die zentrale Zahl: Wenn diese Sequenz bei jedem
   Spin läuft (in *Silent Hunter Spins* ist sie dauerhaft aktiv), bestimmt sie das Tempo der
   ganzen Runde.
2. **Wie ist der Fehlschuss inszeniert?** Das ist der wichtigste Einzelpunkt des Spiels. Ein
   Feature, das danebengehen kann, braucht einen Fehlschlagsmoment, der weh tut, ohne zu
   frustrieren. Zu dokumentieren: Wie lang ist die Pause? Gibt es eine
   Anticipation-Phase, in der der Ausgang noch offen ist? Wie wird das Scheitern quittiert —
   Ton, Bild, Bewegung?
3. **Wie ist das Verhältnis Treffer zu Fehlschuss** über 50 bis 100 Beobachtungen? Falls es im
   Infoscreen steht, dort ablesen.
4. **Wie fährt Walze 3 aus?** Von 4 auf 8 Positionen ist eine Verdopplung — das Raster ändert
   sichtbar seine Form. Zeit messen, Bewegungskurve beschreiben. **Verschiebt sich dabei das
   restliche Layout, oder wächst die Walze über das Feld hinaus?**
5. Wie wird der Nudge nach unten mit dem +1-Multiplikator dargestellt?

**Die beiden Torpedo Builder**
6. **Wo liegt das „Ocular" über Walze 5–6, und wie sieht es aus?** Eine zusätzliche UI-Ebene
   außerhalb des Rasters — thematisiert (Sehrohrblick, Bullauge) oder neutral? Der Name deutet
   auf ein Bullauge, was eine sehr gute Lösung wäre.
7. **Die 3-Spins-Frist zum Sammeln von 4 Torpedoteilen** ist ein Countdown mit Scheiternsrisiko.
   Wie wird der Countdown angezeigt? Wie das Scheitern?
8. Wie unterscheidet sich der **Golden** Torpedo Builder optisch vom normalen?
9. Den ×4.500-Kauf **einmal auslösen** und vollständig aufnehmen. Es ist der teuerste Kaufpunkt
   im ganzen Bestand — was bekommt man dafür zu sehen? Gibt es eine eigene Inszenierung, oder
   ist es dieselbe Sequenz mit besseren Zahlen?

**Die Wolf-Pack-Anomalie**
10. **Warum ist die zweite, teurere Runde die mit der selteneren Kernmechanik?** Das ist im
    ganzen Bestand ein Einzelfall. Zu klären: Was bekommt *Wolf Pack Spins* stattdessen —
    mehrere gleichzeitige Wilds? Höhere Startmultiplikatoren? Der Name legt ein Rudel nahe,
    also Mehrzahl statt Häufigkeit.
11. Alle drei Runden hintereinander kaufen und die Unterschiede belegen.

**Zustandsvergleich**
12. Vier Zustände aufnehmen: Basisspiel und drei Bonusrunden. Wechselt die Szene? Bei
    „grey, murky waters" ist die Bandbreite gering — prüfen, wie NLC drei Runden
    auseinanderhält, wenn die Palette eng ist. **Über Farbe geht es hier kaum; also worüber?**
    Das ist die interessanteste Kohäsionsfrage des Titels.
13. Hat jede Runde eine eigene Leitfarbe, oder arbeitet NLC hier mit Helligkeit statt Farbe?

**Visuelle Grundaufnahme**
14. **Hex-Werte** der grauen Palette. Wie viele Töne wirklich? Bei entsättigten Paletten ist die
    Zahl der Tonwerte wichtiger als die Zahl der Farben.
15. **Ein Schattenton für die ganze Szene** (Signal 1, `kohaesion.md`) — unter Wasser mit
    diffusem Licht gut prüfbar.
16. **Wie treiben die Minen?** Geschwindigkeit, Anzahl, Tiefenstaffelung. Ein bewegter
    Hintergrund mit Parallaxe ist ein konkret nachbaubares Rezept — genau vermessen.
17. Rahmen vorhanden? Bei einem U-Boot wäre ein Schott oder ein Bullauge naheliegend.
18. Walzenfeld hell oder dunkel, und über welche Dimension setzt es sich ab? Bei einer trüben
    grauen Umgebung ist das schwierig — die Lösung ist besonders interessant.
19. Die fünf Besatzungsfiguren einzeln festhalten. **Und wenn möglich den Vorgänger *Das xBoot*
    danebenlegen**, um den „more frazzled"-Wandel konkret zu belegen: was genau ist an den
    Figuren anders?

**Datenlücken**
20. **Wildwert** — nicht belegt.
21. Rangfolge der fünf Figuren, Werte für kürzere Kombinationen.
22. Genaue Multiplikatorobergrenze aus der Nudge-Kette.
