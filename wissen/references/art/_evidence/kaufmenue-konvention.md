# Kaufmenü — Konvention oder Hausregel?

Ausgangsfrage aus `hacksaw-live.md`: Hacksaw hält das Buy-Menü neutral — weiße Karte,
schwarze Systemschrift, grüner BUY-Balken, über alle Titel identisch. Hausregel oder
Branchenkonvention?

**Antwort: beides, aber an verschiedenen Stellen.**

- Die **Optik** ist Hausregel. Die Branche teilt sich fast exakt in zwei Hälften: drei Studios
  bauen die neutrale weiße Karte, vier bauen ein Objekt aus der Spielwelt.
- Das **Layout** ist Konvention. Wer Karten baut, baut sie in derselben Reihenfolge, mit
  denselben fünf Zeilen, mit demselben Farbcode für „aktivieren" gegen „kaufen".
- Die **Preisleiter** ist die härteste Konvention von allen: Einstieg 75–100× Gesamteinsatz,
  Sprung ×2,5 bis ×5, zwei bis drei Kaufstufen.

Erhebung: Live-Demos im Browser (Hacksaw, Nolimit City, Relax, Print Studios, Peter & Sons)
plus Videokorpus und Regelseiten auf Platte (Pragmatic, Paperclip).
Tags: `[GEMESSEN]` am Bild/Regeltext abgelesen oder per Pixel gemessen ·
`[BEOBACHTET]` mehrfach gesehen, nicht ausgezählt · `[VERMUTET]` Schluss.

---

## 1. Wer thematisiert, wer hält neutral

| Studio | Titel geprüft | Bauform | Thematisiert? |
|---|---|---|---|
| **Hacksaw** | Le Bandit (live), + Wanted / Cash Quest aus `hacksaw-live.md` | weiße Karten im Vollbild-Overlay | **nein** — nur das Thumbnail |
| **Paperclip** | Motor Ways (Korpus) | weiße Karten im Vollbild-Overlay | **nein** — nur das Thumbnail |
| **Peter & Sons** | Dig It (live) | weißes Listenfeld, gelbe Kopfzeile | **nein** — nur die Icons |
| **Nolimit City** | Mental, Punk Rocker (live) | Kartenraster über dem laufenden Spiel | **halb** — Chrom neutral, Kacheln aus dem Spiel |
| **Print Studios** | Dreadworks (live) | Ausklapp-Panel an der rechten Kante | **ja** — dunkel/bernstein wie das Spiel |
| **Relax** | Money Train 4 (live) | Dialog als Maschine, mit Reitern | **ja, vollständig** |
| **Pragmatic** | 8 Titel (Korpus) | gar kein Menü, ständige Schilderschiene | **ja, vollständig** |

Drei neutral, drei thematisiert, einer dazwischen. Hacksaws Regel ist damit **keine
Branchenkonvention**, aber auch **keine Einzelmeinung** — sie hat Nachahmer, und zwar bis auf
die Zeilenreihenfolge genau (Abschnitt 3).

### Die eigentliche Trennlinie ist nicht „neutral gegen thematisiert"

Sie ist: **wird der Kauf als Dialog gebaut oder als Gegenstand?**

- **Dialog** (Hacksaw, Paperclip, Peter & Sons, Nolimit, Print): ein Layer geht auf, das Spiel
  tritt zurück, man wählt, der Layer geht zu.
- **Gegenstand** (Relax, Pragmatic): der Kauf ist ein Ding, das immer da ist. Bei Pragmatic ein
  Schilderstapel neben den Walzen, bei Relax ein Hebel mit gelbem `BUY`-Knopf, der links neben
  dem Walzenrahmen im Sand steht.

Wer den Kauf als Gegenstand baut, **muss** thematisieren — ein Ding in der Szene kann nicht
neutral sein. Wer ihn als Dialog baut, hat die Wahl. `[VERMUTET]`

---

