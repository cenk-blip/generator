# Outsourced: Payday — Nolimit City, 2024-12-17

> Demo ab 2024-12-03. Sub-Marke **Nolimit Labs** — die Reihe fuer kleinere Titel.
> Der aelteste und zugleich mildeste Titel der NLC-Auswahl.

## Steckbrief

| Feld | Wert | Beleg |
|---|---|---|
| Raster | **5 Einzelpositionen** (DB: `1-1-1-1-1`) — ein Foerderband mit 5 Symbolen pro Spin, darueber ein Greifarm | [BELEGT] NLC-DB, bigwinboard |
| Auszahlungsmodell | **kein Walzenmodell.** Der Greifer zieht ein Symbol vom Band; haelt er es fest, wird der Preis ausgezahlt | [BELEGT] |
| RTP | 96,00 % — Varianten 94,01 / 92,02 / **84,04** | [BELEGT] bigwinboard |
| Volatilitaet | **bigwinboard 6/10 „medium"** — mildester Titel der NLC-Auswahl; Varianzindex 11.08 | [BELEGT] |
| Max Win | 10.000× | [BELEGT] |
| Hit Rate | **15,08 %** | [BELEGT] NLC-DB |
| Freispielfrequenz | **1 zu 94** — mit Abstand die haeufigste Bonusrunde der NLC-Auswahl | [BELEGT] NLC-DB |
| Einsatzspanne | 0,20 bis 100 | [BELEGT] bigwinboard |
| Demo | `https://nolimitcity.com/demo?game=Payday` — tableId `Payday` | [BELEGT] |

**Mechaniken laut Datenbank:** xGOD®, xBet®

**Bonuskauf** `[BELEGT]` bigwinboard — **acht Plaetze**

| Ebene | Position | Preis |
|---|---|---|
| Booster | Safe Claw Mode | **1,6×** |
| Booster | Three Claws, One Spin | **4×** |
| Booster | xBet | **6×** |
| Booster | Five Claws, One Spin | **10×** |
| Buy | Claw Spins | **35×** |
| Buy | Clawier Spins | **150×** |
| Buy | Clawiest Spins | **400×** |
| Buy | God Mode | **997×** |

Wieder das Nolimit-Muster: **vier billige Booster unterhalb des billigsten Bonuskaufs**, dann
drei Bonusstufen, dann God Mode. Und wieder die Komparativ-Reihe:
*Claw* → *Clawier* → *Clawiest*.

**997× ist kein Zufall** — es liegt knapp unter 1.000×. Nolimit nutzt Preise, die als Ergebnis
einer Rechnung lesbar sind (vgl. Golden Shower 1.969×, Highway to Hell 162×).

## Mechanik

**Es gibt keine Walzen und keine Auszahlungslinien.** Das ist der radikalste Entwurf in
dieser gesamten Sammlung.

1. Auf einem **Foerderband** am unteren Bildrand liegen **fuenf Symbole**.
2. Darueber haengt ein **Greifarm**.
3. Der Greifer faehrt herunter und **greift zufaellig ein Symbol**.
4. **Haelt er es fest**, wird der zugehoerige Preis ausgezahlt. **Laesst er es fallen**, gibt
   es nichts.

**Der Kniff: die gesamte Spannung liegt in einer einzigen Ja/Nein-Frage, und diese Frage hat
eine physische Antwort.**

Ein normaler Slot loest Spannung ueber Kombinatorik auf — welche Symbole, in welcher
Anordnung, auf welcher Linie. Payday ersetzt das durch **eine Geste**: der Greifer haelt oder
er haelt nicht. Jeder kennt das aus der Spielhalle, und jeder weiss, dass der Greifer
meistens loslaesst.

**Fuer den Kunden ist das der wichtigste Titel dieser Auswahl, wenn es um Aufwand geht.**

- **Symbolsatz**: fuenf sichtbare Objekte statt zwanzig.
- **Kein Raster**, keine Zellen, keine Fugen, keine Walzenanimation.
- **Keine Gewinnlinien**, keine Cluster-Markierung, keine Kaskade.
- Die gesamte Animation ist **ein Arm, der herunterfaehrt, greift und hochfaehrt.**

Trotzdem: 10.000× Max Win, 96 % RTP, volle Kaufmenue-Architektur mit acht Plaetzen.
**Das ist der Beweis, dass die Menge an Assets nicht ueber die Produktqualitaet entscheidet.**

Der Preis dafuer ist die **niedrigste Trefferquote der NLC-Auswahl (15,08 %)** — vier von
fuenf Spins enden damit, dass der Greifer loslaesst. Ohne die Vertrautheit der Geste waere
das unertraeglich; weil aber jeder Greifautomaten kennt, ist das Danebengreifen **erwartet**
und damit ertraeglich.

