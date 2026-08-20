# Cybersaurus — Paperclip Gaming, 2026-07-22

> Stake-exklusiv, laeuft auf der Stake Engine. Damit ist dieser Titel fuer den Kunden doppelt
> relevant: als Gestaltungsvorbild **und** als Beleg dafuer, was auf seiner eigenen Plattform
> technisch moeglich ist.

## Steckbrief

| Feld | Wert | Beleg |
|---|---|---|
| Raster | 5×4 | `[BELEGT]` bonustiime, SlotCatalog |
| Auszahlungsmodell | feste Gewinnlinien — **Zahl umstritten: 14 laut bonustiime, 19 laut SlotCatalog** | `[UNSICHER]` |
| RTP | 96 % | `[BELEGT]` bonustiime |
| Volatilitaet | bonustiime: **medium-high**; Katalog: hoch | `[UNSICHER]` |
| Max Win | **25.000×** | `[BELEGT]` bonustiime |
| Hit Rate | **unbekannt** | — |
| Einsatzspanne | 0,10 – 1.000 | `[BELEGT]` bonustiime |
| Demo | `stake.com/casino/games/paperclip-cybersaurus` — keine numerische game-ID | `[BELEGT]` |

Bonuskauf, sieben Plaetze, `[BELEGT]` bonustiime:

| Kauf | Preis | Rolle |
|---|---|---|
| Super Boost | ×3 | Seitenwette, Trigger-Chance |
| Super Chance | ×6 | Seitenwette, zielt auf hoehere Stufen |
| Mutation Spin | ×100 | aufgeladener Einzelspin |
| Bonus | ×100 | Grundstufe |
| Super Bonus | ×300 | Stufe 2 |
| Mystery | ×500 | Zufallsauswurf |
| Mutation Overload | ×1.000 | staerkster Einzelspin |

**25.000× ist die hoechste Decke in diesem Paperclip-Satz** — das Doppelte des zweithoechsten
(Puppetmaster, 20.000×) und das Fuenffache von Pinball Street und Borrowed Time.

**Zum Konflikt bei den Linien.** bonustiime nennt 14, SlotCatalog 19. Auf 5×4 sind beide Zahlen
plausibel. Nicht entschieden — in der Demo abzaehlen. Fuer alles Weitere ist die Zahl ohne
Belang; wichtig ist, dass es **Linien** sind und keine Ways, denn das haelt das Feld ruhig,
waehrend die Dinosaurier-Zaehler die Aufmerksamkeit tragen.

**Zum Mystery-Kauf fuer ×500.** Er wuerfelt mit **50 % / 40 % / 10 %** zwischen „nichts", Super
und Epic aus. Diese Prozentzahlen sind bei **Loan Shark, Lazy Thief und Cybersaurus identisch**
`[BELEGT]` — derselbe Mathe-Baustein, dreimal wiederverwendet. Fuer den Kunden ist das ein
direkt kopierbares Muster: ein Zufallskauf, dessen Verteilung ueber alle eigenen Titel
gleichbleibt, spart pro Spiel eine Kalibrierung.

## Mechanik

**Der Kniff: das Symbol zahlt nicht, es fuettert einen Zaehler und verschwindet dann als Wild.**

Ablauf, `[BELEGT]` bonustiime:

1. **Builder-Symbole** landen mit einem **festen, sichtbaren Multiplikatorwert**.
2. Der Wert wird **auf den Zaehler des zugehoerigen Dinosauriers addiert**. Jeder
   High-Pay-Dinosaurier hat also einen eigenen, dauerhaften Multiplikator-Zaehler.
3. Das Builder-Symbol selbst **wird anschliessend zu einem Wild**.
4. Spaetere Liniengewinne mit diesem Dinosaurier zahlen entsprechend hoeher.

Ein einzelnes Builder-Symbol leistet damit **drei** Dinge nacheinander: es bringt einen Wert
mit, es traegt ihn in einen Zaehler ein, und es raeumt sich selbst als Wild aus dem Weg. Das ist
eine ungewoehnlich dichte Rollenbelegung fuer ein Symbol.

**Vergleich mit Nolimits Breakout (10/2025).** Dort hat ebenfalls jedes High-Pay-Symbol einen
eigenen Multiplikator (×2–×100), der sich auf alle Instanzen dieses Symbols uebertraegt. Der
Unterschied: bei Breakout wirkt der Multiplikator **sofort im laufenden Spin**, bei Cybersaurus
**akkumuliert er ueber die Runde**. Zwei Studios, dieselbe Grundidee, entgegengesetzte
Zeitachse. Die Idee „ein Multiplikator pro Symboltyp statt einer global" ist damit 2025/26 an
zwei Stellen unabhaengig aufgetaucht und ein guter Kandidat fuer eigene Titel.