## 2. Die Belege im Einzelnen

### 2.1 Hacksaw — Le Bandit `[GEMESSEN]`
Aufruf: `static-live.hacksawgaming.com/launcher/static-launcher.html?gameid=…&mode=demo&channel=desktop`

Vollbild-Overlay, Spiel abgedunkelt. Kopfzeile `BONUS BUY`, weiße Versalien, ohne eigene
Fläche. Darunter mittig eine eigene **weiße Karte nur für den Einsatz**: `BET`, `€2.00`,
zwei schwarze Quadratknöpfe `−` `+`. Darunter **vier weiße Karten** in einer Reihe.
Schließen-`X` als weißer Kreis oben rechts.

Kartenaufbau, immer gleich:
`Titel (fette schwarze Versalien)` → `Beschreibungssatz` → `themat. Thumbnail` →
`Volatility: High/Medium (klein, kursiv)` → `Preis (sehr groß, fett)` → `Aktionsbalken`.

| Option | Preis bei €2 | Balken | Wort | Volatilität |
|---|---|---|---|---|
| Bonushunt FeatureSpins™ | €6 = **3×** | orange | `ACTIVATE` | High |
| Rainbow FeatureSpins™ | €100 = **50×** | orange | `ACTIVATE` | Medium |
| Luck of the Bandit | €200 = **100×** | grün | `BUY` | Medium |
| All That Glitters Is Gold | €500 = **250×** | grün | `BUY` | Medium |

Bemerkenswert: **die billigste Option ist die volatilste.** Hacksaw sagt offen, dass man sich
mit dem teuren Kauf Sicherheit erkauft, nicht mehr Risiko.

### 2.2 Paperclip — Motor Ways `[GEMESSEN]`
Quelle: `SLOT REF CORPUS\ways\motor ways paperclip part 2.mp4` @ 28,0 s (PTS, VFR), 2114×1178.

Dasselbe Bauteil wie bei Hacksaw, in anderen Akzentfarben. Vollbild-Overlay, Hintergrund
**gaußgeweichzeichnet und fast vollständig entsättigt** — gemessen `#131413`, S = 2,1 %,
L = 7,7 % oben links, `#2a2a29`, S = 0,5 %, L = 16,6 % rechts. Weißes `X` in dunklem
Rundquadrat oben rechts. **Drei weiße Karten**, darunter eine dunkle Leiste mit
`GUTHABEN $995.00 ⌄` und `EINSATZ $1.00 ⌃`.

Kartenaufbau von oben:
1. **Vorschaubild** über das obere Drittel — kein Symbol, sondern ein *Standbild des Features
   auf den Walzen* (FS-FS-FS-Buchstaben; Raster voller `x10`; Raster voller `x?`).
2. **Volatilität als fünf Blitze**, gefüllt/leer: 3/5 · 4/5 · 5/5.
3. Titel, schwarze fette Versalien.
4. Preis, sehr groß, fett.
5. Aktionsbalken über die volle Breite, abgerundete Pille.

Gemessene Farben:

```
Kartenfläche       #ffffff   S = 0 %          reines Weiß, keine Tönung
Titel und Preis    #000000                    reines Schwarz (dunkelste 2 % der Textbox)
ACTIVATE-Balken    #f8df46   H = 51,5°  S = 93 %  L = 63 %
BUY-Balken         #5ceef8   H = 184,0° S = 93 %  L = 67 %
Blitz gefüllt      H = 184°                   gleicher Farbton wie der BUY-Balken
Blitz leer         S = 1,6 %                  neutralgrau
```

Die beiden Aktionsfarben liegen **132° auseinander** und sind beide auf S ≈ 93 % gedreht.
Das ist kein Farbklima, das ist ein Signalsystem.

| Option | Preis bei $1 | Balken | Wort | Blitze |
|---|---|---|---|---|
| Extra Chance | $3 = **3×** | gelb | `ACTIVATE` | 3/5 |
| Engine Bonus | $100 = **100×** | cyan | `BUY` | 4/5 |
| Nitro Bonus | $300 = **300×** | cyan | `BUY` | 5/5 |

