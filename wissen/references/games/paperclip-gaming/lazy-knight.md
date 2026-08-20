# Lazy Knight — Paperclip Gaming, 2026-05-04

## Steckbrief

| Feld | Wert | Beleg |
|---|---|---|
| Raster | **6×5** | [BELEGT] bonustiime + slotcatalog |
| Auszahlungsmodell | **Quellen widersprechen sich**: slotcatalog führt **19 feste Gewinnlinien**, bonustiime beschreibt ein „ways to win"-System von links | [UNSICHER] |
| RTP | 96 % | [BELEGT] |
| Volatilität | **Quellen widersprechen sich**: bonustiime „medium-to-high", slotcatalog „hoch" | [UNSICHER] |
| Max Win | 20.000× | [BELEGT] |
| Trefferquote | **unbekannt** | — |
| Einsatzspanne | 0,10 bis 1.000 | [BELEGT] bonustiime |
| Demo | `stake.com/casino/games/paperclip-lazy-knight` — keine numerische game-ID | [UNSICHER] |

**Zum Auszahlungsmodell.** `_catalog/paperclip.md` §0 warnt ausdrücklich: SlotCatalogs Feld
„Betways" führt Zahlen wie 14, 15, 16, 19, 21 — das sind **Gewinnlinien, keine Ways**. Für
Solar Eclipse und Lazy Viking ist „feste Gewinnlinien" wörtlich belegt. bonustiimes
„ways to win" ist hier vermutlich lose formuliert. **19 feste Linien ist die wahrscheinlichere
Angabe**, aber nicht bewiesen — im Spiel zu klären.

**Bonuskauf-Preise** [BELEGT] bonustiime

| Name | Preis | Was er kauft |
|---|---|---|
| Extra Chance | ×3 | Bonuschance ×5 |
| Knight Bonus | ×100 | Bonusrunde 1 |
| Knight Spin | Preis unbekannt | bezahlter Einzelspin, Trigger in 3–5 Feldern garantiert |
| Knight Super | ×300 | Bonusrunde 2 |
| Lazy Bonus | ×500 | Bonusrunde 3 |

## Mechanik

Basisspiel: 6×5.

**Der eine Kniff — ein bewegliches Trigger-Feld.** Über dem Raster liegt ein **Trigger Area**,
ein markierter Bereich, der **über das Raster wandert**. Landet ein Trigger-Symbol **innerhalb**
dieses Bereichs, wird es zum **Trigger Wild** und **dehnt sich über den ganzen Bereich aus**.
Es trägt dabei einen Zufallsmultiplikator von **×2 bis ×100** [BELEGT].

Landet dasselbe Symbol **außerhalb** des Bereichs, passiert nichts.

**Warum das mechanisch interessant ist.** Praktisch alle Slotmechaniken machen die Position
eines Symbols entweder ganz gleichgültig (Scatter, Cluster) oder starr wichtig (Linien, feste
Wildwalzen). Hier ist die Position **wichtig und beweglich zugleich** — der Spieler sieht vor
dem Spin, wo der wertvolle Bereich liegt, und schaut beim Drehen dorthin.

Das ist ein sehr billiger Weg zu Spannung: **ein Rechteck-Overlay, das seine Lage ändert.** Es
kostet ein einziges Asset und keine zusätzliche Symbolgrafik, und es erzeugt vor jedem Spin
eine sichtbare Erwartung. Für einen Kunden, dessen Engpass Zeit pro Spiel ist, gehört dieser
Baustein zu den lohnendsten im ganzen Bestand.

Der Bereich **wächst über die Bonusstufen**: 2×2 in den ersten beiden Runden, **3×5** in der
dritten. Bei 3×5 auf einem 6×5-Raster ist das die **halbe Fläche** — die Mechanik kippt damit
von „Glückstreffer" zu „fast sicher".

