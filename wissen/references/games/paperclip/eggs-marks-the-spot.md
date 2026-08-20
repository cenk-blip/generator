# Eggs Marks the Spot — Paperclip Gaming, 2026-06-11

## Steckbrief

| Feld | Wert | Beleg |
|---|---|---|
| Raster | **Quellen widersprechen sich:** slotcatalog 5×5, bonustiime **5×3** | [UNSICHER] |
| Auszahlungsmodell | 15 feste Gewinnlinien, links nach rechts | [BELEGT] bonustiime, slotcatalog |
| RTP | 96 % | [BELEGT] bonustiime |
| Volatilität | mittel | [BELEGT] bonustiime |
| Max Win | 10.000× | [BELEGT] bonustiime |
| Hit Rate | unbekannt | — |
| Einsatzspanne | 0,10 – 1.000 € | [BELEGT] bonustiime |
| Bonuskauf | Extra Chance ×3 · Super Chance ×6 · Treasure Bonus ×100 · Treasure Super ×300 · Mystery ×500 · Egg Spin ×100 · Egg Spin X ×500 | [BELEGT] bonustiime |
| Demo | `stake.com/casino/games/paperclip-eggs-marks-the-spot` | [UNSICHER], aus dem Muster abgeleitet |

**Rasterwiderspruch:** slotcatalog führt 5×5, bonustiime schreibt ausdrücklich „5×3 grid with
15 paylines". 15 Linien auf 5×3 ist ein klassisches Format; 15 Linien auf 5×5 wäre ungewöhnlich
sparsam. Die bonustiime-Angabe ist in sich stimmiger, aber slotcatalog ist die konsistentere
Datenbank. **Nur live zu klären.**

Zweiter Titel der **Egg-Serie** nach Eggventure (11/25). Konstant: Karten-/Knotenlauf als
Bonusstruktur, Hühner-Thema. [BELEGT, `_catalog/paperclip.md` §1.5]

## Mechanik

**Der Bonus ist ein Brettspiel, das vor den Freispielen abläuft.** Das ist der Kniff, und er
ist strukturell — nicht ein Modifikator im Spiel, sondern eine **vorgeschaltete Phase**.

Ablauf:
1. Bonus wird ausgelöst.
2. Ein **Huhn zieht über eine Karte mit 8 Kontrollpunkten**. [BELEGT]
3. An jedem Kontrollpunkt sammelt es ein: **Freispiele**, **garantierte Wilds pro Spin**, einen
   **globalen Multiplikator**. [BELEGT]
4. **Erst danach starten die Freispiele** — mit dem, was unterwegs eingesammelt wurde.

Der Effekt: **die Bonusrunde ist konfiguriert, bevor sie beginnt.** Der Spieler sieht die
Ausstattung wachsen und weiß am Ende des Laufs, wie gut die Runde wird. Das verlegt die
Spannung nach vorn und macht die eigentlichen Freispiele zur Auszahlung eines bereits
bekannten Versprechens.

Für den Kunden ist das ein **billiges und stark wirkendes Bauteil**: ein Kartenlauf braucht
keine neue Walzenlogik, nur ein Brett, eine Figur und acht Felder. Er lässt sich auf jedes
Thema übertragen (Weg, Treppe, Leiter, Route, Rennstrecke) und liefert eine zweite Bühne, die
das Spiel größer wirken lässt, als es ist.

**Wild:** ersetzt alle Symbole **außer Bonussymbolen**, stützt also Linienwins, ohne die
Bonusauslösung zu beeinflussen. [BELEGT] Standardverhalten, sauber getrennt.

## Bonusrunden

Sechs Einträge: drei Stufen, ein Mystery, zwei Einzelspins.

### Treasure Bonus — 3 Bonussymbole, Kauf ×100
Der 8-Punkte-Lauf in Grundausstattung. [BELEGT]

### Treasure Super — 4 Bonussymbole, Kauf ×300
Derselbe 8-Punkte-Lauf, aber **höhere garantierte Mindestwerte je Kontrollpunkt**. [BELEGT]
Nicht mehr Punkte, sondern bessere Punkte — wieder die Aufwertung durch Anheben des Bodens,
wie bei den Fortuna Wheels in Rise of Fortuna.

### Epic Egg Bonus — 5 Bonussymbole
**Erreicht immer die Schatztruhe** (also das Ende des Laufs). Bei vollständigem Durchlauf
werden **alle Niedrigsymbole für den Rest der Runde entfernt**. [BELEGT]

