# Hacksaw, live gespielt — was ein Asset-Set zusammenhält

Erhoben durch Spielen der Demos im Browser, nicht aus Reviews. Direkter Launcher:

```
https://static-live.hacksawgaming.com/launcher/static-launcher.html?gameid=<ID>&channel=desktop&language=en&partner=bigwinboard&mode=demo&token=123
```

`gameid=1067` Wanted Dead or a Wild · `gameid=1100` Cash Quest. Die IDs liegen im 1000er-Bereich;
die Review-Seiten auf bigwinboard.com betten denselben Launcher ein, dort lässt sich die ID
über `document.querySelectorAll('iframe')` auslesen.

Zwei Titel, absichtlich maximal weit auseinander gewählt. Tags: `[GEMESSEN]` am Bild abgelesen.

---

## 1. Der wichtigste Befund: es gibt zwei Register, nicht eines

Der Kunde thematisiert bisher **alles**. Hacksaw trennt streng in zwei Klassen:

| Klasse | Assets | Behandlung |
|---|---|---|
| **Welt** | Hintergrund, Rahmen, Logo, Symbole, Walzenfeld, Feature-Intro-Karten | vollständig im Medium des Themas |
| **Bedienung** | Buy-Menü, HUD-Leiste, Spin-Button, Hamburger, Einsatz-Stepper | neutral, systemhaft, **über alle Spiele identisch** |

Das Buy-Menü von *Wanted Dead or a Wild* und das von *Cash Quest* sind dasselbe Bauteil:
weiße Karte, schwarze Systemschrift, grüner `BUY`-Balken, Kopfzeile `BONUS BUY`, darüber ein
weißer Einsatz-Stepper mit `−`/`+`. Kein Papier, kein Holz, keine Patina — obwohl beide Spiele
sonst bis ins Detail durchgestaltet sind. `[GEMESSEN]`

Auch die HUD-Leiste ist identisch: dunkler Balken, dünne weiße Versalien, großer weißer
Kreis-Spin-Button rechts, Hamburger links, Autoplay-Symbol daneben. Nur der runde
`BUY BONUS`-Knopf links außen wechselt die Farbe (Wanted: mattes Salbeigrün, Cash Quest:
Goldmünze).

**Konsequenz für uns.** Genau hier verliert der Kunde Zeit und Kohärenz. Buy-Karten und HUD
gehören nicht ins Generierungspaket — sie werden **einmal** gebaut und für jedes Spiel
wiederverwendet. Themenarbeit steckt in Hintergrund, Rahmen, Logo, Symbolen und Walzenfeld.

Die Ausnahme, die die Regel bestätigt: dieselben drei Features erscheinen im **Intro** als
vollthematisierte Objekte — bei Wanted als eingerissene Steckbriefe, bei Cash Quest als
Holzschilder mit Ranken. Themen dort, wo *gezeigt* wird; neutral dort, wo *bedient* wird.

---

## 2. Der Rahmen ist ein Bauteil der Welt, kein Rand

In beiden Titeln ist der Rahmen ein Objekt, das in der Szene stehen könnte:

- **Wanted**: eine verwitterte Bretterwand aus dem Galgengerüst. Senkrechte Planken, sichtbare
  Maserung, Nagelköpfe, dunkelbraun. Die Walzen sitzen darin wie in einer Wandöffnung.
- **Cash Quest**: geschnitzte Holzpfosten mit Metall-Eckbeschlägen, wie ein Torrahmen im Wald.

Keiner der beiden ist ein Rechteck mit Dekor darauf. Beide sind **Architektur**.

Und beide brechen ihre Silhouette an derselben Stelle: **das Logo überlappt den oberen Balken
nach oben.** Das ist kein Zufall, das ist dieselbe Entwurfsentscheidung zweimal. `[GEMESSEN]`

---

## 3. Das Walzenfeld ist dunkel und gehört nicht zum Hintergrund

Beide Titel setzen hinter die Symbole eine eigene, sehr dunkle Fläche:

- Wanted: fast schwarzes Holz, in Zellen unterteilt
- Cash Quest: tiefes Dunkelrot, in Zellen unterteilt

Das ist bemerkenswert, weil Cash Quests Hintergrund ein **helles, sattes Waldgrün** ist. Das
Walzenfeld übernimmt davon nichts. Es ist eine harte Trennung, kein Übergang.

Die Wertelogik, die daraus folgt, ist in beiden Spielen dieselbe und ist der eigentliche Grund
für die Lesbarkeit:

```
Symbole      hell und gesättigt      (Wanted: cremeweißes Papier, Cash Quest: helle Objekte)
Walzenfeld   sehr dunkel, entsättigt (beide)
Rahmen       mittel, entsättigt      (Holz in beiden)
Hintergrund  frei, darf hell sein    (Cash Quest ist hell; Wanted ist dunkel)
```

Der Hintergrund darf also machen was er will — **weil das Walzenfeld ihn abkoppelt.** Das ist
die Regel, die uns fehlt: nicht Hintergrund gegen Symbole abstimmen, sondern ein dunkles
Walzenfeld dazwischenlegen. Dann ist der Hintergrund frei.

---

## 4. Was die vier Assets tatsächlich verbindet

Nicht der „Stil". Drei konkrete, promptbare Dinge:

### 4.1 Eine gemeinsame Textur über allem

- **Wanted**: Halbton-Raster. Sichtbare Punktraster in den Mitteltönen des Hintergrunds **und**
  in den Emblemen der Intro-Karten **und** in den Symbolen. Dazu Papierkorn und Druckversatz.
- **Cash Quest**: sauberer Weichverlauf, kein Korn, überall gleich — auch das ist eine
  Entscheidung, konsequent durchgehalten.

Eine Textur, auf jedem Asset, ist der stärkste Kohäsionsmarker. Sie ist auch der am leichtesten
promptbare, weil sie ein Materialbegriff ist und keine Proportion.

### 4.2 Eine sehr kleine Palette, ohne Ausnahme

*Wanted* kommt mit fünf Farben aus: Gold-Gelb, Blaugrün-Emaille, Blutrot, Papiercreme,
Fast-Schwarz. Der Sonnenball, die Symbolrahmen, die Logoschrift, die Kartenembleme — alles
aus diesen fünf. Nichts fällt heraus. `[GEMESSEN]`

*Cash Quest*: Waldgrün, Dunkelrot, Holzbraun, Gold, gebrochenes Weiß.

### 4.3 Eine gemeinsame Schriftlogik

Bei *Wanted* ist die Logoschrift Letterpress mit dicker schwarzer Kontur — und die
Kartenwerte **J Q K A 10** sind in derselben Letterpress-Type auf cremefarbenen Spielkarten
gesetzt. Logo und niedrigste Symbole teilen die Type. Das verbindet die Enden der Wertigkeitsleiter.

---

## 5. Zwei Titel, ein Haus, zwei völlig verschiedene Medien

Zur Erinnerung an die schon dokumentierte Regel, hier ein weiteres Mal bestätigt:

| | Wanted Dead or a Wild | Cash Quest |
|---|---|---|
| Medium | Siebdruck-Western-Plakat | weich gerendertes Fantasy-Cartoon |
| Linie | dicke schwarze Kontur, Druckversatz | fast keine Kontur, nur dunkler Rand |
| Schattierung | Halbton-Raster, harte Flächen | glatter Verlauf, volumig, glänzend |
| Palette | fünf Farben, gebrannt | satt, bunt, hell |
| Textur | Papierkorn, Punktraster | sauber, kein Korn |
| Licht | flach, plakathaft | weiches Umgebungslicht plus Glanzkante |

**Beide sind Hacksaw. Beide sind gut.** Die Frage „welchen Stil hat Hacksaw" hat keine Antwort;
die Frage „was hält ein Set zusammen" hat die Antworten aus Abschnitt 4.

