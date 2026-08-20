# Batch-Prozess — vom Referenzspiel zum fertigen Slot-Look

Festgelegt am 2026-08-14 nach der Analyse von 27 Spielen (21 Hacksaw, 6 Nolimit).

**Das ist der Ablauf, der aufgerufen wird, wenn der Kunde sagt: „Batch starten für <Spiel> im
Stil <Thema>".**

---

## 0. Was der Kunde sagt und was daraus folgt

Der Kunde nennt **ein Referenzspiel** und **ein Thema**. Beides kann beliebig eng oder weit
sein:

| Was der Kunde sagt | Was gezogen wird |
|---|---|
| „Wanted Dead or a Wild, alle 3 Bonus-Mechaniken" | das komplette Dossier, alle drei Runden |
| „nur der Duel-Bonus aus Wanted, ohne die anderen zwei" | **nur** die Duel-Runde, die anderen bleiben weg |
| „Fire in the Hole Ausbaupfad, aber Unterwasser" | die Mechanik aus dem Nolimit-Dossier, neues Thema |

**Erster Schritt ist immer:** das Dossier aus `references/games/<anbieter>/<spiel>-LIVE.md`
lesen und **das Spiel im Demo-Launcher nochmal live prüfen**, weil die Dossiers `OFFEN`-Punkte
haben. Was für den Batch gebraucht wird und unter `OFFEN` steht, wird **vorher nachgeholt**.

---

## 1. Die vier Phasen

Der Batch läuft in vier Phasen. **Jede Phase wird abgenommen, bevor die nächste startet** —
sonst multiplizieren sich Fehler in die teuren Videoschritte hinein.

```
PHASE 1  Gerüst      Grid + Kontrollleiste + Größenverhältnis      keine Credits
PHASE 2  Symbole     Artstyle finden, Symbolsatz generieren        Bild-Credits
PHASE 3  Welt        Background, Rahmen, Logo, Buy-Button, Karten  Bild-Credits
PHASE 4  Bewegung    alle Spritesheets als Video                   Video-Credits, teuerste
```

**Die Reihenfolge ist nicht verhandelbar.** Phase 4 kostet ein Vielfaches von Phase 2 — wer
dort einen Symbolstil korrigieren muss, zahlt doppelt.

---

## 2. PHASE 1 — Gerüst (keine Credits)

**Ziel: das Layout steht, bevor ein einziges Bild generiert wird.**

1. **Rasterform festlegen** — aus dem Referenzspiel übernommen oder bewusst geändert:
   5×4 · 5×5 · 6×5 · 5×6 · 6×4 · variabel (Nolimit-Art) · Megaways
2. **Unsere Kontrollleiste einsetzen** — die bleibt unverändert, nur der **Bonus-Buy-Knopf**
   wird gestaltet.
3. **Größenverhältnis Grid zu Background bestimmen.** Das ist der Punkt, an dem in der
   Vergangenheit Zeit verloren ging.
4. **Rahmenstärke und Öffnungsverhältnis festlegen** — mit `tools/FrameSlice9.cs`, weil
   Prompten die Rahmenstärke nachweislich nicht steuert.

**Ergebnis von Phase 1:** ein Platzhalter-Layout mit exakten Pixelmaßen für jedes Asset.
Damit weiß jeder Generierungsschritt danach, welches Seitenverhältnis er treffen muss.

### Was aus der Datenbank hier einfließt

- **Rasterproportion bestimmt die Flankenbreite.** Schmales Feld (5×6) = große Figuren in
  voller Höhe. Breites Feld (6×5) = Figuren müssen angeschnitten werden. `[Dark Summoning,
  Klowns]`
- **Feldtrennung** muss in mindestens einer Dimension stattfinden — Wert, Sättigung, Textur
  oder Rahmen. Die Richtung ist frei: Dark Summoning hat ein **helleres** Feld als der Grund.
- **Sichtbares Zellraster** ist Pflicht, wenn Symbole einzeln fallen oder kaskadieren.
  `[Klowns, Beam Boys, Bouncy Bombs]`

---

## 3. PHASE 2 — Symbole (Bild-Credits)

**Ziel: der Symbolsatz steht und trägt den Stil.**

### Erst der Artstyle, dann die Symbole

