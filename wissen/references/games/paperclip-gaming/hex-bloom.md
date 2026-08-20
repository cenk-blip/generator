# Hex Bloom — Paperclip Gaming, 2026-06-30

## Steckbrief

| Feld | Wert | Beleg |
|---|---|---|
| Raster | **5×5** | [BELEGT] bonustiime |
| Auszahlungsmodell | Cluster Pays ab **4** waagerecht/senkrecht verbundenen Symbolen, mit Tumble | [BELEGT] bonustiime |
| RTP | **96 %** | [BELEGT] bonustiime, slotcatalog |
| Volatilität | **Quellen widersprechen sich**: bonustiime „medium-high", slotcatalog „hoch" | [UNSICHER] |
| Max Win | 20.000× | [BELEGT] |
| Trefferquote | **unbekannt** | — |
| Einsatzspanne | **0,10 bis 1.000** | [BELEGT] bonustiime |
| Demo | `stake.com/casino/games/paperclip-hex-bloom` — keine numerische game-ID | [UNSICHER] |

**Bonuskauf-Preise** [BELEGT] bonustiime — **sieben** Plätze

| Name | Preis | Was er kauft |
|---|---|---|
| Ante | ×3 | erhöhte Bonuschance |
| Super Ante | ×6 | stärker erhöhte Bonuschance |
| Hex Bonus | ×100 | Hauptrunde ab Stufe 1 |
| Hex Spin | ×250 | Einzelspin mit Pentagramm, Multiplikator ×2–×100 |
| Hex Super | ×300 | Hauptrunde ab **Stufe 2** garantiert |
| Hex Epic | ×500 | Hauptrunde ab **Stufe 3** garantiert |
| Hex Spin X | ×1.000 | Einzelspin, großes Pentagramm garantiert, Multiplikator mindestens ×10 |

Sieben Kaufpunkte sind mehr als bei jedem Hacksaw-Titel in unserem Bestand (dort vier bis
fünf). Zur Struktur des Paperclip-Kaufmenüs siehe `_evidence/kaufmenue-konvention.md`; das
Muster **Ante ×3 / Super Ante ×6** ist bei Paperclip Standard und in
`_catalog/paperclip.md` über das ganze Portfolio belegt.

**Achtung — ein Einsatz bis 1.000 ist bemerkenswert.** Hacksaw deckelt bei 50 oder 100. Ein
×1.000-Kauf bei einem Einsatz von 1.000 wäre ein Einzelbetrag von einer Million. Das ist ein
Hinweis darauf, für welches Publikum Stake-exklusive Titel gebaut werden.

## Mechanik

Basisspiel: 5×5, Cluster ab 4 Symbolen, Tumble (gewinnende Cluster verschwinden, es fällt nach).

**Der eine Kniff — der Zähler ist der Trigger, nicht der Scatter.** Hex Bloom hat **kein
Scattersymbol im üblichen Sinn**. Stattdessen füllt **jedes Gewinnsymbol** einen Zähler. Der
Stand beim Auslösen bestimmt die Rundenlänge [BELEGT]:

| Zählerstand | Freispiele |
|---|---|
| 35 | 4 |
| 40 | 5 |
| 45 | 6 |

**Das ist der wichtigste Befund des Dossiers.** Die übliche Slot-Grammatik lautet: drei Scatter
= Bonus. Hier lautet sie: *genug gesammelt = Bonus*, und **die Menge bestimmt die Länge**. Der
Spieler sieht seinen Fortschritt bei jedem einzelnen Gewinn wachsen und weiß jederzeit, wie weit
er ist. Es gibt keine Situation, in der „nichts passiert" — jeder Treffer zahlt auf den Zähler
ein, auch der kleinste.

Für einen Kunden, dessen Spiele sich lebendig anfühlen sollen, ist das die billigste verfügbare
Antwort: **ein Zähler ersetzt das Scattersymbol und macht jeden Gewinn doppelt bedeutsam.** Er
kostet ein einziges UI-Element und keine zusätzliche Symbolgrafik.

