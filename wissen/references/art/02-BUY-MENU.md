# Das Kaufmenue als wiederverwendbares Bauteil

Arbeitsgrundlage fuer das Bonus-Buy-Panel. Das Ziel dieses Dokuments ist eine Zahl: **pro Spiel
gehoeren null bis drei Bilder ins Generierungspaket, der Rest wird einmal gebaut und nie wieder
angefasst.**

Quellen — 27 Spiele aus sieben Haeusern (Pragmatic 11 · Nolimit City 5 · Colorful Play/Paperclip 4 ·
Hacksaw 3 · Relax 2 · Peter & Sons 1 · Print Studios 1), alle Zahlen dort nachrechenbar:
`_evidence/kaufmenue-korpus.md` (Pragmatic 11 Titel, Nolimit 5, Colorful Play/Paperclip 4, Relax) ·
`kaufmenue-konvention.md` (Live-Demos Hacksaw, Nolimit, Relax, Print Studios, Peter & Sons) ·
`hacksaw-live.md`, `paperclip-motorways.md`, `kohaesion.md`, `00-ARTSTYLE-SYSTEM.md` §2.1b.

Kennzeichnung: **[GEMESSEN]** aus Pixeln oder woertlich aus dem Regeltext ·
**[BEOBACHTET]** im Frame gesehen, nicht numerisch belegt · **[VERMUTET]** Schluss daraus.

Alle Preise als Vielfache des **Gesamteinsatzes**, nie in Waehrung.

---

## 0. Die Kurzfassung — sechs Saetze

1. **Die Optik ist Hausregel, das Layout ist Konvention, die Preisleiter ist Gesetz.** Die Branche
   teilt sich fast exakt in zwei Haelften: drei Studios bauen die neutrale weisse Karte, drei bauen
   ein Objekt aus der Spielwelt. Aber wer Karten baut, baut sie in derselben Reihenfolge mit
   denselben sechs Zeilen. Und **sechzehn von achtzehn** gemessenen Preisleitern fangen zwischen
   75× und 100× an.
2. **Empfehlung: drei Kacheln, eine davon Ante.** `3× ACTIVATE` · `100× BUY` · `300× BUY`.
   Das ist Hacksaw (3/100/250) und Paperclip (3/100/300) — zwei unabhaengige Studios, drei Zahlen,
   praktisch identisch.
3. **Das Kaufmenue gehoert nicht ins Generierungspaket.** Traeger, Preis-Pille, Bedienkonturen und
   Kaufbalken sind flache Vektorwerte. Hacksaw baut die Karte als DOM-Ebene ueber dem Canvas —
   `#FFFFFF`, `border-radius: 5px`, `rgba(0,0,0,.35) 0 14px 15px`. Von **14 geprueften UI-Tokens ist
   genau einer spielabhaengig.** `[GEMESSEN]`
4. **Das eine themenabhaengige Teil ist das Emblem** — das Bild im oberen Drittel der Karte, eins
   pro Kaufoption. Bei zwei Kaufstufen also **zwei Bilder pro Spiel**, sonst nichts.
   Prompt in Abschnitt 5.
5. **Und selbst die zwei sind einsparbar.** Paperclips Vorschaubilder sind Standbilder des Features
   **auf den eigenen Walzen** (FS-FS-FS-Buchstaben, Raster voller `x10`, Raster voller `x?`). Wer
   das so baut, generiert **null** Bilder fuers Kaufmenue. Abschnitt 5.0.
6. **Die teuerste Option wird ueber Inhalt verkauft, nie ueber Layout-Psychologie.** Kein
   "empfohlen"-Abzeichen, kein durchgestrichener Preis, keine Verknappung, kein Groessenunterschied
   — in **keinem** der geprueften Spiele.

---

## 1. Die Entscheidung, die vor allen anderen kommt

Nicht "neutral oder thematisiert". Sondern: **Dialog oder Gegenstand.**

| | **Dialog** | **Gegenstand** |
|---|---|---|
| Wie es aussieht | ein Layer geht auf, das Spiel tritt zurueck, man waehlt, der Layer geht zu | der Kauf ist ein Ding, das immer da ist |
| Wer es macht | Hacksaw, Paperclip, Peter & Sons, Nolimit City, Print Studios | Relax (Hebel im Wuestensand), Pragmatic (Schilderschiene links neben den Walzen) |
| Darf neutral sein? | **ja** | **nein** — ein Ding in der Szene kann nicht neutral sein |
| Assetkosten pro Spiel | 2 Emblembilder, oder 0 bei Walzenstaenden | **2–3 Plaketten im Medium des Spiels, plus der Rahmen, der sie haelt** |
| Wiederverwendbar ueber Spiele | **komplett, bis auf einen Farbtoken** | gar nicht |

**Empfehlung: Dialog.** Begruendung ist die Zeitrechnung des Kunden, nicht der Geschmack. Die
Gegenstand-Route hat einen echten Vorteil — der Preis ist ohne Klick sichtbar, und die Schiene
stoert die Szene nicht — aber sie kostet pro Spiel drei thematisierte Assets und laesst sich
zwischen Spielen zu **null Prozent** wiederverwenden.

Der Beweis, dass die Dialog-Route wiederverwendbar ist, liegt im Korpus: **graffiti ways und savage
santa benutzen dasselbe FEATURES-Panel, nur umgefaerbt.** Karte, Groesse, Rahmen, Typografie und
Aufbau sind identisch; Kopfzeile, X-Knopf, Volatilitaets-Blitze und `AKTIVIEREN` tragen die
Akzentfarbe des Spiels (cyan bzw. orange); **`KAUFEN` bleibt in beiden gruen.** `[GEMESSEN]`

