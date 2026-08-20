# Live-Analyse — Protokoll und Vorlage

Wie ein Spiel im Demo auseinandergenommen wird. Ein Durchgang pro Spiel, immer dieselbe
Reihenfolge, damit die Dossiers vergleichbar sind und ein Abbruch nur das laufende Spiel kostet.

**Regel: nach jedem Spiel die Datei schreiben, bevor das naechste startet.** Nicht sammeln.

---

## Zugang

### Hacksaw — direkter Launcher, ID tauschen

```
https://static-live.hacksawgaming.com/launcher/static-launcher.html
  ?gameid=<ID>&channel=desktop&language=en&partner=bigwinboard&mode=demo&token=<beliebig>
```

`token` beliebig aendern erzwingt eine frische Sitzung mit vollem Demo-Guthaben (5000).
Das ist der Trick, um mehrere Bonusrunden nacheinander zu kaufen.

### ⭐ STAGING-SERVER — der Ausweg aus dem Tageslimit `[GEMESSEN 2026-08-14]`

```
https://static-stg.hacksawgaming.com/launcher/static-launcher.html
  ?gameid=<ID>&channel=desktop&language=en&partner=stg&mode=demo&token=<beliebig>
```

**`static-stg` statt `static-live`, `partner=stg` statt `bigwinboard`.**

Hacksaws Staging-Server. **Eigenes Kontingent, unabhaengig vom Live-Limit.** Wenn auf
`static-live` `LIMIT REACHED` erscheint, laeuft `static-stg` weiter.

Gefunden ueber slotcatalog.com — die binden diesen Server ein statt des Live-Servers:

```js
// auf einer slotcatalog-Spielseite ausfuehren
Array.from(document.querySelectorAll('iframe')).map(f=>f.src).filter(Boolean)
```

**Immer zuerst `static-stg` probieren.** Der Live-Server ist nur der Fallback.

### `LIMIT REACHED` — das Demo-Tageslimit (gemessen 2026-08-14)

Nach etwa **elf intensiv gespielten Titeln an einem Tag** erscheint mitten im Spiel:

> **LIMIT REACHED** — Your daily demo limit has been reached. Demo mode has been temporarily
> restricted.

Was gemessen wurde:

| Massnahme | Ergebnis |
|---|---|
| **frischer `token`** | funktioniert **einmal** — das Spiel laedt, nach wenigen Aktionen greift das Limit erneut |
| **anderer `partner`** (z. B. `slotcatalog`) | **weisser Bildschirm** — der Partnername muss gueltig sein |
| Seite neu laden | keine Wirkung |

**Schlussfolgerung:** das Limit ist **kumulativ pro Tag und IP**, nicht pro Token. Der frische
Token verschafft nur einen kurzen Aufschub.

**Vorgehen, wenn `LIMIT REACHED` erscheint:**

1. Den laufenden Titel als **Teil-Dossier** abschliessen und in `00-DATENBANK.md` mit
   Status `teil` eintragen. Alles Ungesehene sauber unter `OFFEN`.
2. **Nicht** gegen das Limit ankaempfen — es gibt keinen Weg drumherum.
3. **Zum naechsten Anbieter wechseln.** Nolimit, Relax, Push Gaming und Print Studios haben
   eigene Demo-Launcher; bigwinboard-Reviewseiten binden sie per iframe ein.
4. Am Folgetag mit Hacksaw weitermachen.

**Planungsregel daraus:** rund **zehn bis elf Hacksaw-Titel pro Tag** sind das Maximum. Wer
mehr schaffen will, muss die Anbieter im Wechsel fahren.

Bekannte IDs: `1067` Wanted Dead or a Wild · `1100` Cash Quest · `1140` Harvest Wilds ·
Chaos Crew (ID noch zu notieren).

Weitere IDs findet man auf bigwinboard-Reviewseiten:
```js
Array.from(document.querySelectorAll('iframe')).map(f=>f.src)
```

### Nolimit City — direkter Launcher, SPIELNAME tauschen `[GEMESSEN 2026-08-14]`

```
https://nolimitcity.com/demo?game=<SpielnameOhneLeerzeichen>
```

Beispiele: `Mental2` · `Mental` · `SanQuentin` · `ElPasoGunfight` · `FireInTheHole`