Hier steigt die Volatilität mit dem Preis — **umgekehrt zu Hacksaw**. Die Anzeige ist also
kein Ornament, sondern eine echte Aussage über die Mathematik, und beide Studios meinen es
ernst genug, um in entgegengesetzte Richtungen zu zeigen.

Und beachte: `3× / 100× / 300×` gegen Hacksaws `3× / 100× / 250×`. Zwei Studios, drei
Zahlen, praktisch identisch.

### 2.3 Peter & Sons — Dig It `[GEMESSEN]`
Aufruf: `peterandsons.org/launcher.html?gameId=<slug>` (leitet auf `cdn-demo.spinart.cloud`)

Kein Vollbild-Overlay: ein **kleines weißes Feld** mitten auf den Walzen, ohne Abdunklung.
Kopfstreifen gelb mit schwarzer Schrift `POWER-UPS`, schwarzes Kreis-`X` rechts.
Darunter **drei Zeilen** (Liste, nicht Kartenreihe), jede: goldenes Mini-Icon · Titel schwarz ·
Preis in Gold · grauer Erklärsatz · **Kippschalter `OFF`** am rechten Rand. Ganz unten
`− bet 200 +`.

| Reihenfolge von oben | Preis bei bet 200 | |
|---|---|---|
| BUY SUPER FREE SPINS | 32 000 = **160×** | „10 spins with unlimited multipliers" |
| BUY FREE SPINS | 16 000 = **80×** | „8 spins with unlimited multipliers" |
| GOLDEN BET | 300 = **1,5×** | erhöht die Trigger-Chance |

Zwei Abweichungen von allen anderen: **absteigend sortiert** (das Teuerste oben) und der Kauf
ist ein **Schalter, kein Knopf** — man scharfschaltet und drückt dann Spin. Die HUD-Leiste
darunter ist ebenfalls neutral: fast schwarzer Balken, dünne weiße Kleinschrift, gelbe
Konturkreise.

### 2.4 Nolimit City — Mental und Punk Rocker `[GEMESSEN]`
Aufruf: `nolimitcity.com/load-game/?game=<NameOhneLeerzeichen>&device=desktop`
(`Mental`, `PunkRocker`; mit Leerzeichen schlägt es fehl)

Panel schwebt über dem **weiterhin sichtbaren, kaum abgedunkelten** Spiel. Oben eine magenta
Pille `⚡ Nolimit Bonus` — Studioname, nicht Spielname. Schließen-`X` oben rechts.
Kein Einsatz-Stepper im Panel; der bleibt rechts im HUD.

Die HUD-Leiste ist über beide Titel **pixelgleich**: gelber Stern links oben, Hamburger,
Lautsprecher, Münze, großes weißes Quadrat mit Rundpfeil rechts, rote Blitzpille rechts oben.
Nolimit trennt also auch Welt und Bedienung — nur zieht es die Grenze anders als Hacksaw:
**bei Nolimit ist der Kauf Welt und das HUD System.**

Der Beleg dafür, dass die Kachel wirklich mitspielt:

- *Mental*: gerissenes, angebranntes Papier mit dunkler Kante — dieselbe Aktenwelt wie die
  Symbole. Darauf ein kleines Diagramm des Walzenfelds, das **zeigt**, was man kauft.
- *Punk Rocker*: weiße Aufkleber mit den Feature-Logos (`aNARCHY FREE SPINS` mit Union Jack,
  `8 CIVIL WAR FREE SPINS` mit brennendem Auto) — dieselbe Sticker-Collage wie das Spiel.

Rasterform folgt der Anzahl: vier Optionen → 2×2, zwei Optionen → eine Reihe.

