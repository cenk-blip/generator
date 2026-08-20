# Batch 01 — Boxing, nach Wanted Dead or a Wild

**Status: Phase 2 und Phase 3 abgeschlossen. Phase 4 (Bewegung) offen.**
Erstellt 2026-08-14 nach der vollständigen Wanted-Analyse.

**Titel: `HAYMAKER — SAVED BY THE WILD`**

| Ordner | Inhalt |
|---|---|
| [`_boxing/v6/`](_boxing/v6/) | Symbolsatz, 16 Assets, `_KONTAKTBOGEN.png` und `_WALZENBILD.png` |
| [`_boxing/world/`](_boxing/world/) | Phase-3-Assets, `_SPIELBILDSCHIRM.png`, `_UEBERGANGSKARTEN.png`, `_MARQUEES-TOTALWIN.png` |
| [`_boxing/fonts/`](_boxing/fonts/) | Alfa Slab One (OFL) |

**Was lokal statt per Generierung entstand — alles zu 0 Credits:**
Farbgrading der Hintergründe auf die vermessenen Zielwerte · Title-Fight-Hintergrund aus dem
Basisbild abgeleitet · 9-Slice-Korrektur des Rahmens · sämtliche Typografie (Kartenwerte,
Rundennamen, Marquee-Stufen, Total Win) · die Abdunkelungsebene als Verlauf.

Referenzspiel: [`wanted-dead-or-a-wild-LIVE.md`](games/hacksaw/wanted-dead-or-a-wild-LIVE.md)
Ablauf: [`_BATCH-PROZESS.md`](_BATCH-PROZESS.md)

---

## 1. Was übernommen wird

**Alles Strukturelle bleibt. Nur Thema und Artstyle wechseln.**

| | Wanted | Boxing |
|---|---|---|
| Raster | 5×5 | **5×5** |
| Modell | 15 Gewinnlinien | **15 Gewinnlinien** |
| Max Win | 12 500× | **12 500×** |
| RTP | 96,38 % | **96,38 %** |
| Symbolzahl | 5 niedrig + 5 hoch + Wild + 3 Scatter | **identisch** |
| Bonusrunden | 3 | **3** |
| Akzentfarben | 3 + 2 Neutrale | **3 + 2 Neutrale** |
| Schriftfamilien | 1 Display + 1 Grotesk | **1 Display + 1 Grotesk** |

---

## 2. Die Symbolübertragung

### Niedrig — alle fünf zahlen identisch, keine Kachel

Wanted nutzt **gefächerte Spielkarten** mit `10 J Q K A`. Das Boxing-Äquivalent muss
dieselbe Funktion erfüllen: **ein Papierobjekt, das fünf Werte tragen kann und ohne Kachel
auskommt.**

**Vorschlag: Wertungszettel der Punktrichter.** Gefächerte Kärtchen mit `10 J Q K A`, creme,
mit Stempelabdruck und Knick. Das hält die Kartenwerte bei (der Spieler kennt sie) und
begründet sie thematisch.

*Alternative, falls du ganz weg von Buchstaben willst:* fünf **Rundenkarten** mit den
Ziffern 1–5, wie sie die Ringgirls hochhalten. Dann fallen die Buchstaben weg — funktioniert,
kostet aber die Vertrautheit.

### Hoch — Kachelfarbe kodiert die Wertstufe

| Wert bei 5 | Wanted | Kachel | **Boxing** |
|---|---|---|---|
| 10,00 | Longhorn-Schädel | **türkis** | **Mundschutz** |
| 10,00 | Bandit mit Hut | **türkis** | **Springseil** |
| 20,00 | Geldsack | **gold** | **Preisgeld-Bündel** |
| 20,00 | Whiskeyflasche | **orange** | **Wasserflasche mit Schwamm** |
| **40,00** | **Revolvertrommel** | **rot** | **Championship-Gürtel** |
| **40,00** | **WILD** | orange-gold | **Boxhandschuh mit `WILD`** |