Vor der Generierung werden **Inspirations-Artstyles präsentiert** — welcher Stil, warum, und
was er kostet. Erst nach Freigabe wird generiert.

### Die Symbolzahl folgt dem Referenzspiel

Weil wir die Mathematik des Referenzspiels übernehmen, übernehmen wir auch **die Anzahl der
Symbole und die Auszahlungsstruktur** — angepasst auf unsere Version.

Typische Struktur aus dem Korpus: **5 niedrige + 4–5 hohe + Wild + Scatter**.

### Die Wertlesbarkeit muss vor der Generierung entschieden sein

**Elf gemessene Verfahren**, eines davon wählen und durchhalten:

| Verfahren | Referenz |
|---|---|
| Kachelfarbe | Wanted |
| Eigenfarbe pro Symbol | Le Bandit, Dork Unit |
| Eigenfarbe + Kachel | Dawn of Kings, Cursed Crypt |
| Sättigung gegen null | RIP City, Beam Boys |
| Silhouette / Körpergröße | Dork Unit |
| Relief / Materialtiefe | Stormforged |
| Strahlenkranz dahinter | Toshi Video Club |
| Beseeltheit (Gesicht gegen leblos) | Bouncy Bombs |
| Trägerform (rund gegen eckig) | Dorks of the Deep |
| Kachelmaterial | Blademaster |
| **Die Zahl steht auf dem Symbol** | **Tombstone R.I.P.** |

### Die vier Symbolregeln — am Boxing-Batch erarbeitet, gelten immer

**1. Das Objekt bricht über die Plattenkante aus.**
Die Zierplatte sitzt **hinter** dem Objekt und ist **kleiner** als es. Das Objekt überlappt
Ober- und Unterkante und unterbricht die Plattenkontur. Die Platte ist eine **Rückenplatte,
kein Behälter**.

**2. Das Objekt dominiert, das Dekor ist Hintergrund.**
Die Platte füllt den **ganzen quadratischen Rahmen** bis an die Kanten. Das Objekt füllt
**rund 80 % der Platte**. Ornamentränder, Sternenringe und Strahlen dürfen nie so viel Fläche
belegen, dass das Objekt klein wirkt.

> Beide Regeln lassen sich **nicht allein durch Prompten** durchsetzen. Es braucht ein
> **echtes Referenzbild mit der gewünschten Proportion** — beim ersten Anlauf setzte das
> Modell das Objekt jedes Mal brav in die Kachel.

**2b. Prozentangaben allein greifen nicht — der Maßstab muss überschossen und zurückgezogen
werden.** Fünf Durchgänge, jedesmal zu klein: das Modell hält den Ornamentring bei konstanter
Proportion, egal welche Zahl im Prompt steht (`80 %`, `88 %`, `nur ein schmaler Ring`). Was
funktioniert:

1. **Absichtlich überschießen** — ein Testbild, in dem das Objekt so groß ist, dass es der
   Rahmen **anschneidet**. Formulierung, die das auslöst: *the object fills the WHOLE image
   edge to edge, its top and bottom are cropped by the frame, only a THIN SLIVER of the disc
   is still visible in the four corners*.
2. **Dieses Bild hochladen** und als Kompositionsreferenz übergeben.
3. Im finalen Prompt: *copy the scale of the reference EXACTLY, pull back only about 12 percent
   so the COMPLETE object fits with a hair of margin. Nothing cropped.*

Der Umweg über das beschnittene Zwischenbild ist der eigentliche Trick. Direkt auf die
Zielgröße zu prompten scheitert reproduzierbar.

> **Schrift nie über ein Schrift-Referenzbild skalieren.** Ein hochgeladenes Buchstabenbild
> schleppt seine eigene Letternform mit und erzeugt **Geister-Doubletten** — ein zweites,
> versetztes Wort hinter dem ersten. Zweimal aufgetreten, beide Male beim `VS`. Lösung: für
> Textsymbole ein **Objekt**-Bild als Maßstabsreferenz nehmen und die Buchstabenzahl hart
> ausschreiben: *exactly ONE V and exactly ONE S, no ghost copy, no echo, two letters total*.