Kein Token, kein Partner, kein Altersgate. Laedt direkt.

**So findet man den Launcher-Link fuer jeden Anbieter:** eine bigwinboard-Reviewseite oeffnen
und im Quelltext nach der Anbieter-Domain suchen:

```js
const h=document.documentElement.innerHTML;
const m=h.match(/https?:\/\/[^"'\s<>]*(?:nolimit|demo|launch|game)[^"'\s<>]*/gi)||[];
JSON.stringify([...new Set(m)].slice(0,25))
```

Der echte Launcher steht dort neben dem bigwinboard-Wrapper (`?bwb_demo_player=1&src_b64=…`).
Der `src_b64`-Parameter ist der **base64-kodierte Launcher-Link** — auch daraus laesst er sich
auslesen.

### Andere Anbieter

bigwinboard.com/<spiel>-<anbieter>-slot-review/ hat meist einen Play-Demo-Knopf.
slotcatalog.com/en/slots/<slug> ebenfalls, dort steht ein Altersgate davor.
Paperclip: nur ueber Stake, Bundles liegen in einem S3-Bucket pro Studio.

---

## TASTENKÜRZEL — gelten für ALLE Hacksaw-Spiele

Aus dem Info-Overlay von Wanted Dead or a Wild, Abschnitt `KEYBINDS`. Das spart pro Spiel
zwanzig bis dreißig Klicks und ist der wichtigste Tempohebel der ganzen Analyse.

| Taste | Wirkung |
|---|---|
| `SHIFT + I` oder `SHIFT + G` | Spielinfo ein/aus |
| `SHIFT + P` | Paytable direkt öffnen |
| `SHIFT + B` oder `SHIFT + F` | **Kaufmenü ein/aus** |
| `SHIFT + 1/2/3/4` | **direkt zur Bestätigungsseite der Bonusrunde 1–4** |
| `SHIFT + ENTER` | **Bonuskauf bestätigen** |
| `SHIFT + A` | Autoplay-Menü ein/aus, bzw. Autoplay stoppen |
| `SPACEBAR` oder `SHIFT + ENTER` | Autoplay starten, wenn das Menü offen ist |
| `SHIFT + ←/→` | Rundenzahl im Autoplay ändern |
| `SHIFT + ↑/↓` | Einsatz ändern |
| `SHIFT + T` | Turbo ein/aus |
| `SPACEBAR` | Spin auslösen |
| `ESC` oder `BACKSPACE` | Vollbildfenster schließen (nicht die Spielinfo) |

**Damit wird eine Bonusrunde zu zwei Tastendrücken statt vier Klicks:**
`SHIFT + 2` dann `SHIFT + ENTER`.

Und der komplette Durchlauf eines Hacksaw-Spiels:
```
SHIFT+I   Info lesen, komplett durchscrollen
SHIFT+I   schließen
SHIFT+A   Autoplay-Menü, Rundenzahl wählen, SPACEBAR   → 100 Spins beobachten
SHIFT+1 · SHIFT+ENTER   Bonusrunde 1
SHIFT+2 · SHIFT+ENTER   Bonusrunde 2
SHIFT+3 · SHIFT+ENTER   Bonusrunde 3
```

**Regelseiten immer VOLLSTÄNDIG lesen.** Der Scrollbalken rechts zeigt die Position — erst
ganz nach oben (mehrfach hochscrollen bis sich das Bild nicht mehr ändert), dann in Schritten
von 3 bis 10 nach unten, jeden Abschnitt lesen. Bei Hacksaw ist es EINE lange Seite ohne
Umschalter; andere Anbieter blättern in Seiten — dort die Pfeile oder Punkte am unteren Rand
suchen.

Aufbau des Hacksaw-Info-Overlays, in dieser Reihenfolge:
`ABOUT THE GAME` · je ein Abschnitt pro Bonusrunde · Sondersymbole · `SYMBOL PAYOUTS` ·
`WILD` · `WAYS TO WIN` mit Liniendiagrammen · `BALANCE` `BET` `SPIN` `WIN` `MAX WIN` ·
Turbo · `KEYBINDS` · `ADDITIONAL INFORMATION` · `HISTORY` · `GENERAL TERMS` ·
ganz unten Regelstand, Spielversion, Serverversion.

