# Paperclip / Motor Ways — Premium durch Weglassen

Der Kunde hat Paperclip als Zielniveau benannt. Diese Analyse geht deshalb tiefer als die
anderen. Quelle: eigene Aufnahme, `SLOT REF CORPUS\ways\motor ways paperclip.mp4`,
2114 × 1178, 67 s. Frames per `ffmpeg -ss <t> -i <datei> -frames:v 1` gezogen.

Tags: `[GEMESSEN]` am Frame abgelesen.

---

## 0. Die Kernaussage

**Paperclip erreicht „teuer" durch Reduktion, nicht durch Aufwand.** Weniger Farben, weniger
Details, weichere Schattierung, ein fast leerer Hintergrund, ein dünner Rahmen. Was den
Qualitätseindruck trägt, ist nicht Ornament, sondern **Oberflächengüte und Konsequenz**.

Das ist die Gegenrichtung zu dem, was wir bisher gemacht haben — und der Grund, warum unsere
Sachen „billig" wirken, obwohl mehr drin steckt.

---

## 1. Keine Outline. Stattdessen weißer Keyline-Rand plus weicher Schlagschatten

Der wichtigste einzelne Befund. Motor Ways hat **an keinem Symbol eine dunkle Kontur**.
Getrennt wird über:

1. einen dünnen, hellen (fast weißen) Rand rund um jedes Symbol
2. einen weichen, dunklen Schlagschatten leicht nach unten versetzt
3. eine sehr dunkle Zellfläche dahinter

`[GEMESSEN]` an allen Symbolen in mw1_2 und mw1_26.

**Das widerspricht direkt der Regel in unserem Skill.** `03-ai-asset-generation-findings.md` §5
sagt „dicke Outline UND satte Verlaufsschattierung, beides". Das stimmt für Pragmatic und für
die Cartoon-Ecke von Hacksaw. Für Paperclip ist es falsch. Die Outline-Regel ist
**familienabhängig, nicht universell** — siehe `00-ARTSTYLE-SYSTEM.md`.

Merksatz: *dunkle Kontur trennt durch Linie, heller Keyline trennt durch Licht.* Der zweite
Weg wirkt moderner und teurer, verlangt aber ein konsequent dunkles Walzenfeld.

## 2. Weiche, flache Schattierung ohne Glanzpunkte

Jedes Symbol besteht aus sehr wenigen Tonwerten: eine Grundfarbe, eine leicht abgedunkelte
Unterseite, fertig. Keine harten weißen Speculars, keine Glanzlichter-Sterne, kein Hochglanz.
Das Material liest sich als **mattes Spritzguss-Plastik**, wie Spielzeug.

Alle Kanten sind großzügig verrundet. Es gibt im ganzen Bild keine scharfe Ecke.

## 3. Sehr kleine Palette, alles im selben Sättigungsband

Rot, Blau, Grün, Gelb — Primärfarben, alle etwa gleich gesättigt und gleich hell. Dazu Grau
für Rahmen und Hintergrund. Keine Farbe fällt heraus, keine ist deutlich greller als die
anderen. `[GEMESSEN]`

## 4. Der Hintergrund tut fast nichts — und das ist Absicht

Eine Werkstatt, gemalt in flachen, entsättigten Flächen: hellgraue Wände, ein türkises Auto
links, ein rotes rechts, dunkle Decke. **Keinerlei Textur.** Kein Korn, kein Muster, kein
Verlaufsdrama. Wenige Tonwerte, alles vereinfacht, Ränder weich.

Es ist kein Schauplatz, es ist ein Bühnenbild. Der Hintergrund konkurriert zu keinem Zeitpunkt
mit dem Spielfeld.

Das ist der direkte Gegenentwurf zu unserem Fruit-Stacks-Hintergrund, wo wir Detail hinzugefügt
haben, um „hochwertiger" zu wirken.

## 5. Der Rahmen ist ein gefrästes Maschinenteil, dünn und kühl