**Zweiter Baustein — der Zähler.** Je **drei** gesammelte Bonussymbole geben **+3 Freispiele
und ein größeres Trigger-Feld** [BELEGT `_catalog/paperclip.md` §15]. Der Zähler startet je
nach Runde auf einem anderen Wert (1, 3 oder 6).

**Wild:** Trigger Wild, entsteht nur im Trigger-Bereich.
**Scatter:** Bonussymbole, 3 / 4 / 5 für die drei Runden.

## Bonusrunden

**Drei Stufen plus ein Einzelspin.** Der Unterschied zwischen den Stufen liegt in **zwei
Zahlen**: dem Startwert des Zählers und der Größe des Trigger-Felds.

| Runde | Trigger | Kaufpreis | Zähler-Startwert | Trigger-Feld |
|---|---|---|---|---|
| **Knight Bonus** | 3+ Bonussymbole | ×100 | **1** | 2×2 |
| **Knight Super** | 4+ Bonussymbole | ×300 | **3** | 2×2 |
| **Lazy Bonus** | 5+ Bonussymbole | ×500 | **6** | **3×5** |

[BELEGT] bonustiime für alle Werte.

### 1. Knight Bonus
- Einstiegsstufe. Zähler bei 1, kleines Trigger-Feld. Alles muss erarbeitet werden.

### 2. Knight Super
- **Unterschied:** nur der Zählerstand ist höher (3 statt 1). Das Trigger-Feld ist **identisch**
  mit Stufe 1. Die zweite Stufe ist damit die sparsamste denkbare — **eine einzige Zahl**.

### 3. Lazy Bonus
- **Unterschied:** Zähler bei 6 **und** das Trigger-Feld springt von 2×2 auf **3×5**. Hier
  ändert sich zum ersten Mal etwas Strukturelles.

### Knight Spin (bezahlter Einzelspin)
- Ein Spin, Trigger in einem Bereich von 3 bis 5 Feldern garantiert. Preis unbekannt.
- Paperclip-Hausstandard (siehe Hex Bloom, Toon Biker, Loan Shark).

**Merkposten für den Kunden.** Drei kaufbare Bonusrunden, die sich in **zwei Parametern**
unterscheiden und **keine** eigenen Welten brauchen. Vergleiche Le Fisherman (Hacksaw), wo drei
Runden drei komplett verschiedene Schauplätze und einen Kostümwechsel der Hauptfigur bedeuten.
Beides funktioniert und wird verkauft. **Paperclip liefert 57 Titel in 15 Monaten
(durchschnittlich 7,9 Tage pro Spiel), Hacksaw nicht** — und genau hier liegt der Grund.

## Paytable

**Unbekannt.** Keine Quelle nennt Symbolwerte, Symbolliste oder Rangfolge.

Belegt: Trigger-Wild-Multiplikatoren ×2 bis ×100; heraldische Symbole auf den Walzen (siehe
Visuelles).

## Thema und Welt

Märchenhaftes Mittelalter, komisch statt düster. Der Titel gehört zur **„Lazy"-Reihe** —
`_catalog/paperclip.md` §1 führt vier Titel: Lazy Viking (01/26), Lazy Pirate (03/26), Lazy
Knight (05/26), Lazy Thief (08/26). Alle 6×5, 19 Linien, Zähler-Freispiele, und **die dritte
Stufe heißt immer „Lazy Bonus"**.

**Das ist Paperclips Le-Reihe.** Ein Mechanikgerüst, vier Themen, ein durchgehendes
Namensschema — genau das Modell, das der Kunde für sich braucht. Der Unterschied zu Hacksaws
„Le"-Reihe: dort trägt **eine Figur** (Smokey) alle Titel, hier trägt **ein Adjektiv** („Lazy")
sie. Paperclips Variante ist die billigere, weil sie nicht einmal eine wiederverwendbare Figur
verlangt.