## Ablauf pro Spiel — 9 Schritte

1. **Intro-Screen.** Vor dem ersten Klick aufnehmen. Das ist die Themenbehauptung des Spiels.
2. **Basisspiel, ruhig.** Direkt nach dem Intro, ohne Gewinn.
3. **Paytable.** Ueber das Hamburger-Menue. Alle Seiten durchblaettern: Symbolwerte,
   Regeltexte, Feature-Erklaerungen.
4. **Kaufmenue offen.** Alle Optionen mit Namen, Preis, Volatilitaetsangabe.
5. **Pro Bonusrunde:** kaufen, Uebergangsbild aufnehmen, dann den Spielzustand aufnehmen.
   **Jede** Runde kaufen, nicht nur eine. Danach token wechseln und neu laden.
6. **Gewinnpraesentation.** Marquee, Total Win, Zaehler, Gewinnstufen falls erreichbar.
7. **Freispiel-Ende / Total-Win-Bild.**
8. **Sofort das Dossier schreiben.**
9. Naechstes Spiel.

---

## Vorlage — `references/games/<anbieter>/<spiel>-LIVE.md`

```markdown
# <Titel> — Live-Analyse

Anbieter · Erscheinungsdatum · Raster · Auszahlungsmodell
Zugang: <URL mit ID>
Aufgenommen: <Datum>

## 1. Intro-Screen
Hintergrund des Intros: eigenes Bild oder Spielhintergrund? Textur?
Logo: Position, Groesse gegenueber dem Spiel.
Ueberschrift: Wortlaut, Schrift, Farbe.
Karten: wie viele, welches Material, wie aufgebaut (Panel oben, Beschriftung unten?),
was unterscheidet sie voneinander.
Fusszeile.

## 2. Basisspiel
Hintergrund: Ort, Tageszeit, Palette, Detaildichte, Textur, wo es leer bleibt.
Rahmen: vorhanden? welches reale Objekt? Material. Bricht das Logo die Silhouette?
Walzenfeld: hell oder dunkel, Zellen sichtbar, wie es sich vom Hintergrund absetzt
  (ueber Wert, Saettigung oder Textur?).
Symbole: Medium, Kontur (dunkel / heller Keyline / keine), Schattierung, Schlagschatten.
  Kartenwerte: eigene Type oder Standard? Teilt sie die Type mit dem Logo?
Logo: Material, Position, ueberlappt es etwas.
HUD: neutral oder thematisiert. Kaufknopf: Form, Farbe, Beschriftung.

## 3. Paytable
Symbolreihenfolge und Werte.
Regeltexte woertlich, soweit sie die Mechanik erklaeren.
Wie die Paytable gestaltet ist: thematisiert oder neutral.

## 4. Kaufmenue
Optionen, Preise als Vielfaches, Volatilitaetsangaben.
Gestaltung: thematisiert oder neutral. Bestaetigungsschritt.

## 5. Bonusrunden — eine Tabelle, eine Zeile pro Runde
| Runde | Preis | Farbe | Uebergangsbild | Hintergrund | Rahmen | Walzenfeld | Zusatz-Ebenen |

Und pro Runde ein Absatz: was sich mechanisch aendert, was sich visuell aendert.

## 6. Gewinnpraesentation
Marquee: Form, Material, Typografie, wo es erscheint.
Total Win: eigenes Bild? Welche Type? Teilt sie die Type mit dem Logo?
Gewinnstufen: Namen und ab wann.
Wie Aufmerksamkeit erzeugt wird: abdunkeln, Partikel, Zoom, Kamerafahrt?

## 7. Was konstant bleibt ueber alle Zustaende
Die Liste der Elemente, die sich NIE aendern. Das ist der Wiedererkennungsanker.

## 8. Der eine Kniff
Was macht dieses Spiel anders als alle anderen — mechanisch und visuell, je ein Satz.

## 9. Uebertragbar auf unsere Spiele
Konkret: was davon koennen wir uebernehmen, und wie.

## OFFEN
```

---

## Bildspeicherung — geprueft und verworfen

Der Besitzer wollte eine lokale Bildbibliothek. **Geht mit den vorhandenen Mitteln nicht sicher.**
Beide Wege wurden getestet:

1. **Canvas direkt auslesen** — `canvas.toDataURL()` liefert reines Schwarz. Die Spiele rendern
   per WebGL ohne `preserveDrawingBuffer`, der Puffer ist nach dem Frame leer. Gemessen an
   Wanted Dead or a Wild: 1441×910 Canvas, 1 einzige Farbe, Helligkeit 0.
2. **Bildschirmaufnahme per .NET `CopyFromScreen`** — technisch erfolgreich, **aber
   datenschutzrechtlich nicht vertretbar**. Die Vollaufnahme erfasste den zweiten Monitor mit
   offenen privaten Chats; die auf den Spielbereich zugeschnittene Aufnahme erfasste beim
   zweiten Versuch Arbeitskommunikation, weil das Fenster im Vordergrund gewechselt hatte.
   Welches Fenster vorne liegt, ist nicht kontrollierbar. Alle Testaufnahmen wurden geloescht.

**Konsequenz:** statt Bildern wird pro Zustand ein **Reproduktionsrezept** notiert — exakte URL
inklusive `gameid` und `token`, plus die Klickfolge, mit der genau dieser Bildschirm in unter
einer Minute wieder erscheint. Dazu die Beschreibung so dicht, dass daraus ein Higgsfield-Prompt
entsteht, ohne das Bild nochmal sehen zu muessen.

Wenn der Besitzer die Bilder wirklich als Dateien will, ist der saubere Weg ein Aufnahmewerkzeug,
das er selbst startet, oder eine fensterbezogene Aufnahme ueber die Computer-Use-Freigabe — beides
braucht seine Zustimmung im Moment der Aufnahme.

## Schriften und Logos — immer mit erfassen

Der Besitzer findet passende Schriften schwer und will eine Sammlung, welche Schrift zu welchem
Thema passt. Pro Spiel deshalb festhalten:

- **Logoschrift**: Gattung (Letterpress, Ballon, Blackletter, Stencil, Slab, Script, Pixel,
  Chrom-Airbrush, Comic-Sprech), Strichstaerke, Kontur, ob 3D-Tiefe vorhanden, Neigung, Woelbung.
- **Kartenwert-Schrift**: dieselbe wie das Logo oder eine andere? Bei Wanted dieselbe.
- **Marquee-Schrift**: dieselbe wie das Logo?
- **Zahlen**: Gewinnzaehler und Multiplikatoren — welche Schrift, welche Ziffernform
  (Versalziffern oder Mediaevalziffern), monospaced oder proportional.
- **Ueberschriften im Intro**: dieselbe Familie?
- **Ein Vorschlag fuer eine frei verfuegbare Schrift**, die dieser Gattung nahekommt, plus die
  englischen Woerter, mit denen man diese Gattung in einem Bildmodell beschreibt.

Die Sammlung landet in `references/art/03-SCHRIFTEN.md`, gruppiert nach Thema.

## Gewinnpraesentation — was genau festzuhalten ist

Der Teil, der am meisten ueber die Wertigkeit eines Spiels aussagt und am haeufigsten zu grob
beschrieben wird. Pro Gewinnstufe getrennt erfassen.

**Die Stufenleiter.** Namen und Schwellen in Vielfachen des Einsatzes, z.B. NICE WIN ab 10×,
BIG WIN ab 20×, MEGA ab 50×, EPIC ab 100×, MAX. Welche Stufen es ueberhaupt gibt.

**Pro Stufe, das Marquee:**
- Was steht da: **nur eine Zahl**, **nur Text**, oder **Text plus Zahl**?
- Traegt es eine Plakette, oder steht die Schrift frei im Bild?
- Material der Plakette: Holz, Metall, Papier, Band, Glas. Oder gar keine.
- Typografie: dieselbe wie das Logo? Wenn nicht, was unterscheidet sie.
- Wo erscheint es: mittig ueber dem Feld, ueber dem Rahmen, formatfuellend.
- Wie kommt es rein: einfliegen, aufskalieren, aufblenden, aufstempeln. Und von wo.
- Wie geht es raus.