**Warum das gut skaliert.** Der Zaehler ersetzt eine Fortschrittsleiste, ohne eine zu sein — er
sitzt am Symbol selbst. Statt eines zusaetzlichen UI-Elements bekommt jedes High-Pay-Symbol eine
Ziffer. Fuer die Asset-Arbeit heisst das: **keine neue Grafikebene, nur ein Textfeld je
Symboltyp.**

## Bonusrunden

Drei Stufen, alle mit **10 Freispielen**, plus eine Nachphase.

### Bonus — 3 Bonussymbole — Kauf ×100
- 10 Freispiele mit der Basismechanik. `[BELEGT]`
- Einstiegsstufe.

### Super Bonus — 4 Bonussymbole — Kauf ×300
- 10 Freispiele. **Overdrive garantiert.** `[BELEGT]`

### Epic Bonus — 5 Bonussymbole — nicht direkt bepreist
- 10 Freispiele. **Volle 5 Overdrive-Spins.** `[BELEGT]`

### Overdrive — Nachphase, keine eigenstaendige Runde
- **3 bis 5 Spins** im Anschluss an die Freispiele. `[BELEGT]`
- **In Overdrive landen nur Dinosaurier.** `[BELEGT]`
- Das ist der eigentliche Ertragsteil: die Zaehler wurden waehrend der Freispiele aufgebaut,
  Overdrive kassiert sie ein, indem es garantiert nur noch die Symbole liefert, die etwas wert
  sind.

**Die Dramaturgie ist damit zweiteilig: sammeln, dann ernten.** Das ist eine saubere Struktur,
die die Bonusleiter erklaert — Stufe 1 hofft auf Overdrive, Stufe 2 bekommt ihn, Stufe 3 bekommt
ihn maximal lang. Verkauft wird nicht die Erntephase, sondern ihre **Laenge**.

Nach `zustand-hacksaw-live.md` ist jede Bonusrunde ein Mini-Reskin. Overdrive waere hier ein
**vierter** Zustand, der auf allen drei Stufen auftritt — also ein Asset-Satz, der sich ueber
die Stufen wiederverwenden laesst. Live zu pruefen.

## Paytable

**Keine Symbolwerte in den Quellen.** Weder bonustiime noch SlotCatalog veroeffentlichen eine
Tabelle.

Belegt ist nur die Struktur:

| Element | Beleg |
|---|---|
| High Pays sind **Dinosaurier**, jeder mit eigenem Multiplikator-Zaehler | `[BELEGT]` |
| **Builder-Symbole** tragen feste Multiplikatorwerte und werden danach zu Wilds | `[BELEGT]` |
| Bonussymbole, 3 / 4 / 5 fuer die drei Stufen | `[BELEGT]` |

Zahl der Zahlsymbole, Werte, Rangfolge, Spanne der Builder-Multiplikatoren — alles
**unbekannt**. Die Builder-Spanne ist die wichtigste fehlende Zahl, weil sie zusammen mit der
Spinzahl die 25.000×-Decke erklaeren muss.

## Thema und Welt

**Cyberpunk-Labor mit Dinosauriern.** `[BELEGT]` bonustiime und Katalog.

Ort: ein Science-Fiction-Labor. Figuren: **Cartoon-Dinosaurier mit mechanischen Details** —
also nicht Roboter und nicht Tiere, sondern beides. Die Rundennamen *Mutation Spin* und
*Mutation Overload* setzen das fort: das Thema ist **Veraenderung des Lebendigen durch Technik**,
und die Kernmechanik (ein Symbol laedt einen Dinosaurier auf) bildet genau das ab.

Das ist die sauberste Thema-Mechanik-Kopplung in diesem Paperclip-Satz. Bei Toon Pilot,
Solar Eclipse und Dungeon Run ist die Mechanik austauschbar; hier **bedeutet** das Aufladen
etwas im Thema.

Fuer eigene Titel ist das die uebertragbare Frage: **was heisst „Multiplikator steigt" in
meiner Welt?** Wenn es dort einen Vorgang gibt, der Aufladen, Fuettern, Zuechten oder Wachsen
heisst, traegt das Thema die Mechanik statt sie nur zu bebildern.

## Visuell — soweit aus Bildern erkennbar

**Quelle: Reviewtext und Screenshots von bonustiime. Nicht aus dem laufenden Spiel.**

