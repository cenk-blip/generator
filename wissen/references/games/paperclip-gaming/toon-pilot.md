# Toon Pilot — Paperclip Gaming, 2026-02-11

> Stake-exklusiv, Stake Engine.

## Steckbrief

| Feld | Wert | Beleg |
|---|---|---|
| Raster | 5×5 | `[BELEGT]` bonustiime, SlotCatalog |
| Auszahlungsmodell | 15 feste Gewinnlinien; **links nach rechts, ab 3 gleichen Symbolen** | `[BELEGT]` bonustiime, SlotCatalog |
| RTP | 96,00 % | `[BELEGT]` bonustiime |
| Volatilitaet | hoch | `[BELEGT]` bonustiime |
| Max Win | 10.000× | `[BELEGT]` bonustiime |
| Hit Rate | **unbekannt** | — |
| Einsatzspanne | 0,10 – 1.000 | `[BELEGT]` bonustiime |
| Demo | `stake.com/casino/games/paperclip-toon-pilot` — keine numerische game-ID | `[BELEGT]` |

Bonuskauf, `[BELEGT]` bonustiime:

| Kauf | Preis | Rolle |
|---|---|---|
| Extra Chance | ×3 | Seitenwette |
| Pilot Bonus | ×100 | Bonusrunde 1 |
| Toon Bonus | ×300 | Bonusrunde 2 |

Drei Plaetze, dieselbe schmale Struktur wie Dungeon Run. Der Katalog fuehrte den Preis der
zweiten Runde noch als unbekannt; bonustiime nennt **×300** `[BELEGT]` — damit ist die Luecke
geschlossen.

## Mechanik

**Der Kniff: der Multiplikator gehoert der Walze, nicht dem Symbol und nicht dem Spiel.**

Ablauf, `[BELEGT]` bonustiime:

1. Ein **Wild** landet auf einer Walze.
2. Es **addiert seinen Multiplikator auf diese Walze** und **schaltet sie fuer den Spin scharf**.
3. Gewinnlinien, die durch eine scharfe Walze laufen, werden entsprechend multipliziert.

Damit gibt es **fuenf getrennte Multiplikatorzustaende** statt einem globalen. Das erzeugt eine
raeumliche Ordnung: es macht einen Unterschied, **wo** ein Wild landet, nicht nur **dass** es
landet. Eine Linie kann durch zwei aufgeladene Walzen laufen, eine andere durch keine.

**Warum das gestalterisch dankbar ist.** Ein globaler Multiplikator braucht ein einziges
Anzeigefeld, das ausserhalb des Spielfeldes sitzt und deshalb nie richtig dazugehoert. Ein
Walzen-Multiplikator sitzt **auf der Walze**, also im Bild. Der Zustand des Spiels ist damit im
Spielfeld ablesbar statt in einer Randleiste. Fuer den Kunden ist das ein guenstiger Weg,
Zustaende sichtbar zu machen, ohne HUD-Flaeche zu verbrauchen.

**Verwandtschaft im Korpus.** Cybersaurus haengt den Multiplikator an den **Symboltyp**,
Breakout (Nolimit) ebenso, Toon Pilot an die **Walze**, Puppetmaster an eine
**Aufdeckungssequenz**, Hot Ross und The Count (Hacksaw) an **Ueberdeckung**. Fuenf Traeger fuer
dieselbe Groesse. Die Wahl des Traegers ist die eigentliche Designentscheidung — nicht die
Spanne.

## Bonusrunden

Zwei Runden. Beide bauen auf Walzen-Multiplikatoren, unterscheiden sich im **Startzustand**.

### Pilot Bonus — 3 Bonussymbole — Kauf ×100
- Freispiele. **Wilds addieren Multiplikatoren auf ihre Walze, und diese bleiben ueber die
  ganze Runde bestehen.** `[BELEGT]`
- **Retrigger:** 3 weitere Bonussymbole geben **+5 Spins, ohne die Multiplikatoren
  zurueckzusetzen.** `[BELEGT]`
- Spinzahl beim Start **unbekannt**.

### Toon Bonus — 4 Bonussymbole — Kauf ×300
- Wie Pilot Bonus, aber **jede Walze startet mit einem Zufallsmultiplikator zwischen ×2 und
  ×100**, bevor ueberhaupt ein Wild gelandet ist. `[BELEGT]`