**2c. Der Hintergrund muss als eine einzige zentrierte Scheibe benannt werden.**
Sobald das Objekt groß wird, sieht das Modell nur noch vier Ecken und malt **vier separate
Eckfächer** statt einer Scheibe. Das bricht die Reihe, weil die anderen Symbole eine zentrierte
Scheibe tragen. Gegenmittel: *ONE SINGLE large sunburst disc centred behind the object, rays
radiating from the centre point, only fragments visible in the corners. Do NOT place separate
small sunbursts in the corners.*

> Und: bei hellen Objekten kippt der Grund ins Weiße und die Wertstufen-Farbe geht verloren.
> Die Grundfarbe deshalb immer **positiv und mit Ausschluss** setzen — `deep saturated amber
> brown, absolutely NOT white, NOT pale, NOT cream`.

**3. Die Ornamentsprache muss zum Jahrzehnt des Themas passen, nicht zum Referenzspiel.**
Wanteds Kompositionsreferenz schleppt **viktorianische Voluten** mit ein — richtig für Western,
falsch für 70er-Boxen. Der Prompt braucht einen **expliziten Ausschluss**
(`no victorian scrollwork, no curls, no filigree`) **plus** eine positive Anweisung auf die
richtige Sprache (`sunburst rays, five-pointed stars, double rule border`).

**Dasselbe gilt für die Schrift:** die Schriftempfehlung aus dem Referenzdossier ist auf das
Thema des Referenzspiels gemünzt. Sie muss aufs neue Thema umgestellt werden —
Western-Letterpress wird zu 70er-Slab-Serif.

**4. Schrift auf Symbolen wird auf echter Rastergröße beurteilt, nie auf 2K.**
Im Spiel steht ein Symbol bei **rund 140 px**. Auf dem 2K-Rendering sieht jede Textbehandlung
gut aus — das täuscht. Der Prüfschritt, der die Entscheidung tatsächlich fällt:

```bash
ffmpeg -i symbol.png -vf "scale=140:140,scale=380:380:flags=neighbor" test.png
```

Runterrechnen auf Rastergröße, dann stumpf (`neighbor`) wieder hoch. Was da noch lesbar ist,
ist im Spiel lesbar.

Drei Behandlungen gegeneinander getestet, alle drei Scatter, Ergebnis eindeutig:

| Behandlung | bei 140 px |
|---|---|
| Schrift direkt aufs Objekt, off-white mit Kontur | säuft ab, sobald der Grund hell ist |
| Banderole am **Unterrand** | Text liest, aber das Objekt rutscht hoch und wird wieder klein |
| **Banderole quer durch die Mitte, soot black auf off-white** | **hält durchgehend** |

> **Die Gewinnerformel:** Banderole waagerecht auf **50 % Bildhöhe**, volle Breite, Enden
> **symmetrisch** über beide Bildkanten hinaus. Text **soot black auf off-white** — der
> höchste verfügbare Kontrast, und der einzige, der die Verkleinerung übersteht. Objekt
> füllt das ganze Quadrat und bleibt **über *und* unter** der Banderole sichtbar.

Symmetrie muss ausgeschrieben werden (`its flared ends run off BOTH edges by the SAME amount,
equal margin on both sides`), sonst rutscht die Banderole zur Seite.

**Und: jede Bonusrunde bekommt ihre eigene Grundfarbe.** Zwei Scatter auf demselben Grund sind
im Raster nicht auseinanderzuhalten. Boxing-Batch: Training = Stahlblau, Title Fight =
Vermilion, Final Round = Messing.

**5. Freistellen ist beim Kachelsymbol der falsche Griff — die Kachel *ist* die Wertstufe.**
Wanted kodiert die Hierarchie über die Kachelfarbe, und die niedrigen Symbole haben
**gar keine Kachel**: die Klassentrennung läuft über „Kachel ja/nein", die Feinstufung über
die Farbe. Daraus folgt für jeden Batch:

- **Zahlsymbole, Wild, Scatter, Bonussymbol:** Grund bleibt drin, `remove_background` **nie**.
- **Nur die Kartenwerte** werden freigestellt — sie müssen kachellos sein.

Spart nicht nur Credits, sondern verhindert, dass man das einzige Signal wegschneidet, an dem
der Spieler die Hierarchie abliest.