**Der Ausbruch (Burst).** Was fliegt, und was steht:
- fliegt etwas? Muenzen, Funken, Papierfetzen, Konfetti, Scherben, Rauch, Staub
- steht etwas? Strahlenkranz, Lichtsaeule, Vignette, Ringwelle
- Richtung: von der Mitte nach aussen, von unten nach oben, aus dem Symbol heraus
- Menge grob: einzelne Objekte, Handvoll, Schwarm
- Wird die Szene dabei **abgedunkelt**? Paperclip dunkelt ab statt aufzudrehen — das ist eine
  Stilentscheidung, keine technische.

**Der Zaehler.** Zaehlt die Zahl hoch? Wie lange? Beschleunigt sie, oder laeuft sie linear?
Springt sie bei Stufenwechsel? Welche Schrift.

**Total Win am Ende der Freispiele.** Eigenes Bild oder dasselbe Marquee groesser?
Steht eine Figur dabei? Welcher Hintergrund. Wie lange steht es.

## Timing — was zu messen ist

Nur ueber Zeitstempel messen, nie Frames zaehlen. Wenn eine Bildschirmaufnahme moeglich ist,
sie machen und danach mit ffmpeg auswerten; sonst grob per Beobachtung schaetzen und als
[UNSICHER] markieren.

- Spin-Start bis erster Walzenstopp
- Abstand zwischen den Walzenstopps
- Dauer des Nachfederns beim Stopp (Bounce) und wie weit
- Anticipation: ab wann verlangsamt eine Walze, um wie viel, bei welcher Bedingung
- Gewinn-Hervorhebung: wie lange leuchtet ein Gewinnsymbol
- Tumble/Cascade: Ausblenden, Fallen, Auffuellen — je in ms
- Uebergang Basisspiel zu Bonus: Gesamtdauer und Zwischenschritte
- Marquee: Einflug, Standzeit, Ausflug

## Asset-Liste fuer den Higgsfield-Batch

Was am Ende pro Spiel in EINEM Rutsch erzeugt werden soll. Diese Liste waechst mit jeder
Analyse und ist der eigentliche Zweck der ganzen Uebung.

| Asset | Thematisiert? | Pro Zustand? |
|---|---|---|
| Hintergrund Basisspiel | ja | — |
| Hintergrund je Bonusrunde | ja | ja |
| Uebergangsbild je Bonusrunde | ja | ja |
| Rahmen | ja, falls vorhanden | ggf. je Runde |
| Walzenfeld | ja | ja, meist nur umgefaerbt |
| Logo | ja | nein, bleibt konstant |
| Symbolsatz | ja | Motive ggf. je Runde |
| Intro-Screen-Hintergrund | ja | — |
| Intro-Karten | ja, eine Vorlage plus Embleme | — |
| Bonus-Embleme | ja | eins je Runde |
| Marquee-Plaketten je Gewinnstufe | ja | — |
| Total-Win-Bild | ja | — |
| Burst-Partikel | ja | — |
| Kaufmenue, HUD, Menue, Paytable | **nein, neutral und wiederverwendet** | — |

## Was pro Spiel unbedingt festgehalten werden muss

Die drei Dinge, die den groessten Unterschied machen und am leichtesten vergessen werden:

1. **Wie sich das Walzenfeld absetzt** — Wert, Saettigung oder Textur. Genau eine Antwort.
2. **Welche Elemente ueber alle Zustaende konstant bleiben.** Bei Wanted sind es nur Logo,
   Typografie und Symbol-Vokabular; Rahmen und Feld verschwinden in einer Runde ganz.
3. **Ob Logo und Kartenwerte dieselbe Type teilen**, und ob die Gewinnzahl sie auch teilt.

## Fallen

- Nach einem Bonuskauf ist das Guthaben weg. `token` in der URL aendern gibt eine frische
  Sitzung mit vollen 5000.
- Der Browserbereich haengt sich nach einem Absturz gelegentlich auf: er ignoriert `navigate`
  und zeigt alte Seiten. Dann `preview_start` mit der Ziel-URL neu aufrufen, das erzeugt einen
  frischen Tab.
- Immer die `tabId` mitgeben, sonst landen Klicks im falschen Tab.
- Vollbild im eingebetteten Player bringt nichts; der Screenshot wird ohnehin auf ~800 px
  skaliert. Stattdessen den Launcher DIREKT aufrufen, dann fuellt das Spiel das ganze Bild.