| Mental, Einsatz €1 | Preis | | Punk Rocker, Einsatz €1 | Preis |
|---|---|---|---|---|
| Autopsy Freespins 8-11 | **80×** | | Anarchy Free Spins | **80×** |
| Lobotomy Freespins 9-13 | **230×** | | 8 Civil War Free Spins | **238×** |
| Mental Freespins 10-15 | **1000×** | | | |
| Zufallsziehung 50/40/10 % | **232×** | | | |

Beide Titel steigen bei **80×** ein. Der Preis steht immer **außerhalb** der Kachel darunter,
weiß auf dunkel — die Kachel bleibt Bild, der Preis bleibt Zahl.

Der Systemlayer daneben (`Nolimit Promotions`) ist dagegen völlig neutral: flache grüne
Fläche, weiße Grotesk, Flat-Icons.

### 2.5 Print Studios — Dreadworks `[GEMESSEN]`
Aufruf: `d2drhksbtcqozo.cloudfront.net/casino/games-mt/<slug>/index.html?gameid=<slug>&jurisdiction=MT&channel=web&moneymode=fun&partnerid=1`

Kein Modal und kein Blackout: ein **halbtransparentes Panel fährt von der rechten Kante ein**
und überlappt die Walzen zur Hälfte; die Walzen bleiben voll beleuchtet. Titel `FEATURE BET`
in bernsteinfarbenen Versalien mit kleinem Sternornament — dieselbe Bronze-Filigranschrift wie
das HUD, das bei Print Studios ebenfalls vollständig thematisiert ist (Bronzering statt
Spin-Kreis, `FEATURE BET`/`BET` in Bronze).

**Drei Optionen in einer Reihe**, jede: kleine Versalien-Marke · thematisiertes Icon (eine
Metallkiste) · Preis darunter. Kein Kaufknopf; darunter steht kursiv `Select feature bet`,
man wählt und drückt dann Spin.

| Option | Preis bei 1,00 |
|---|---|
| Scatter Boost | 1,20 = **1,2×** |
| Enhanced Scatter Boost | 10,00 = **10×** |
| Big Jack Bonus | 99,00 = **99×** |

**99×, nicht 100×.** Siehe Abschnitt 4.4.

### 2.6 Relax — Money Train 4 `[GEMESSEN]`
Aufruf: `d2drhksbtcqozo.cloudfront.net/casino/launcher.html?channel=web&gameid=<id>&moneymode=fun&jurisdiction=MT&partnerid=1`

Der Einstieg ist ein **Gegenstand in der Szene**: ein gelber `BUY`-Knopf auf einem Metallpfosten,
der links neben dem Walzenrahmen im Wüstensand steht, mit Signalmast daneben. Kein HUD-Knopf.

Der Dialog ist eine **Maschine**: genietetes Blechgehäuse, blaue LED-Streifen an den Flanken,
Chromschädel mit leuchtend blauen Augen obendrauf, Geschützläufe seitlich, Drehgestelle unten.
Titel `BUY FEATURE` auf einer abgeschrägten Platte. Schließen-`X` in einem **gelben Kreis** —
selbst das X ist eingefärbt.

Struktur: **zwei Reiter statt zwei Karten.**

```
[ Original Feature ] [ Persistent Feature ]      goldbraune Pillenreiter
 −  2.00  +   |   200.00                         BET PER SPIN | TOTAL BET, blaue LED-Ziffern
 "Guarantees the bonus game is triggered."       blauer Erklärstreifen
              [ BUY ]                            einzelner gelber Achtkant
```

| Reiter | TOTAL BET bei 2,00 | |
|---|---|---|
| Original Feature | 200 = **100×** | „Guarantees the bonus game is triggered." |
| Persistent Feature | 1000 = **500×** | „…with 1 Persistent Symbol." |

Beim Umschalten auf den teuren Reiter **reagiert das Gehäuse**: blaue Schubstrahlen zünden aus
den Düsen unten. Der Preisunterschied wird nicht nur geschrieben, er wird gezündet.