**6. Die Stufenfarben müssen als Helligkeitsleiter durchlaufen, nicht nur als Farbwechsel.**
Erster Durchgang am Boxing-Satz: das 20er-Paar saß auf dunklem Bernstein, das 10er-Paar auf
hellem Creme — die billigeren Symbole wirkten dadurch **wertiger** als die teureren. Erst im
5×5-Walzenbild sichtbar, im Einzelbild nicht.

> Deshalb: **jeden Satz als Walzenbild zusammenbauen, bevor er als fertig gilt.** Einzelne
> Symbole nebeneinander im Kontaktbogen zeigen den Fehler nicht.

Endstand Boxing, als Muster für weitere Themen:

| Stufe | Grund | Symbole |
|---|---|---|
| Kartenwerte | kachellos, cremefarbenes Blatt | `10 J Q K A` |
| 10,00 | gesättigtes Stahlblau | Mundschutz, Springseil |
| 20,00 | Bernstein/Messing | Preisgeld, Wasserflasche |
| 40,00 | gesättigtes Vermilion | Championship-Gürtel |
| Wild | **Rußschwarz** | Boxhandschuh |

Das Wild bekommt einen Grund, den **keine Wertstufe benutzt** — dadurch ist es im Raster ohne
Beschriftung sofort erkennbar. Jede Bonusrunde bekommt ebenfalls ihre eigene Grundfarbe.

### Die harte Regel für gleich zahlende Symbole

> **Gleich zahlende Symbole müssen mindestens ein Merkmal teilen** — Farbe, Form,
> Zeichenklasse, Graustufe oder Kachelmaterial. **Sieben Belege, keine Ausnahme.**

### Billigste Symbolsatz-Konstruktionen aus dem Korpus

1. **Eine Form in fünf Farben** — Bouncy Bombs. Ein Asset, fünf Farbwerte.
2. **Eine Farbfolge für beide Klassen** — Merlin's Alchemy. Blau·grün·braun·rot·violett, in
   beiden Klassen identisch, Faktor 10 dazwischen. Der Spieler lernt fünf Farben und kennt
   zehn Werte.
3. **Ein Material für den ganzen Satz** — Mental II. Alles auf vergilbtem Aktenpapier.

### Kartenwerte müssen keine Buchstaben sein

Zehn gemessene Verfahren: Buchstaben · Runen · Hieroglyphen · Piktogramme · nur Bildmotive ·
eine Form in fünf Farben · Blasenbuchstaben · geritzte Zeichen · echte Spielkarten ·
anatomische Zeichnungen.

**Ergebnis von Phase 2:** kompletter Symbolsatz in Zielauflösung, freigegeben.

---

## 4. PHASE 3 — Welt (Bild-Credits)

**Ziel: alles Statische steht.**

Reihenfolge: **Background → Rahmen → Logo → Buy-Button → Intro-Karten → Kaufkarten →
Übergangsbilder → Marquee-Träger → Total-Win-Bild.**

### Background

- **Die Mitte muss frei bleiben.** Bewährtes Prompt-Rezept: **eine Bühne, ein Fenster, ein
  Torbogen, eine Vitrine** beschreiben — Räume, deren Mitte konstruktionsbedingt leer ist.
  `[Dork Unit]`
- **Am Rand darf Leben sein**, in der Mitte Ruhe. `[Bouncy Bombs]`
- **Zwei Lager, zwei Farben** funktioniert sehr gut und ist Hacksaws aktuelles Leitmotiv —
  vier Belege im neuesten Block.

### Rahmen

**Fünfzehn gemessene Typen.** Wichtiger als der Typ ist die Funktion:

| Funktion | Referenz |
|---|---|
| **Bühnenportal** — trennt Welt und Feld | Hacksaw-Norm |
| **UI-Fläche** — trägt Scatter-Anzeige, Phasenname, Spinzähler | Rusty & Curly |
| **Behälter** — umfasst mehr als das aktive Feld, zeigt den Ausbaupfad | Fire in the Hole |
| **kein Rahmen** — die Welt umschließt das Feld direkt | Mental II |

**Der Rahmen ist der bevorzugte Träger des Zustandswechsels** — fünf Belege. Er ist groß genug
um aufzufallen und klein genug um billig zu sein.

### Logo