---

## 2. Anzahl der Optionen und Preisstaffelung

### 2.1 Die Empfehlung

```
┌───────────────┐  ┌───────────────┐  ┌───────────────┐
│  EXTRA CHANCE │  │  FREE SPINS   │  │  SUPER FREE   │
│               │  │               │  │  SPINS        │
│  3 / 5 Blitze │  │  4 / 5        │  │  5 / 5        │
│      3×       │  │     100×      │  │     300×      │
│ [ AKTIVIEREN ]│  │  [ KAUFEN ]   │  │  [ KAUFEN ]   │
│    Akzent     │  │     gruen     │  │     gruen     │
└───────────────┘  └───────────────┘  └───────────────┘
```

**Drei Kacheln, eine davon Ante. Zwei echte Kaufstufen. Faktor 3.**

Begruendung Zeile fuer Zeile aus den Belegen:

- **Zwei Kaufstufen sind der Normalfall** — in **11 von 18** gemessenen Zeilen (Le Bandit,
  Motor Ways, savage santa, wild storm, Dig It, Money Train 4, Punk Rocker, Tombstone, Sugar Rush,
  Sweet Bonanza, Zeus je Modus). Drei in dreien, vier in dreien, eine in einer.
  **Vier ist die Obergrenze; niemand baut fuenf.** `[GEMESSEN]`
- **Drei gleichrangige Einmalkauf-Optionen gibt es im Korpus nicht.** Drei Eintraege gibt es nur,
  wenn einer davon ein laufender Einsatzmodus ist (Dog House Megaways) oder wenn die dritte Stufe
  ausdruecklich **unverkaeuflich** ist (wild storm `HIDDEN BONUS`, nur ueber 5 Scatter erreichbar).
- **Der Ante gehoert nie in die Kaufleiter.** Er liegt in allen gemessenen Faellen bei
  **1.2× bis 50×** und wird optisch abgetrennt: andere Balkenfarbe, anderes Verb, Kippschalter statt
  Preis, oder eigene Zeile.
- **Zusammen liegen also drei bis vier Kacheln auf dem Schirm, nie mehr.** `[GEMESSEN]`

### 2.2 Die Preisleiter

Die haerteste Konvention im ganzen Datensatz.

| Spiel | Studio | Ante / FeatureBet | Kaufstufen |
|---|---|---|---|
| Le Bandit | Hacksaw | 3× · 50× | **100× · 250×** |
| Motor Ways | Paperclip | 3× | **100× · 300×** |
| graffiti ways | Colorful Play | 3× · 100× · 1000× | **100× · 500× · 500×(Zufall)** |
| savage santa | Colorful Play | 2× · 50× | **100× · 300×** |
| wild storm | Colorful Play | — | **100× · 250×** (+ dritte Stufe unverkaeuflich) |
| Dig It | Peter & Sons | 1.5× | **80× · 160×** |
| Dreadworks | Print Studios | 1.2× · 10× | **99×** |
| Money Train 4 | Relax | — | **100× · 500×** |
| Mental | Nolimit City | — | **80× · 230× · 232×(Zufall) · 1000×** |
| Punk Rocker | Nolimit City | — | **80× · 238×** |
| True Grit Redemption 2 | Nolimit City | 1.5× · 7.5× · 30× · 1869× | **66× · 239× · 260×(Zufall) · 669×** |
| Blood & Shadow 2 | Nolimit City | 2.5× · 66× | **100× · 240×(Zufall) · 500×** |
| Tombstone R.I.P | Nolimit City | 1.10× | **70× · 3000×** |
| Sugar Rush 1000 | Pragmatic | — | **100× · 500×** |
| Sweet Bonanza 1000 | Pragmatic | +25 % | **100× · 500×** |
| Dog House Megaways 1000 | Pragmatic | 3× · 20× · 500× | **100× · 500× · 2500×** |
| Vampy Party | Pragmatic | +40 % | **78× · 128×(Zufall) · 150× · 288×** |
| Zeus vs Hades | Pragmatic | — | Olymp **75× · 300×**, Hades **150× · 300×** |

**Vier Regeln, alle `[GEMESSEN]`:**

1. **Der Einstieg liegt bei 75–100×.** Sechzehn von achtzehn Zeilen. Die zwei Ausreisser liegen
   mit **66×** (True Grit) und **70×** (Tombstone) darunter, beide bei Nolimit City. **Kein
   einziges Spiel startet ueber 150×.** Die stabilste Zahl im ganzen Datensatz.
2. **Der Sprung ist multiplikativ, nie additiv.** Gemessene Faktoren: ×2.0 (Peter & Sons 80→160) ·
   ×2.5 (Hacksaw 100→250) · ×2.9 (Nolimit 80→230) · ×3.0 (Paperclip 100→300) · ×4.0 (Zeus 75→300) ·
   ×4.3 (Nolimit 230→1000) · ×5.0 (Pragmatic 100→500, dreimal) · ×5.0 (Dog House 500→2500).
   **Median ≈ ×3.5.** Pragmatic hat sich auf ×5 festgelegt und zieht es durch.
3. **Der Zufallskauf steht ans Ende der Reihe, nicht ans Ende der Preisleiter.** In **5 von 5**
   Faellen ist er die letzte Kachel. In vieren davon kostet er **weniger** als die Spitzenstufe
   (Vampy Party 128 gegen 288 · Mental 232 gegen 1000 · True Grit 260 gegen 669 · Blood & Shadow
   240 gegen 500), in graffiti ways genau gleich viel (500 gegen 500). **Teurer als die Spitzenstufe
   ist er nirgends.**