Der Preis steht hier **nicht** als Zahl neben einer Option, sondern als `TOTAL BET` — Relax
formuliert den Kauf als hochgedrehten Einsatz, nicht als Ware.

### 2.7 Pragmatic — kein Kaufmenü `[GEMESSEN]`
Quelle: `SLOT REF CORPUS\pragmatic-08-08\`, Frames per PTS aus den `…_aufnahme_…bonuskauf….mov`.

Es gibt keinen Dialog. Links neben dem Walzenfeld klebt ein **dauerhaft sichtbarer Stapel
thematisierter Schilder mit dem Preis im Klartext darauf**. Ein Klick kauft.

*Sugar Rush 1000* (@0,5 s, Einsatz $2,00): Panel oben links, gerahmt wie ein Bonbonautomat —
magenta Fläche, obere Kante aus Zuckerguss mit Streuseln. Darin zwei Plaketten übereinander:

```
FREE SPINS KAUFEN         dunkelrote Plakette, weiße Versalien      $200,00   = 100×
FREE Super SPINS KAUFEN   mintgrüne Plakette, „Super" in Regen-     $1.000,00 = 500×
                          bogenschrift mit schwarzer Kontur
```

*Sweet Bonanza 1000* (@2 s): dieselbe Anordnung, andere Farben, drei Schilder:

```
KAUFEN FREE SPINS         $200,00      pink/magenta
KAUFEN SUPER FREE SPINS   $1.000,00    orange, „SUPER" gelb
EINSATZ $2,50 · DOPPEL    AN ✅         grün — Ante-Kippschalter, Häkchen statt Preis
CHANCE AUF SIEG-FEATURE
```

Die Schilder sind im **Medium des Spiels** — Zuckerguss, Bonbonrahmen, Regenbogenschrift,
dieselbe Kontur wie das Logo. Und die Ante-Option ist kein Menüpunkt, sondern ein Schalter in
einer eigenen Farbe.

---

## 3. Das wiederkehrende Layout

Wer Karten baut, baut sie so. Hacksaw und Paperclip stimmen in **allen** Punkten überein,
Peter & Sons in vier von sechs.

```
┌──────────────────────────── Overlay: Spiel abgedunkelt oder weichgezeichnet ──┐
│                                                              [ ✕ ]  oben rechts│
│                        BONUS BUY / POWER-UPS   (Kopfzeile)                     │
│                                                                                │
│   ┌─ Karte ───────┐  ┌─ Karte ───────┐  ┌─ Karte ───────┐                      │
│   │ Vorschaubild  │  │               │  │               │  1 Bild, thematisiert│
│   │ Risikoanzeige │  │               │  │               │  2 Blitze / „Volatility:"│
│   │ TITEL         │  │               │  │               │  3 schwarze Versalien│
│   │ (Erklärsatz)  │  │               │  │               │  4 optional          │
│   │ € PREIS groß  │  │               │  │               │  5 fett, schwarz     │
│   │ [ AKTION ]    │  │               │  │               │  6 Vollbreite, farbig│
│   └───────────────┘  └───────────────┘  └───────────────┘                      │
│                                                                                │
│              [ − Einsatz + ]   Stepper im Overlay, nicht im HUD                │
└────────────────────────────────────────────────────────────────────────────────┘
```

Sechs Regeln, die sich über die Studios halten: `[GEMESSEN]` wo Karten gebaut werden

1. **Gleich breite Kacheln in einer Reihe.** Erst ab vier Optionen wird auf 2×2 umgebrochen
   (Nolimit Mental). Nie eine Scrollliste. Peter & Sons ist die Ausnahme: drei Zeilen.
2. **Der Preis ist das größte Element auf der Kachel** — größer als der Titel.
3. **Das Bild zeigt das Ergebnis, nicht das Feature.** Paperclip zeigt Walzen voller `x10`,
   Nolimit zeigt das Walzendiagramm mit Symbolpositionen, Hacksaw zeigt das Feature-Emblem.
   Niemand zeigt ein abstraktes Icon.
4. **Der Einsatz-Stepper liegt im Overlay**, weil der Preis ein Vielfaches davon ist.
   Ausnahme Nolimit — dort bleibt er im HUD, dafür steht er dem Panel direkt gegenüber.
5. **Ein Farbcode für zwei Klassen:** eine Farbe für „erhöht den Einsatz, du drehst weiter"
   (`ACTIVATE`), eine für „du bekommst die Runde jetzt" (`BUY`).
   Hacksaw orange/grün · Paperclip gelb `#f8df46` / cyan `#5ceef8` · Pragmatic grüner
   Kippschalter gegen Preisplakette · Peter & Sons „GOLDEN BET" unter den beiden „BUY"-Zeilen.