Das Entfernen der Niedrigsymbole ist mechanisch die stärkste Aufwertung: es verdichtet die
Symbolverteilung auf die Premiumsymbole und hebt damit den Wert jedes einzelnen Treffers, ohne
einen Multiplikator zu erhöhen.

### Mystery Bonus — Kauf ×500
**45 % Treasure Bonus · 45 % Treasure Super · 10 % Epic Egg Bonus.** [BELEGT]

Bemerkenswert im Vergleich zu Lazy Thief: dort lautet die Verteilung **50/40/10 mit 50 % Niete**.
Hier gibt es **keine Niete** — man bekommt immer eine Runde. **Paperclip fährt also zwei
verschiedene Mystery-Modelle.** Für die eigene Preisgestaltung ist das eine Wahl, die
bewusst getroffen werden muss: garantierte Runde mit schlechterem Schnitt, oder Nietenchance
mit besserer Spitze.

### Egg Spin — Kauf ×100
Ein Einzelspin mit **3 bis 15 Wilds** und **bis zu 200× globalem Multiplikator**. [BELEGT]

### Egg Spin X — Kauf ×500
Ein Einzelspin mit **5 bis 15 Wilds** und **25× bis 200× globalem Multiplikator**. [BELEGT]

**Der Vergleich der beiden ist ein fertiges Preisrezept.** Bei fünffachem Preis ändern sich
nur zwei Zahlen: die Wild-Untergrenze steigt von 3 auf 5, und die Multiplikator-Untergrenze
von (vermutlich) 1× auf 25×. **Die Obergrenzen sind identisch (15 Wilds, 200×).** Wieder:
Aufwertung durch Anheben des Bodens bei festem Deckel. Dieses Muster taucht in dieser Gruppe
zum dritten Mal auf (Rise of Fortuna, Eggs Marks the Spot, und in Lazy Thief über den
Zählerstand) und ist damit belastbar genug, um es als Regel zu übernehmen:

> **Eine teurere Kaufstufe hebt die Untergrenze und lässt die Obergrenze stehen.**

**Kaufmenü, vollständig** [BELEGT]:

| Name | Preis |
|---|---|
| Extra Chance | ×3 |
| Super Chance | ×6 |
| Treasure Bonus | ×100 |
| Egg Spin | ×100 |
| Treasure Super | ×300 |
| Mystery Bonus | ×500 |
| Egg Spin X | ×500 |

Alle sieben Preispunkte stammen aus der festen Paperclip-Preisliste
(`_catalog/paperclip.md` §1.3). Kein einziger ist frei erfunden.

## Paytable

Symbolwerte: **unbekannt.** Weder bonustiime noch slotcatalog führen eine Werteliste.

Bekannt:
- Es gibt **Niedrigsymbole**, die im Epic Egg Bonus komplett entfernt werden können. [BELEGT]
- Wild ersetzt alles außer Bonus. [BELEGT]

Reihenfolge der Wertigkeit nicht rekonstruierbar. **Nicht geraten.** → Live-Liste.

## Thema und Welt

**Piratenabenteuer mit Hühnern.** [BELEGT]

**Figur:** ein **Huhn** als Spielfigur auf dem Kartenlauf. [BELEGT] Cartoon-Hühner als
Symbolpersonal. [BELEGT, `_catalog/paperclip.md`]

**Ort:** tropisch. Wasser, Insel, Schatzkarte. Die Quelle nennt „map imagery" ausdrücklich als
Bildmotiv. [BELEGT]

**Objekte:** Schatzkarte mit 8 Kontrollpunkten, Schatztruhe am Ende, Eier, Gold.

Der Titel ist ein Wortspiel auf „X marks the spot" — Ei statt X. Die Rundennamen *Treasure
Bonus*, *Treasure Super*, *Epic Egg Bonus*, *Egg Spin* verbinden die beiden Begriffsfelder
Schatz und Ei durchgehend.

## Visuell — soweit aus Bildern erkennbar

**Quellenlage: nur Textbeschreibung von bonustiime. Keine eigenen Screenshots ausgewertet.**
Alles hier ist [UNSICHER].

- **Palette:** helle Tropentöne, **helle Wassertöne**, **warme Goldakzente**. [BELEGT als
  Textaussage] Hell und warm — deutlich freundlicher als der Paperclip-Schnitt.