Eine Aluminium-Platte: abgerundetes Rechteck, Schraubenlöcher in den Ecken, zwei Zapfen links
und rechts, kühles Grau mit sanftem Verlauf und heller Oberkante. Dünn.

Er ist ein reales Bauteil — dieselbe Regel wie bei Hacksaw. Aber er ist **kühl und neutral**,
er nimmt keine Aufmerksamkeit. Er rahmt, er dekoriert nicht.

Unterschied zu Hacksaw: das **Logo liegt nicht auf dem Rahmen**, sondern links daneben auf dem
Hintergrund. Die Silhouette wird nicht gebrochen. Bei diesem Grad an Reduktion würde ein
Silhouettenbruch stören.

## 6. Das Walzenfeld trennt hart

Dunkelanthrazit, in abgerundete Zellen unterteilt, mit sichtbaren Fugen dazwischen und einem
leichten Innenverlauf. Im Freispiel färben sich aktive Zellen grün.

Wertestruktur, dieselbe Logik wie bei Hacksaw, nur strenger durchgezogen:

```
Symbole      hell, gesättigt, mit weißem Keyline
Zellen       sehr dunkel, entsättigt
Rahmen       mittleres Grau, entsättigt
Hintergrund  hell, aber stark entsättigt und detailarm
```

## 7. Eine Schrift für Logo und Gewinnzahl

Das Logo ist Ballon-Type: dicke, verrundete 3D-Buchstaben mit weißem Rand auf einer dunklen
Klecksform. Die **Gewinnzahl bei der Auszahlung nutzt exakt dieselbe Type** — „12.23" in
denselben verrundeten Buchstaben mit demselben weißen Rand. `[GEMESSEN]` in mw1_34.

Dieselbe Kohäsionsregel wie bei Wanted, wo Logo und Kartenwerte die Letterpress-Type teilen,
nur an einem anderen Paar angewendet.

## 8. Gewinnpräsentation: abdunkeln statt aufdrehen

Bei der Auszahlung wird das **gesamte Brett abgedunkelt** und die Zahl schwebt groß darüber.
Keine Partikel, keine Strahlen, kein Blitzen. Die Aufmerksamkeit entsteht durch Wegnehmen von
Licht, nicht durch Hinzufügen.

---

## Das Rezept, falls wir dieses Niveau treffen wollen

1. Höchstens fünf Farben, alle im selben Sättigungs- und Helligkeitsband
2. Keine dunklen Konturen. Trennung über hellen Keyline plus weichen Schlagschatten
3. Zwei Tonwerte pro Objekt, matt, keine Speculars
4. Alles verrundet, keine scharfe Ecke im ganzen Spiel
5. Hintergrund entsättigt, detailarm, texturfrei — ein Bühnenbild, keine Szene
6. Rahmen als kühles, dünnes Maschinenteil, das keine Aufmerksamkeit zieht
7. Walzenfeld sehr dunkel, Zellen mit sichtbaren Fugen
8. Eine Type für Logo und Gewinnzahl
9. Bei Gewinnen abdunkeln, nicht aufdrehen

Der schwierige Teil davon ist Punkt 1 bis 4, weil ein Bildmodell von sich aus Detail und Glanz
hinzufügt. Der Prompt muss aktiv dagegen halten — aber **positiv formuliert**, weil Verbote
schwach wirken: „matte injection-moulded plastic, two tones per object, a thin light keyline
around every shape, one soft shadow beneath" statt „no outlines, no gloss".

---

## GAPS

- Nur Basisspiel, Freispiel und Gewinnanzeige erfasst. Intro, Buy-Menü und Freispiel-Übergang
  fehlen — Teil 2 der Aufnahme ist noch nicht durchgesehen.
- Keine Hex-Werte gemessen, nur Beschreibung. Ein Histogramm über die Symbolflächen würde die
  Aussage „alles im selben Sättigungsband" in Zahlen fassen.
- Keine Messung der Keyline-Stärke im Verhältnis zur Symbolgröße.
- Nur ein Paperclip-Titel. Ob das Rezept ihr Haus-Stil ist oder nur Motor Ways, ist offen.