**Die Logik bleibt exakt:** zwei türkise Ausrüstungsgegenstände unten, zwei gold/orange
Belohnungsobjekte in der Mitte, der Gürtel als rote Spitze.

### Scatter — drei Stück, je einer pro Runde

| Wanted | Boxing |
|---|---|
| `DUEL` (türkis-gold, Wagenrad) | **`FIGHT`** — gekreuzte Handschuhe |
| `DEAD` (rot-grün) | **`K.O.`** — Zählglocke |
| `THE GREAT TRAIN ROBBERY` (grün-türkis, Zug) | **`TRAINING`** — Sandsack |

### Das VS-Symbol

Bleibt **`VS`** — im Boxen ist das die native Bildsprache. Wanted nutzt ein rot-oranges
Wappen mit gelbem `VS`. Für Boxing: **`VS` auf einem Kampfplakat-Schild**, gleiche Farbwelt.

**Wichtig aus der Analyse:** das VS-Symbol liegt oft **ungenutzt** im Feld, weil es nur
expandiert, wenn es einen Gewinn bilden würde. Es muss also **auch im Ruhezustand attraktiv**
sein.

---

## 3. Die drei Bonusrunden

### 3a. `TRAINING` — 80×, Medium, RTP 96,27 %

**Mechanik unverändert:** 10 Freispiele, alle Wilds bleiben klebrig.

**Warum das trägt:** Trainingsfortschritt bleibt — man verliert nicht, was man erarbeitet hat.
Das Wortspiel Train → Training trägt sich selbst.

| Element | Wanted | Boxing |
|---|---|---|
| **Rahmen** | fällt weg | **fällt weg** |
| **Hintergrund** | Lokomotive frontal | **Trainingshalle**, Sandsäcke, Seile, Fenster mit Morgenlicht |
| Farbe | Blau-Türkis | **Kaltblau** |
| Klebrig-Markierung | grünes Glühen | **Schweißglanz / Bandagen-Umwicklung** |

### 3b. `THE FIGHT` — 200×, Very high, RTP 96,33 %

**Mechanik unverändert:** 10 Freispiele mit deutlich mehr VS-Symbolen.
Ein VS expandiert über die ganze Walze, **zwei Boxer** erscheinen mit verschiedenen
Multiplikatoren, einer geht zu Boden, **der Sieger gibt seinen Multiplikator auf die ganze
Walze**, die Walze wird Wild.

**Das ist die stärkste Übertragung des ganzen Konzepts** — ein Duell zwischen zwei Kämpfern
ist im Boxen keine Metapher, sondern der Sport selbst.

| Element | Wanted | Boxing |
|---|---|---|
| Zustandswechsel | Graden, dunkler und oranger | **Graden**, dunkler, Scheinwerferkegel |
| Hintergrund | Wüstendämmerung | **Ring bei Nacht**, Publikum im Dunkeln, Rauch im Lichtkegel |
| Farbe | Orange-Rot | **Signalrot + Scheinwerfergold** |

### 3c. `THE FINAL ROUNDS` — 400×, High, RTP 96,43 %

**Mechanik unverändert:** Sammelphase (Treffer sammeln, jeder Fund setzt auf 3 Runden zurück,
Ende nach drei wirkungslosen Runden), dann **drei Showdown-Spins** mit allen gesammelten Wilds
und dem Gesamtmultiplikator. Obergrenze **20 Wilds und 31×**.

| Element | Wanted | Boxing |
|---|---|---|
| **Feld in der Sammelphase** | Totenkopf-Blankokarten | **Blanko-Punktekarten** oder **graue Handschuh-Silhouetten** |
| **Zähler links** | `WILDS` | **`HITS`** |
| **Zähler rechts** | `MULTIPLIER` | **`MULTIPLIER`** |
| **Spin-Anzeige** | Patronengurt, gelb → rot | **drei Zahnschützer** oder **Rundenglocken**, gelb → rot |
| Hintergrund | grüne Wüste | **Ringecke**, Eimer, Handtuch, Cutman |
| Farbe | Grün | **Grün** (Sanitäter-Grün der Ringecke) |