**Uebertragbar:** wenn eine Mechanik aus dem Alltag stammt, darf sie haerter sein, weil der
Spieler ihre Ungerechtigkeit schon akzeptiert hat.

## Bonusrunden

Eine Runde in drei Kaufstufen, plus ein Kaufmodus.

### Claw Spins — Kauf 35× / 150× / 400× (drei Stufen)
Der Greifer holt das **Bonussymbol, ohne es fallen zu lassen**: **3 Spins**, jedes weitere
Bonussymbol gibt **+3 Spins**. `[BELEGT]` `_catalog/nolimit.md`

Die drei Kaufstufen (*Claw* / *Clawier* / *Clawiest*) unterscheiden sich in den Quellen nicht
weiter — vermutlich in der Startzahl der Spins oder der Preisverteilung auf dem Band
`[UNSICHER]`.

### Safe Claw Mode — Booster, Kauf 1,6×
Ein Modus, in dem der Greifer **nicht loslaesst**. Also: die Kernspannung des Spiels wird
gegen Geld abgeschaltet.

**Das ist eine bemerkenswerte Kaufoption.** Sie verkauft nicht mehr Gewinn, sondern
**weniger Frust** — und sie kostet 1,6×, also fast nichts. Der Spieler kann sich fuer den
Preis von anderthalb Einsaetzen die Sicherheit kaufen, dass der Greifer haelt. Dass so etwas
funktioniert, sagt viel ueber die emotionale Wirkung der Grundmechanik.

**Freispielfrequenz 1 zu 94** — der Bonus kommt im Schnitt alle 94 Spins. Zum Vergleich:
*Outsourced* (der Vorgaenger) liegt bei 1 zu 355. **Faktor 3,8 zwischen zwei Titeln derselben
Reihe.** Payday ist bewusst als milder Titel angelegt.

## Paytable

`[BELEGT]` bigwinboard:

| Objekt | Wert |
|---|---|
| **Preissymbole** — je Symbol ein eigener Wert | **2× bis 1.000×** |

Es gibt **keine Hoch-/Niedrig-Klassen und keine Kombinationen.** Jedes Symbol traegt einen
eigenen Preis, und dieser Preis wird ausgezahlt, wenn der Greifer es haelt.

**Das ist die einfachste Paytable in der ganzen Sammlung** — eine Liste aus Objekt und Zahl,
ohne Kombinationsstufen, ohne 3/4/5-of-a-kind, ohne Clustergroessen. Ein Anfaenger versteht
sie in fuenf Sekunden.

Die Spanne 2× bis 1.000× ist dabei sehr weit (Faktor 500). Bei einem einzigen gezogenen
Symbol pro Spin muss sie das auch sein: die gesamte Varianz des Spiels steckt darin, **welches**
Symbol auf dem Band liegt.

## Thema und Welt

Fabrik und Billigproduktion — Fortsetzung von *Outsourced* (2024-08).

Ort: eine **Fabrikhalle** mit Foerderband und Greifautomat.
Objekte: Plastikwaren, Konsumartikel, Greifarm, Foerderband.
Figuren: in den Quellen nicht genannt.

Bonusnamen: *Claw Spins*, *Clawier Spins*, *Clawiest Spins*, *Safe Claw Mode*. **Alles aus
einem einzigen Wort** — „claw", viermal gebeugt. Das ist Namensbildung auf dem
Minimalniveau, und sie funktioniert, weil das Wort die Mechanik ist.

Der Titel *Payday* spielt auf Zahltag an — die Fabrikarbeit wird ausgezahlt.

**Reihenbefund:** *Outsourced* (08/2024) → *Outsourced: Payday* (12/2024) →
*Outsourced 2 — Balkan Engineering* (2026). Drei Titel, ein Thema, **drei voellig
verschiedene Mechaniken** (Ways mit Print Spins / Greifautomat / Ways auf 4×5). Nolimit
behandelt das Thema als Marke und die Mechanik als frei — genau umgekehrt zu Push Gaming, das
die Mathematik behaelt und das Thema tauscht.

**Fuer den Kunden sind das die zwei moeglichen Sparstrategien:**
1. **Thema behalten, Mechanik tauschen** (Nolimit) — spart Konzept- und Marketingarbeit.
2. **Mechanik behalten, Thema tauschen** (Push, Paperclip) — spart Entwicklung und
   Mathematik.
Die zweite ist fuer ihn die richtige, weil sein Engpass Zeit pro Spiel ist, nicht Ideen.

## Visuell — soweit aus Bildern erkennbar

> **Aus Screenshots und Review-Text, nicht aus dem laufenden Spiel.**