4. **Runde Preise sind nicht selbstverstaendlich.** Vampy Party faehrt 78 · 128 · 150 · 288,
   Print Studios **99×** statt 100×, Nolimit 80 · 230 · 232 · 238. Krumme Preise sind so verbreitet
   wie runde.

### 2.3 Wie man die teuerste Option verkauft

Sieben belegte Mechaniken. Die meisten Spiele benutzen zwei bis drei gleichzeitig.

1. **Ein Wort, kein Adjektiv: `SUPER`.** Pragmatic durchgehend, Peter & Sons ebenso. Bei Sugar Rush
   ist "Super" das **einzige** Wort im ganzen Panel in Regenbogenschrift mit Kontur; alles andere
   ist einfarbig weiss.
2. **Eine eigene Farbe, kein dunklerer Ton derselben.** Sugar Rush rot → mint, Sweet Bonanza magenta
   → orange. Die teure Stufe **wechselt die Familie**, sie wird nicht gesteigert.
3. **Garantie statt Chance.** Vampy Party staffelt nicht die Auszahlung, sondern die *Sicherheit*:
   78× garantiert 3 Scatter, 150× garantiert 4, 288× garantiert 5. Money Train 4 woertlich:
   "Guarantees the bonus game is triggered" gegen "…with 1 Persistent Symbol."
4. **Wahlrecht als Belohnung.** Dog House Megaways: erst wer 2500× zahlt, darf **waehlen** zwischen
   Sticky-Wild- und Random-Wild-Freispielen. Die billigen Stufen haben keine Wahl.
5. **Der Vorteil ist ab Spin eins da.** Sugar Rush Super: alle Rasterfelder starten bereits mit ×2.
   Nicht "bessere Chancen", sondern "du faengst weiter vorne an".
6. **Der Lostopf als Preisanker.** Mental verkauft fuer **232×** eine Zufallsziehung mit
   ausgeschriebenen 50 / 40 / 10 %. Das ist **exakt** der wahrscheinlichkeitsgewichtete Mittelwert:
   0.50 × 80 + 0.40 × 230 + 0.10 × 1000 = **232**, ohne Auf- oder Abschlag. Sie kostet praktisch
   dasselbe wie die mittlere Option (230×), verspricht aber 10 % auf die 1000×-Runde — sie macht
   die 1000× teuer aussehen und ist zugleich der einzige Weg dorthin, den man sich leisten mag.
   `[GEMESSEN]`
7. **Die Risikoanzeige zeigt in eine Richtung — und beide Richtungen kommen vor.** Paperclip staffelt
   3 → 4 → 5 Blitze mit steigendem Preis. Hacksaw markiert die **billigste** Option als
   `Volatility: High` und alle teuren als `Medium` — man kauft sich Sicherheit, nicht Risiko.
   Beide Studios meinen es ernst. **Wer die Anzeige einbaut, muss wissen, was drinsteht.**

**Was niemand tut**, in keinem der geprueften Spiele: `[BEOBACHTET]`
kein "beliebt"/"empfohlen"-Abzeichen · kein durchgestrichener Vergleichspreis, kein Rabatt ·
keine Verknappung, kein Countdown · **kein Hervorheben durch Groesse — alle Kacheln sind exakt
gleich gross.**

**Die eine belegte Ausnahme fuer Hervorhebung:** Zeus vs Hades hebt die teure Option ueber
**Helligkeit plus Zusatztext** hervor — H 292° → 30° **und V 51 → 89**, dazu Lichtausbruch,
Garantie-Schriftrolle und die Zeile `SEHR HOHE VOLATILITAET`. Wer hervorheben will, macht es so:
**+38 Punkte Helligkeit und eine zusaetzliche Textzeile. Nie ueber Groesse oder Rahmenstaerke.**

---

## 3. Layout

### 3.1 Das Panel

```
┌──── Overlay: Spiel weichgezeichnet, entsaettigt, abgedunkelt ────────────────┐
│                                                            [ ✕ ]  oben rechts│
│                    BONUS BUY        (Kopfzeile, Akzentfarbe)                 │
│                                                                              │
│   ┌─ Karte ──────┐   ┌─ Karte ──────┐   ┌─ Karte ──────┐                     │
│   │ ① Emblem     │   │              │   │              │  randlos, Vollbreite│
│   │ ② 5 Blitze   │   │              │   │              │  Akzentfarbe        │
│   │ ③ TITEL      │   │              │   │              │  schwarze Versalien │
│   │ ④ Erklaersatz│   │              │   │              │  optional, ein Satz │
│   │ ⑤ 300×       │   │              │   │              │  GROESSTES Element  │
│   │ [ ⑥ KAUFEN ] │   │              │   │              │  Vollbreite, Pille  │
│   └──────────────┘   └──────────────┘   └──────────────┘                     │
│                                                                              │
│        GUTHABEN $995.00        EINSATZ  [ − 1.00 + ]                         │
└──────────────────────────────────────────────────────────────────────────────┘
```

**Sechs Regeln, die sich ueber alle kartenbauenden Studios halten:** `[GEMESSEN]`

1. **Gleich breite Kacheln in einer Reihe.** Erst ab vier Optionen wird auf 2×2 umgebrochen
   (Nolimit Mental, blood & shadow 2, True Grit). **Nie eine Scrollliste.**
2. **Der Preis ist das groesste Element auf der Kachel** — groesser als der Titel.
3. **Das Bild zeigt das Ergebnis, nicht das Feature.** Paperclip zeigt Walzen voller `x10`, Nolimit
   zeigt das Walzendiagramm mit Symbolpositionen, Hacksaw zeigt das Feature-Emblem.
   **Niemand zeigt ein abstraktes Icon.**