**Zweiter Baustein — das Pentagramm.** Im Bonus markiert ein Pentagramm Zellen des Rasters.
Eine **vollständig aufgeleuchtete** Zelle beschwört dort ein **Block-Wild** [BELEGT]. Die
Multiplikatoren der Hauptrunde eskalieren über die Stufen von ×1 bis ×100.

**Wild:** Block-Wild, entsteht über das Pentagramm.
**Scatter:** keiner belegt — der Zähler ersetzt ihn.

## Bonusrunden

**Der Sonderfall im Paperclip-Portfolio.** `_catalog/paperclip.md` §7 nennt Hex Bloom
ausdrücklich den **einzigen Titel mit vierstufiger Eskalation innerhalb einer Bonusrunde**
statt drei getrennter Einstiegsstufen.

### Hex Bonus — die Hauptrunde, vier Stufen in einem Durchlauf
- **Trigger** Zähler bei 35 / 40 / 45
- **Kaufpreis** ×100 (Start Stufe 1)
- **Freispiele** 4 / 5 / 6 je nach Zählerstand
- **Was sich ändert:** Jede Stufe hat **eigene Freispiele, ein eigenes Pentagramm und einen
  wachsenden globalen Multiplikator**, der über die Stufen von ×1 bis ×100 läuft [BELEGT].
- **Unterschied zu allem anderen im Bestand:** Die Steigerung passiert **innerhalb** der Runde,
  nicht zwischen verschiedenen kaufbaren Runden. Der Spieler steigt während des Spielens auf.
  Das ist mechanisch dasselbe wie drei getrennte Bonusstufen, kostet aber **einen** Kontext
  statt dreier — und erzeugt eine durchgehende Kurve statt dreier getrennter Erlebnisse.

### Kaufvarianten derselben Runde
- **Hex Super** ×300 — garantiert mindestens **Stufe 2**
- **Hex Epic** ×500 — garantiert mindestens **Stufe 3**

Beide sind **keine eigenen Runden**, sondern Einstiegspunkte in dieselbe Eskalation. Das ist
für die Asset-Planung entscheidend: drei Kaufpunkte, **null zusätzliche Bonuswelten**.

### Zwei Einzelspins
- **Hex Spin** ×250 — ein Spin, Pentagramm gesetzt, Multiplikator ×2 bis ×100
- **Hex Spin X** ×1.000 — ein Spin, **großes** Pentagramm garantiert, Multiplikator mindestens ×10

Der Einzelspin als Kaufprodukt ist bei Paperclip Hausstandard (`_catalog/paperclip.md` nennt ihn
bei Loan Shark, Minedrop 2, Toon Biker, Soul Rush, CTRL ALT DELETE, Dragonspire Frostfall). Er
ist das billigste Bonusprodukt überhaupt: **ein Spin, kein Zustandswechsel, kein Zähler, kein
Ende-Bildschirm.**

## Paytable

**Unbekannt.** Keine Quelle nennt Symbolwerte, Symbolliste oder Rangfolge.

Belegt ist nur die Struktur: Cluster ab 4 Symbolen auf 5×5 (also maximal 25). Multiplikatoren
im Bonus ×1 bis ×100.

## Thema und Welt

Hexerei in einer Neon-Fantasy-Welt. Kirschblüte und Pentagramm als Leitmotive.

**Ort:** nicht klar benannt; „mystical, neon-lit fantasy world" [BELEGT bonustiime].
**Figuren:** Anime-Figurenkunst, keine Namen belegt.
**Objekte:** Pentagramm, Sakura-Blüten, Hexenmotive.

Die Kombination ist ungewöhnlich: **Anime plus Okkultismus plus Neon**. `_catalog/paperclip.md`
ordnet den Titel dieser Linie zu; die Dunkelfantasy-Verwandtschaft läuft über *Manor Gray* und
*Ritual*.

## Visuell — soweit aus Bildern erkennbar

