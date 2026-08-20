# Tombstone Begins — Nolimit City, 2026-05-12

(Demo-Veröffentlichung 2026-05-05, Review 2026-05-05)

## Steckbrief

| Feld | Wert | Beleg |
|---|---|---|
| Raster | **4-5-5-5-4** (asymmetrisch, NLC-typisch) | [BELEGT] beide Quellen |
| Auszahlungsmodell | **22 Gewinnlinien** — ausdrücklich **keine** Ways | [BELEGT] bigwinboard |
| RTP | 96,02 % / 94,03 % / 92,03 % | [BELEGT] bigwinboard |
| Volatilität | **hoch, 10/10**; Varianzindex 17.58 | [BELEGT] |
| Max Win | 20.000× | [BELEGT] NLC-DB |
| Trefferquote | **20,45 %**; Freispielfrequenz **1 zu 216**; Max-Win-Chance **1 zu ~217 Mio.** | [BELEGT] |
| Einsatzspanne | **0,20 bis 100** | [BELEGT] bigwinboard |
| Mechanikmarken | xTra™, xSplit®, xNudge® | [BELEGT] NLC-DB |
| Demo | `https://nolimitcity.com/demo?game=TombstoneBegins` — tableId `TombstoneBegins` | [BELEGT] |

**Bemerkung zum Auszahlungsmodell.** 22 feste Linien statt Ways ist bei Nolimit City die
Ausnahme. `_catalog/nolimit.md` zählt nur fünf Linien-Titel gegen eine große Mehrheit an
Ways-Titeln. Bei einem 4-5-5-5-4-Raster mit 23 Positionen ist das eine bewusste Entscheidung
gegen die eigene Hausnorm.

**Kaufmenü — neun Positionen** [BELEGT] bigwinboard

| Name | Preis | Art |
|---|---|---|
| Bonus Booster | ×2 | Booster (erhöht Bonuschance) |
| xNudge Showdown | ×30 | Einzelfeature |
| xNudge Fully Loaded | ×190 | Einzelfeature |
| **Gunslinger Spins** | **×70** | Bonusrunde 1 |
| **Outlaw Spins** | **×200** | Bonusrunde 2 |
| **Lucky Draw** | **×255** | Zufallsvergabe einer Runde |
| **Widowmaker Spins** | **×600** | Bonusrunde 3 |
| Revolver Mayhem | **×999** | Spitzenkauf |

Neun Kaufpunkte gegen Hacksaws vier bis fünf und Paperclips drei bis sieben. **Nolimit City
verkauft sein Featureset in kleineren Scheiben** — das ist die Studio-Signatur im Kaufmenü.
Der *Lucky Draw* (Zufallsvergabe, hier ×255) taucht bei NLC über den ganzen Katalog auf.

## Mechanik

Basisspiel: 4-5-5-5-4, 22 feste Gewinnlinien.

**Der eine Kniff — Symbole, die auf andere Symbole schießen.**

Auf dem Feld landen **Revolver-Symbole**. Jeder Revolver trägt **3 bis 6 Kugeln** [BELEGT].
Pro Spin **feuert jeder Revolver eine Kugel auf ein Zahlsymbol**, und an der getroffenen
Position passiert eines von sechs Dingen [BELEGT bigwinboard]:

| Treffer | Wirkung |
|---|---|
| Wild | Position wird Wild |
| xSplit | Symbol wird verdoppelt |
| Upgrade | Symbol wird auf eine höhere Wertstufe gehoben |
| xNudge Wild | Wild, das nach unten schiebt und dabei den Multiplikator hebt |
| xNudge Multiplier | Multiplikator, der über das Schieben wächst |
| Random | zufällige Wirkung |

Dazu zwei Sondersymbole: **Unleash** feuert alle verbliebenen Kugeln sofort ab, **Refill** setzt
alle Revolver auf 6 Kugeln zurück.

**Warum das mechanisch interessant ist.** In fast jedem Slot wirken Modifikatoren **auf sich
selbst** oder **auf das ganze Feld**. Hier wirkt ein Symbol **gezielt auf ein anderes Symbol** —
mit einer sichtbaren Richtung, einem Absender und einem Ziel. Das ist ein räumliches
Beziehungssystem auf einem Raster, das sonst nur nebeneinanderliegende Zellen kennt.

Zwei Konsequenzen:

1. **Es erzeugt eine Kausalkette statt eines Ergebnisses.** Der Spieler sieht: Revolver landet →
   Revolver zielt → Kugel fliegt → Ziel verwandelt sich → Gewinn entsteht. Vier Ereignisse
   statt einem. Genau das macht eine Runde spürbar.
2. **Der Kugelvorrat ist ein sichtbarer, endlicher Zustand.** Ein Revolver mit 6 Kugeln ist
   sichtbar mehr wert als einer mit 3 — ohne dass eine Zahl erklärt werden muss. Das ist ein
   Zähler, der als Objekt existiert statt als UI-Element.

**Für den Kunden übertragbar:** Ein Symbol, das ein anderes Symbol verändert, kostet eine
Flugbahn-Animation und eine Trefferregel. Beides ist billig. Der Ertrag — sichtbare Ursache und
Wirkung — ist hoch. `_catalog/nolimit.md` nennt Tombstone Begins ausdrücklich den besten
Kandidaten für Bonusstufen-Vergleiche.

**Weiterer Baustein: Win Respins.** Gewinnsymbole bleiben klebend, es wird nachgespinnt, bis
kein neuer Gewinn mehr kommt [BELEGT].

**Wild:** zahlt wie das beste Premium (Goldbarren), ersetzt reguläre Symbole.
**Scatter:** Drei-Stufen-Leiter 3/4/5.

## Bonusrunden

Drei Runden, **kurz** — 6, 8 und 10 Spins. Das ist deutlich weniger als Hacksaws Standard von
10 Freispielen und ein Kennzeichen von Nolimit City: kürzere, dichtere Runden.

### 1. Gunslinger Spins — 3 Scatter
- **Kaufpreis** ×70
- **Freispiele** **6**
- **Was sich ändert:** der **xNudge-Multiplikator wird nicht zurückgesetzt** — er läuft über die
  ganze Runde weiter. Ein Scatter während der Runde gibt **+1 Spin**.
- **Unterschied:** die Persistenz ist hier die Zutat. Bei nur 6 Spins ist ein
  nicht-zurücksetzender Multiplikator der einzige Weg, überhaupt Höhe aufzubauen.

### 2. Outlaw Spins — 4 Scatter
- **Kaufpreis** ×200
- **Freispiele** **8**
- **Was sich ändert:** **alle Revolver sind voll geladen** (6 Kugeln), xNudge bleibt persistent.
- **Unterschied:** der Vorrat wird maximiert. Nicht die Trefferwirkung wird besser, sondern die
  **Anzahl der Treffer**.

### 3. Widowmaker Spins — 5 Scatter
- **Kaufpreis** ×600
- **Freispiele** **10**
- **Was sich ändert:** **alle Kugeln feuern automatisch ab** [BELEGT] — der Revolver hält nichts
  zurück.
- **Unterschied:** die dritte Stufe entfernt die Rate-Begrenzung ganz. Aus „eine Kugel pro Spin"
  wird „alles sofort".

**Die Steigerungslogik ist sauber und lehrreich:**

```
Stufe 1   Wirkung bleibt bestehen        (Persistenz)
Stufe 2   Vorrat ist maximal             (Menge)
Stufe 3   Ausschüttungsrate ist maximal  (Tempo)
```

Drei Stufen, die **drei verschiedene Stellschrauben derselben Mechanik** drehen — und keine
davon braucht ein neues Asset. **Das ist für den Kunden das direkt kopierbare Muster dieses
Dossiers.** Vergleiche Hacksaws Le Fisherman, wo drei Stufen drei ganze Welten bedeuten.

## Paytable

[BELEGT] bigwinboard.

| Klasse | Symbole | 5 gleiche |
|---|---|---|
| Niedrig | Kartenwerte 10 bis A | **1× bis 1,8×** Einsatz |
| Hoch | **Messer, Pistolen, Dynamit, Geldbündel, Goldbarren** | **3× bis 10×** Einsatz |
| Wild | — | wie Goldbarren (also 10×) |

Rangfolge der Hochsymbole: die Aufzählung der Quelle (Messer → Pistolen → Dynamit → Geldbündel
→ Goldbarren) ergibt eine plausible Steigerung, ist aber nicht als Rangliste ausgewiesen.
[UNSICHER]

**Einordnung.** Die Werte liegen im selben Band wie bei Hacksaw (Royals um 1×, Premiums bis
10×). Auch hier gilt: der Weg von 10× zu 20.000× führt vollständig über die Modifikatoren, nicht
über die Symbole.

## Thema und Welt