---

---

## 6. Zwei weitere Titel — und zwei Regeln, die dadurch fallen

Nachtrag aus einer zweiten Runde. `gameid=1140` **Harvest Wilds**, dazu **Chaos Crew**.

**Harvest Wilds** — heller Bauernhof-Cartoon. Weiche, runde Gemüsesymbole mit dünner dunkler
Kontur, pastellige Landschaft, 7×7-Cluster-Gitter.

**Chaos Crew** — Graffiti auf Beton. Sprühschablone, Marker, Neon-Pink und Giftgrün auf
verwittertem Putz, gerissene Ränder.

Das sind, zusammen mit Wanted und Cash Quest, **vier völlig verschiedene Medien in einem Haus**.

### 6.1 Ein Rahmen ist nicht zwingend

Harvest Wilds hat **überhaupt keinen Rahmen**. Die Walzen sitzen auf einem hellen Beigefeld mit
dünnen weißen Zelltrennern, das ohne Kante in den Hintergrund übergeht. Kein Holz, kein Metall,
keine Architektur. `[GEMESSEN]`

Damit fällt die Verallgemeinerung aus §2. Richtig ist: **entweder** der Rahmen ist ein reales
Bauteil der Welt, **oder** es gibt gar keinen. Was es nicht gibt, ist der dekorierte Rand um ein
Rechteck — also genau das, was ein CSS-Kasten produziert.

### 6.2 Das dunkle Walzenfeld ist ebenfalls nicht zwingend

Harvest Wilds' Walzenfeld ist ein **helles Beige**, heller als der halbe Hintergrund. Die
Trennung läuft hier nicht über den Wert, sondern über **Sättigung und Kontur**: die Symbole sind
kräftig gesättigt und umrandet, das Feld ist entsättigt und flach, der Hintergrund ist pastellig
und detailarm.

Die allgemeine Regel ist also nicht „dunkles Feld", sondern:

> Das Walzenfeld muss sich in **mindestens einer** Dimension deutlich von beiden Nachbarn
> absetzen — Wert, Sättigung oder Textur. Welche, ist frei. Dass es sich absetzt, nicht.

Wanted und Cash Quest lösen es über den Wert, Harvest Wilds über die Sättigung.

### 6.3 Die Intro-Karten bestätigen sich zum dritten und vierten Mal

- Wanted: eingerissene Steckbriefe aus vergilbtem Papier
- Cash Quest: Holzschilder mit Ranken
- Harvest Wilds: Holzschilder auf Pfosten, wie Feldbeschilderung
- Chaos Crew: gerissene, sprühlackierte Schablonenrahmen

Vier Titel, vier Materialien, jedes aus der eigenen Welt. Die Intro-Karte ist immer ein Objekt,
das im Spiel vorkommen könnte. Und der Kaufmenü-Gegensatz aus §1 hält.

---

## GAPS

- Vier Titel live gespielt. Le Bandit, RIP City, Hand of Anubis, Dork Unit fehlen — die IDs
  müssen noch gesammelt werden. Bekannt: 1067 Wanted, 1100 Cash Quest, 1140 Harvest Wilds.
- Von Harvest Wilds und Chaos Crew fehlt das Kaufmenü — der Browser brach vorher ab. Damit ist
  die Aussage „Kaufmenü ist über alle Spiele identisch" weiterhin nur an zwei Titeln geprüft.
- Freispiel-Zustand bei keinem der vier erfasst.
- Die Palettenaussagen sind am Bild abgelesen, nicht per Histogramm gemessen. Hex-Werte fehlen.
- Das Verhältnis Outline-Stärke zu Objektgröße ist noch nicht in Zahlen gefasst.
- Freispiel-Modus und Gewinnpräsentation nicht erfasst — nur Basisspiel, Intro und Buy-Menü.
- Ob die HUD-Gleichheit über alle Hacksaw-Titel gilt oder nur über diese zwei, ist ungeprüft.