> **Achtung: aus Textbeschreibungen einer Reviewseite, nicht aus Screenshots und nicht aus dem
> laufenden Spiel.** Eigene Aufnahmen liegen für diesen Titel nicht vor.

Belegt [BELEGT bonustiime]:
- **Palette:** dunkles **Violett** als Grundton, **Türkis** als Akzent, dazu **Pink**.
  Bezeichnet als „witchy look".
- **Figurenkunst:** Anime-Stil.
- **Grundhaltung:** „functional rather than flashy", „measured" — also **zurückhaltend**, nicht
  laut. Die Quelle stellt das ausdrücklich fest.

**Das passt exakt zum Paperclip-Befund aus der eigenen Motor-Ways-Analyse**
(`art/_evidence/paperclip-motorways.md`): *Premium durch Weglassen.* Weniger Farben, weniger
Details, weichere Schattierung, texturfreier Hintergrund, dünner Rahmen. Wenn eine
Reviewseite unabhängig davon „functional rather than flashy" schreibt, bestätigt sie diese
Handschrift an einem zweiten Titel.

**Violett-Grund mit Türkis-Akzent ist außerdem eine sehr kleine Palette** im Sinne von
`kohaesion.md`: zwei Farben plus eine Zwischenstufe (Pink liegt zwischen Violett und Rot).

Nicht belegt: Konturbehandlung (Keyline oder dunkle Outline), Schattierungsart, Hex-Werte,
Textur, ob ein Rahmen existiert, Helligkeit des Walzenfelds, Logo-Behandlung.

**Was aus dem Hausmuster zu erwarten wäre** (ausdrücklich Hypothese): nach Motor Ways keine
dunklen Konturen, sondern heller Keyline plus weicher Schlagschatten; sehr dunkles Walzenfeld
mit abgerundeten Zellen und sichtbaren Fugen; texturfreier, entsättigter Hintergrund; dünner,
neutraler Rahmen; Logo neben dem Feld statt darauf. **Ob Paperclip dieses Rezept über das
ganze Portfolio hält oder nur bei Motor Ways fährt, ist die zentrale offene Frage** — und
Hex Bloom ist wegen der dunklen Palette ein guter Prüffall.

## QUELLEN

- `https://bonustiime.com/slots/all-slots/hex-bloom/` — Raster 5×5, Cluster ab 4, Tumble, RTP,
  Volatilität „medium-high", Max Win, Einsatzspanne 0,10–1.000, alle sieben Kaufpreise,
  Zählerschwellen 35/40/45 mit 4/5/6 Freispielen, vierstufige Eskalation mit ×1–×100,
  Pentagramm-/Block-Wild-Mechanik, Hex Spin und Hex Spin X mit Multiplikatorspannen,
  Palettenangabe und Stilbewertung
- `references/games/_catalog/paperclip.md` §7 — Kurzeintrag, Einordnung als einziger Titel mit
  vierstufiger Eskalation, Volatilität „hoch" (Widerspruch zu bonustiime)
- `references/games/_catalog/paperclip.md` §1 — Portfoliostruktur, Kaufmenü-Konventionen
- `references/art/_evidence/paperclip-motorways.md` — eigene Messung an *Motor Ways*, nur als
  Erwartungsrahmen herangezogen, nicht als Befund für diesen Titel

## OFFEN — was nur im laufenden Spiel zu klären ist

Demo: `stake.com/casino/games/paperclip-hex-bloom` (kein freier Launcher mit game-ID — Paperclip
läuft über die Stake Engine mit Session-Tokens).

**Die zentrale Frage: gilt das Motor-Ways-Rezept portfolioweit?**
1. **Konturbehandlung prüfen.** Motor Ways hat an **keinem** Symbol eine dunkle Kontur, sondern
   hellen Keyline plus weichen Schlagschatten. Hat Hex Bloom das auch? Bei Anime-Figurenkunst
   wäre eine dunkle Kontur das Naheliegende — wenn Paperclip **trotzdem** ohne auskommt, ist
   das Rezept Hausstil und für uns direkt kopierbar. **Das ist die wichtigste Einzelmessung.**