- **Medium** „**scribbly**, in a good way, cartoon graphics". [BELEGT] bigwinboard

  **„Scribbly" ist der brauchbarste Einzelbegriff aus dieser Review.** Es heisst: sichtbar
  gekritzelt, mit unruhiger, nicht nachgezogener Linie. Also ausdruecklich **keine saubere
  Vektorkontur**, sondern eine Handschrift, die ihre Entstehung zeigt.

  Das ist die dritte Konturvariante in dieser Sammlung, neben:
  - dunkle, saubere Comic-Kontur (Grug Make Fire, Pigeon Mail)
  - heller Keyline ohne Kontur (Motor Ways)
  - **unruhige Kritzellinie (Payday)**

  Und die dritte ist fuer uns die interessanteste, weil sie **das Gegenteil dessen ist, was
  ein Bildmodell von sich aus liefert.** Modelle glaetten. Eine absichtlich unsaubere Linie
  muss aktiv verlangt werden — und sie ist zugleich das staerkste Signal gegen den Eindruck
  „automatisch erzeugt".
- **Ort** „a factory floor". [BELEGT]
- **Aufbau** das Foerderband mit fuenf Symbolen sitzt **am unteren Rand** des Spielbereichs,
  der Greifer darueber. [BELEGT] Also eine **waagerechte Komposition** statt eines Rasters —
  das ganze Bild ist anders organisiert als ein Slot.
- **Haltung** „playfulness tinged with punishment". [BELEGT] Verspieltheit mit einem Stich
  ins Strafende — das ist die Grundhaltung des ganzen *Outsourced*-Stoffs.
- **Palette, Rahmen, Logo, Textur, Licht** unbekannt.

## QUELLEN

- bigwinboard.com/outsourced-payday-nolimit-city-slot-review/ (2024-12-02) — Symbolwerte,
  Einsatzspanne, RTP-Varianten, vollstaendige Kaufpreisliste mit Booster-Ebene, „scribbly",
  Aufbau des Spielbereichs
- `references/games/_catalog/nolimit.md` §36 — Mechanik, Claw Spins, Safe Claw Mode,
  Freispielfrequenz, tableId, Sub-Marke Labs
- `references/games/nolimit-city/outsourced.md` — Vorgaenger, Reihenvergleich

## OFFEN — was nur im laufenden Spiel zu klaeren ist

Demo: `https://nolimitcity.com/demo?game=Payday`

1. **Den kompletten Greifvorgang aufzeichnen — Timing in Sekunden.** Das ist die zentrale
   Aufgabe. Ein Spin besteht aus: Band faehrt, Greifer positioniert sich, faehrt herunter,
   greift, hebt, **haelt oder laesst los**. Jeder dieser Schritte hat eine Dauer, und die
   Gesamtdramaturgie haengt vollstaendig daran.
   **Das ist die reinste Studie zu Anticipation, die im gesamten Bestand verfuegbar ist** —
   weil hier nichts anderes ablenkt. Kein Raster, keine Linien, keine Kaskade. Nur Warten.
2. **Wie lange dauert der Moment zwischen Greifen und Fallenlassen?** Und gibt es ein
   Wackeln, ein Rutschen, ein Zoegern? Bei einem echten Greifautomaten ist genau dieses
   Zoegern der Kern.
3. **Ist der Ausgang vorher erkennbar?** Also: gibt es Anzeichen (Greifposition, Griffweite),
   die dem Spieler erlauben zu ahnen, was passiert? Falls nein — wie erzeugt das Spiel
   trotzdem Spannung?
4. **„Scribbly" konkretisieren.** Linienstaerke, Gleichmaessigkeit, ob dieselbe Linie ueber
   Symbole, Hintergrund und Maschine laeuft. **Und ob die Linie animiert zittert** (Boiling
   Line) — das waere das staerkste Merkmal und in der Herstellung sehr teuer.
5. **Safe Claw Mode kaufen (1,6×)** und den Unterschied ansehen. Wenn der Greifer immer
   haelt, wie fuehlt sich das Spiel an? Und wird der Modus visuell markiert?
6. **Wie sieht der Bonusmodus aus?** 3 Spins, keine Walzen — was passiert dort ueberhaupt?
7. **Wo stehen die Preiswerte?** Auf den Symbolen selbst, ueber ihnen, in einer Liste am
   Rand? Bei einer Paytable aus Objekt-plus-Zahl ist das die einzige Anzeige, die es braucht.
8. **Die Komposition ausmessen.** Ein waagerechtes Band statt eines Rasters — wie viel
   Bildflaeche bekommt es, was fuellt den Rest, wo sitzt das HUD?
9. **Acht Kaufplaetze** ansehen und mit Dead Men Walking vergleichen (ebenfalls acht) —
   ist es dasselbe Menue-Bauteil?
10. **Direktvergleich mit Outsourced (tableId `Outsourced`)** — wie viel Asset wurde
    uebernommen, obwohl die Mechanik voellig anders ist?