**Der Farbwechsel des Zählers zwischen Sammel- und Showdown-Phase ist bindend** — das war bei
Wanted das eleganteste Detail.

---

## 4. Die Farbtrias

Wanted kommt mit **drei Akzentfarben plus zwei Neutralen** aus. Für Boxing:

| Rolle | Wanted | **Boxing** |
|---|---|---|
| Akzent 1 — Spitze, Gefahr | Blutrot | **Signalrot** — Ringseile, Gürtel, der Fight-Bonus |
| Akzent 2 — Wert, Belohnung | Orange-Gold | **Messinggold** — Gürtelschnalle, Scheinwerfer, alle Gewinnziffern |
| Akzent 3 — Ausrüstung, Ruhe | Türkis | **Kaltblau** — Mundschutz, Springseil, der Training-Bonus |
| Neutral hell | Creme (Karten) | **Segeltuchweiß** — Ringboden, Wertungszettel |
| Neutral dunkel | Dunkelbraun (Rahmen) | **Ruß-Schwarz** — alles außerhalb des Lichtkegels |

**Mehr nicht.** Die Wirkung kommt aus der Disziplin.

---

## 5. Vier Artstyle-Richtungen zur Auswahl

**Eine davon wählen, bevor Phase 2 startet.**

### A — Vintage-Kampfplakat *(am nächsten am Original)*

Letterpress-Holzschnitt wie Wanted, aber Boxen der 1930er. Vergilbtes Plakatpapier,
Druckversatz, dicke Konturen, Halbtonraster.

**Passt, weil:** Wanteds gesamte Qualität aus der Letterpress-Typografie kommt. Diese Richtung
erbt sie direkt.
**Risiko:** wirkt eventuell zu ähnlich zum Original.

`vintage boxing fight poster, letterpress wood type, aged paper, halftone dots, thick black
outline, gold and vermilion, printed registration offset`

### B — Grindhouse-70er *(mein Favorit)*

Rocky-Ära. Körniger Filmlook, Siebdruck-Farbflächen, harte Schlagschatten, warmes Kunstlicht,
sichtbares Filmkorn.

**Passt, weil:** die Farbtrias Rot/Gold/Kaltblau in diesem Register natürlich vorkommt, und der
Schmutz gibt dem Ring Gewicht ohne unsauber zu wirken.
**Risiko:** braucht Disziplin beim Korn, sonst wird es matschig.

`1970s boxing film poster, screen print, heavy grain, hard rim light, warm tungsten, deep
shadows, muted vermilion and brass, gritty texture`

### C — Moderner Cel-Shade

Anime-Boxen wie Fist of Destruction. Dicke Konturen, flache Farbflächen, Speed-Lines,
Halbtonraster als Schattierung.

**Passt, weil:** Fist of Destruction beweist, dass Hacksaw dieses Register erfolgreich fährt,
und Kampfsport-Anime hat eine eigene starke Bildsprache.
**Risiko:** weiter vom Wanted-Original entfernt, wirkt jünger.

`anime boxing splash art, cel shading, thick black outlines, flat saturated colours, speed
lines, halftone shading, dramatic low angle`

### D — Schwarzweiß plus eine Farbe

Raging Bull. Alles entsättigt, **nur der Gürtel und die Gewinnziffern in Messinggold**.

**Passt, weil:** Beam Boys zeigt, dass eine Grauwelt mit einer Akzentfarbe extrem
kosteneffizient ist — Zustandswechsel entstehen durch reinen Farbtausch.
**Risiko:** verliert die Farbcodierung der Wertstufen. **Müsste über Materialtiefe oder
Kachelrahmen ersetzt werden** — machbar, aber ein Eingriff in die Struktur.