- **Formen: „rounded shapes".** [BELEGT als Textaussage] Das deckt sich **exakt** mit dem
  Motor-Ways-Befund: „Alle Kanten sind großzügig verrundet. Es gibt im ganzen Bild keine
  scharfe Ecke." (`paperclip-motorways.md` §2) **Zwei unabhängige Quellen zu zwei
  verschiedenen Titeln nennen Verrundung — das ist ein Hausmerkmal.**
- **Rahmen: „golden frames" und „framed panels".** [BELEGT als Textaussage] Also ein sichtbarer
  goldener Rahmen ums Feld. **Das widerspricht Motor Ways**, wo der Rahmen kühl-grau und
  neutral ist und ausdrücklich keine Aufmerksamkeit zieht. Hier ist der Rahmen goldfarben und
  wird als Merkmal genannt. Entweder ist der Rahmen bei Paperclip themenabhängig, oder eine der
  beiden Beschreibungen ist ungenau. **Offener Punkt.**
- **Oberfläche: „polished iconography".** Glatt, sauber gezeichnet.
- **Register:** „playful", „family-friendly". [BELEGT als Textaussage]
- **Walzenfeld** hell oder dunkel: unbekannt. Bei hellen Tropentönen und goldenem Rahmen wäre
  ein sehr dunkles Feld (wie Motor Ways) der stärkste Kontrast.
- **Logo:** unbekannt.

## QUELLEN

- bonustiime.com/slots/all-slots/eggs-marks-the-spot/ — Raster (5×3, widersprüchlich),
  15 Linien, RTP 96 %, Volatilität mittel, Max Win 10.000×, Einsatzspanne 0,10–1.000 €,
  alle sechs Bonuseinträge mit Triggern, Mystery-Verteilung 45/45/10, Egg Spin und Egg Spin X
  mit Wild-Zahlen und Multiplikatorspannen, alle Kaufpreise, Wild-Verhalten, Optikbeschreibung
- slotcatalog.com — Raster 5×5 (widersprüchlich), Erscheinungsdatum 2026-06-11
- `references/games/_catalog/paperclip.md` §2 Nr. 10, §1.2, §1.3, §1.5
- `references/art/_evidence/paperclip-motorways.md` — Hausstil-Abgleich (Verrundung, Rahmen)

## OFFEN — was nur im laufenden Spiel zu klären ist

1. **Rasterwiderspruch auflösen.** 5×3 oder 5×5? Reihen zählen. Das ist die Grundangabe des
   Spiels und derzeit unsicher.
2. **Die komplette Paytable.** Kein Symbolwert belegt.
3. **Der Kartenlauf.** Das wichtigste Bauteil. Fotografieren: Form des Bretts (gerade Linie,
   Schlangenlinie, verzweigt?), Aussehen der 8 Kontrollpunkte, wie das Huhn zieht (Würfel?
   Schritt für Schritt? Sprung?), wie die eingesammelten Werte angezeigt werden (drei Zähler
   nebeneinander?), wie der Übergang in die Freispiele aussieht.
4. **Wird der Kartenlauf über das Walzenfeld gelegt oder ersetzt er es?** Nach
   `zustand-hacksaw-live.md` darf das Walzenfeld in einer Bonusphase verschwinden. Hier ist die
   Frage besonders relevant, weil eine zweite Bühne existiert.
5. **Der goldene Rahmen** — wie sieht er aus, wie breit, welches Material? Und der Abgleich
   mit Motor Ways: ist der Paperclip-Rahmen themenabhängig oder gibt es doch ein Grundmuster?
6. **Epic Egg Bonus** kaufen (über Mystery ×500 oder direkt, falls verfügbar) und beobachten,
   **wie das Entfernen der Niedrigsymbole gezeigt wird**. Verschwinden sie mit Animation? Wird
   das Feld sichtbar leerer?
7. **Egg Spin (×100) und Egg Spin X (×500)** beide kaufen und die Wild-Zahlen zählen.
8. **Paperclip-Hausstil prüfen** nach den fünf Punkten aus `paperclip-motorways.md`
   (Konturen, Keyline, Hintergrundtextur, Feldhelligkeit, Logo-/Gewinnzahl-Type).
9. **Verrundung bestätigen:** gibt es irgendwo im Bild eine scharfe Ecke?
10. **Vergleich mit Eggventure** (11/25), dem Serienvorgänger: derselbe Kartenlauf? Wie viele
    Kontrollpunkte hatte der? Was wurde übernommen, was neu gezeichnet?
