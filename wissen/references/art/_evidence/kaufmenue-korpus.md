# Kaufmenue-Korpus — Bonus-Buy-Panels aus den Aufnahmen

Quelle: `C:\Users\noski\Desktop\SLOT REF CORPUS\`
Methode: Frames per ffmpeg, schnelles Seeking (`-ss` vor `-i`) zum Suchen, exaktes Seeking
(`-ss` nach `-i`) fuer die Messframes. Der Korpus ist VFR — alle Zeitangaben sind Sekunden
im Container, nie Framenummern. Farbwerte per `_evidence\tools\probe.py stats` mit
angegebener Box `x y w h` im Vollbild-Koordinatensystem des jeweiligen Messframes; jeder
Vergleich benutzt **dieselbe Boxgroesse** in beiden Zustaenden.

Kennzeichnung: **[GEMESSEN]** aus Pixeln oder woertlich aus dem Regeltext gelesen —
**[BEOBACHTET]** im Frame gesehen, nicht numerisch belegt — **[VERMUTET]** Schluss daraus.

---

## 0. Vier Hausstile in einer Zeile

| Haus | Wo der Kaufknopf sitzt | Bauform des Menues | Optionen |
|---|---|---|---|
| **Pragmatic Play** | Karte in der **linken Randspalte** neben den Walzen, dauerhaft mit Preis sichtbar | meist gar kein Menue, sondern direkt ein **thematisierter Bestaetigungs-Dialog**; bei mehreren Optionen ein Vollbild-Panel im Spielthema | 1–4 |
| **Nolimit City** | **runder Blitzknopf** in der Knopfreihe neben Spin, ohne Preis | dunkles Overlay, **Kartenraster** aus abgerissenen Tickets, Kopfzeile als Magenta-Pille, zwei Sektionen | 2–4 + Booster |
| **Colorful Play / Paperclip** (graffiti ways, savage santa, wild storm, motor ways) | Blitz- oder `BONUS`-Plakette **am Walzenrahmen**, oft als Requisit getarnt | **flaches Kartenregal, alle Optionen in EINER Reihe**, weisse App-Karten mit Volatilitaets-Blitzen | 4–6 |
| **Relax** (Hazakura Ways) | **`MEGA BET`-Pille am rechten Walzenrahmen** | in der Aufnahme kein Kaufmenue geoeffnet | — |

---

# 1. PRAGMATIC PLAY

## 1.1 Preistabelle — woertlich aus den Spielregel-Screens [GEMESSEN]

Bezug ist immer der **Gesamteinsatz**. In allen Aufnahmen ist der Basiseinsatz $2,00, damit
lassen sich die Panel-Preise gegen den Regeltext gegenpruefen.

| Spiel | Optionen | Preis (x Gesamteinsatz) | Was garantiert wird |
|---|---|---|---|
| Gates of Olympus 1000 | 1 | **100x** | garantiert 4 Scatter im ausloesenden Spin |
| Starlight Princess 1000 | 1 | **100x** | Standard-Free-Spins |
| Gold Portals | 1 | **100x** | Standard-Free-Spins |
| Sky Bounty | 1 | **100x** | zufaellig 3/4/5/6 Bonus-Symbole |
| Fruit Party | 1 | **100x** | Standard-Free-Spins, **kein Ante im Spiel** |
| Big Bass Splash | 1 | **100x** ($200 bei $2,00) | Free Spins |
| Sweet Bonanza 1000 | 2 | **100x / 500x** | 100x: min. 4 Scatter. 500x Super: min. 4 Scatter **und alle Multiplikator-Bomben min. 20x** |
| Sugar Rush 1000 | 2 | **100x / 500x** | Kauf gibt zufaellig 3–7 Scatter. 500x Super: **x2-Multiplikatoren auf allen Rasterfeldern von Beginn an** |
| Zeus vs Hades | 2 **je Modus** | Olymp **75x / 300x**, Hades **150x / 300x** | teure Stufe: expandierendes Wild mit Zufalls-Multiplikator im ersten Free Spin |
| Vampy Party | 4 | **78x / 150x / 288x / 128x** | 3 / 4 / 5 garantierte Scatter; 128x = zufaellig 3/4/5/6 |
| The Dog House Megaways 1000 | 3 | **100x / 500x / 2500x** | 500x Super 1: Super-Bonus moeglich. 2500x Super 2: Spieler waehlt vor Rundenstart Sticky- oder Random-Wilds, min. 25x Multiplikator |

**Preismuster.** Der Einstieg ist bei Pragmatic praktisch immer **100x**. Die zweite Stufe
ist **Faktor 5 (500x)**, die dritte nochmal **Faktor 5 (2500x)**. Wo es vier Stufen gibt
(Vampy Party), liegen sie enger: 78 / 150 / 288 — etwa **Faktor 1,9 je zusaetzlichem
garantiertem Scatter**. Zeus bricht das Schema, weil der Preis am gewaehlten Modus haengt:
die Sonderoption kostet in beiden Modi 300x, aber die Standardoption kostet im
risikoaermeren Olymp-Modus nur die Haelfte (75x statt 150x). [GEMESSEN, Regeltext]

**Der Zufallskauf ist nie die teuerste Option.** Vampy Party: 128x liegt zwischen der 150x-
und der 288x-Stufe, steht aber als **letzte** Kachel ganz rechts. Die Reihenfolge im Panel
ist *Scatter-Anzahl aufsteigend, dann Zufall* — nicht *Preis aufsteigend*.
[GEMESSEN, Panel + Regeltext]

## 1.2 Wo der Kaufknopf sitzt

Immer **ausserhalb** des Walzenrahmens, damit er das Spielfeld nicht verdeckt, und er
traegt **immer den Preis in Waehrung**, nie den Multiplikator. Der Spieler muss nichts
oeffnen, um zu wissen, was der Kauf kostet.

- **Sugar Rush 1000** — linke Randspalte. **Ein** Lebkuchen-Rahmen mit Zuckerguss-Kante und
  rot-weiss gestreiften Stangen, darin **zwei Innenkacheln**: oben `FREE SPINS KAUFEN
  $200,00`, unten `FREE Super SPINS KAUFEN $1.000,00`, "Super" in violetten Blasenbuchstaben
  mit orangener Kontur als eigenes Emblem.
- **Sweet Bonanza 1000** — linke Randspalte. Eine Goldrahmen-Kapsel mit zwei Innenkacheln:
  oben `KAUFEN FREE SPINS $200,00`, unten `KAUFEN SUPER FREE SPINS $1.000,00`.
- **Starlight Princess 1000 / Gold Portals / Sky Bounty / Fruit Party** — linke Randspalte,
  eine Karte, `FREE SPINS KAUFEN` + Preis.
- **Big Bass Splash** — **keine** Randspalten-Karte, sondern eine **tau-umrandete
  Ovalplakette im Bildraum oben links**, an der Angelrute der Kulisse haengend:
  `FREE SPINS KAUFEN` in goldenen Serifenversalien, `$200` in weissem Bevel darunter.
  Der Kaufknopf ist hier **Requisit statt UI**. [BEOBACHTET]
- **Vampy Party** — keine Karte. Flache Pille **unten rechts in der Bedienleiste**: dunkle
  Platte, duenner gelber Rand, `FREE SPINS KAUFEN` in gelben Versalien, gleiche Hoehe wie
  der Ante-Schalter links davon. Deutlich zurueckhaltender als die Randspalten-Karten.
- **Zeus vs Hades** — haengendes **Banner oben links** an einer Stange mit Goldkappen,
  `FREE SPINS KAUFEN` in Gold auf Dunkelrot. Direkt darunter ein zweites, identisch
  gebautes Banner `VOLATILITAET WAEHLEN`.
- **The Dog House Megaways 1000** — **zwei** gestapelte Knoepfe in der linken Randspalte,
  beide mit Chevron und dem Wort OPTIONEN: `FEATURE KAUFEN ▸ OPTIONEN` (rot) und
  `SPEZIAL-EINSAETZE ▸ OPTIONEN` (blau-violett). Der Chevron kuendigt an, dass ein
  Untermenue folgt statt eines direkten Kaufs. Bei aktivem Ante wechselt der untere Knopf
  auf `ANTE-EINSATZ AKTIV`. [BEOBACHTET]

## 1.3 Wie zwei Kaufstufen optisch getrennt werden — gemessen

Alle drei Messungen: gleiche Boxgroesse, gleicher Frame, gleiche Karte.

**Sweet Bonanza 1000** (`swb_rail_f.png`, 2194x1242):

| Kachel | Box | RGB | H | S_med | V |
|---|---|---|---|---|---|
| 100x | `(300,140,90,20)` | 237, 58, 188 | **311°** | 71,9 | **90,4** |
| 500x | `(300,340,90,20)` | 237, 107, 100 | **17°** | 65,8 | **89,9** |
| Ante-Karte | `(300,560,90,20)` | — | 101° (gruen) | — | 78,6 |

**Sugar Rush 1000** (`sug_rail_g.png`, 2194x1242):

| Kachel | Box | RGB | H | S_med | V |
|---|---|---|---|---|---|
| 100x | `(60,155,70,18)` | 228, 12, 3 | **24°** | 100 | **79,6** |
| 500x | `(60,300,70,18)` | 151, 148, 114 | **163°** | 73,4 | **81,0** |

**Zeus vs Hades** (`zeu_menu.png`, 2186x1238), die beiden haengenden Banner:

| Banner | Box | RGB | H | S | V |
|---|---|---|---|---|---|
| Standard (150x) | `(560,600,80,60)` | 113, 0, 130 | **292°** | 100 | **51** |
| Super (300x) | `(1400,300,80,60)` | 230, 116, 1 | **30°** | 99 | **89** |

**Die Regel daraus:** Die Stufen werden ueber den **Farbton** getrennt, nicht ueber
Groesse oder Rahmen. Der Abstand ist gross und eindeutig — 66°, 139°, 262° in den drei
Faellen. **Die Saettigung bleibt praktisch gleich** (72↔66, 100↔73, 100↔99). Die
**Helligkeit bleibt gleich, ausser wenn die teure Stufe zusaetzlich hervorgehoben werden
soll** — Sweet Bonanza 90,4↔89,9 und Sugar Rush 79,6↔81,0 sind identisch, Zeus dagegen
51↔89, und genau Zeus ist auch das einzige der drei, das die teure Option zusaetzlich mit
Lichtausbruch, Garantie-Schriftrolle und der Zeile `SEHR HOHE VOLATILITAET` bewirbt.
[GEMESSEN]

Eine gemeinsame Richtung "billig kalt, teuer warm" gibt es **nicht**: Sweet Bonanza und
Zeus gehen magenta → orange, Sugar Rush geht rot → mint. Was zaehlt, ist der Abstand im
Farbkreis, nicht die Richtung.

**Dog House Megaways, Menue SPEZIAL-EINSAETZE** (`dhm_spez.png`, 2194x1226) — hier laeuft
die Rampe in kleinen, gleichmaessigen Schritten, weil drei Stufen naebeneinander liegen:

| Kachel | Preis | Box | H | S | V |
|---|---|---|---|---|---|
| `ANTE-EINSATZ` | $6,00 = 3x/Spin | `(700,470,40,20)` | **250,6°** | 68 | 85 |
| `SUPER-SPIN 1` | $40,00 = 20x/Spin | `(1150,470,40,20)` | **270,0°** | 82 | 84 |
| `SUPER-SPIN 2` | $1.000,00 = 500x/Spin | `(1600,470,40,20)` | **285,1°** | 66 | 76 |
| Panelgrund | — | `(700,330,60,25)` | 227,3° | 87 | 64 |

Schritte **+19,4°** und **+15,1°**, immer **weg vom Farbton des Panelgrunds** (227°).
Rahmenfarbe der Kacheln laeuft mit: hellblau → violett → rose, die teuersten zwei bekommen
zusaetzlich kleine Ring-Ornamente in den Ecken. [GEMESSEN Farben, BEOBACHTET Ornamente]

## 1.4 Die zwei Menue-Bauformen

### Bauform A — kein Menue, direkt der Bestaetigungs-Dialog

Bei allen Ein-Options-Titeln. Klick auf die Randspalten-Karte oeffnet sofort eine modale
Tafel: Ueberschrift `FREE SPINS KAUFEN`, Preis gross darunter, links ein **roter X-Knopf**,
rechts ein **gruener Haken-Knopf**. Rot/gruen und die Reihenfolge X links, Haken rechts
sind ueber alle Titel identisch — das ist die **einzige Konstante** ueber alle Themen
hinweg. Die Tafel selbst ist vollstaendig ins Thema gebaut:

| Spiel | Tafel |
|---|---|
| Fruit Party (2020) | violette Platte, doppelter Gold/Orange-Rahmen, Preis in einer rosa Pille, Schrift gelb + cyan |
| Starlight Princess 1000 | violette Platte, ornamentaler Gold-Rokoko-Rahmen mit Kroenchen, Text weiss |
| Gold Portals | **blaue Steintafel auf einem Felssockel**, Gold-Serifenschrift, Blattwerk am Fuss |
| Sky Bounty | genietete Messing-Plakette wie ein Bullauge, Tau- und Gold-Volute in den Ecken, tuerkises Feld |
| Sugar Rush 1000 | **Bonbon-Rahmen** — Zuckerguss oben, rot-weiss gestreifte Stange rundum, cyanes Feld, Titel in Waffelversalien, X und Haken als dicke Bonbonknoepfe |

Die aeltesten Titel haben die schlichteste Tafel, die neuesten (Sky Bounty, Gold Portals)
die am staerksten ins Thema gebaute. [BEOBACHTET]

**Der Scrim ist gemessen.** Waehrend der Dialog offen ist, wird der Hintergrund abgedunkelt.
Gleiche Boxen in Sugar Rush 1000, einmal ohne Dialog (`sug_rail_g.png`) und einmal mit
(`sug_rail_f.png`):

| Box | ohne Dialog | mit Dialog | Aenderung |
|---|---|---|---|
| `(60,155,70,18)` | V 79,6 / S_med 100 | V **18,4** / S_med 100 | **V auf 23 %**, S unveraendert |
| `(60,300,70,18)` | V 81,0 / S_med 73,4 | V **19,2** / S_med 67,5 | **V auf 24 %**, S −8 % |

Also: der Scrim **multipliziert die Helligkeit auf rund ein Viertel und laesst Farbton und
Saettigung stehen**. Das ist ausdruecklich etwas anderes als der Sperrzustand in 1.6.
[GEMESSEN]

### Bauform B — echtes Auswahl-Panel ueber dem Spielfeld

- **Zeus vs Hades** — zwei **haengende Banner nebeneinander**, jedes an einer Stange mit
  Goldkappen, links das Standard-Angebot, rechts das teure. Das Preisschild ist bei beiden
  dasselbe: gruene abgerundete Platte, Goldrand, Ziffern in gelbem Bevel — die gruene
  Geldplatte ist das **einzige gemeinsame Element** der beiden Stufen. Nur das Super-Banner
  traegt einen **radialen Lichtausbruch** dahinter, eine rote Unter-Schriftrolle mit der
  Garantie (`MIT EINEM EXPANDIERENDEN WILD-SYMBOL GARANTIERT`) und unter dem Preis die
  Zeile `SEHR HOHE VOLATILITAET`. Unter beiden mittig ein einzelner **roter X-Knopf**. Nach
  der Wahl folgt trotzdem noch der Bestaetigungs-Dialog aus Bauform A.
  [BEOBACHTET; Farben in 1.3 gemessen]

- **Vampy Party** — **Vollbild-Panel**. Blauer Stein-Sturz als Kopfzeile (`FREE SPINS
  KAUFEN` in blassblau-weissen Versalien), magenta getufteter Samt als Hintergrund
  (Sarginnenfutter). Vier **exakt gleich grosse Spalten**, jede aus: violettem Sarg mit
  gepraegter Fledermaus → **goldenem Eintrittsticket** mit Perforationsrand und Kerben,
  darauf die Zahl in Dunkelrot → Wort `SCATTER` in goldenen 3D-Buchstaben → blauer
  Steinplatte mit dem Preis in blassem Cyan.
  Die Optionen unterscheiden sich **nur durch die Ziffer auf dem Ticket und den Preis**.
  Keine Farb-, Groessen- oder Rahmenstaffelung, die teuerste Option ist **nicht**
  hervorgehoben. Einziger messbarer Unterschied ist ein Glanzunterschied auf dem Ticket der
  Zufallsoption: Box `(520,560,40,25)` H 57,5 / V 78 gegen Box `(1560,560,40,25)` H 52,8 /
  V 85 — das ist kein Kodierungssignal. [GEMESSEN]
  Das Panel **faehrt animiert auf**: erst breitet sich die Samtflaeche aus, dann setzt sich
  die Ticket-Reihe. [BEOBACHTET]
  Bestaetigung danach: dunkle Steinplatte, `3 SCATTER KAUFEN` / `$156,00` / rotes X /
  gruener Haken.

- **Dog House Megaways 1000, SPEZIALWETTE** — blaues Panel mit Holzmaserung im Feld, oben
  mittig ein **cyaner Knochen** als Emblem, Titel `SPEZIALWETTE WAEHLEN` in weissen
  Versalien mit Kontur, kleines rotes X oben rechts. Drei gleich grosse Kacheln
  nebeneinander, jede mit **drei Textzeilen**: Name in weiss, **Preis in gelbem Bevel**,
  darunter eine Zeile Kleingedrucktes zur Wirkung
  (`WAEHREND JEDES SPINS ERSCHEINEN 2 ZUFAELLIGE WILDS`). Unten eine Zeile
  `BASISEINSATZ [− $2,00 +]`. Die Preise sind **pro Drehung**, nicht einmalig. Farbrampe
  siehe 1.3.

## 1.5 Ante-Bet — wie er dargestellt wird

Immer eine **eigene Karte direkt unter der Kauf-Karte**, in **Gruen** gehalten (Ausnahmen:
Vampy Party und Dog House Megaways). Aufbau von oben nach unten: Wort `EINSATZ`, der
**erhoehte** Betrag gross, die Nutzenzeile, ganz unten ein **Schiebeschalter mit den
Beschriftungen AN und AUS**; bei AN erscheint ein gruener Haken.

| Spiel | Ante-Mult | Normal | Angezeigter Einsatz bei $2,00 | Nutzenzeile |
|---|---|---|---|---|
| Gates of Olympus 1000 | 25x | 20x | $2,50 | doppelte Chance auf Free Spins |
| Starlight Princess 1000 | 25x | 20x | $2,50 | `DOPPEL CHANCE AUF SIEG-FEATURE` |
| Sweet Bonanza 1000 | 25x | 20x | $2,50 | `DOPPEL CHANCE AUF SIEG-FEATURE` |
| Gold Portals | — | — | $2,50 | gleiche gruene Karte |
| Sky Bounty | 30x | **25x** | $2,40 | `DOPPELTE CHANCE AUF BONUS` |
| Vampy Party | **28x** | 20x | $2,80 | `DOPPELTE CHANCE AUF SCATTER` |
| Dog House Megaways | 60x | 20x | $6,00 | "10x hoehere Chance, Free Spins zu gewinnen" |
| Fruit Party, Big Bass Splash | **kein Ante** | — | — | — |

Der angezeigte Betrag ist immer `Basiseinsatz x (Ante-Mult / Normal-Mult)` und steht **auf
der Karte selbst**, nicht nur in der Einsatzleiste. Bei Vampy Party sitzt derselbe Schalter
als flache Leiste **unten links am Walzenrahmen**, spiegelbildlich zum Kaufknopf unten
rechts. Bei Dog House Megaways ist der Ante keine eigene Karte, sondern die **erste von
drei Kacheln** im Spezialwetten-Menue. [GEMESSEN]

## 1.6 Ante und Kauf schliessen sich aus — und das Menue zeigt es

Gemessen an Starlight Princess 1000, gleiche Boxen, gleicher Karteninhalt
(`stp_anteON.png` gegen `stp_anteOFF.png`, 2174x1254):

| Box | Zustand | RGB | S | V | H | Y_std |
|---|---|---|---|---|---|---|
| `(230,235,25,25)` | Kauf **aktiv** (Ante aus) | 101, 8, 252 | **96,8** | **96,5** | 263° | — |
| `(230,235,25,25)` | Kauf **gesperrt** (Ante an) | 100, 66, 188 | **64,8** | **72,9** | 257° | — |
| `(40,200,210,125)` ganze Karte | aktiv | — | S_med 89,5 | — | 265° | **63,9** |
| `(40,200,210,125)` ganze Karte | gesperrt | — | S_med 63,2 | — | 258° | **39,5** |

**Das Rezept fuer "gesperrt": Farbton bleibt (±6°), Saettigung faellt um rund ein Drittel
(97 → 65), Helligkeit um rund ein Viertel (96 → 73), Binnenkontrast der Karte faellt um
38 % (Y_std 64 → 40).** Kein Ausgrauen ins Neutrale, kein Deckel darueber, keine
Transparenz — nur Saettigung und Kontrast runter. [GEMESSEN]

Der Unterschied zum Scrim aus 1.4 ist wichtig: **Scrim = Helligkeit auf 23 %, Saettigung
bleibt. Sperre = Saettigung auf 67 %, Helligkeit auf 76 %.** Die Welt abdunkeln und ein
Bedienelement sperren sind zwei verschiedene Operationen.

---

# 2. NOLIMIT CITY

## 2.1 Wo der Kaufknopf sitzt

Ein **runder Knopf mit gelbem Blitz auf rotem Grund**, in derselben Groesse wie die uebrigen
Rundknoepfe (Ton, Menue, Turbo), direkt neben dem grossen Spin-Knopf. **Kein Preis, kein
Text.** [BEOBACHTET in punk rocker, mental, True Grit Redemption 2, bushido,
blood & shadow 2]

## 2.2 Das Panel

Dunkles, halbtransparentes Overlay ueber dem Spielfeld, das die Walzen durchscheinen laesst.
Oben links eine **Magenta-Pille** mit Blitzsymbol und dem Wort `Nolimit Bonus`, oben rechts
ein **weisser Kreis mit schwarzem X**. Die Optionen liegen als **Karten in einem Raster** —
in punk rocker eine waagerechte Reihe mit Chevron zum Blaettern, in mental, blood & shadow 2
und True Grit Redemption 2 ein **2x2-Raster**.

**Kartenaufbau, identisch ueber alle fuenf Titel:**
- **weisse Karte im Format eines abgerissenen Tickets** — die Kanten sind rau und
  perforiert gezeichnet, nie glatt geschnitten
- rechts an der Karte ein schmaler **Goldstreifen** als Kantenakzent, der die
  Sektionszugehoerigkeit markiert
- die Karte enthaelt fast vollflaechig das **Artwork des jeweiligen Features**: den
  Feature-Namen in der Hausschrift des Spiels, die Spannenangabe der Free Spins, und
  darunter die **Scatter-Symbole in genau der Anzahl, die diese Option kauft**
- der **Preis steht ausserhalb der Karte, mittig darunter**, in weissem Sans mit dem
  Waehrungsglyph des Spiels (bei Nolimit ein Kirschenpaar)

Das Artwork traegt die Staffelung: 3 Scatter im Bild = billigste Stufe, 5 Scatter =
teuerste. Keine Farbe und keine Zahl markiert die Stufe. [BEOBACHTET]

**Ausgewaehlter Zustand** — gemessen an blood & shadow 2 bei t≈24 s: die Karte wechselt von
weissem auf **dickes Gold-Doppelrahmen**, und der Preis wandert aus dem freien Text in eine
**rote Pille mit gelbem Rand und gelben Ziffern**. Zwei Aenderungen gleichzeitig, Rahmen und
Preisschild — dieselbe Loesung in punk rocker. [BEOBACHTET]

## 2.3 Gemessene Preise (Einsatz 1,00, Preise damit direkt = x Einsatz)

**Punk Rocker** — 2 Optionen, waagerechte Reihe
| Option | Preis |
|---|---|
| `ANARCHY FREE SPINS`, 8 Spins, 3 Bonus im Bild | **80x** |
| `CIVIL WAR FREE SPINS`, 8 Spins, 4 Bonus im Bild | **238x** |

**Mental** — 4 Optionen, 2x2
| Option | Preis |
|---|---|
| `Autopsy Freespins 8-11` | **80x** |
| `Lobotomy Freespins 9-…` | **230x** |
| `Mental Freespins 10-15` | **1000x** |
| Zufallsoption `?`, zeigt `50% Autopsy / 50% Mental` | **232x** |

**True Grit Redemption 2** — 4 Optionen, Sektion *Nolimit Bonus*
| Option | Preis |
|---|---|
| 3 BONUS | **66x** |
| 4 BONUS | **239x** |
| `REDEMPTION SPINS`, 5 BONUS | **669x** |
| `LUCKY DRAW`, `25% / 50% / 25%` zwischen Redemption Spins und Vengeance Spins | **260x** |

**Blood & Shadow 2** — Sektion *Nolimit Bonus* (Ausschnitt)
| Option | Preis |
|---|---|
| `10 REIGN OF TERROR SPINS` | **500x** |
| `40% 40% 20% LUCKY DRAW` | **240x** |

**Das Nolimit-Preismuster.** Drei benannte Stufen mit steilem Sprung — grob
**80 → 230 → 1000** bzw. **66 → 239 → 669**, also **Faktor ~3 je Stufe**, deutlich steiler
als Pragmatics Faktor 5 bei nur zwei Stufen, aber ueber mehr Stufen verteilt. Und wie bei
Vampy Party ist die **Zufallsoption absichtlich billiger als die Spitzenstufe** (232 gegen
1000, 260 gegen 669, 240 gegen 500) und steht trotzdem als **letzte** Karte im Raster.
[GEMESSEN]

## 2.4 Zweite Sektion: Nolimit Booster

True Grit Redemption 2 und Blood & Shadow 2 zeigen unter den Bonus-Karten eine **zweite
Pille** in derselben Magenta-Form, aber mit einem `)))`-Chevron-Glyph statt des Blitzes:
`Nolimit Booster`. Darunter dieselbe Kartenform, aber **ohne den Goldstreifen an der
Kante** — die Sektionszugehoerigkeit haengt an genau diesem einen Detail. [BEOBACHTET]

| Karte (True Grit Redemption 2) | Preis pro Drehung |
|---|---|
| `BONUS` | 1,50x |
| `GRITTY SPINS 5x` | 7,50x |
| `GRITTIER SPINS 20x` | 30x |
| `GRITTIEST SPINS 500x` | 1869x |

| Karte (Blood & Shadow 2) | Preis pro Drehung |
|---|---|
| `100% SPLIT WILD, 1 SPIN` | 66x |

Die grosse Zahl **auf** der Karte (5x, 20x, 500x, 100%) beschreibt die Wirkung, nicht den
Preis; der Preis steht wie ueberall darunter. [BEOBACHTET]

## 2.5 Der Bestaetigungs-Dialog — und der strukturelle Unterschied zu Pragmatic

Nach der Auswahl erscheint ein **flaches Magenta-Blatt ohne jede Ornamentik**: oben die
gewaehlte Feature-Karte verkleinert, darunter Flieszttext, eine Checkbox
`Nicht erneut anzeigen`, unten ein weiss umrandeter Knopf `AKTIVIEREN`. Der Text lautet
sinngemaess, dass die Gesamtkosten der aktivierten Funktion **bei jeder Drehung** vom
Guthaben abgezogen werden.

Das ist der entscheidende Unterschied: **Nolimit verkauft keinen Einmalkauf, sondern
schaltet einen Modus scharf.** Der gewaehlte Preis wird zum Einsatz pro Spin, der Spin-Knopf
bekommt einen **magentafarbenen Konturring** und darunter eine rote Pille mit dem neuen
Gesamtpreis (in punk rocker `238`), links unten steht `GESAMTKOSTEN 238`. Gekauft wird durch
**Druecken des normalen Spin-Knopfes**. [BEOBACHTET: punk rocker t≈25–40 s, True Grit
Redemption 2 t≈9–17 s, blood & shadow 2 t≈24–32 s]

Optisch heisst das: das Panel ist **App-UI, nicht Spielwelt** — flaches Magenta,
Systemschrift ohne Serifen, Standard-Checkbox, keine Textur, kein Rahmen. Das einzig
Thematische sind die Kartenbilder. Genau umgekehrt zu Pragmatic, wo der Dialograhmen ins
Thema gebaut ist und die Inhalte nuechtern bleiben.

---

# 3. COLORFUL PLAY / PAPERCLIP — graffiti ways, savage santa, wild storm, motor ways

Das vollstaendigste Kaufmenue im ganzen Korpus, und das einzige, das als **wiederverwendete
Komponente ueber mehrere Spiele** nachweisbar ist.

## 3.1 Wo der Knopf sitzt

- **graffiti ways** und **motor ways**: Blitz in einem Kreis unten rechts am Walzenrahmen
  (graffiti cyan, motor ways magenta).
- **wild storm**: **tau-umrandete Ovalplakette `BONUS`** unten links im Bildraum — wie bei
  Big Bass Splash ein Requisit statt eines UI-Knopfes.
- **savage santa**: kleine `BONUS`-Plakette unten links in der Leiste. [BEOBACHTET]

## 3.2 Das FEATURES-Panel

Dunkles, fast schwarzes abgerundetes Rechteck ueber dem Spielfeld. Kopfzeile `FEATURES` in
**Fettversalien in der Akzentfarbe des Spiels**, oben rechts ein X in einem abgerundeten
Quadrat derselben Akzentfarbe. Fusszeile mit `GUTHABEN` und `EINSATZ [− 1,00 +]`.
Alle Optionen liegen in **einer einzigen waagerechten Reihe**, alle Karten exakt gleich
gross.

**graffiti ways — 6 Optionen** (Einsatz $1.00, Panel bei t≈36 s und t≈150 s) [GEMESSEN]

| # | Name | Volatilitaet | Preis | Knopf |
|---|---|---|---|---|
| 1 | `EXTRA CHANCE` | **4 von 5** Blitzen | $3.00 = **3x** | blau `AKTIVIEREN` |
| 2 | `GRAFFITI SPIN` | 5 von 5 | $100.00 = **100x** | blau `AKTIVIEREN` |
| 3 | `MAX MODE` | 5 von 5 | $1,000.00 = **1000x** | blau `AKTIVIEREN` |
| 4 | `BONUS` | 5 von 5 | $100.00 = **100x** | **gruen `KAUFEN`** |
| 5 | `SUPER BONUS` | 5 von 5 | $500.00 = **500x** | gruen `KAUFEN` |
| 6 | `RANDOM BONUS` | 5 von 5 | $500.00 = **500x** | gruen `KAUFEN` |

Karte 5 und 6 kosten **denselben Preis** — der Zufallskauf ist hier nicht billiger als die
Spitzenstufe, sondern gleich teuer. Das ist der einzige Fall im Korpus, in dem der
Zufallskauf nicht unterboten wird. Er steht trotzdem an letzter Stelle. [GEMESSEN, im
hochaufgeloesten Ausschnitt beider Karten zweifelsfrei lesbar]

**savage santa — 4 Optionen** (Einsatz 1,00 $, Panel bei t≈72 s) [GEMESSEN]

| # | Name | Volatilitaet | Preis | Knopf |
|---|---|---|---|---|
| 1 | `EXTRA CHANCE` | **3 von 5** Blitzen | 2,00 $ = **2x** | **orange** `AKTIVIEREN` |
| 2 | `SAVAGE SPIN` | 5 von 5 | 50,00 $ = **50x** | orange `AKTIVIEREN` |
| 3 | `BONUS` | 5 von 5 | 100,00 $ = **100x** | **gruen `KAUFEN`** |
| 4 | `SUPER BONUS` | 5 von 5 | 300,00 $ = **300x** | gruen `KAUFEN` |

**wild storm — aus dem Regeltext** [GEMESSEN]

| Stufe | Preis | Anmerkung |
|---|---|---|
| `BONUS` | **100x** | garantiert eine bewegliche Tornado-Wild-Walze im ersten Spin |
| `SUPER BONUS` | **250x** | garantiert Tornado-Wild-Walze mit 8x Multiplikator |
| `HIDDEN BONUS` | **nicht kaufbar** | nur durch 5 Scatter erreichbar, 16x Multiplikator |

Die dritte Stufe ist ausdruecklich **vom Verkauf ausgenommen** und wird trotzdem in den
Regeln direkt neben den kaufbaren aufgefuehrt — der teuerste Effekt bleibt dem Zufall
vorbehalten. Dasselbe Muster steckt in graffiti ways in der sechsten Karte, die im
Kopfbild `HIDDEN` traegt. [GEMESSEN Text, BEOBACHTET Karte]

## 3.3 Kartenaufbau — die sauberste Vorlage im Korpus

Von oben nach unten:
1. **Artwork-Banner** randlos ueber die volle Kartenbreite, mit eigenem farbigem Hintergrund
   je Karte. Das Bild zeigt jeweils genau die Mechanik: `5X` + Bonusfigur, `2X-10X` +
   Symbolen, ein U-Bahnwagen fuer Max Mode, drei BONUS-Symbole, drei BONUS + Ring,
   `HIDDEN ?` ueber drei BONUS.
2. **Name** in schwarzen Fettversalien auf weiss.
3. **Volatilitaetsrating als fuenf Blitz-Glyphen**, in der Akzentfarbe gefuellt, ungenutzte
   grau (graffiti ways) bzw. schwarz (savage santa). Das ist der **einzige explizite,
   abgestufte Volatilitaetshinweis im ganzen Korpus**.
4. **Preis** in schwarzer Fettschrift, Waehrung ausgeschrieben.
5. **Knopf** ueber die volle Kartenbreite, abgerundet.

## 3.4 Zwei Farbschichten: eine spielspezifisch, eine systemweit

Der Vergleich graffiti ways gegen savage santa zeigt die Trennung sauber:

| Element | graffiti ways | savage santa | wechselt mit dem Spiel? |
|---|---|---|---|
| Kopfzeile `FEATURES`, X-Knopf, Beschriftungen `GUTHABEN`/`EINSATZ` | cyan | orange | **ja** |
| Blitze im Volatilitaetsrating | cyan | orange | **ja** |
| Knopf `AKTIVIEREN` | blau | orange | **ja** |
| Knopf `KAUFEN` | **gruen** | **gruen** | **nein** |
| Karte, Groesse, Rahmen, Typografie, Aufbau | identisch | identisch | **nein** |

**Die Kaufhandlung ist gruen und bleibt gruen, egal welches Spiel.** Alles andere wird
umgefaerbt. Das ist ein Bauplan, den man direkt uebernehmen kann: eine Panel-Komponente,
zwei Farbslots (Akzent des Spiels + festes Gruen fuer Kauf), pro Spiel nur Artwork, Namen,
Blitzzahlen und Preise austauschen. [GEMESSEN]

**Die Knopf-Farbe traegt die Bedeutung:** Akzentfarbe + `AKTIVIEREN` = laufender Modus, der
**pro Drehung** kostet; gruen + `KAUFEN` = Einmalkauf einer Runde. Das ist dieselbe
Trennung, die Nolimit ueber zwei Sektionen loest und Dog House Megaways ueber zwei
Randspalten-Knoepfe.

## 3.5 Detailansicht

Ein Klick auf eine Karte oeffnet **dieselbe Karte allein und vergroessert**, mit einem
zusaetzlichen Beschreibungsabsatz zwischen Blitzrating und Preis ("Jeder Spin garantiert,
dass das gesamte Spielfeld mit Wege-Multiplikatoren zwischen 2x und 10x gefuellt ist!").
Kein neues Layout, nur ein aufgeklappter Beschreibungs-Slot in derselben Komponente.
[BEOBACHTET graffiti ways t=48 s, savage santa t≈24 s — dort zeigt der Absatz "10 Freispiele
mit expandierenden Wild-Symbolen" unter der Karte `BONUS`, Preis 100,00 $, gruener Knopf]

---

# 4. RELAX GAMING — Hazakura Ways

In der Aufnahme (124 s, komplett durchgesehen) **kein Kaufmenue**. Stattdessen sitzt rechts
am Walzenrahmen auf halber Hoehe eine **Pille mit der Aufschrift `MEGA BET`**, die den
Fuellton wechselt, wenn sie aktiv ist (bernstein → blau). Sie ist als einziges Bedienelement
**am Rahmen befestigt** statt in der Leiste — ein Ante-Aequivalent, das optisch zum
Spielfeld gehoert und nicht zur Systemleiste. [BEOBACHTET]

---

# 5. Was daraus fuer eigene Kaufmenues folgt

**Anzahl der Optionen.** 1 (Pragmatic-Standard), 2 (Standard + Super, das haeufigste
Muster), 4 (Nolimit, Vampy Party, savage santa), 6 (graffiti ways). Es gibt im Korpus **kein
Menue mit drei gleichrangigen Einmalkauf-Optionen** — drei Eintraege gibt es nur, wenn einer
davon ein laufender Einsatzmodus ist (Dog House Megaways) oder wenn die dritte Stufe
ausdruecklich unverkaeuflich ist (wild storm).

**Preisleiter.**
- zwei Stufen: Faktor 5 (100x → 500x → 2500x)
- drei bis vier Stufen bei Nolimit: Faktor ~3 (80 → 230 → 1000)
- vier Stufen ueber Scatter-Anzahl: Faktor ~1,9 je Scatter (78 → 150 → 288)
- Einstieg liegt praktisch immer bei **100x**, ausser bei Nolimit (66–80x) und bei Boost-
  bzw. Ante-Optionen (2x–3x)

**Die Zufallsoption gehoert ans Ende der Reihe, nicht ans Ende der Preisleiter.** In fuenf
von fuenf Faellen steht sie als letzte Kachel. In vieren davon (Vampy Party 128 gegen 288,
Mental 232 gegen 1000, True Grit Redemption 2 260 gegen 669, Blood & Shadow 2 240 gegen
500) kostet sie **weniger als die Spitzenstufe**, in graffiti ways genau gleich viel
(500 gegen 500). Teurer als die Spitzenstufe ist sie nirgends.

**Wodurch sich Optionen unterscheiden duerfen** — im Korpus belegt, absteigend nach
Haeufigkeit:
1. **Artwork im Kartenbild, das die Mechanik zeigt** — alle vier Haeuser. Bei Nolimit und
   Colorful Play ist das der Hauptunterschied ueberhaupt.
2. Preis
3. Name bzw. Nummer
4. **Farbton der Kachel bei gleicher Saettigung und gleicher Helligkeit** — Sweet Bonanza
   311°→17°, Sugar Rush 24°→163°, Dog House 251°→270°→285°
5. Knopf-Farbe fuer Kauf gegen Modus (graffiti ways, savage santa)
6. ein Kantenakzent fuer die Sektionszugehoerigkeit (Nolimit Goldstreifen)
7. explizite Volatilitaetsanzeige — **nur** bei Colorful Play (fuenf Blitze) und Zeus
   (`SEHR HOHE VOLATILITAET` als Textzeile)

**Wird die teuerste Option hervorgehoben?** Nur bei **Zeus vs Hades** (Lichtausbruch,
Helligkeit +38 Punkte, Garantie-Schriftrolle, Volatilitaetszeile) und ansatzweise bei
**Sweet Bonanza** (waermere Zeile unten in derselben Karte). Bei Vampy Party, Mental, True
Grit Redemption 2, Blood & Shadow 2, graffiti ways und savage santa ist sie **nicht**
hervorgehoben — nur teurer. Wer hervorheben will, sollte es also **nicht** ueber Groesse
oder Rahmenstaerke tun, sondern ueber Helligkeit plus ein zusaetzliches Textelement.

**Drei Zustaende, drei verschiedene Rezepte** [alle GEMESSEN]:
| Zustand | H | S | V | Kontrast |
|---|---|---|---|---|
| Hintergrund abdunkeln (Scrim hinter dem Dialog) | bleibt | bleibt | **auf 23 %** | bleibt |
| Bedienelement sperren (Kauf bei aktivem Ante) | bleibt (±6°) | **auf 67 %** | **auf 76 %** | **auf 62 %** |
| Option ausgewaehlt (Nolimit) | Rahmen weiss → gold | — | — | Preis wandert in eine rote Pille mit gelbem Rand |

**Wo der Kaufknopf hingehoert.** Zwei belegte Loesungen, keine dritte:
- **ausserhalb des Walzenrahmens als Karte mit Preis** (Pragmatic) — der Preis ist immer
  sichtbar, das Spielfeld bleibt frei
- **als runder Knopf ohne Preis in der Bedienleiste** (Nolimit, Colorful Play) — dann muss
  das Panel den Preis liefern
Eine dritte Variante steckt in Big Bass Splash und wild storm: die Karte wird als
**Requisit in die Kulisse gehaengt** (Tau-Plakette an der Angelrute, Schild an der Scheune)
statt als UI-Element gezeichnet — dieselbe Funktion, aber sie stoert die Szene nicht.

---

## Anhang — verwendete Messframes

Alle im Arbeitsverzeichnis
`…\scratchpad\buy\`:
`zeu_menu.png` (2186x1238) · `vam_menu.png` (2188x1242) ·
`stp_anteON.png` / `stp_anteOFF.png` (2174x1254) · `swb_rail_f.png` (2194x1242) ·
`sug_rail_g.png` (ohne Dialog) / `sug_rail_f.png` (mit Dialog) · `dhm_spez.png` (2194x1226) ·
`graf_menu.png`, `graf_d48.png` · `sant_menu.png` · `ment_menu.png` ·
`tgr_panel.png` · `bs_menu.png` · `punk_25.png` · `bbs_0.png`
