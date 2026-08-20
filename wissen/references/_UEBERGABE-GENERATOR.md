# Übergabe an den Generator — HAYMAKER

**Zweck:** dieses Dokument ist der vollständige Bauauftrag. Alles darin ist entweder
**gemessen** am Referenzspiel oder **entschieden**. Nichts muss nachgefragt werden.

Referenzspiel: Wanted Dead or a Wild (Hacksaw, ID 1067).
Messprotokoll: [`games/hacksaw/wanted-dead-or-a-wild-LIVE.md`](games/hacksaw/wanted-dead-or-a-wild-LIVE.md), Abschnitte 7b–7d.

---

## 1. Was gebaut wird

| | |
|---|---|
| Titel | **HAYMAKER** · Untertitel **SAVED BY THE WILD** |
| Raster | **5 × 5** |
| Modell | **15 Gewinnlinien** |
| RTP | 96,38 % |
| Max Win | 12 500× |
| Artstyle | Grindhouse 70er, Halbtonraster, dicke Rußkonturen, Siebdruck |
| Display-Schrift | **Alfa Slab One** (OFL), liegt unter `_boxing/fonts/` |
| Palette | Vermilion `#B33A26` · Messing `#C9A227` · Stahlblau `#41637A` · Segeltuch `#F2EDE3` · Ruß `#14120F` |

---

## 2. Symbolsatz — fertig, liegt unter `_boxing/v6/`

**Die Kachelfarbe kodiert die Wertstufe. Niedrige Symbole haben gar keine Kachel.**

| Datei | Symbol | Grund | Auszahlung 3/4/5 bei €2 |
|---|---|---|---|
| `cards/card-{10,J,Q,K,A}.png` | Wertungskarten | **kachellos**, freigestellt | 0,20 / 1,00 / 2,00 |
| `mouthguard.png` | Mundschutz | Stahlblau | 1,00 / 5,00 / 10,00 |
| `rope.png` | Springseil | Stahlblau | 1,00 / 5,00 / 10,00 |
| `money.png` | Preisgeld | Bernstein/Messing | 2,00 / 10,00 / 20,00 |
| `bottle.png` | Wasserflasche | Bernstein/Messing | 2,00 / 10,00 / 20,00 |
| `belt.png` | Championship-Gürtel | Vermilion | 4,00 / 20,00 / 40,00 |
| `glove-wild.png` | **WILD** — Boxhandschuh | **Rußschwarz** | — / — / 40,00 |
| `sc-training.png` | Scatter TRAINING | Stahlblau | Bonus |
| `sc-titlefight.png` | Scatter TITLE FIGHT | Vermilion | Bonus |
| `sc-finalround.png` | Scatter FINAL ROUND | Messing | Bonus |
| `vs.png` | VS-Symbol | Vermilion | löst Duell aus |

`_KONTAKTBOGEN.png` zeigt alle 16, `_WALZENBILD.png` zeigt sie als 5×5-Board.

> **Regel:** Wild und Scatter dürfen **nie** freigestellt werden — der Grund *ist* die
> Wertstufe. Nur die Wertungskarten sind kachellos.

---

## 3. Weltassets — fertig, liegen unter `_boxing/world/`

| Datei | Was | Hinweis |
|---|---|---|
| `bg-base-g.png` | Hintergrund Basisspiel | bereits auf Zielwerte gegradet |
| `bg-titlefight-g.png` | Hintergrund Title Fight | **lokal aus Basis abgeleitet**, nicht generiert |
| `bg-finalround-g.png` | Hintergrund Final Round | getauscht |
| `bg-training-g.png` | Hintergrund Training | Rahmen *und* Feld fallen hier weg |
| `frame-9slice.png` | Rahmen, **bereits 9-slice-korrigiert** | 2275 × 1981, Öffnung 1740 × 1596 bei (270, 160) |
| `banner-alpha.png` | Banderole, **freigestellt mit Alpha** | Träger für alle Marquees und Total Win |
| `buybutton.png` | Bonus-Buy-Knopf | rund, einziges thematisiertes Bedienelement |
| `logo-a.png` / `logo-b.png` | Logo, zwei Fassungen | **b** ist gesetzt: Handschuh bricht durch die Wortmarke |
| `card-{training,titlefight,finalround}.png` | Übergangskarten mit Text | fertig gesetzt |
| `scene-*.png` | dieselben Szenen **ohne Text** | für die Loops |
| `MQ1-bigwin.png` · `MQ2-megawin.png` · `MQ3-epicwin.png` | Marquee-Stufen | Text bereits gesetzt |
| `intro-card-blank.png` | gerissene Papierkarte | Träger für den Spiel-Intro-Screen |
| `_SPIELBILDSCHIRM.png` | **Referenzmontage** | zeigt die Zielkomposition |