Wilder Westen, Vorgeschichte („Begins") zur Tombstone-Reihe von Nolimit City — einer der
bekanntesten Titelstränge des Studios.

**Ort:** eine **zerstörte alte Stadt** („a wrecked old town") [BELEGT].
**Figuren:** Revolverhelden, Gesetzlose. Die Rundennamen (*Gunslinger*, *Outlaw*, *Widowmaker*)
sind Figurenbezeichnungen, keine Orte — anders als bei Hacksaws Nitro Nights (Städte) oder
Le Fisherman (Schauplätze).
**Objekte:** Revolver, Kugeln, Messer, Dynamit, Geldbündel, Goldbarren, Totenköpfe.

## Visuell — soweit aus Bildern erkennbar

> **Achtung: aus der Textbeschreibung einer Reviewseite, nicht aus Screenshots und nicht aus
> dem laufenden Spiel.** Eigene Aufnahmen liegen nicht vor.

**Dieser Abschnitt ist der wichtigste des Dossiers — weil die Quelle den Titel visuell
ausdrücklich als misslungen bewertet.**

bigwinboard schreibt [BELEGT, wörtlich]: „The distinctive appearance of Tombstone/No Mercy is
absent, the dreary, everyone is going to suffer of Slaughter, and RIP has been sanded away" —
und weiter: „nothing leapt off the screen the way it did in previous Tombstone slots."

Vorhanden sind laut Quelle: Totenköpfe, Waffen, eine zerstörte alte Stadt. Also die
**Zutatenliste** des Genres. Was fehlt, ist die **Handschrift**.

**Warum das für den Kunden wertvoller ist als jede positive Beschreibung.** Es ist ein belegter
Fall von *thematisch korrekt, visuell folgenlos*. Die Objekte stimmen alle — Totenköpfe, Waffen,
Ruinenstadt — und trotzdem stellt ein Rezensent, der die Vorgänger kennt, fest, dass nichts
heraussticht.

Das ist genau der Fehlermodus, den `kohaesion.md` beschreibt: **Kohäsion entsteht nicht aus
richtigen Motiven, sondern aus messbaren Signalen** — ein Schattenton für die ganze Szene, eine
Textur über allem, eine sehr kleine Palette, eine gemeinsame Schriftlogik. Ein Set kann jedes
Motiv des Genres enthalten und trotzdem flach bleiben, wenn diese Signale fehlen.

Die Vorgänger der Reihe hatten laut Quelle jeweils ein **benennbares** visuelles Prinzip:
Tombstone/No Mercy eine eigene Erscheinung, Slaughter eine trostlose Härte, RIP einen eigenen
Ton. Tombstone Begins hat keines. „Sanded away" — abgeschliffen.

**Für die Live-Analyse ist das eine konkrete Aufgabe:** Nicht prüfen, ob es gut aussieht, sondern
**messen, welches Signal fehlt.** Wenn wir benennen können, was Tombstone Begins gegenüber
Tombstone Slaughter verloren hat, haben wir eine negativ definierte Regel — und die sind für
Prompts oft brauchbarer als positive.

Nicht belegt: Palette und Hex-Werte, Konturbehandlung, Schattierung, Textur, Rahmen ja/nein,
Helligkeit des Walzenfelds, Logo-Behandlung.

## QUELLEN

- `https://www.bigwinboard.com/tombstone-begins-nolimit-city-slot-review/` — Raster 4-5-5-5-4,
  22 Linien, drei RTP-Stufen, Volatilität 10/10, Max Win, Freispielfrequenz 1 zu 216,
  Max-Win-Chance 1 zu ~217 Mio., Einsatzspanne, **alle neun Kaufpreise**, komplette
  Revolver-Mechanik mit sechs Trefferwirkungen, Unleash und Refill, Win Respins, alle drei
  Bonusrunden mit Spinzahlen 6/8/10 und Wirkung, komplette Symbolklassen mit Werten,
  Wildverhalten, **Optikkritik wörtlich**
- `references/games/_catalog/nolimit.md` §6 — Kurzeintrag, Trefferquote 20,45 %, Varianzindex
  17.58, Mechanikmarken, tableId
- `references/games/_catalog/nolimit.md` §Muster — Einordnung der Linien-Titel als
  NLC-Ausnahme, Bonusstufen-Namensmatrix
- `references/art/_evidence/kohaesion.md` — die fünf messbaren Kohäsionssignale, gegen die die
  Optikkritik gelesen wird

## OFFEN — was nur im laufenden Spiel zu klären ist

Demo: `https://nolimitcity.com/demo?game=TombstoneBegins`

**Der Vergleich, der diesen Titel wertvoll macht**
1. **Tombstone Begins gegen Tombstone Slaughter und gegen Tombstone/No Mercy spielen.** Ein
   Rezensent, der alle drei kennt, sagt, diesem Titel fehle die Handschrift. **Unsere Aufgabe
   ist es, das in Signale zu übersetzen.** Für alle Titel messen und gegenüberstellen:
   - **Anzahl der Farben** in der Szene
   - **Ein Schattenton?** Gleiche Schattenfarbe unter allen Objekten, oder unterschiedliche?
   - **Textur über allem?** Korn, Raster, Papier, Schmutz — vorhanden und einheitlich?
   - **Gemeinsame Schriftlogik?** Teilen Logo und Symbolbeschriftung eine Type?
   - **Konturstärke im Verhältnis zur Objektgröße** — einheitlich?
   Das sind die fünf Signale aus `kohaesion.md`. Wenn Tombstone Begins bei einem oder zwei davon
   abfällt, haben wir eine belegte Diagnose statt eines Geschmacksurteils. **Das ist der
   direkteste Weg, dem Kunden zu zeigen, woran „billig wirkend" tatsächlich liegt.**
2. Zusatzfrage: Ist der Unterschied ein **Reduktions**problem (weniger Signale) oder ein
   **Streuungs**problem (Signale vorhanden, aber uneinheitlich)? Beides führt zu „flach", die
   Gegenmittel sind aber verschieden.

**Die Revolver-Choreografie**
3. **Wie wird gezielt?** Sieht man, auf welches Symbol ein Revolver zielt, **bevor** er feuert?
   Wenn ja, ist das der Spannungsmoment — und ein sehr billiger dazu.
4. **Wie sieht die Flugbahn aus?** Sichtbare Kugel, Linie, Blitz, Rauchspur? Zeit per PTS
   messen.
5. **Wie werden die 3 bis 6 Kugeln am Revolver dargestellt?** Als Trommel mit gefüllten
   Kammern? Das wäre die naheliegende und beste Lösung — ein Zähler, der als Objekt existiert.
   **Genau prüfen, weil es der übertragbarste Kniff des Spiels ist.**
6. **Wie werden mehrere Revolver gleichzeitig aufgelöst** — nacheinander oder zugleich? Bei
   *Widowmaker Spins*, wo alles auf einmal feuert, kann das sehr lang werden. Zeit messen.
7. Wie unterscheiden sich die **sechs Trefferwirkungen** optisch voneinander? Sechs verschiedene
   Ergebnisse an derselben Position müssen sofort unterscheidbar sein — über Farbe, Form, Ton?
8. Wie sehen **Unleash** und **Refill** aus?

**Die drei Bonusrunden**
9. Alle drei kaufen (×70, ×200, ×600) und aufnehmen. Zentrale Frage: **Wechselt der Hintergrund
   je Runde?** Bei NLC ist das nicht selbstverständlich; Hacksaw tut es fast immer.
10. Hat jede Runde eine eigene Leitfarbe? Wird sie im Kaufmenü-Emblem vorweggenommen?
11. Wie wird der persistente xNudge-Multiplikator angezeigt, und wo?

**Das Kaufmenü mit neun Positionen**
12. **Vollständig aufnehmen.** Neun Positionen sind das größte Kaufmenü in dieser
    Spielgruppe. Zu klären: Wie wird das layoutet, ohne unübersichtlich zu werden? Gibt es
    Gruppen? Sind die Embleme thematisiert oder neutral?
13. Gegen Hacksaws Vier-Plätze-Karte und Paperclips Sieben-Punkte-Menü halten und in
    `_evidence/kaufmenue-korpus.md` nachtragen.

**Datenlücken**
14. **Rangfolge der fünf Hochsymbole** und Werte für 3 und 4 gleiche.
15. Was tun *xNudge Showdown* (×30), *xNudge Fully Loaded* (×190) und *Revolver Mayhem* (×999)
    genau? Aus der Quelle geht nur der Preis hervor.
16. Trefferquote 20,45 % im Infoscreen gegenprüfen.

**Visuelle Grundaufnahme**
17. Palette in Hex. Rahmen ja/nein. Walzenfeld hell oder dunkel.
18. Logo-Behandlung, und ob die Logotype anderswo wiederkehrt.