6. **Schließen-`X` oben rechts**, in jedem einzelnen geprüften Spiel. Bei den neutralen
   Studios weiß/schwarz, bei den thematisierten eingefärbt (Relax: gelber Kreis).

---

## 4. Die Preisleiter — die härteste Konvention

Alle Preise als Vielfache des **Gesamteinsatzes**. Quellen: Regelseiten und Live-Menüs. `[GEMESSEN]`

| Spiel | Studio | Ante / FeatureBet | Kaufstufen |
|---|---|---|---|
| Le Bandit | Hacksaw | 3× · 50× | **100× · 250×** |
| Motor Ways | Paperclip | 3× | **100× · 300×** |
| Dig It | Peter & Sons | 1,5× | **80× · 160×** |
| Dreadworks | Print Studios | 1,2× · 10× | **99×** |
| Money Train 4 | Relax | — | **100× · 500×** |
| Mental | Nolimit City | — | **80× · 230× · 232×(Zufall) · 1000×** |
| Punk Rocker | Nolimit City | — | **80× · 238×** |
| Sugar Rush 1000 | Pragmatic | — | **100× · 500×** |
| Sweet Bonanza 1000 | Pragmatic | +25 % | **100× · 500×** |
| Dog House Megaways 1000 | Pragmatic | 3× Einsatz | **100× · 500× · 2500×** |
| Vampy Party | Pragmatic | +40 % | **78× · 128×(Zufall) · 150× · 288×** |
| Zeus vs Hades, Olymp | Pragmatic | — | **75× · 300×** |
| Zeus vs Hades, Hades | Pragmatic | — | **150× · 300×** |

### 4.1 Der Einstieg liegt bei 75–100×
Zehn von dreizehn Zeilen fangen zwischen 75× und 100× an. Kein einziges Spiel startet unter
75× oder über 150×. Das ist die stabilste Zahl im ganzen Datensatz.

### 4.2 Der Sprung ist multiplikativ
Nie „+50", immer „mal soundsoviel". Gemessene Faktoren von Stufe zu Stufe:
**×2,0** (Peter & Sons 80→160) · **×2,5** (Hacksaw 100→250) · **×2,9** (Nolimit 80→230) ·
**×3,0** (Paperclip 100→300) · **×4,0** (Zeus 75→300) · **×4,3** (Nolimit 230→1000) ·
**×5,0** (Pragmatic 100→500, dreimal) · **×5,0** (Dog House 500→2500).

Median ≈ ×3,5. Pragmatic hat sich auf **×5** festgelegt und zieht es durch.

### 4.3 Zwei Kaufstufen sind der Normalfall
Zwei in neun von dreizehn Zeilen, drei in zwei, vier in zwei. **Vier ist die Obergrenze** —
niemand baut fünf. Zusammen mit ein bis zwei Ante-Optionen liegen also **drei bis vier
Kacheln** auf dem Schirm, nie mehr.