`black and white boxing photography, high contrast, film grain, single brass accent colour,
raging bull aesthetic, harsh key light, sweat and smoke`

---

## 6. Asset-Liste

### Phase 1 — Gerüst · keine Credits

Raster 5×5, unsere Kontrollleiste, Größenverhältnis, Rahmenstärke per `FrameSlice9`.

### Phase 2 — Symbole · **13 Bilder**

| Anzahl | Was |
|---|---|
| 5 | Kartenwerte `10 J Q K A` auf Wertungszetteln |
| 5 | hohe Symbole (Mundschutz, Springseil, Preisgeld, Wasserflasche, Gürtel) |
| 1 | Wild — Boxhandschuh |
| 3 | Scatter — `FIGHT`, `K.O.`, `TRAINING` |
| 1 | VS-Symbol |

*(15 Positionen, davon 2 als Varianten aus derselben Generierung)*

### Phase 3 — Welt · **12 Bilder**

Ursprünglich mit 19 angesetzt. Die Korpusrecherche vom 14.08.2026 hat drei Doppelzählungen
aufgedeckt — die Kürzung ist keine Sparmaßnahme, sondern beseitigt Posten, die es gar nicht gibt.

| Anzahl | Was | Anmerkung |
|---|---|---|
| 1 | Hintergrund Basisspiel | Ringecke, Bühnenmetapher |
| 1 | Hintergrund **Final Round** | getauscht — eigenes Bild |
| 1 | Hintergrund **Training** | Rahmen *und* Feld fallen weg, Symbole schweben auf der Szene |
| **0** | Hintergrund **Title Fight** | **lokal umgegradet** aus dem Basisbild |
| 1 | Rahmen Basisspiel | danach `FrameSlice9`, siehe unten |
| 3 | Logo | drei Anläufe, das Logo trägt den ganzen Titel |
| 1 | Buy-Button | rund, das einzige thematisierte Bedienelement |
| 3 | Übergangs-/Introkarte pro Runde | getöntes Vollbild, Wanteds teuerste Bauart |
| 1 | Marquee-Träger | **Doppelnutzen**: trägt auch Total Win und die Max-Win-Karte |
| **0** | Kaufmenü-Embleme | **die drei Scatter aus Phase 2** |

**Die drei gestrichenen Posten und warum:**

1. **Intro-Karten und Übergangsbilder waren derselbe Posten.** Wanteds drei Übergangsbilder
   *sind* die Introkarten — ein Vier-Takt-Ablauf, nicht zwei Assetklassen. `3 + 3` wird `3`.
2. **Die Kaufmenü-Embleme sind die Scatter.** Jede Runde hat eine Farbe, und die steht schon
   im Kaufmenü-Emblem, wird im Übergangsbild groß eingeführt und trägt dann die Runde.
   Wir haben sie bereits: TRAINING · TITLE FIGHT · FINAL ROUND.
3. **Total-Win-Träger und Marquee-Träger sind ein Asset.** Belegt bei Rusty & Curly,
   2 Wild 2 Die, Mental II und Blademaster — dort trägt nachweislich *dasselbe* Asset
   Max-Win-Karte, Marquee und Total-Win-Bild.

Dazu die vierte Ersparnis, die keine Streichung ist: **Title Fight wird lokal umgegradet.**
Wanted macht bei Duel at Dawn genau das — derselbe Hintergrund, nur dunkler und oranger,
Rahmen und Feld bleiben. Das ist ein Farbgrading, keine Generierung.

### Phase 4 — Bewegung · **24 Clips**

| Anzahl | Was | Modell |
|---|---|---|
| 10 | Landing + Win pro Symbolklasse | `autosprite` |
| 1 | Wild-Animation | `autosprite` |
| 3 | Scatter-Animation + Anticipation | `autosprite` |
| 2 | VS-Expansion und Duell | `seedance_2_0` |
| 4 | Background-Loops (Basis + 3 Runden) | `seedance_2_0` |
| 3 | Marquee-Bursts pro Gewinnstufe | `seedance_2_0` |
| 1 | Total-Win-Vignetten-Loop | `seedance_2_0` |