2. **Anzahl der Tonwerte pro Symbol zählen.** Motor Ways: zwei (Grundfarbe plus abgedunkelte
   Unterseite), matt, keine Speculars. Gilt das hier auch, oder ist Dunkelfantasy glänzender?
3. **Hintergrundtextur:** Motor Ways hat **keinerlei** Textur. Prüfen, ob Hex Bloom das hält —
   Neon und Nebel verführen zu Verläufen und Partikeln.
4. **Rahmen:** vorhanden? Wenn ja, dünn und neutral wie die Aluminiumplatte bei Motor Ways, oder
   thematisiert?
5. **Logo:** liegt es neben dem Feld auf dem Hintergrund (Motor Ways) oder bricht es eine Kante
   (Hacksaw)? Und teilt es seine Type mit der Gewinnzahl?
6. **Gewinnpräsentation:** dunkelt Paperclip auch hier das ganze Brett ab, statt aufzudrehen?
   Das war bei Motor Ways der markanteste Einzelbefund.
7. **Ein Schattenton für die ganze Szene** (Signal 1, `kohaesion.md`) — bei einer Neonpalette
   mit Violett und Türkis der härteste denkbare Prüffall.
8. Hex-Werte der drei Hauptfarben abgreifen und mit Motor Ways vergleichen: liegt alles im
   selben Sättigungs- und Helligkeitsband?

**Die Zählermechanik — der übertragbarste Teil des Spiels**
9. **Wo liegt der Zähler und wie sieht er aus?** Er ist das einzige permanente UI-Element, das
   den Spielfluss trägt. Thematisiert (Zaubertrank, Blütenkranz) oder neutral?
10. **Wie wird das Einzahlen animiert?** Wandern die Gewinnsymbole sichtbar in den Zähler?
    Zeit per PTS messen — bei einem Cluster-Spiel mit Tumble passiert das sehr oft, und die
    Länge dieser Animation bestimmt das Grundtempo.
11. Werden die drei Schwellen 35/40/45 sichtbar markiert, sodass man sieht, welche Stufe man
    gerade erreichen würde?
12. Was passiert bei Überschreiten — kann man weiterlaufen lassen, um 45 statt 35 zu erreichen,
    und wird das dem Spieler gezeigt?

**Die vierstufige Eskalation — der Sonderfall des Portfolios**
13. **Alle vier Stufen aufnehmen.** Zentrale Frage: Wechselt der Hintergrund je Stufe, oder
    bleibt die Welt gleich und nur der Multiplikator wächst? Nach
    `zustand-hacksaw-live.md` wäre ein Wechsel die Norm — hier ist die Erwartung eher, dass
    Paperclip auf einen Wechsel verzichtet, weil die Stufen **innerhalb** einer Runde liegen.
    Ein belegter Verzicht wäre für den Kunden sehr wertvoll: **Eskalation ohne neue Assets.**
14. Wie wird der Stufenaufstieg gezeigt? Übergangsbild oder nahtlos?
15. Wie wächst das Pentagramm über die Stufen — mehr Zellen, größere Form, andere Farbe?
16. Wie sieht ein Block-Wild aus, und über wie viele Zellen geht es?

**Kaufmenü**
17. **Alle sieben Punkte aufnehmen.** Paperclip-Kaufmenüs sind bisher nur aus Textquellen
    bekannt. Zu klären: sind die Embleme thematisiert (wie Hacksaws Intro-Karten) oder neutral
    (wie Hacksaws Kaufkarte)? Hat jeder Kaufpunkt eine eigene Farbe, und taucht sie später im
    Spiel wieder auf?
18. Preisgestaltung gegenprüfen und in `_evidence/kaufmenue-korpus.md` nachtragen.

**Datenlücken**
19. **Vollständige Paytable** — bisher nichts. Symbolliste, Clusterwerte für 4 bis 25 Symbole,
    Rangfolge.
20. **Trefferquote** — in keiner Quelle.
21. **Volatilität klären**: bonustiime sagt medium-high, slotcatalog hoch.