- **Zweigeteiltes Logo** ist bei den neuesten Titeln die Mehrheit — sieben von den letzten
  zwölf Hacksaw-Titeln. Oben Schreibschrift oder Serifen, unten Blockversalien.
- **Logo überlappt den Rahmen nach oben** — gilt in 16 von 21 Titeln.

### Buy-Button

**Bei den neuesten Hacksaw-Titeln durchgehend rund** — neun Titel in Folge. Farbe frei.

### Kaufkarten

- **Farbcodierung orange `ACTIVATE` / grün `BUY`** — fünfzehn Belege, keine Ausnahme.
- **Das Emblem ist die Regel, nicht Dekoration:** Rasterdiagramm mit markierten Walzen
  `[Beam Boys]`, Symbolmenge = Auslösebedingung `[Klowns]`, Zahlen-Badge `[Cursed Crypt]`.
- **BonusHunt-Preis = Garantie ÷ 2, aufgerundet.** `×3` → 2× · `×5` → 3× · `×10` → 5×.
  Neun Belege, exakte Passung.

### Übergangsbild — 19 Bauarten, fünf davon zu Nullkosten

| Bauart | Kosten | Referenz |
|---|---|---|
| Spielszene unscharf + Text | **0** | Hand of Anubis |
| Textbildschirm aus vorhandenen Symbolen | **0** | Chaos Crew 2 |
| Symbol als vergrößerte Tapete | **0** | Toshi Video Club |
| Text über abgedunkelter Szene | **0** | Beam Boys |
| Farbfläche mit angeschnittenen Symbolen | **0** | Bouncy Bombs |
| Farbklecks über getönter Szene | 1 Asset gesamt | Klowns |
| Steintafel vor scharfer Bonuswelt | 1 Asset gesamt | Cursed Crypt |
| Fester Textträger, wechselnde Kulisse | 1 + 1 pro Runde | Dorks of the Deep |

**Die stärkste Idee:** ein Layout für **Übergangsbild und Total Win**. `[Rusty & Curly,
2 Wild 2 Die]` — und in der besten Ausführung wird daraus eine Erzählung: **das Fragezeichen
im Übergang wird im Gewinnbild zur Zahl.** `[Mental II]`

### Marquees — die Gewinnleiter ist vermessen

| Stufe | gemessener Auslöser |
|---|---|
| `WIN` | **12,7×** |
| `BIG WIN` | **17,7× – 40×** |
| `MEGA WIN` | **70× – 98×** |
| `SUPER MEGA WIN` | **128×** |
| `EPIC WIN` | darüber |

**Die Schwellen sind spielspezifisch, nicht branchenweit.** Aus der eigenen Gewinnverteilung
ableiten. Brauchbare Anker: 12× · 25× · 70× · 130×.

**Eskalation über drei Achsen** `[Klowns]` — Bildinhalt (Detail → ganze Figur), Hintergrund
(nichts → Strahlenkranz), Partikel (keine → fliegend). **Die Typografie bleibt konstant.**

### Total Win

**Ein Bild für alle Runden** — sechs Belege. Der Träger bleibt, der Grund darf der Runde folgen.

Aufbau: Wort und Zahl unterschiedlich eingefärbt, Zahl deutlich größer, Spinzahl in eigener
Zeile. **Bei den neuesten Titeln setzt sich einfarbig durch** — drei Belege, Trennung nur über
Größe und Leuchtkraft.

**Gewinnziffern im Material der Spielsymbole** — drei Belege. Ballongummi, Blase, Graffiti.

---

## 5. PHASE 4 — Bewegung (Video-Credits, teuerste Phase)

**Ziel: alle Spritesheets.**

**Erst starten, wenn Phase 2 und 3 vollständig freigegeben sind.**

### Was gebraucht wird

| Asset | Zweck |
|---|---|
| **Landing-Animation** pro Symbolklasse | das Aufkommen beim Fall |
| **Win-Animation** pro Symbol | Hervorhebung bei Gewinn |
| **Wild-Animation** | Erscheinen und Wirken |
| **Scatter-Animation** | Landen und Anticipation |
| **Background-Loop** | lebende Welt |
| **Marquee-Burst** pro Gewinnstufe | die Eskalation |
| **Total-Win-Burst** | der Abschluss |
| **Transition-Clips** | Übergänge zwischen Zuständen |

### Regeln aus der Analyse