**Videos:** `_boxing/intro-loops/LOOP-{training,titlefight,finalround}.mp4` — je 109 Frames,
geschlossene Loops für die Bonus-Introschirme.
`_boxing/duel/duel-{red,blue}-wins.mp4` plus `panel-{standoff,red-wins,blue-wins}.png`.

---

## 4. Layout — die Zahlen, an denen es scheitert wenn man sie rät

| Größe | Wert | Quelle |
|---|---|---|
| Rasteröffnung, Seitenverhältnis | **1,09** — *kein* 1:1 | gemessen an Vice Heat 5×5 |
| Rahmenstärke nach Korrektur | **5,8 %** der Öffnungsbreite | Zielwert `FrameSlice9` |
| Symbolgröße im Spiel | **~140 px** | Prüfgröße |
| Öffnung in `frame-9slice.png` | 1740 × 1596 px bei Offset (270, 160) | gemessen |

> `[FALLE]` **Die Rahmenstärke aus dem Bildmodell ist reproduzierbar falsch** — 16,4 % bei
> 5:4-Generierung über sieben Versuche, Streuung unter 0,1 pp. **Prompten korrigiert das
> nicht.** Der mitgelieferte `frame-9slice.png` ist bereits korrigiert; wer den Rahmen neu
> generiert, muss die 9-Slice-Korrektur wiederholen.

> `[FALLE]` **Symbolqualität nur auf 140 px beurteilen**, nie auf der 2K-Datei:
> `ffmpeg -i sym.png -vf "scale=140:140,scale=380:380:flags=neighbor" test.png`

**Ebenenstapel, von hinten nach vorn:**
`Hintergrund → Feldfläche → Zellraster → Rahmen → Silhouettenbruch (Logo) → Kontrollleiste`

Das Logo sitzt **auf dem oberen Rahmenbalken und überlappt ihn nach oben**.
Die Kontrollleiste ist thematisch neutral — **einziges thematisiertes Element ist der runde
Buy-Knopf**. Im Bonus schrumpft sie auf Total Win und Freispielzähler.

---

## 5. Timings — alle gemessen

| Vorgang | Wert |
|---|---|
| Spin-Dauer | **~1820 ms** |
| Walzen-Stoppversatz, links nach rechts | **~162 ms** |
| Stoppfächer erste bis letzte Walze | 640–755 ms |
| **Anticipation-Tease** auf der Trefferwalze | **+1400 bis +1750 ms** |
| Autoplay-Pause zwischen zwei Spins | ~830 ms |
| **Landing-Animation** | **existiert nicht** |
| **Win-Animation** | **~546 ms**, Zyklus **~2960 ms**, läuft endlos |
| Win-Erstreveal davor | 491 ms, dann 158 ms |
| Marquee-Burst je Stufenwechsel | ~500 ms |
| Hochzähler | **~4,3 s feste Dauer**, unabhängig vom Betrag |
| Übergangskarte, Eintritt / Austritt | 270–780 ms / 150–600 ms |
| VS-Expansion | **205 ms** in 4 Takten |
| VS-Duell gesamt | **945 ms** |

> **Zwei Konsequenzen für die Umsetzung:**
> 1. **Keine Landing-Spritesheets bauen.** Eine Zelle ohne Gewinnbeteiligung ist nach dem
>    Walzenstopp vollständig statisch — kein Aufploppen, kein Nachwippen.
> 2. **Der Hochzähler hat feste Dauer, nicht feste Rate.** Zähldauer konstant halten und die
>    Schrittweite aus dem Betrag ableiten.

---

## 6. Gewinnlinien-Anzeige

1. Alle **nicht beteiligten Symbole dunkeln ab** und entsättigen, die gewinnenden bleiben hell.
2. Eine **dünne türkise Knicklinie** verbindet die Gewinnsymbole quer über das Raster.
3. Der **Betrag steht als Zahl direkt im Raster**, am Anfang der Linie, in der Display-Schrift.
4. Mehrere Linien laufen **nacheinander**, je 130–600 ms mit Pausen — nie gleichzeitig.

---

## 7. Marquee-Leiter

| Stufe | Schwelle | Was zu sehen ist |
|---|---|---|
| `BIG WIN` | **20×** | nur Banderole, Wort, Zahl |
| `MEGA WIN` | **50×** | zusätzlich die Faust, die durch das Banderolenende schlägt |
| `EPIC WIN` | zwischen 50× und 395× `[OFFEN]` | brüllender Boxer über der Banderole, dichter Strahlenkranz |

**Beide unteren Schwellen sind bei zwei Einsatzhöhen bestätigt** (€2 und €0,20) und damit
eindeutig **Vielfache des Einsatzes**, keine absoluten Beträge.

> **Bauregel:** Träger, Schriftfarbe und Zahlenmaterial bleiben über alle Stufen **konstant**.
> Eskaliert wird **nur** über Figur und Hintergrundeffekt. Die Stufe wechselt **mitten im
> Hochzählen** und zündet dabei den Burst.
> Die Zahl steht **im Material der Spielsymbole** — Messing mit Rußkontur und Vermilion-Schatten.