### 4.4 Die Ante-Option ist nie Teil der Kaufleiter
Sie liegt immer bei **1,2× bis 50×** und wird optisch abgetrennt: andere Balkenfarbe, anderes
Verb (`ACTIVATE` statt `BUY`), Kippschalter statt Preis, oder eigene Zeile. Bei Pragmatic
formuliert sie sich als Prozentaufschlag (+25 %, +40 %) statt als Vielfaches.
Und mehrfach schließen sich Ante und Kauf gegenseitig aus — Vampy Party schaltet den Kauf ab,
sobald der Ante-Einsatz läuft.

### 4.5 Runde Preise sind nicht selbstverständlich
Pragmatics „1000er"-Reihe fährt glatte 100/500. Aber Vampy Party fährt **78 · 128 · 150 · 288**,
Print Studios **99**, Nolimit **80 · 230 · 232 · 238**. Krumme Preise sind so verbreitet wie
runde. `99×` statt `100×` ist bei Print Studios eine bewusste Unterschreitung. `[BEOBACHTET]`

---

## 5. Wie die teuerste Option verkauft wird

Sieben Mechaniken, alle mehrfach belegt. Die meisten Spiele benutzen zwei bis drei gleichzeitig.

1. **Ein Wort, kein Adjektiv: `SUPER`.** Pragmatic durchgehend — `FREE SPINS` gegen
   `SUPER FREE SPINS`. Bei Sugar Rush ist „Super" das **einzige** Wort im ganzen Panel in
   Regenbogenschrift mit Kontur; alles andere ist einfarbig weiß. Peter & Sons ebenso:
   `BUY FREE SPINS` gegen `BUY SUPER FREE SPINS`.

2. **Eine eigene Farbe, kein dunklerer Ton derselben.** Sugar Rush rot → mint.
   Sweet Bonanza magenta → orange. Die teure Stufe wechselt die Familie, sie wird nicht
   „gesteigert".

3. **Garantie statt Chance.** Vampy Party staffelt nicht die Auszahlung, sondern die
   *Sicherheit*: 78× garantiert 3 Scatter, 150× garantiert 4, 288× garantiert 5. Man kauft
   Determinismus. Money Train 4 formuliert es wörtlich: „Guarantees the bonus game is
   triggered" gegen „…with 1 Persistent Symbol."

4. **Wahlrecht als Belohnung.** The Dog House Megaways: erst wer 2500× zahlt, darf vor
   Rundenbeginn **wählen** zwischen Sticky-Wild- und Random-Wild-Freispielen. Die billigen
   Stufen haben keine Wahl.

5. **Der Vorteil ist ab Spin eins da.** Sugar Rush Super: alle Rasterfelder starten bereits
   mit ×2. Money Train 4 Persistent: ein bleibendes Symbol liegt schon drin.
   Nicht „bessere Chancen", sondern „du fängst weiter vorne an".

6. **Der Lostopf als Preisanker.** Nolimit Mental verkauft für **232×** eine Zufallsziehung mit
   ausgeschriebenen 50 / 40 / 10 %. Sie kostet praktisch dasselbe wie die mittlere Option
   (230×), verspricht aber 10 % auf die 1000×-Runde. Sie macht die 1000× teuer aussehen und
   ist zugleich der einzige Weg dorthin, den man sich leisten mag. Pragmatic macht dasselbe
   bei Vampy Party mit der 128×-Zufallsstufe zwischen 78× und 288×.

7. **Die Risikoanzeige zeigt in eine Richtung — und beide Richtungen kommen vor.**
   Paperclip: 3 → 4 → 5 Blitze mit steigendem Preis. Hacksaw Le Bandit: die **billigste**
   Option ist `Volatility: High`, alle teuren sind `Medium`. Beide Studios meinen es ernst;
   das Feld ist keine Dekoration, sondern eine Aussage über die Mathematik der jeweiligen
   Stufe. Wer es einbaut, muss wissen, was drinsteht.