**Der Unterschied ist der Startwert, nicht die Regel** — dieselbe Bauform wie bei Dungeon Run
(Startstufe) und bei Cybersaurus (Overdrive-Laenge). Paperclip staffelt seine Bonusleitern
durchgehend ueber **Anfangsbedingungen**, nicht ueber neue Mechanik. Das ist mathematisch billig
und visuell billig: es braucht keine zweite Featureszene, nur andere Startwerte.

**Die Persistenz ist der eigentliche Ertragsmotor.** Ein Multiplikator, der die ganze Runde
haelt, macht spaete Spins wertvoller als fruehe. Zusammen mit dem Retrigger, der ausdruecklich
**nicht** zuruecksetzt, entsteht eine Runde, deren Erwartungswert mit jedem Spin steigt. Das ist
die Umkehrung der ueblichen Kurve, bei der jede Bonusrunde gleich viel wert ist.

Der Preisabstand ×100 zu ×300 bezahlt damit: den Aufbau ueberspringen. Bei ×2 bis ×100 je Walze
kann Toon Bonus mit fuenf aufgeladenen Walzen starten, wo Pilot Bonus bei null anfaengt.

## Paytable

**Keine Symbolwerte in den Quellen.** bonustiime nennt ausdruecklich keine.

Belegt:

| Element | Beleg |
|---|---|
| 15 feste Gewinnlinien, links nach rechts, ab **3** gleichen Symbolen | `[BELEGT]` bonustiime |
| Wild traegt Multiplikator, addiert auf die Walze | `[BELEGT]` |
| Toon Bonus: Startmultiplikator je Walze **×2 – ×100** | `[BELEGT]` |
| Basisspiel-Spanne der Wild-Multiplikatoren | **unbekannt** |

Die Basisspiel-Spanne ist die wichtigste fehlende Zahl. ×2–×100 ist nur fuer den
**Startzustand** der zweiten Bonusrunde belegt — ob Wilds im Basisspiel dieselbe Spanne tragen,
ist offen.

Symbolbestand: **Piloten und Fluggeraete** `[BELEGT]`, Anzahl und Werte **unbekannt**.

## Thema und Welt

**Cartoon-Himmel mit ueberzeichneten Piloten und Fluggeraeten.** `[BELEGT]` Katalog und
bonustiime.

Ort: eine helle Himmels-Skyline. `[BELEGT]` bonustiime spricht von einer „bright cartoon skyline
packed with quirky pilots and flying gadgets".

Objekte: Piloten, Fluggeraete. Welche konkret, ist **unbekannt**.

**Die Themenkopplung ist hier schwaecher als bei den Geschwistertiteln.** Bei Cybersaurus laedt
man Dinosaurier auf, bei Dungeon Run steigt man Stufen auf, bei Puppetmaster zieht jemand
Faeden — jeweils bildet das Thema den Vorgang ab. Bei Toon Pilot ist der Zusammenhang zwischen
„Walze wird scharfgeschaltet" und „Flugzeug" nicht gegeben; das Thema ist Dekor.

Das ist keine Kritik am Titel, sondern ein verwertbarer Kontrast: **Paperclip koppelt Thema und
Mechanik nicht immer.** Fuer den Kunden bedeutet das, dass eine reine Umthematisierung ohne
Mechanikbezug im Markt akzeptiert ist — nuetzlich zu wissen, wenn Zeit knapp ist.

## Visuell — soweit aus Bildern erkennbar

**Quelle: Reviewtext und Screenshots von bonustiime. Nicht aus dem laufenden Spiel.**

Dieser Titel liefert die **konkreteste Stilbeschreibung** im gesamten Paperclip-Satz:

- **Medium** Cartoon. bonustiime verortet es als **„Saturday morning cartoon"** mit moderner
  Animationsglaette und Anklaengen an Arcade-Grafik. `[BELEGT]`
- **Linie** `[BELEGT]` **„clean outlines"** — also **es gibt Konturen**. Das ist ein
  **direkter Gegenbefund zu `paperclip-motorways.md` §1**, wo an keinem Symbol eine dunkle
  Kontur ist und die Trennung ueber einen hellen Keyline plus weichen Schatten laeuft.

  Damit steht fest: **Paperclip hat mindestens zwei Konturregister.** Motor Ways trennt ueber
  Licht, Toon Pilot ueber Linie. Die Regel aus `paperclip-motorways.md` gilt also nicht fuer das
  Haus, sondern fuer den Titel. Das ist der wichtigste Einzelbefund aus diesem Dossier — und er
  ist mit einem Blick im laufenden Spiel zu bestaetigen oder zu widerlegen.

  `[UNSICHER]` insofern, als „clean outlines" auch eine lose Formulierung fuer „klare Silhouette"
  sein kann. Genau deshalb steht es oben auf der Live-Liste.