**Gesamt: 32 Bilder + 24 Clips.**

---

## 7. Modellzuordnung

| Zweck | Modell | Warum |
|---|---|---|
| Symbole, Welt, Karten | **`nano_banana_2`** | image-to-image für Stilkonsistenz über den ganzen Satz, 2k/4k möglich |
| Freistellen | **`remove_background`** | Symbole brauchen Transparenz |
| Symbol-Spritesheets | **`autosprite`** | macht direkt Spritesheet + Atlas aus einem Standbild, 2–64 Frames, wahlweise mit Freistellung |
| Loops und Bursts | **`seedance_2_0`** | akzeptiert `start_image` und `image_references`, 4–15 s, hält die Identität |
| Budget-Alternative | `veo3_1_lite` | falls die Clipzahl den Rahmen sprengt |

**`autosprite` ist der wichtigste Fund** — es ersetzt den manuellen Schritt
Video → Trimmen → Speed → Spritesheet komplett.

---

## 8. Credits

**Gemessen: 2 Credits pro Bild** (`nano_banana_2`, 2K, 1:1). Hintergrundfreistellung ebenfalls 2.

| Phase | Posten | Credits |
|---|---|---|
| 1 | Gerüst, lokal | 0 |
| 2 | Symbolsatz — **abgeschlossen**, inkl. aller Nachzüge | **96** *(ist)* |
| 3 | Welt, 12 Bilder | 24 |
| 3 | Reserve für Nachzüge, erfahrungsgemäß ~30 % | 8 |
| 4 | Bewegung | noch nicht kalkuliert |

Phase 2 hat 96 statt der geplanten 26 gekostet, weil der Objektmaßstab fünf Anläufe brauchte
und die Stufenfarben nach dem Walzenbild-Test noch einmal umgefärbt werden mussten. Beide
Ursachen sind inzwischen als Regel festgeschrieben (`_BATCH-PROZESS.md` 2b und 6) und sollten
sich beim nächsten Thema nicht wiederholen.

---

## 9. Was noch offen ist

**Aus der Wanted-Analyse, für Phase 4 relevant:**

- **Keine Gewinnstufen gemessen.** 500 Basisspiel-Spins und drei Bonusrunden brachten kein
  einziges Marquee. Höchster Einzelgewinn 25,26 (12,6×). Ob Wanted überhaupt benannte Stufen
  hat, ist ungeklärt — **die Marquee-Schwellen müssen wir aus dem Korpus-Korridor setzen**
  (`WIN` ~12×, `BIG WIN` ~25×, `MEGA WIN` ~70×).
- **Der Duell-Moment selbst** wurde nicht erwischt — nur das Ergebnis. Für die VS-Animation
  brauchen wir ihn. **Nachholen mit gezielten Duel-at-Dawn-Käufen.**
- **Timing komplett ungemessen** — Spin-Dauer, Walzen-Stoppabstand, Marquee-Standzeit.
- **Landing- und Win-Animation** nicht in Einzelframes zerlegt.

**Keiner dieser Punkte blockiert Phase 1 bis 3.** Sie blockieren Phase 4.

---

## 10. Entscheidungen — Stand 14.08.2026

| | Entschieden |
|---|---|
| Artstyle | **Grindhouse 70er / Rocky** |
| Schrift | **Alfa Slab One** (OFL, liegt unter `_boxing/fonts/`) |
| Kartenwerte | Buchstaben auf Wertungszetteln, typografisch gesetzt |
| Rundennamen | **TRAINING · TITLE FIGHT · FINAL ROUND** |
| Symbolsatz | abgenommen, `_boxing/v6/` |