4. **Der Einsatz-Stepper liegt im Overlay**, weil der Preis ein Vielfaches davon ist. Ausnahme
   Nolimit — dort bleibt er im HUD, steht dem Panel aber direkt gegenueber.
5. **Ein Farbcode fuer zwei Klassen.** Eine Farbe fuer "erhoeht den Einsatz, du drehst weiter"
   (`AKTIVIEREN`), eine fuer "du bekommst die Runde jetzt" (`KAUFEN`).
6. **Schliessen-`X` oben rechts**, in jedem einzelnen geprueften Spiel.

**Die Detailansicht ist kein zweites Layout.** Ein Klick auf eine Karte oeffnet dieselbe Karte
allein und vergroessert, mit einem zusaetzlichen Beschreibungsabsatz zwischen Blitzrating und Preis.
Nur ein aufgeklappter Slot in derselben Komponente. `[BEOBACHTET, graffiti ways / savage santa]`

### 3.2 Wie sich die Optionen optisch unterscheiden duerfen

Absteigend nach Haeufigkeit im Korpus:

1. **Artwork im Kartenbild, das die Mechanik zeigt** — alle vier Haeuser. Bei Nolimit und
   Colorful Play ist das der **Hauptunterschied ueberhaupt**.
2. Preis
3. Name bzw. Nummer
4. **Farbton der Kachelflaeche bei gleicher Saettigung und gleicher Helligkeit** — Sweet Bonanza
   311° → 17° bei **V 90.4 ↔ 89.9**, Sugar Rush 24° → 163° bei **V 79.6 ↔ 81.0**, Dog House
   250.6° → 270.0° → 285.1°.
5. Knopf-Farbe fuer Kauf gegen Modus
6. ein Kantenakzent fuer die Sektionszugehoerigkeit (Nolimit: Goldstreifen an der Kartenkante — die
   Sektionszugehoerigkeit haengt an genau diesem einen Detail)
7. explizite Volatilitaetsanzeige — **nur** bei Colorful Play (fuenf Blitze) und Zeus

**Die Regel fuer Punkt 4, mit Zahlen:**
- **Zwei Stufen → 60 bis 140 Grad Farbtonabstand.** Gemessen: 66°, 139°, 262°.
- **Drei Stufen → gleichmaessige Schritte von 15 bis 20 Grad**, alle **weg vom Farbton des
  Panelgrunds**. Dog House: +19.4° und +15.1°, Panelgrund bei 227.3°.
- **Saettigung und Helligkeit bleiben gleich.** 72 ↔ 66, 100 ↔ 73, 100 ↔ 99.
- **Die Richtung ist frei.** Sweet Bonanza und Zeus gehen magenta → orange, Sugar Rush geht
  rot → mint. Es gibt **kein** "billig kalt, teuer warm". Was zaehlt, ist der Abstand im Farbkreis.

---

## 4. Was thematisiert wird und was neutral bleibt

### 4.1 Die Aufteilung

| Ebene | Zustand | Begruendung aus den Belegen |
|---|---|---|
| **Emblem im oberen Kartendrittel** | **thematisiert** | Es ist der einzige Unterschied zwischen den Optionen, den alle vier Haeuser fahren. Ohne Bild ist die Karte eine Preisliste. |
| **Akzentfarbe** (Kopfzeile, X, Blitze, `AKTIVIEREN`) | **ein Farbtoken pro Spiel** | graffiti ways cyan gegen savage santa orange — dasselbe Panel, ein Token |
| Kartenflaeche, Radius, Schatten | **neutral, fest** | Hacksaw `#FFFFFF`, `border-radius: 5px`, `rgba(0,0,0,.35) 0 14px 15px` |
| Titel, Preis, Erklaersatz | **neutral, fest** | `#000000`, fette Grotesk-Versalien |
| **`KAUFEN`-Balken** | **neutral, fest gruen** | graffiti ways cyan-Spiel und savage santa orange-Spiel: **`KAUFEN` ist in beiden gruen** |
| Blitzsymbole ungenutzt | **neutral, fest** | S = 1.6 %, neutralgrau |
| Scrim | **neutral, fest** | Abschnitt 6.4 |
| X-Knopf, Stepper, Kopfzeile-Layout | **neutral, fest** | in allen geprueften Spielen an derselben Stelle |

### 4.2 Warum genau diese Aufteilung

Sie ist nicht Geschmack, sondern der gemessene Zwei-Schichten-Befund aus
`00-ARTSTYLE-SYSTEM.md` §2.1b:

- **Weltschicht** (Hintergrund, Rahmen, Symbole, Logo) — themenspezifisch, zwischen Titeln nie
  wiederverwendet.
- **Plattformschicht** (Kaufkarten-Traeger, Preis-Pille, Bedienkonturen, Kaufknopf) —
  **byteweise identisch ueber Titel hinweg.** `#EA2048` exakt bei x = 1804..1819,
  `n_unique_colours = 1`, `Y_std = 0.0000`, bis in das Antialiasing-Pixel der abgerundeten Ecke
  hinein, das in beiden Spielen auf derselben Spalte denselben Mischwert `#AA3255` trifft. Der
  dunkle Saum `#8F173A` ist in allen drei geprueften Nolimit-Titeln gleich. Der runde Kaufknopf ist
  in Tombstone, Bushido und Blood & Shadow **dasselbe Asset** (rote Scheibe `#EB2147` / `#B31D45`
  mit gelbem Blitz `#FEEA00`, 132 px = 6.2 % der Bildbreite). `[GEMESSEN]`

**Konsequenz fuers Prompten:** wer ein Bildmodell nach einer "hochwertigen Bonus-Buy-Karte" fragt,
bekommt genau den texturierten Kitsch, den die Referenztitel an dieser Stelle vermeiden. Traeger,
Preis-Pille und Bedienkonturen sind flache Vektorwerte, die man **hinterher darueberlegt**.