- **Farbe** `[BELEGT]` **„high contrast colours"** — kontraststark, hell.
- **Form** `[BELEGT]` **„chunky shapes"** — grosse, gedrungene Formen. Das deckt sich mit dem
  Motor-Ways-Befund der grosszuegigen Verrundung und der wenigen Details je Objekt.
- **Grundhaltung** `[BELEGT]` „reduce visual clutter", „prioritizes clarity and focus over
  chaotic visuals". Also **doch** die Reduktionslinie — auf der Ebene der Bildmenge, wenn auch
  nicht auf der Ebene der Kontur.
- **Rahmen** **unbekannt**, ob vorhanden.
- **Walzenfeld hell oder dunkel** **unbekannt**. Bei einem hellen Himmel als Hintergrund ist das
  besonders interessant: nach `hacksaw-live.md` §6.2 muss sich das Feld absetzen, und gegen
  einen hellen Hintergrund geht das am einfachsten ueber den Wert (dunkles Feld). Cash Quest
  loest genau diese Konstellation so.
- **Logo-Behandlung** **unbekannt**.
- **Schattierung, Textur, Licht** **unbekannt** in messbarer Form.

**Prompt-Bausteine aus den belegten Begriffen:**
`clean outlines, high-contrast colours, chunky rounded shapes, Saturday-morning cartoon
readability, low visual clutter`

## QUELLEN

- bonustiime.com/slots/all-slots/toon-pilot/ — RTP, Max Win, Einsatzspanne, Kaufpreis der
  zweiten Runde, Retrigger-Regel, Startmultiplikatoren, Stilbeschreibung
- `references/games/_catalog/paperclip.md` §28 — Katalogeintrag
- `references/art/_evidence/paperclip-motorways.md` §1 — Keyline-statt-Kontur-Befund, hier
  moeglicherweise widerlegt
- Demo: `stake.com/casino/games/paperclip-toon-pilot`

## OFFEN — was nur im laufenden Spiel zu klaeren ist

1. **Kontur oder Keyline — die entscheidende Frage.** `paperclip-motorways.md` §1 haelt fest,
   dass Motor Ways an keinem Symbol eine dunkle Kontur hat und stattdessen mit hellem Keyline
   plus weichem Schatten trennt. bonustiime schreibt fuer Toon Pilot „clean outlines". Beides
   kann nicht fuer dasselbe Haus gelten.

   Konkret zu pruefen: **hat ein Symbol eine dunkle Umrandung, ja oder nein?** Falls ja, ist die
   Keyline-Regel titelgebunden und muss im Skill entsprechend eingeschraenkt werden. Falls nein,
   war „outlines" eine ungenaue Formulierung und die Regel steht.

   Diese eine Beobachtung ist mehr wert als der ganze Rest der Liste.
2. **Wie wird ein aufgeladener Walzenzustand angezeigt?** Der Kern des Titels. Sitzt die Zahl
   oben auf der Walze, laeuft die Walze farbig an, gibt es eine Leiste unter jeder Walze?
   Antwort ist direkt uebertragbar.
3. **Basisspiel-Spanne der Wild-Multiplikatoren.** Nur die Bonus-Startspanne ×2–×100 ist belegt.
4. **Startspinzahl beider Bonusrunden.** In keiner Quelle genannt.
5. **Wie sieht ein Feld aus, in dem fuenf Walzen unterschiedliche Multiplikatoren tragen?**
   Toon Bonus startet so. Das ist ein dichter Zustand — funktioniert die Lesbarkeit noch?
6. **Wie setzt sich das Walzenfeld gegen einen hellen Himmel ab?** Wert, Saettigung oder Textur.
7. **Paytable** aus den Spielinfos.
8. **Vergleich Toon Pilot gegen Motor Ways (01/2026) und Dungeon Run (04/2026).** Drei
   Paperclip-Titel innerhalb von drei Monaten, alle angeblich reduziert, einer davon mit
   Konturen. Nebeneinander gestellt zeigt sich, ob Paperclip zwei Register faehrt oder ob die
   Reviewsprache ungenau ist.
9. **„Chunky shapes" nachmessen.** Verhaeltnis Objektbreite zu Zellbreite, Radien der
   Verrundung. Das sind zwei Zahlen, die sich direkt in einen Prompt uebersetzen lassen.