- **Medium** Cartoon mit Comic-Anmutung („comic-book styling"). `[BELEGT]`
- **Palette** ausdruecklich eine **helle Neon-Palette**. `[BELEGT]` — bemerkenswert, weil
  Cyberpunk sonst dunkel ausgefuehrt wird. bonustiime hebt hervor, dass der Ton **verspielt
  bleibt statt duester** zu werden.
- **Walzenfeld** **metallische Walzen mit Neon-Akzenten**. `[BELEGT]` Damit ist das Feld
  als eigenstaendiges Material ausgefuehrt, nicht als Hintergrundausschnitt — dieselbe Trennung
  wie in `paperclip-motorways.md` §6 und `hacksaw-live.md` §3. Hell oder dunkel ist
  **unbekannt**.
- **Bedienoberflaeche** `[BELEGT]` **„crisp panels, rounded menus and strong contrast"**. Das
  deckt sich mit dem Paperclip-Befund aus `paperclip-motorways.md` §2 und §5: verrundete Kanten
  ueberall, kuehle und neutrale Bedienteile. Die Menues sind Teil des Bedien-Registers, nicht
  des Welt-Registers — dieselbe Zweiteilung, die `hacksaw-live.md` §1 fuer Hacksaw belegt.
- **Rahmen** **unbekannt**, ob vorhanden.
- **Logo-Behandlung** **unbekannt**.
- **Linie, Schattierung, Textur, Licht** **unbekannt** in messbarer Form.

**Zur Einordnung gegen `paperclip-motorways.md`.** Das dort abgeleitete Hausrezept lautet: kleine
Palette, keine dunklen Konturen, heller Keyline plus weicher Schatten, matte Zweitonflaechen,
texturfreier Hintergrund, alles verrundet. Cybersaurus passt in mehreren Punkten (verrundet,
sauber, kontraststark), widerspricht aber moeglicherweise bei der **Palette**: „bright neon"
ist nicht offensichtlich dieselbe Reduktion wie Motor Ways' vier gleichmaessig gesaettigte
Primaerfarben. Ob Neon hier **wenige, sehr helle** Farben meint oder **viele**, entscheidet, ob
das Hausrezept haelt. Das ist die interessanteste offene Frage dieses Titels.

## QUELLEN

- bonustiime.com/slots/all-slots/cybersaurus/ — RTP, Max Win, Einsatzspanne, alle sieben
  Kaufpreise, Overdrive-Regeln, Palettenbeschreibung, Bedienoberflaeche
- `references/games/_catalog/paperclip.md` §4 sowie §1.3 — Katalogeintrag, Preisliste,
  Mystery-Verteilung 50/40/10
- `references/art/_evidence/paperclip-motorways.md` — Hausrezept als Vergleichsrahmen
- Demo: `stake.com/casino/games/paperclip-cybersaurus`

## OFFEN — was nur im laufenden Spiel zu klaeren ist

1. **Haelt das Paperclip-Hausrezept aus `paperclip-motorways.md`?** Die konkreten Pruefpunkte,
   jeder einzeln entscheidbar:
   - Haben die Symbole **dunkle Konturen** oder einen **hellen Keyline plus weichen Schatten**?
   - Wie viele Tonwerte hat ein Symbol — zwei (matt) oder mehr mit Glanzlichtern?
   - Ist der Hintergrund **texturfrei**?
   - Gibt es im ganzen Bild eine **scharfe Ecke**?

   Motor Ways ist bisher der einzige gemessene Paperclip-Titel. Cybersaurus ist anderthalb Jahre
   juenger und thematisch weit entfernt — der beste verfuegbare Test dafuer, ob das Rezept ein
   Hausstil ist oder eine Einzelloesung.
2. **Wie viele Farben hat „bright neon" wirklich?** Zaehlen, nicht schaetzen.
3. **Wie sieht ein Dinosaurier-Zaehler aus?** Sitzt die Ziffer am Symbol, unter dem Feld, in
   einer Leiste? Das ist das kennzeichnende UI-Element des Titels und der Punkt, an dem die
   Mechanik lesbar wird oder nicht.
4. **Wie viele Dinosaurier gibt es?** Jeder braucht einen eigenen Zaehler — das begrenzt die
   Zahl der High Pays nach oben. Vermutlich drei bis fuenf.
5. **Overdrive als Zustand.** Wechselt der Hintergrund, wechselt das Walzenfeld? Falls
   Overdrive auf allen drei Bonusstufen gleich aussieht, ist es ein **wiederverwendeter**
   Zustand — das waere ein Gegenbefund zur Hacksaw-Regel „jede Runde eine eigene Szene" und
   damit eine deutlich guenstigere Bauweise.
6. **Wie sieht der Moment aus, in dem ein Builder-Symbol zum Wild wird?** Drei Ereignisse in
   einem Symbol (Wert zeigen, Wert uebertragen, sich verwandeln) brauchen eine gestaffelte
   Animation.
7. **Der Mystery-Kauf mit 50/40/10.** Wie wird das Ergebnis praesentiert, besonders die 50 %
   „nichts"? Ein Kauf, der in der Haelfte der Faelle nichts liefert, braucht eine Aufloesung,
   die das ertraeglich macht. Das ist fuer eigene Kaufmenues direkt verwertbar.
8. **Linienzahl abzaehlen** — 14 oder 19.
9. **Paytable** aus den Spielinfos, besonders die Spanne der Builder-Multiplikatoren.
10. **Der blaue Bueroklammer-Knopf.** Nach dem Katalog ist er der Zugang zum Kaufmenue und das
    Anbieterzeichen im Bedien-Layer. Bestaetigt sich das hier?