Was **niemand** tut, in keinem der geprüften Spiele: `[BEOBACHTET]`
- kein „beliebt"/„empfohlen"-Abzeichen auf einer Kachel
- kein durchgestrichener Vergleichspreis, kein Rabatt
- keine Verknappung, kein Countdown
- kein Hervorheben durch Größe — alle Kacheln sind exakt gleich groß

Die teuerste Option wird über **Inhalt** verkauft, nicht über Verkaufspsychologie am Layout.

---

## 6. Was das für die Asset-Pakete heißt

- **Wenn du Hacksaws Route nimmst** (weiße Karte), gehört das Kaufmenü **nicht ins
  Generierungspaket**. Es wird einmal gebaut und für jedes Spiel wiederverwendet. Ins Paket
  gehören dann nur: pro Option **ein Vorschaubild**, das das Feature auf den Walzen zeigt.
  Bei drei Optionen also drei Bilder, sonst nichts. Das ist der billigste Weg und er ist von
  zwei unabhängigen Studios belegt.
- **Wenn du Pragmatics Route nimmst** (Schilderschiene), gehört pro Kaufstufe **eine Plakette
  im Medium des Spiels** ins Paket, plus der Rahmen, der sie hält. Zwei bis drei Plaketten.
  Dann brauchst du aber gar kein Menü-Layout.
- Die **Preise** setzt du unabhängig vom Stil: erste Stufe 75–100×, zweite ×2,5 bis ×5,
  Ante separat bei 1–3×. Nicht mehr als vier Kacheln.
- Der Farbcode `aktivieren` gegen `kaufen` ist zwei Farben, beide auf S ≈ 90 %, mindestens
  100° Farbtonabstand. Er ist unabhängig vom Thema und kann fest verdrahtet werden.

---

## 7. Aufruf-Rezepte (für spätere Sitzungen)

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
`data-real-src` des Elements `a.iframe-bwb__button` — ein JS-Einzeiler holt sie:
`document.querySelector('a.iframe-bwb__button').dataset.realSrc`

---

## GAPS

- **Push Gaming** nicht erfasst: die Demos sind geoblockt („Unfortunately this service is
  unavailable in your region"), und in den Screenshot-Galerien (slotcatalog, bigwinboard) ist
  kein Kaufmenü dabei. Aus Textquellen bekannt, **nicht am Bild geprüft**: Big Bamboo mit
  vier Kaufprodukten von 99× bis 608×, Retro Sweets mit 120× und 400×,
  10 Cash Bisons mit 85× Zufallskauf. Das passt in die Leiter, ist aber `[VERMUTET]`.
- **ELK Studios** nicht erfasst: der Launcher (`static.contentmedia.eu` bzw. `-stage`) bleibt
  im Ladebildschirm hängen bzw. meldet „Out of bandwidth".
- Farbmessungen liegen nur für **Paperclip Motor Ways** in Hex vor, weil dieser Frame als
  Datei auf Platte liegt. Für die Live-Demos gibt der WebGL-Canvas kein `readPixels` her
  (`preserveDrawingBuffer=false`), und die Browser-Screenshots kommen nur auf 800 px Breite
  herunter. Hacksaws Kartenweiß und Balkengrün sind daher `[GEMESSEN]` am Bild, aber ohne
  Hex-Wert.
- **Mobile/Hochkant-Layout** nirgends erfasst. Bei drei bis vier Kacheln nebeneinander muss
  im Portrait etwas passieren — vermutlich Umbruch auf eine Spalte. Ungeprüft.
- Typografie nicht bestimmt: „schwarze Versalien, fette Grotesk" ist eine Beschreibung, keine
  Schriftidentifikation. Zeilenabstände und Kartenradien nicht vermessen.
- Nur je ein Titel pro Studio bei Relax, Print, Peter & Sons und Paperclip. Ob die Bauform
  dort über den Katalog konstant ist, wie bei Hacksaw (3 Titel) und Nolimit (2 Titel) geprüft,
  ist offen.