- **Das Material bestimmt die Landing-Animation.** Ballons stauchen (Squash & Stretch),
  Steinplatten nicht. `[Klowns]` Wer die Animation nicht zum Material passend baut, verliert
  die Glaubwürdigkeit des ganzen Sets.
- **Vier Hervorhebungsverfahren, alle ohne eigenes Asset:** Umgebung abdunkeln · Gewinner von
  innen überstrahlen · Verlierer entsättigen + Gewinner vergrößern · Gewinner einfärben
  (nur in Grauwelten).
- **Partikel aus Welt-Assets bauen**, nicht abstrakt. Fischschwarm `[Dorks of the Deep]`,
  Goldmünzen `[Merlin's Alchemy]`, Spielkarten `[Klowns]`.
- **Wenn der Hintergrund lebt, braucht das Marquee keine Partikel.** `[Cursed Crypt]`
- **Auch die Blende gehört zum Thema** — aufsteigende Seifenblasen statt Überblendung.
  `[Dorks of the Deep]`
- **Anticipation als Zustandsänderung der Walze**, nicht als Verlangsamung. Die letzte Walze
  brennt. `[Mafia Clash]`

### Technischer Ablauf pro Clip

1. Video generieren (4 Sekunden reichen)
2. **Trimmen** auf den nutzbaren Bereich
3. **Geschwindigkeit anpassen** an die Zielspieldauer
4. Als Spritesheet exportieren

**CPU-Grenze beachten:** keine parallelen ffmpeg-Läufe auf große Videos. Das war die Ursache
aller bisherigen Abstürze.

---

## 6. Vor jedem Batch — die Vorlage

**Immer vor der ersten Generierung liefern:**

1. **Ideenskizze** — was wird gebaut, in welchem Stil, warum dieser Stil zum Thema passt
2. **Inspirations-Artstyles** — konkrete Referenzen, gern aus dem Korpus
3. **Credits-Kalkulation** — aufgeschlüsselt nach Phase:
   - Phase 2: Anzahl Symbolbilder × Kosten
   - Phase 3: Anzahl Weltbilder × Kosten
   - Phase 4: Anzahl Videoclips × Kosten
4. **Was NICHT im Batch ist** und später nachkommt

**Erst nach Freigabe generieren.**

---

## 7. Was wir besser machen als die Vorbilder

Das Ziel ist ausdrücklich, **das Top-Provider-Niveau zu übertreffen**, nicht es zu erreichen.
Aus der Analyse ergeben sich konkrete Hebel:

| Hebel | Woher | Warum es besser ist |
|---|---|---|
| **Extraspin-Kauf mitten in der Runde** | Nolimit | Hacksaw hat es gar nicht; eigener Umsatzkanal |
| **Das Feld zeigt seinen Ausbaupfad** | Nolimit | Hacksaw zeigt nie, was kommen könnte |
| **Frage im Übergang, Antwort im Gewinnbild** | Nolimit | ein Bild, zwei Momente, eine Erzählung |
| **Rahmen als komplette UI-Fläche** | Hacksaw | Nolimit nutzt dafür Weltobjekte — beides geht, wir können beides |
| **Vermessene Gewinnleiter** | eigene Messung | die meisten Studios raten hier |
| **Eintrittsfragen statt Ladebildschirm** | Nolimit | die Wartezeit wird zur Charakterisierung |
| **Geteilte Charaktere über Titel hinweg** | Nolimit | eine Zeichnung, mehrere Spiele |

---

## 8. Offene Punkte vor dem ersten echten Batch

- **Spritesheet-Details** sind in den Dossiers noch dünn. Landing-, Win-, Scatter- und
  Wild-Animationen stehen bei fast allen Titeln unter `OFFEN`, weil sie im Autoplay schwer
  isoliert zu erwischen sind. **Für den ersten Batch reicht es**, weil wir die Bewegung aus
  dem Material ableiten — für spätere Feinarbeit muss das nachgeholt werden.
- **Timing ist bei keinem Titel gemessen.** Spin-Dauer, Landing-Verzögerung pro Walze,
  Marquee-Standzeit. Das braucht Videoaufnahmen mit PTS-Messung.
- **Paperclip, Relax, Massive Studios, Colorful Play** sind noch nicht angefasst.