**Und die Karte traegt keine Kontur.** Gemessen an Wild Storm: Maske Y < 15 ueber das ganze Bild
sitzt nur auf Walzensymbolen, Logo-Unterkante und Plattform-UI — **null auf der Bonus-Buy-Karte**.
`[GEMESSEN, kohaesion.md]`

### 4.3 Wenn doch thematisiert werden soll

Dann gilt die 6/6-Regel: **die Kaufkarte ist in allen sechs geprueften Pragmatic-Titeln aus dem
RAHMENMATERIAL gebaut, nie aus dem Symbolmaterial.** Und sie kommt in der Generierungsreihenfolge
**nach** dem Rahmen, nie davor (`00-ARTSTYLE-SYSTEM.md` §2.5).

---

## 5. Der Prompt fuer das Emblem

### 5.0 Erst pruefen: braucht es ueberhaupt eine Generierung?

**Nein, wenn das Feature einen sichtbaren Walzenstand hat.** Paperclips drei Vorschaubilder sind
Standbilder des Features auf den **eigenen** Walzen: FS-FS-FS-Buchstaben in einer Reihe · ein Raster
voller `x10` · ein Raster voller `x?`. Nolimit macht dasselbe mit einem Walzendiagramm, in dem die
gekauften Scatter an ihren Positionen stehen — bei Nolimit traegt das Artwork die ganze Staffelung:
**3 Scatter im Bild = billigste Stufe, 5 Scatter = teuerste, und keine Farbe und keine Zahl markiert
die Stufe.** `[BEOBACHTET]`

Das kostet **null Generierungen** und benutzt Assets, die ohnehin existieren. Ein Walzenausschnitt
mit den eigenen Symbolen, im richtigen Zustand komponiert, exportiert als PNG.

**Der Prompt unten ist fuer den Fall, dass das Feature keinen Walzenstand hat** — ein Modus, eine
Runde, ein Ort, ein Charakter. Dann ist ein Emblem noetig, und dann genau eins pro Kaufoption.

### 5.1 Der Prompt

Aufbau nach Hausregel: der **STYLE BLOCK** wird **Zeichen fuer Zeichen** aus dem Prompt des
Rahmens uebernommen (`00-ARTSTYLE-SYSTEM.md` §1.x der gewaehlten Familie). Er beschreibt Medium,
Linie, Schattierung, Palette, Textur und Licht — und **nichts** ueber Aufbau oder Motiv.
Darunter steht die ASSET-NOTIZ, und die ist fuer das Emblem in jedem Spiel dieselbe bis auf drei
Platzhalter.

```
────────────────────────────────────────────────────────────────────────────────
STYLE BLOCK
────────────────────────────────────────────────────────────────────────────────
{STYLE_BLOCK}
   ← wortwoertlich und unveraendert aus dem Rahmen-Prompt uebernehmen.
     Keine Zeile ergaenzen, keine streichen.

────────────────────────────────────────────────────────────────────────────────
ASSET
────────────────────────────────────────────────────────────────────────────────
A single square emblem for a buy-menu card. It shows one thing only:
{ERGEBNIS} — the state the player is buying, already happened, seen head on.

Build it from the material of the reel frame, not from the material of the
symbols: {RAHMENMATERIAL}. The emblem is an object that could sit in the frame
of this game, photographed straight on, filling the picture.

Composition. Full bleed, edge to edge, no margin, no card, no border, no panel,
no rounded corners, no drop shadow behind the object. The subject sits dead
centre and its silhouette touches or crosses all four edges of the picture. The
background of the picture is one flat field in {AKZENT_HEX} with a soft radial
falloff toward the corners, nothing else in it — no scenery, no horizon, no
floor, no props.

Rendering. No outline anywhere in this picture, not on the object and not on
the background — this asset carries no keyline of any kind. Every shaded plane
and every cast shadow resolves to {SCHATTENTON_HEX}, the same tone the frame
and the background use. Pure white appears nowhere in this asset. Nothing in
the picture goes below {DUNKELSTER_TON}.

No lettering, no numbers, no glyphs, no runes, no signage, no labels, no
banners with writing on them. All text is set separately over this image.
────────────────────────────────────────────────────────────────────────────────
NEGATIV
────────────────────────────────────────────────────────────────────────────────
no white card behind the object, no ticket, no torn paper edge, no perforation,
no coupon, no price tag, no rosette, no ribbon banner, no starburst, no rays,
no confetti, no coin shower, no UI chrome, no button, no frame, no vignette,
no grain, no noise, no halftone, no watermark, no signature.
```

### 5.2 Die Platzhalter

| Platzhalter | Was hineingehoert | Beleg |
|---|---|---|
| `{STYLE_BLOCK}` | wortwoertlich der Block der gewaehlten Familie, identisch mit Rahmen, Hintergrund und Logo | §2.1 Kohaesionsvertrag |
| `{ERGEBNIS}` | **der Zustand nach dem Kauf, nicht das Feature.** "a wall of golden multiplier tiles", "a locked reel of stacked wilds", "three scatter tokens seated in their cells". Nie "a free spins feature" | Regel 3 in §3.1 |
| `{RAHMENMATERIAL}` | ein Satz, derselbe wie im Rahmen-Prompt | 6/6 Pragmatic-Titel |
| `{AKZENT_HEX}` | Kachelgrund dieser Option. Bei zwei Stufen 60–140 Grad Abstand, bei drei Stufen Schritte von 15–20 Grad, **immer weg vom Panelgrund**, S und V gleich halten | §3.2 |
| `{SCHATTENTON_HEX}` | **derselbe Hex wie in allen anderen Prompts des Spiels** | Wild Storm ueber 10 Assets: Hue 345–15, S 55–70, Y 27–40 |
| `{DUNKELSTER_TON}` | neutrales Register: `Y 1.5–2.3, Kanalspreizung unter 7`. Chromatisches Register: `Y 27 at saturation 0.47 or higher` | §2.2 P4 |