---

## 8. Die drei Bonusrunden

| | Training | Title Fight | Final Round |
|---|---|---|---|
| Vorbild | Train Robbery | Duel at Dawn | Dead Man's Hand |
| Kaufpreis | 80× | 200× | 400× |
| Rundenfarbe | Stahlblau | Vermilion | Messing |
| Zustandswechsel | **Rahmen und Feld fallen weg**, Symbole schweben auf der Szene | Hintergrund nur **umgegradet** | **Hintergrund getauscht**, Feld dunkelrot, zwei Zähler in den Balken |
| Mechanik | klebende Wilds, 10 Freispiele | VS-Duell, 10 Freispiele | sammeln bis 3 gewinnlose Spins, dann Showdown |

**Kopfzeile der Übergangskarte ist pro Runde verschieden** — beim Vorbild
`CONGRATULATIONS` / `YOU WON 10 FREESPINS` / `SHOWDOWN`. Kein festes Feld.

> Fällt das Feld weg (Training), **muss die Symbolkontur die Trennung leisten** — farbige
> Kontur mit Glühen pro Symbol. Eins von beidem muss es geben, Feld oder Kontur.

**Spin-Dauer schrumpft im Rundenverlauf** von ~1870 auf ~1520 ms, je mehr Wilds kleben.

---

## 9. Das VS-Duell

**Vier Takte, 205 ms bis die Säule steht:**
Blitz an der Kachel → dünner Lichtstrahl schießt senkrecht nach oben und unten →
Strahl verbreitert sich auf Walzenbreite → beide Figuren und Multiplikatoren blenden ein.

Dann **Standoff 190 ms → Schlagabtausch 380 ms → Verlierer-Ende färbt sich ein 170 ms.**

- Oben **rote Ecke**, unten **blaue Ecke**, je ein Multiplikator am eigenen Ende
- **Der höhere Multiplikator gewinnt NICHT automatisch** — der Ausgang ist zufällig
- Gewinnt oben: Schlag fährt nach unten. Gewinnt unten: Uppercut fährt nach oben
- Der Handschuh des Verlierers bleibt im Fleck liegen

Assets: `duel-red-wins.mp4`, `duel-blue-wins.mp4`, `panel-standoff.png`,
`panel-red-wins.png`, `panel-blue-wins.png`.

> `[ZU TUN]` Die Panels sind auf 9:16 gebaut, eine echte Walzensäule bei 5×5 ist rund **1:5**.
> Sie brauchen denselben **vertikalen 9-Slice** wie der Rahmen: Kopfkappe mit dem oberen Boxer,
> dehnbares Mittelstück, Fußkappe mit dem unteren.

---

## 10. Total Win

Vier Zeilen: `TOTAL WIN` → Betrag → `N free spins played` → `CLICK TO CONTINUE`.
Wort und Zahl **unterschiedlich eingefärbt, die Zahl deutlich größer**.
Grund ist die **abgedunkelte Bonusszene**, Träger ist dieselbe `banner-alpha.png`.

> **Der Hintergrund lebt** — beim Vorbild pulsiert die Vignette, während Text und Zahl
> stillstehen. Hintergrund-Loop statt statischer Grafik.

---

## 11. Was noch fehlt

- **Spiel-Intro-Screen** zusammensetzen: `intro-card-blank.png` dreimal, darauf die drei
  Scatter-Embleme, Rundennamen und je eine Regelzeile, darüber das Logo und `BONUS FEATURES`.
  Alle Teile liegen vor, es fehlt nur die Montage.
- **Marquee-Burst als Video** — noch nicht generiert, ~22,5 Credits für eines.
- **Vertikaler 9-Slice der Duell-Panels.**
- **EPIC-Schwelle** eingrenzen.
- **Scatter-Landing und Scatter-Win im Basisspiel** — nur das VS in der Duel-Runde gemessen.
- **Ob bei mehreren Gewinnlinien versetzt oder gleichzeitig animiert wird.**

---

## 12. Regeln, die beim Bauen nicht verhandelbar sind

1. **Kachel = Wertstufe.** Zahlsymbole nie freistellen.
2. **Stufenfarben als Helligkeitsleiter**, nicht nur als Farbwechsel — sonst wirken billige
   Symbole wertiger als teure. Nur im Walzenbild sichtbar, nie im Einzelbild.
3. **Alle Schrift lokal setzen**, nie generieren. Das Bildmodell erzeugt Geister-Doubletten.
4. **Rahmen und Panels immer 9-slice-korrigieren.**
5. **Jede Bonusrunde bekommt eine eigene Grundfarbe**, sonst sind die Scatter im Raster nicht
   auseinanderzuhalten.
6. **Das Wild bekommt einen Grund, den keine Wertstufe benutzt** (hier Rußschwarz) — dadurch
   ohne Beschriftung sofort erkennbar.