**Ort:** Burg, Mittelalter.
**Figuren:** Cartoon-Ritter „in comic book style armour" [BELEGT].
**Objekte:** Burgen, Wappen, Rüstungen.

## Visuell — soweit aus Bildern erkennbar

> **Achtung: aus Textbeschreibungen einer Reviewseite, nicht aus Screenshots und nicht aus dem
> laufenden Spiel.** Eigene Aufnahmen liegen nicht vor.

Belegt [BELEGT bonustiime], für einen Paperclip-Titel ungewöhnlich konkret:

- **Palette:** „ornate blue, gold and purple" — Blau, Gold, Violett. Also **drei Farben**.
- **Grundhaltung:** „whimsical medieval look", „light-hearted rather than grim",
  „storybook atmosphere" — verspielt, hell im Ton, Bilderbuch statt Dark Fantasy.
- **Figurenstil:** „comic book style armour" — Comic, nicht gerendert.
- **Hintergrund:** eine **leuchtende** Burgkulisse („glowing castle backdrop").
- **Walzenfeld: dunkel.** Die Quelle sagt „heraldic symbols on **darkened reels**" [BELEGT].

**Der letzte Punkt ist der wertvollste.** Ein dunkles Walzenfeld unter einem hellen, leuchtenden
Hintergrund ist exakt die Wertestruktur, die sowohl bei Hacksaw (Cash Quest: helles Waldgrün
außen, tiefes Dunkelrot im Feld) als auch bei Paperclip/Motor Ways gemessen wurde:

```
Symbole      hell, gesättigt
Walzenfeld   sehr dunkel, entsättigt
Hintergrund  frei, darf hell sein
```

Der Hintergrund darf leuchten, **weil das dunkle Walzenfeld ihn abkoppelt**. Lazy Knight
bestätigt diese Regel an einem dritten Titel.

**Heraldik als Symbolgrundlage** ist außerdem ein sehr günstiger Kunstgriff: Wappen sind
per Definition flach, zweifarbig, silhouettenstark und in einem geschlossenen Formenvokabular.
Ein Wappensatz ist damit fast automatisch kohärent.

Nicht belegt: Konturbehandlung (Keyline oder dunkle Outline), Anzahl der Tonwerte pro Symbol,
Hex-Werte, Textur, ob ein Rahmen existiert, Logo-Behandlung.

## QUELLEN

- `https://bonustiime.com/slots/all-slots/lazy-knight/` — Raster 6×5, RTP, Volatilität
  „medium-to-high", Max Win, Einsatzspanne, Kaufpreise ×3 / ×100 / ×300 / ×500,
  Trigger-Wild-Mechanik mit ×2–×100, Zähler-Startwerte 1 / 3 / 6, Trigger-Feldgrößen 2×2 und
  3×5, Knight Spin, komplette Optikbeschreibung inkl. „darkened reels"
- `references/games/_catalog/paperclip.md` §15 — Kurzeintrag, +3 Freispiele je drei Bonussymbole
- `references/games/_catalog/paperclip.md` §0 — Warnung zur SlotCatalog-Spalte „Betways"
- `references/games/_catalog/paperclip.md` §1 — „Lazy"-Reihe über vier Titel, Kadenz 7,9 Tage
  pro Titel
- `references/art/_evidence/paperclip-motorways.md` — eigene Messung an *Motor Ways*, als
  Vergleichsrahmen für die Wertestruktur

## OFFEN — was nur im laufenden Spiel zu klären ist

Demo: `stake.com/casino/games/paperclip-lazy-knight`

**Das bewegliche Trigger-Feld — der Grund, diesen Titel zu spielen**
1. **Wie sieht der Bereich aus?** Rahmen, eingefärbte Zellen, Leuchten, Overlay? Verdeckt er die
   Symbole darunter oder liegt er hinter ihnen? Das entscheidet, ob der Kniff kopierbar ist.
2. **Wann bewegt er sich** — vor dem Spin, während des Spins, nach der Auswertung? Sieht der
   Spieler die neue Lage, **bevor** er dreht? Wenn ja, ist das der eigentliche Spannungsbogen.
3. **Wie bewegt er sich** — springt er oder gleitet er? Zeit per PTS messen.
4. Wie sieht die Ausdehnung zum Trigger Wild aus? Zeit messen.
5. Wie wird der Multiplikator ×2 bis ×100 auf dem Wild dargestellt? Unterscheidet sich ×100
   optisch von ×2, oder ist es nur eine andere Zahl?
6. **Wie sieht das 3×5-Feld in Lazy Bonus aus?** Es bedeckt die halbe Fläche des Rasters — an
   dem Punkt ist die Frage, ob die Markierung überhaupt noch lesbar bleibt oder ob Paperclip
   sie dann anders darstellt.

**Der Zähler**
7. Wo liegt er, wie ist er gestaltet — thematisiert (Schriftrolle, Schild) oder neutral?
8. Wie wird das +3-Freispiele-Ereignis angezeigt, und wie das Wachsen des Trigger-Felds?

**Die zentrale Paperclip-Frage: gilt das Motor-Ways-Rezept portfolioweit?**
9. **Konturbehandlung.** Motor Ways hat an keinem Symbol eine dunkle Kontur — heller Keyline
   plus weicher Schlagschatten. Bei „comic book style armour" wäre eine dunkle Kontur das
   Naheliegende. **Wenn Lazy Knight trotzdem ohne auskommt, ist das Rezept Hausstil.**
10. Tonwerte pro Symbol zählen (Motor Ways: zwei, matt, keine Speculars).
11. Hintergrundtextur: Motor Ways hat keinerlei. Hier ist von einer „glowing" Burg die Rede —
    prüfen, ob das Leuchten Textur mitbringt oder eine flache Fläche bleibt.
12. Rahmen: vorhanden? Dünn und neutral, oder thematisiert (Burgtor, Wappenschild)?
13. Logo: neben dem Feld auf dem Hintergrund (Motor Ways) oder auf dem Rahmen (Hacksaw)? Teilt
    es seine Type mit der Gewinnzahl?
14. **Gewinnpräsentation:** dunkelt Paperclip auch hier das Brett ab statt aufzudrehen?
15. **Ein Schattenton für die ganze Szene** (Signal 1, `kohaesion.md`) — vor einer leuchtenden
    Burg der harte Prüffall.
16. Hex-Werte der drei Farben (Blau, Gold, Violett) abgreifen. Liegt alles im selben
    Sättigungs- und Helligkeitsband, wie es Motor Ways tut?

**Der Reihenvergleich — der wertvollste Auftrag dieses Titels**
17. **Lazy Viking, Lazy Pirate, Lazy Knight und Lazy Thief hintereinander spielen.** Vier Titel,
    dasselbe Gerüst, vier Themen, gestreut über sieben Monate. Zu dokumentieren:
    - Sind Mechanik, Zählerlogik und Kaufmenü wirklich identisch?
    - Welche Assets sind neu, welche wiederverwendet?
    - Ist die **Symbolgeometrie** identisch — sitzen die neuen Motive in denselben Umrissen?
    - Wie stark unterscheiden sich die **Paletten** der vier Titel? Wenn Paperclip mit vier
      klar getrennten Farbwelten arbeitet, ist die Palette der Haupthebel für „neues Thema".
    Das ist der direkteste verfügbare Nachweis, wie ein Studio in 7,9 Tagen ein Spiel liefert.

**Datenlücken**
18. **Auszahlungsmodell klären** — 19 feste Linien oder Ways? Im Infoscreen nachsehen.
19. **Vollständige Paytable**: Symbolliste, 3/4/5/6-Werte, Rangfolge.
20. **Preis für Knight Spin** — unbekannt.
21. **Trefferquote** — in keiner Quelle.
22. Volatilität klären (medium-high gegen hoch).