**Offen für Phase 3:** ob die Übergangskarten als drei getönte Vollbilder gebaut werden
(Wanteds teuerste Bauart, 3 Bilder) oder als ein Träger mit drei Tönungen (Le Bandit, Klowns,
1 Bild). Empfehlung: **drei Vollbilder** — der Anspruch ist, das Referenzniveau zu übertreffen,
und dies ist die Stelle, an der Wanted selbst am meisten investiert.

---

## 10b. Das VS-Duell — Übertragung aufs Boxen `[GEBAUT 2026-08-15]`

Grundlage: die Bild-für-Bild-Zerlegung von Wanteds Duel at Dawn, siehe
[Abschnitt 7b im Dossier](games/hacksaw/wanted-dead-or-a-wild-LIVE.md).
Assets unter [`_boxing/duel/`](_boxing/duel/).

### Warum die Übertragung so sauber fällt

Wanted setzt **zwei Outlaws mit je einem Multiplikator** an die Enden einer hohen Säule, einer
stirbt. Boxen hat diese Zwei-Parteien-Logik **im Regelwerk**: **rote Ecke gegen blaue Ecke.**
Das ist keine Erfindung, sondern die Konvention des Sports — und sie liefert die beiden Farben
gratis, ohne die Dreier-Palette zu sprengen.

| Wanted | HAYMAKER |
|---|---|
| Pergament-Panel, Goldrahmen | **Ringboden-Segeltuch**, Messingrahmen |
| Outlaw oben, Outlaw unten | **Roter Boxer oben, blauer Boxer unten** |
| Multiplikator über/unter der Figur | identisch — leere Bänder oben und unten |
| Rautenmarke in der Säulenmitte | identisch, Messingraute |
| Schusswechsel entlang der Säule | **Schlag entlang der Säule** |
| Verlierer-Ende wird blutrot | **Segeltuch säuft in Rostrot ab** |
| Toter Outlaw bleibt liegen | **Handschuh des Verlierers bleibt im Fleck liegen** |

### Die beiden Videos

Beide starten vom selben Standoff-Bild und halten den **Rahmen absolut still** — es ist ein
UI-Bauteil, nur der Inhalt bewegt sich.

**`duel-red-wins.mp4` — oben gewinnt.** Der rote Boxer holt aus und schlägt **senkrecht nach
unten**; der Schlag rast als weißer Schockstreifen die ganze Säule hinab, trifft den blauen
Boxer, der aus dem unteren Bildrand geschlagen wird. Danach breitet sich der Rostfleck **von
unten nach oben** aus.

**`duel-blue-wins.mp4` — unten gewinnt.** Der blaue Boxer lädt tief und reißt einen
**Uppercut senkrecht nach oben**; der Arm fährt die gesamte Säulenlänge hoch, Einschlag mit
Sternexplosion am Kinn des roten Boxers, der nach oben aus dem Bild gehoben wird. Der Fleck
**tropft von oben nach unten** — schwerkraftrichtig, und dadurch klar vom anderen Video zu
unterscheiden.

> Beide laufen 5 s bei 24 fps, 720 × 1280. Wanteds echter Ablauf dauert **945 ms** — für den
> Einsatz wird also auf die Beats geschnitten, nicht die volle Länge verwendet.

### Die drei Standbilder

`panel-standoff.png` · `panel-red-wins.png` · `panel-blue-wins.png` — je 1536 × 2752.
Multiplikatoren sind **typografisch in Alfa Slab One** gesetzt, in der jeweiligen Eckenfarbe,
und damit zur Laufzeit frei austauschbar.

`[OFFEN]` Das Panel ist auf 9:16 gebaut, eine echte Walzensäule ist bei 5×5 aber rund **1:5**.
Es braucht denselben **vertikalen 9-Slice** wie der Rahmen: Kopfkappe mit dem oberen Boxer,
dehnbares Mittelstück, Fußkappe mit dem unteren. Erst danach passt es aufs Raster.

---

## 11. Vermessene Vorgaben für Phase 3