### 5.3 Die drei Emblem-Fassungen, die man wirklich braucht

Pro Spiel, in dieser Reihenfolge:

| Kachel | `{ERGEBNIS}` | Bemerkung |
|---|---|---|
| **Ante** | braucht **kein** Emblem, wenn man Paperclip folgt — dort traegt die Extra-Chance-Karte ein Walzenstandbild | oder ein Emblem, das dasselbe Objekt **einmal** zeigt |
| **100× Kauf** | das Ergebnis in einfacher Ausfuehrung | dasselbe Objekt |
| **300× Kauf** | **dasselbe Objekt, mehr davon oder groesser** | Nolimit macht genau das: 3 Scatter gegen 5 Scatter, **ein** Bildkonzept |

**Das ist die eigentliche Einsparung.** Die Staffelung braucht kein zweites Motiv, sondern dieselbe
Sache in groesserer Menge. Bei Nolimit ist das der **Hauptunterschied ueberhaupt** zwischen den
Optionen, und weder Farbe noch Zahl markiert die Stufe. `[BEOBACHTET]`

---

## 6. Bauanleitung fuer den neutralen Rest

Einmal bauen. Danach pro Spiel **einen** Farbwert setzen.

### 6.1 Die Token

```
/* fest — ueber alle Spiele identisch */
--card-bg          #FFFFFF          S = 0 %, keine Toenung           [Hacksaw, Paperclip]
--card-radius      5px                                              [Hacksaw DOM]
--card-shadow      rgba(0,0,0,.35) 0 14px 15px                      [Hacksaw DOM]
--ink              #000000          Titel und Preis                 [Paperclip, dunkelste 2 %]
--buy              #47B04B          24px / 700                      [Hacksaw]
--bolt-off         S = 1.6 %        neutralgrau                     [Paperclip]
--gap              alle Kacheln exakt gleich breit

/* pro Spiel — der EINZIGE Token, der wechselt */
--accent           <Akzentfarbe des Spiels>
                   faerbt: Kopfzeile, X-Knopf, gefuellte Blitze, AKTIVIEREN-Balken
```

**Der Beleg fuer "ein Token":** ueber vier Hacksaw-Titel ist von **14 geprueften UI-Tokens genau
einer** spielabhaengig (`--hg-bg-accent`). `[GEMESSEN]`

**Die Regel fuer das Farbpaar `AKTIVIEREN` gegen `KAUFEN`:** mindestens **100 Grad Farbtonabstand**,
**beide auf S ≈ 90–93 %**. Gemessen bei Paperclip: `#F8DF46` (H 51.5°, S 93 %, L 63 %) gegen
`#5CEEF8` (H 184.0°, S 93 %, L 67 %) — **132 Grad auseinander**. Das ist kein Farbklima, das ist
ein Signalsystem. Hacksaw faehrt orange gegen gruen. `[GEMESSEN]`

**Und der Befund, an dem man sich festhalten kann:** graffiti ways ist cyan, savage santa ist
orange, und in **beiden** ist der `KAUFEN`-Balken **gruen**. Die Kaufhandlung wird nicht umgefaerbt.

### 6.2 Die Kachel — sechs Zeilen

| # | Zeile | Spezifikation |
|---|---|---|
| ① | **Emblem** | randlos ueber die volle Kartenbreite, oberes Drittel, quadratisch, eigener Farbgrund je Karte |
| ② | **Volatilitaet** | fuenf Blitz-Glyphen, gefuellte in `--accent`, leere in `--bolt-off`. **Nur einbauen, wenn die Zahl stimmt** |
| ③ | **Titel** | `--ink`, fette Grotesk-Versalien |
| ④ | **Erklaersatz** | optional, ein Satz, was passiert. In der Detailansicht wird daraus ein Absatz |
| ⑤ | **Preis** | `--ink`, **groesstes Element der Kachel**, groesser als der Titel, Waehrung ausgeschrieben |
| ⑥ | **Aktionsbalken** | Vollbreite, abgerundete Pille. `--buy` + `KAUFEN` **oder** `--accent` + `AKTIVIEREN` |

### 6.3 Das Panel

- Overlay ueber dem Spiel, Kacheln in **einer** Reihe, ab vier auf 2×2.
- Kopfzeile mittig oben in `--accent`, ohne eigene Flaeche.
- Schliessen-`X` **oben rechts**, weisses Glyph in dunklem Rundquadrat.
- Fusszeile: `GUTHABEN` und `EINSATZ [ − x +]` — **im Overlay**, nicht im HUD.
- Kein Rahmen um das Panel, keine Textur, keine Ornamentik. Nolimits Panel ist ausdruecklich
  **App-UI, nicht Spielwelt**: flaches Magenta, Systemschrift ohne Serifen, Standard-Checkbox.
  Das einzig Thematische sind die Kartenbilder. `[BEOBACHTET]`

### 6.4 Der Scrim — zwei gemessene Rezepte

| Rezept | Was passiert | Beleg |
|---|---|---|
| **Pragmatic** | **V auf 23 %, Farbton und Saettigung bleiben stehen** | Sugar Rush, gleiche Box mit und ohne Dialog: V 79.6 → 18.4 bei S_med 100 → 100 · V 81.0 → 19.2 bei S 73.4 → 67.5 |
| **Paperclip** (empfohlen) | **Gaussweichzeichnen plus fast vollstaendiges Entsaettigen plus Abdunkeln** | `#131413` S = 2.1 % L = 7.7 % oben links · `#2a2a29` S = 0.5 % L = 16.6 % rechts |