Aus der Korpusrecherche vom 14.08.2026 (sechs parallele Leser über `art/_evidence/`,
`00-DATENBANK.md`, `01-STATE-DESIGN.md`, den Videokorpus und das Wanted-Dossier).
Alles hier ist belegt, nicht geschätzt.

### Der Ebenenstapel

`Hintergrund → Feldfläche → Zellraster → Rahmen → Silhouettenbruch → Kontrollleiste`

Die Feldfläche **koppelt den Hintergrund von den Symbolen ab**. Deshalb darf der Hintergrund
farblich tun, was er will — er muss nicht gegen die Symbole abgestimmt werden. Gemessene
Wertelogik: Symbole hell und gesättigt · Walzenfeld sehr dunkel und entsättigt · Rahmen
mittel und entsättigt · Hintergrund frei.

### Hintergrund

- **Ein Ende des Wertebereichs wird geopfert** — neun Titel, ausnahmslos. Entweder Deckel auf
  die Helligkeit oder auf die Sättigung. Wanted: Luma-Median **26,8**, Sättigung **88**,
  Maximum **205 statt 255** — der Hintergrund gibt das Weiß an die Symbole ab.
- **Mitte hell und leer, Rand dunkel und detailreich** — und ausdrücklich *kein Vignettenfilter,
  sondern Bildaufbau*. Prompt-Rezept dafür ist die **Bühnenmetapher**: Bühne, Fenster,
  Torbogen, Vitrine — Räume, deren Mitte konstruktionsbedingt leer ist.
- **Tiefe über Texturmaßstab**, nicht über Ebenen: Wanteds Halbtonraster misst **7 px hinten
  gegen 4 px auf den Symbolen**, Faktor ~1,6. Grob hinten, fein vorn.
- Der Hintergrund trägt **nirgends eine Kontur** — nur Silhouette gegen Fläche.
- Vordergrundrequisiten **müssen vom Bildrand angeschnitten sein**, sonst lesen sie als Aufkleber.

### Rahmen

- **Entweder reales Bauteil der Welt oder gar keiner** — nie ein dekorierter Rand um ein
  Rechteck. Sechs Belege. Wanted nimmt die Bretterwand des Galgengerüsts; unser Gegenstück
  ist die **Ringecke mit Pfosten und gespannten Seilen**.
- Der Rahmen liegt **helligkeitsgleich mit dem Hintergrund** (Wanted: Y 29,3 gegen 26,8,
  Verhältnis 1,09) — er begrenzt, er konkurriert nicht.
- **Das Logo sitzt auf dem oberen Balken und überlappt ihn nach oben** — Silhouettenbruch,
  16 von 21 Hacksaw-Titeln.
- `[ACHTUNG]` **Die Rahmenstärke aus dem Bildmodell ist reproduzierbar falsch**: 16,4 % der
  Öffnungsbreite bei 5:4-Generierung (sieben Versuche, Streuung < 0,1 pp), 22–26 % bei 1:1.
  **Prompten korrigiert das nicht** — es braucht `FrameSlice9` danach. Zielwert nach Korrektur:
  Rand 5,8 % der Öffnungsbreite.
- **Ein 5×5-Raster bedeutet keine 1:1-Öffnung.** Vice Heat ist 5×5 und misst 1,0897, weil die
  Zellen nicht quadratisch sind.
- **Die Feldgeometrie bleibt in 17 von 17 vermessenen Titeln unangetastet.** Es ändert sich die
  Welt, nicht das Gerät. Einzige Ausnahme im Korpus ist Wanteds Train Robbery.

### Zustandswechsel — Wanted fährt drei verschiedene Verfahren

| Runde | Verfahren | Kosten bei uns |
|---|---|---|
| Duel at Dawn → **Title Fight** | **graden** — gleiches Bild, dunkler und oranger | lokal, 0 |
| Dead Man's Hand → **Final Round** | **Hintergrund tauschen**, Feld wechselt auf Dunkelrot | 1 Bild |
| Train Robbery → **Training** | **Rahmen und Feld fallen ganz weg**, Symbole schweben | 1 Bild |

Fällt das Feld weg, **muss die Symbolkontur die Trennarbeit leisten** — bei Wanted eine farbige
Kontur mit Glühen pro Symbol. Eins von beidem muss es geben, Feld oder Kontur.

### Marquees

Fünf Ebenen: **Grund → Träger → Wort → Zahl → zuschaltbare Effekte.**

- Gemessene Stufenleiter, **kein Spiel nutzt alle fünf**:
  `WIN` 12,7× → `BIG WIN` 17,7–40× → `MEGA WIN` 70–98× → `SUPER MEGA WIN` 128× →
  `EPIC WIN` (in keinem laufenden Spiel je gesehen, nur auf Intro-Max-Win-Karten).
- **Marquee-Schrift = Logo-Schrift, nur umgefärbt** — vier Titel, als belastbar geführt.
- **Die Zahl wird im Material der Spielsymbole gerendert.** Stärkster Befund: Klowns setzt sie
  in giftgrünes Ballongummi, identisch bei BIG WIN, MEGA WIN und TOTAL WIN.
- **Eskaliert wird über Partikel und Hintergrundeffekt, nicht über die Typografie.** Träger,
  Schriftfarbe, Zahlenmaterial und Kante bleiben konstant.
- Wanted legt das Marquee **über das Feld**, das Feld bleibt voll sichtbar. Korpusformel:
  *Hacksaw legt etwas darüber, Nolimit ersetzt.*

### Übergangskarte

Kein Bild, sondern ein **Vier-Takt-Ablauf** — 16 von 17 vermessenen Titeln:
**Blende → Karte → Deckung, unter der umgeschaltet wird → Einschwingen.**
Nie eine Überblendung der Welt.

- Eintritt **270–780 ms**, Median ~400 ms. Austritt **150–600 ms**, Median ~300 ms.
- Der Hold ist in 9 von 10 Fällen **spielergesteuert** — beobachtete Standzeiten sind
  Reaktionszeiten, keine Designwerte.
- Die Karte frisst **60–90 % der gesamten Übergangsdauer**.
- Wanteds Kartenaufbau, fünf Lagen von oben: Kopfzeile in Versalien → **Rundenname groß in der
  Rundenfarbe** → Feature-Symbol in Originalgröße mittig → Regeltext in der Rundenfarbe →
  `CLICK TO CONTINUE`.
- Davor liegt immer ein **Stillstand**: Freeze 600–2800 ms, Stille oder Duck bei −3 bis −20 dB,
  dann ein Reveal-Sting +7 bis +19 dB.

### Total Win

Vier Zeilen: `TOTAL WIN` → Betrag → `N free spins played` → `CLICK TO CONTINUE`.
Wort und Zahl **unterschiedlich eingefärbt, die Zahl deutlich größer**.

> `[BINDEND FÜR PHASE 4]` **Wanteds Total-Win-Hintergrund lebt.** Zwei Screenshots desselben
> Bildes wenige Sekunden auseinander unterscheiden sich — die Vignette pulsiert, der
> Hintergrund wird heller und dunkler, während Text und Zahl stillstehen.
> **Hintergrund-Loop statt statischer Grafik.**

Und der billige Gegenweg, ebenfalls belegt: **lebt der Hintergrund, spart man das
Partikelsystem** — Cursed Crypt zeigt bei 204× überhaupt keine Partikel.

Ob die Zahl hochzählt, ist eine **Entscheidung, keine Konvention**: Tombstone zählt
0 → 4430,50 in ~2,0 s mit Ease-out, Hazakura und San Quentin zählen gar nicht.

### Der Rückweg ist immer kürzer als der Hinweg

Gemessene Verhältnisse: 4,5:1 · 5:1 · 11:1 · 17:1 · 82:1.