**Empfehlung Paperclip**, weil das Weichzeichnen die Lesekonkurrenz des Hintergrunds mit ausschaltet
— eine weisse Karte auf einem scharfen, gesaettigten Spielbild kaempft; auf einem entsaettigten
Weichbild nicht.

### 6.5 Die drei Bedienzustaende — drei verschiedene Rezepte

Alle `[GEMESSEN]`. **Das sind drei verschiedene Operationen, sie duerfen nicht vermischt werden.**

| Zustand | H | S | V | Binnenkontrast |
|---|---|---|---|---|
| **Hintergrund abdunkeln** (Scrim) | bleibt | **bleibt** | **auf 23 %** | bleibt |
| **Bedienelement sperren** (Kauf bei aktivem Ante) | bleibt (±6°) | **auf 67 %** | **auf 76 %** | **Y_std 63.9 → 39.5, auf 62 %** |
| **Option ausgewaehlt** | Rahmen weiss → **gold** | — | — | **Preis wandert in eine rote Pille mit gelbem Rand** |

Zur Sperre, gemessen an Starlight Princess (`stp_anteON` gegen `stp_anteOFF`, gleiche Box
`(230,235,25,25)`): 101,8,252 (S 96.8, V 96.5, H 263°) → 100,66,188 (S 64.8, V 72.9, H 257°).
**Kein Ausgrauen ins Neutrale, kein Deckel darueber, keine Transparenz — nur Saettigung und
Kontrast runter.**

Zur Auswahl: **zwei Aenderungen gleichzeitig**, Rahmen und Preisschild. Eine allein reicht Nolimit
nicht. `[BEOBACHTET, blood & shadow 2 t ≈ 24 s und punk rocker]`

### 6.6 Wohin der Kaufknopf gehoert

Drei belegte Loesungen:

1. **Ausserhalb des Walzenrahmens als Karte mit Preis** (Pragmatic) — der Preis ist **immer**
   sichtbar, das Spielfeld bleibt frei. Der Knopf traegt **immer den Preis in Waehrung**, nie den
   Multiplikator; der Spieler muss nichts oeffnen, um zu wissen, was der Kauf kostet.
2. **Runder Knopf ohne Preis in der Bedienleiste** (Nolimit, Colorful Play) — dann muss das Panel
   den Preis liefern.
3. **Als Requisit in die Kulisse gehaengt** — Big Bass Splash haengt eine tau-umrandete Ovalplakette
   an die Angelrute, wild storm ein Schild an die Scheune. Dieselbe Funktion, aber sie stoert die
   Szene nicht. `[BEOBACHTET]`

**Empfehlung: Loesung 2** bei der Dialog-Route, weil sie null Assets kostet und der Knopf in
Tombstone, Bushido und Blood & Shadow nachweislich **dasselbe Asset** ist (rote Scheibe `#EB2147` /
`#B31D45`, gelber Blitz `#FEEA00`, 132 px = 6.2 % der Bildbreite).

### 6.7 Einmalkauf gegen laufenden Modus — die Trennung muss sichtbar sein

Drei Haeuser loesen dieselbe Aufgabe auf drei Arten, und alle drei loesen sie **explizit**:

| Haus | Wie getrennt wird |
|---|---|
| Colorful Play | zwei Knopffarben: `--accent` + `AKTIVIEREN` gegen gruen + `KAUFEN` |
| Nolimit City | zwei Sektionen mit eigener Kopfpille — `Nolimit Bonus` (Blitzglyph, Karte **mit** Goldstreifen) gegen `Nolimit Booster` (`)))`-Glyph, Karte **ohne** Goldstreifen) |
| Dog House Megaways | zwei Randspalten-Knoepfe, beide mit Chevron und dem Wort `OPTIONEN`: `FEATURE KAUFEN` (rot) gegen `SPEZIAL-EINSAETZE` (blau-violett) |

**Der Grund, warum es explizit sein muss:** bei Nolimit wird der gewaehlte Preis zum **Einsatz pro
Spin**, nicht zu einer Einmalzahlung. Der Spin-Knopf bekommt einen magentafarbenen Konturring, eine
rote Pille mit dem neuen Gesamtpreis, und links unten steht `GESAMTKOSTEN 238`. Gekauft wird durch
Druecken des **normalen Spin-Knopfes**. Wer das nicht kennzeichnet, verkauft dem Spieler
versehentlich einen Dauerauftrag. `[BEOBACHTET]`

---

## 7. Abnahme-Checkliste

**Anzahl und Preis**
- [ ] Drei Kacheln, hoechstens vier. Nie fuenf
- [ ] Einstieg zwischen 75× und 100×
- [ ] Sprung multiplikativ, Faktor 2.5 bis 5
- [ ] Ante bei 1.2× bis 50×, optisch abgetrennt, nicht Teil der Kaufleiter
- [ ] Falls Zufallsoption: **letzte** Kachel, Preis **nicht** ueber der Spitzenstufe
- [ ] Falls Zufallsoption: der Preis ist der wahrscheinlichkeitsgewichtete Mittelwert, und die
      Prozente stehen ausgeschrieben auf der Karte

**Layout**
- [ ] Alle Kacheln exakt gleich gross
- [ ] Preis ist das groesste Element auf der Kachel, groesser als der Titel
- [ ] Bild zeigt das **Ergebnis** auf den Walzen, kein abstraktes Icon
- [ ] Einsatz-Stepper im Overlay
- [ ] Schliessen-`X` oben rechts
- [ ] Eine Reihe bei zwei bis drei Optionen, 2×2 ab vier

**Farbe**
- [ ] `AKTIVIEREN` und `KAUFEN` liegen ≥ 100 Grad auseinander, beide S ≈ 90 %
- [ ] `KAUFEN` ist ueber alle Spiele **dieselbe** Farbe
- [ ] Kachelgruende: zwei Stufen 60–140 Grad Abstand, drei Stufen Schritte von 15–20 Grad
- [ ] Kachelgruende haben **gleiche** Saettigung und **gleiche** Helligkeit
- [ ] Genau **ein** Farbtoken wechselt pro Spiel

**Emblem**
- [ ] STYLE BLOCK Zeichen fuer Zeichen identisch mit Rahmen, Hintergrund und Logo
- [ ] Derselbe Schattenton-Hex wie in allen anderen Prompts
- [ ] **Keine Kontur** auf dem Emblem `[C]` — Maske Y < 15 ueber dem Emblembereich = 0 Pixel
- [ ] **Kein reines Weiss** `[C]` — Weissbudget 0 %
- [ ] Kein Text im generierten Bild
- [ ] Aus dem Rahmenmaterial, nicht dem Symbolmaterial
- [ ] Die teure Stufe zeigt **dasselbe Objekt in groesserer Menge**, kein zweites Motiv

**Zustaende**
- [ ] Scrim: Weichzeichnen + Entsaettigen + Abdunkeln, oder V auf 23 % bei stehendem H und S
- [ ] Sperre: H bleibt, S auf 67 %, V auf 76 % — **kein** Ausgrauen
- [ ] Auswahl: **zwei** Aenderungen gleichzeitig
- [ ] Falls der Kauf ein laufender Modus ist: eigene Knopffarbe, eigenes Verb, und der
      Gesamtpreis steht sichtbar am Spin-Knopf

**Was nicht drin sein darf**
- [ ] Kein "empfohlen"-Abzeichen, kein Rabatt, kein durchgestrichener Preis
- [ ] Keine Verknappung, kein Countdown
- [ ] Keine Kachel groesser als die anderen
- [ ] Keine Volatilitaetsanzeige, wenn die Zahlen dahinter nicht stimmen

---

## 8. Aufruf-Rezepte (fuer spaetere Sitzungen)

```
Hacksaw       static-live.hacksawgaming.com/launcher/static-launcher.html
              ?gameid=<ID>&channel=desktop&language=en&mode=demo&token=123
Nolimit City  nolimitcity.com/load-game/?game=<NameOhneLeerzeichen>&device=desktop
Relax + Print d2drhksbtcqozo.cloudfront.net/casino/launcher.html
              ?channel=web&gameid=<slug>&moneymode=fun&jurisdiction=MT&partnerid=1
Print direkt  d2drhksbtcqozo.cloudfront.net/casino/games-mt/<slug>/index.html?gameid=<slug>&…
Pragmatic     demogamesfree.pragmaticplay.net/gs2c/openGame.do?gameSymbol=<sym>&lang=en&cur=USD&jurisdiction=99
Peter & Sons  peterandsons.org/launcher.html?gameId=<slug>
```

Jede Startadresse steht auf `bigwinboard.com/<slug>-<studio>-slot-review/` im Attribut
`data-real-src` des Elements `a.iframe-bwb__button`:
`document.querySelector('a.iframe-bwb__button').dataset.realSrc`

---

## GAPS

- **Push Gaming** nicht erfasst — Demos geoblockt. Aus Textquellen bekannt, **nicht am Bild
  geprueft**: Big Bamboo vier Kaufprodukte von 99× bis 608×, Retro Sweets 120× und 400×,
  10 Cash Bisons 85× Zufallskauf. Passt in die Leiter, ist aber `[VERMUTET]`.
- **ELK Studios** nicht erfasst — Launcher haengt im Ladebildschirm bzw. meldet "Out of bandwidth".
- **Hex-Werte nur fuer Paperclip Motor Ways**, weil dieser Frame als Datei auf Platte liegt. Fuer
  die Live-Demos gibt der WebGL-Canvas kein `readPixels` her (`preserveDrawingBuffer=false`).
  Hacksaws Kartenweiss und Balkengruen sind `[GEMESSEN]` am Bild, aber ohne Hex-Wert; die
  DOM-Werte stammen aus dem Stylesheet, nicht aus dem Pixel.
- **Mobile/Hochkant-Layout nirgends erfasst.** Bei drei bis vier Kacheln nebeneinander muss im
  Portrait etwas passieren — vermutlich Umbruch auf eine Spalte. Ungeprueft.
- **Typografie nicht bestimmt.** "Schwarze Versalien, fette Grotesk" ist eine Beschreibung, keine
  Schriftidentifikation. Zeilenabstaende und Kartenradien ausser bei Hacksaw nicht vermessen.
- **Nur je ein Titel pro Studio** bei Relax, Print, Peter & Sons und Paperclip. Ob die Bauform dort
  ueber den Katalog konstant ist, wie bei Hacksaw (3 Titel), Nolimit (5) und Colorful Play (4)
  geprueft, ist offen.
- **Hazakura Ways zeigt kein Kaufmenue** in der 124-s-Aufnahme, nur eine `MEGA BET`-Pille am rechten
  Walzenrahmen. Das `FEATURE KAUFEN`-Untermenue von Dog House Megaways ist in keiner der drei
  Aufnahmen geoeffnet — die drei Preise stammen dort aus dem Regelscreen.
- **Hover- und Fokuszustaende** nirgends erfasst, nur Ruhe, Sperre und Auswahl.
