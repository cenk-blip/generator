# Das Artstyle-System — vier Assets auf einen Schlag, die zusammenpassen

Arbeitsgrundlage fuer jedes neue Spiel. Ersetzt das Herumprobieren mit Stil-Adjektiven.

Quellen: `_evidence/nolimit-a.md`, `nolimit-b.md`, `hacksaw.md`, `pragmatic.md`, `modern.md`,
`kohaesion.md`, `kaufmenue-konvention.md`, `paperclip-motorways.md` — rund 40 Titel, alle Zahlen
dort nachrechenbar. Pipeline-Seite: `../ux/03-ai-asset-generation-findings.md`,
`../ux/04-frame-asset-recipe.md`, `../feel/10-background-layer-asset-spec.md`,
`../../tools/FrameSlice9.cs`.

Luma-Konvention durchgehend **BT.601, Studio-Range 16–235**: `#000000` = Y 16.0,
`#FFFFFF` = Y 235.0. `tools/probe.py` rechnet Vollbereich und ist mit diesen Zahlen **nicht**
vergleichbar. Saettigung als HSV-S, teils in Prozent, teils als 0–1 — steht jeweils dabei.

---

## 0. Die Kurzfassung — was das System behauptet

1. **Es gibt keinen Studio-Stil.** Valkyrie hat drei Medien in zwei Wochen veroeffentlicht
   (Hel's Domain 01.06., Red Strike 15.06.2026). Nolimit hat sieben Medien. Nach "dem Hacksaw-Look"
   zu fragen liefert nichts. Was man waehlt, ist eine **Familie** aus §1 — also ein imitiertes
   reales Verfahren.
2. **Kohaerenz ist nicht Aehnlichkeit.** In keinem einzigen gemessenen Titel sehen die vier Assets
   gleich aus. Sie teilen sechs Groessen (§2.1) und duerfen sich in allem anderen unterscheiden.
   Punk Rocker faehrt drei voellig unabhaengige Lichtmodelle nebeneinander, und es faellt nicht auf.
3. **Der Stil kommt aus dem Referenzbild, die Kohaerenz aus dem STYLE BLOCK, die Geometrie
   aus dem Post-Processing.** Drei getrennte Werkzeuge, drei getrennte Aufgaben. Wer Geometrie
   promptet, verbrennt Generierungen: die Randstaerke lag ueber sieben Versuche bei 16.4 % und
   bewegte sich um hoechstens 0.1 Prozentpunkte. `[GEMESSEN]`
4. **Der STYLE BLOCK ist in allen vier Prompts wortwoertlich identisch.** Er beschreibt Medium,
   Linie, Schattierung, Palette, Textur und Licht — und **nichts** ueber Aufbau oder Motiv.
   Der Aufbau steht in den ASSET-NOTIZEN, die pro Asset verschieden sind. Das ist die Trennung,
   an der die bisherigen Versuche gescheitert sind.
5. **Die Reihenfolge ist Teil des Rezepts.** Rahmen zuerst, dann Hintergrund, dann Kaufkarte,
   dann Logo. Begruendung in §2.5.

### Die drei Saetze, die man sich merken muss

> Stil per Adjektiv beschreiben liefert Generisches. Stil kommt ueber ein Referenzbild;
> im Prompt beschreibt man **Material und Aufbau, Position fuer Position**.

> "flat solid fills, no gradients" ergibt ein Kindermalbuch. Moderne Casual-Art ist
> **dicke Kontur UND satte Verlaufsschattierung** — beides, nicht entweder-oder.

> Verbote wirken schwach, **ausser** sie benennen ein konkretes Konkurrenzobjekt, das das Modell
> sonst zeichnet. "nicht flach" wirkt nicht. "keine Bretter, keine Planken, kein Holz" wirkt,
> weil das Modell genau Bretter zeichnen wollte. `[GEMESSEN]`

---

# TEIL 1 — DIE STIL-FAMILIEN

Zehn Familien. Zusammengefuehrt aus zwei unabhaengig erhobenen Taxonomien; was sich doppelte,
ist gestrichen (Zusammenfuehrungsprotokoll in §1.11).

## 1.0 Wie man die Familie waehlt

Die Familien sind **nicht** nach Thema getrennt, sondern nach der **Linienregel** — der einen
Entscheidung, die alles andere nach sich zieht. Zwei Familien mit derselben Linienregel waeren
eine Familie.

| # | Familie | Linienregel — die Silhouette wird getragen durch |
|---|---|---|
| 1 | **Tempelgold** | hellen Fasengrat: hellster Punkt der Form liegt **auf** dem Umriss |
| 2 | **Zuckerguss** | gar nichts — 3 px Antialiasing plus weichen Schlagschatten im Grundton |
| 3 | **Hofwaerme** | schwere neutrale Kontur, unten 2–3x so breit wie oben |
| 4 | **Werkstatt** | hellen weissen Keyline-Rand bzw. entsaettigten Chromwulst |
| 5 | **Gemalte Ferne** | gar nichts — gemalte Fassung um das Motiv plus 90–140 Y Grosswertabstand |
| 6 | **Pinselkante** | halbe Kontur: 3 px auf der Schattenseite, null auf der Lichtseite |
| 7 | **Strassendruck** | die schwarze Druckplatte selbst als Flaeche (oder weisse Stanzkante) |
| 8 | **Tusche** | geschlossene Tuschekontur gleichmaessiger Staerke, Farbe folgt dem Objekt |
| 9 | **Archiv** | gar nichts — weichen Tonwertabfall ueber ~0.4 % der Bildbreite |
| 10 | **Neonnacht** | farbiges Rimlight aus zwei gegenfarbigen Quellen |

**Themenindex** — vom Thema zur Familie:

| Thema | erste Wahl | zweite Wahl |
|---|---|---|
| Suessigkeiten, Obst, Aquarium, Spielzeug, Haustiere | 2 Zuckerguss | 3 Hofwaerme |
| Mythologie, Aegypten, Wikinger, Schatzkammer, Vault | 1 Tempelgold | 5 Gemalte Ferne |
| Bauernhof, Kueche, Comic-Heist, Piraten, Sport-Maskottchen | 3 Hofwaerme | 2 Zuckerguss |
| Motorsport, Technik, Robotik, Mining-Rigs, Arcade | 4 Werkstatt | 1 Tempelgold |
| Japan, Nordisches, Winter, Tiefsee, Berge, High-Fantasy | 5 Gemalte Ferne | 1 Tempelgold |
| Gangster, Gefaengnis, Boxen, Rockabilly, Superhelden | 6 Pinselkante | 8 Tusche |
| Graffiti, Punk, Skate, Bandenkrieg, Protest, Degen-Kultur | 7 Strassendruck | 3 Hofwaerme |
| 1930er Gangster, Zirkus, Slapstick, Vampire, Metal, Maerchen | 8 Tusche | 6 Pinselkante |
| Anstalt, Wildwest-Steckbrief, Noir, Archiv, Beerdigung | 9 Archiv | 6 Pinselkante |
| Hexenkueche, Cyberpunk, Nachtclub, Kristallhoehle, Krypto-Nacht | 10 Neonnacht | 1 Tempelgold |

**Der Auftrag des Kunden** — "nicht gezeichnet, aber cartoon-maessig cool smooth matchend" — ist
**Familie 3 Hofwaerme**, mit **2 Zuckerguss** als glatterer Nachbarschaft. Familie 3 ist die einzige,
die dicke Kontur und satten Verlauf gleichzeitig fuehrt; Familie 2 ist die Referenz fuer "smooth"
im woertlichen Sinn (Dork Unit).

### Aufbau eines Familieneintrags

Jeder Eintrag hat dieselben Felder. **STYLE BLOCK** geht wortwoertlich und unveraendert in alle
vier Prompts. **ASSET-NOTIZEN** sind vier verschiedene Saetze, je einer pro Prompt.

---

## 1.1 TEMPELGOLD — gerendertes Mineral und Metall in einer Fassung

**Imitiertes Medium.** Materialsimulation statt Zeichenverfahren: gegossenes Gold, geschliffener
Edelstein, gemeisselter Stein mit echter Fase, Emaille auf Metall, polierte Jade, roter Lack mit
Goldbeschlag. Jedes Symbol ist ein Gegenstand **in einer Fassung** — Sechskantplakette, Muenzscheibe,
Steinkachel, Medaillon. Der Hintergrund darf gemalt sein, die Vordergrundebene ist immer Material.

**Linie.** Keine gezeichnete. Der Umriss ist ein Fasengrat, und der Wert **steigt** zur Kante hin an.
`[GEMESSEN]` Gates of Olympus, Uebergang Feld → Symbol: Y 2.8 / 67.1 / 176.3 / 188.9 ueber 3 px,
danach faellt es nach innen wieder ab. Cygnus 4: Hell-Dunkel-Hell in 8 px, 163 Y-Stufen
(Schatten 53 → Ringscheitel 216 → Innenschatten 62 → Fuellung 143). Loki's Vault: 185 Y-Stufen
auf 2 px, tiefster Randwert `#270000` bei S = 100 %. Wenn ueberhaupt eine dunkle Kontur, dann im
Farbton der Fuellung und rund 20 Y unter dem dunkelsten Fuellton (Big Bamboo 2: Delta 21.1 gruen /
19.1 rot, Breite 0.15–0.22 % der Bildbreite). Y = 16 kommt nur als Kontaktschatten vor, nie als Kante.

**Schattierung.** Facettiert: harter Wertsprung **zwischen** den Flaechen, weicher Verlauf
**innerhalb**. Mittlere Nachbarschrittweite ueber einen Transekt: Gates 12.19 (27 Stufen > 12 Luma),
Starlight 9.30 (35), Zeus vs Hades 4.65 (18, weil wenige klare Fasen statt vieler Facetten).
Zum Vergleich Familie 2: 3.24–3.94. Emaille- und Jadefuellungen bleiben absichtlich flach
(Cygnus gruen: 16 Y-Stufen), damit Relief und Ring lesbar bleiben. Immer ein kleiner harter
Spiegelglanz plus ein harter Kontaktschatten (Gates: 3–4 px auf `#000000`, an den Auflagepunkten
Y bis 0, in der Symbolmitte nur bis Y 27).

**Palette.** Das Feld ist dunkel, gesaettigt, flach und **nie neutral**. `[GEMESSEN]`
`#2C1122` Y 27.8 S 0.60 · `#002349` Y 29.4 S 1.00 · `#101A58` Y 30.1 S 0.82 (std 0.000 ueber
40×40 px — der einzige mathematisch flache Wert des Korpus) · `#330A62` Y 32.4 S 0.90.
Darauf Gold `#F7E865` (221.6 / S 0.59) → `#E7C146` (190.0 / 0.70) → `#C88E36` (149.0 / 0.73) →
`#AD5C25` (110.0 / 0.79): **die Saettigung steigt, waehrend der Wert faellt, und der Farbton bleibt
stehen.** Gold ist die Ereignisfarbe — True Grit haelt den ganzen Basisbildschirm zwischen Y 32 und
Y 99, und nur Gold geht auf Y 184.
**Der uebertragbarste Kniff der Familie:** kollidieren Symbolfarbe und Feldfarbe, aendert man
nicht die Symbolfarbe, sondern legt einen Metallring dazwischen. Starlight-Stein gegen Feld nur
13 Grad Hue und 4 Luma auseinander (unlesbar), Goldring 176 Grad komplementaer und +99 Luma
(sofort lesbar). `[GEMESSEN]`

**Textur.** Nur Materialtextur, lokal: Steinkorn, Absplitterungen, Kratzer im Gold, Nietenkoepfe,
Schweissnaehte. Kein Korn, kein Raster, keine Rauschebene. Die Detailstaffelung laeuft ueber
Detaildichte, nicht ueber Material: Gates Himmel hf 0.49, Wolken 7.78, Tempel 13.01,
Rahmenschiene 15.43, Logo 14.59; Zeus-Olymp-Wolken 1.14 / 1.30 — die glattesten Hintergruende
des ganzen Korpus.

**Licht.** Drei Quellen, hart. (1) Schluessellicht steil von oben, leicht frontal, ueber **alle**
Objekte im gleichen Winkel; der Glanz springt in 1–2 px von Y 108 auf Y 219 — spiegelnd, nicht
diffus. (2) Ein seitlicher Aufheller, der **beide** Flanken anhebt (links 176–188, rechts 179–207);
eine einzelne Quelle koennte das nicht. (3) Szeneneigenlicht als Motiv im Bild: gluehender Boden
`#F6CE14` (S 0.989), Petroleumlaternen am Rahmen, Lava von unten (Zeus-Hades ist der einzige Titel
mit Unterlicht). Kontaktschatten hart und fast schwarz (`#070000`, Y 2).

**Beispieltitel.** Gates of Olympus 1000 (Pragmatic) · Hand of Anubis (Hacksaw) ·
Cygnus 4 (ELK) · Loki's Vault (Valkyrie) · Zeus vs Hades (Pragmatic).

**Themen.** Olymp und Mythologie, Aegypten, asiatische Tempel, Wikinger, Drachenhort, Kronjuwelen,
Aztekengold, Tresor- und Vault-Motive fuer Krypto. Wirkung: ein Treffer liest sich als Fund.
Traegt hohe Einsaetze und hohe Kaufpreise glaubhaft. Ungeeignet fuer Alltagshumor, Food, Street.

**Chroma-Key.** Gold/Warm dominiert → **Gruen `#00FF00`**. Bei blauem Feld und blauen Steinen
ebenfalls Gruen. Nie Magenta (frisst Lack, Rubine, Amethyst).

**STYLE BLOCK**

```
Rendered hard mineral and polished metal, not drawing and not brushwork. Every object is one
nameable substance: cast gold, cut gemstone, chiselled stone, enamel over metal. Surfaces are
faceted, flat planes meeting at hard edges about twelve luma apart with a smooth gradient inside
each plane. There is no drawn outline anywhere. An edge is a bevel crest: reading outward to
inward the value runs dark, rises to the brightest point of the whole shape exactly on the rim,
drops again, then settles into the body. Where a dark edge exists at all it is the body's own hue
with the value lowered by about twenty steps, saturated, never neutral and never near black. One
small hard specular per object and one hard near-black contact shadow directly beneath it. As a
surface darkens its saturation rises and its hue stays fixed. Texture appears only where the
substance itself has it: stone grit, chipped edges, scratches in the gold, rivet heads, weld
seams, nothing laid over the picture. One hard light from steeply above and slightly in front at
the same angle on every object, a bright edge on top and a shadow trough underneath, plus a side
fill that lifts both flanks equally.
```

**ASSET-NOTIZEN**

| Asset | Bauform |
|---|---|
| Rahmen | Steinportal oder Metallschiene mit derselben Fase und demselben Spiegelglanz; Gravur im Rahmen, nicht Ornament auf dem Rahmen |
| Hintergrund | gemalte Weichzeichner-Kulisse, kontrastarm, Hochfrequenz **unter 1.5** — er darf nicht mitspielen |
| Kaufkarte | aus dem **Rahmen**material geschnitten (6/6 Pragmatic-Titel), nie aus dem Symbolmaterial |
| Logo | dasselbe Gold, mit gesaettigter Keyline; einziges Asset mit echter mehrlagiger Kontur |

**Fallen.** Ein flaches, gesaettigtes Feld ist Pflicht — wer den Hintergrund bis unter die Symbole
durchlaufen laesst, verliert die Ebene, die die Kohaerenz traegt. Und: nie Neutralgrau als
Feldfarbe, fuenf von fuenf gemessenen Feldern sind bunt.

---

## 1.2 ZUCKERGUSS — Airbrush-Bonbon und glasiertes Spielzeugplastik

**Imitiertes Medium.** Gegossenes, lichtdurchlaessiges Material: Gelee, glasierter Zuckerguss,
Spritzguss-Kunststoff, Vinyl-Spielzeug, genaehte Lederpuppe in Chromfassung. Alles wirkt gegossen
und entformt, ueberall grosszuegige Rundungsradien, **keine einzige scharfe Ecke im ganzen Bild**.
Nachgeahmtes Subsurface Scattering: duenne Stellen (Ohren, Arme, Beine) leuchten heller als dicke.
`[GEMESSEN]`

**Linie.** Keine, in keinem der vier Assets. Dork Unit, Scanline quer durch die pinke 10:
33, 21, 48, 159, 183, 192, 187 — vom Walzenboden (Y 21–37) auf die volle Symbolfarbe (Y ~190) in
drei Pixel, ohne dunklen Rand, reines Antialiasing. Sugar Rush: Feld Y 174 → Koerper Y 130 in 3 px,
und der Koerper ist **dunkler** als das Feld. Getragen wird die Silhouette von (a) einem weichen
Multiply-Schlagschatten im Farbton des Feldes, ~14 px bei ~45 % Deckung, und (b) einem Randglanz,
weil das Material an der Kante aufleuchtet (`#F376EE`, Y 169). Sweet Bonanzas Apfelsaum sieht aus
wie eine Kontur, ist aber Schattierung: monotone Rampe ueber ~30 px (41.5, 38.5, 37.6, 37.6, 41.0,
42.0, 43.2, 44.2, 46.1, 49.5, 57.7 … 88.5), kein Plateau.
**Der Test, der beides trennt:** Plateau + Sprung = Strich; monotone Rampe ueber mehr als 20 px =
Licht. `[GEMESSEN]`

**Schattierung.** Weicher Volumenverlauf ohne Stufen. Mittlere Nachbarschrittweite: Sugar Rush 3.24
(nur 9 Stufen > 12 Luma), Sweet Bonanza 3.43 (9), Dog House 3.94 (19). Pro Koerperteil genau **ein**
kleines, scharf begrenztes Spiegel-Highlight, und zwar knapp ueber dem Grundton statt als Weisspunkt:
Dork Unit `#F9EC83` (Y 228) ueber `#FCD007` (Y 198), also 15 % darueber. Verlaufstiefe innerhalb
einer Flaeche **10–22 %, nicht 50 %**.

**Palette.** Zwei Kopplungen, unabhaengig an Rohr, Karte, Logo und Symbolen gemessen:
(1) **Je heller, desto weniger gesaettigt** — Puffer Stacks Rohr S 93.1 % bei Y 47.8 gegen S 41.5 %
bei Y 180.1; Karteninnenflaeche 85.6 % → 66.7 %; Logo 94.4 % → 48.6 %.
(2) **Der Farbton wird eingefroren**, waehrend S und V gegenlaeufig laufen: Sugar-Rush-Baer wandert
ueber fuenf Toene nur 11 Grad (H 293–304), Sweet-Bonanza-Apfel nur 4.4 Grad (352.8–357.2), waehrend
S von 0.07 auf 1.00 laeuft.
Das Feld ist **entweder** fast weiss (`#D9ECFE` Y 233.0 S 0.15 / `#FDF5FC` Y 249.2 S 0.03)
**oder** tief und satt (`#062271` Y 45.7 S 94.7) — nie dazwischen. Tiefster Ton eines Objekts ist
ein voll gesaettigter Dunkelton der Objektfarbe (`#550000`, Y 37.8, S 100 %), nie Neutralschwarz.

**Textur.** Keine. Der Extremwert der ganzen Sammlung: Puffer-Stacks-Hintergrund LapVar **2.2** bei
15 Y-Stufen Wertespanne ueber 180×130 px; Verhaeltnis Symbol zu Hintergrund **808 : 1**.
**Wer diesen Look will, darf kein Textur-, Korn-, Grunge- oder Rauschwort in den Prompt schreiben.**
Genau daran geht diese Familie kaputt. Einzige Ausnahme: gegenstaendlich begruendete Mikrostruktur
(Ledernarbung, Wabenmuster im Feld, Rasenhalme), nie eine Ebene ueber dem Bild.

**Licht.** Eine weiche Quelle von oben, leicht links (belegt durch den Schlagschatten, der bei jedem
Symbol nach unten rechts faellt). Dazu ein Durchlicht von hinten fuer die duennen Partien und im
Hintergrund ein weicher Lichtkegel, der die Bildmitte anhebt (Y 54.7 Mitte gegen 34–46 an den
Raendern). Kein hartes Licht, keine zweite Farbquelle. Der Kontaktschatten ist **kein** Schwarz,
sondern ein entsaettigter Multiply-Ton im Feldfarbton.

**Beispieltitel.** Sugar Rush 1000 (Pragmatic) · Dork Unit (Hacksaw) · Puffer Stacks (Titan Gaming) ·
Sweet Bonanza 1000 (Pragmatic) · Red Strike (Valkyrie).

**Themen.** Suessigkeiten und Obst, Tiere und Maskottchen, Spielzeug, Sport und Stadion, Aquarium,
Jahrmarkt, niedliche Meme-Coin-Maskottchen. Wirkung: harmlose Euphorie, breite Mobil-Zielgruppe.
Ungeeignet fuer Horror, Grit, Street, alles was Patina braucht.

**Chroma-Key.** Bei hellem Feld und bunten Symbolen: **Dunkelblau `#0A1482`** (Magenta frisst
Pink/Violett, das ist hier die haeufigste Symbolfarbe). Bei blauem Feld: **Gruen `#00FF00`**.

**STYLE BLOCK**

```
Cast translucent confection and glazed moulded plastic, airbrushed as smooth volume. Every form is
inflated and generously filleted; there is not one sharp corner anywhere. No outline of any kind:
a silhouette resolves across about three pixels of soft edge with no dark band inside it, and is
carried instead by a soft drop shadow in the ground's own hue at roughly forty-five percent
opacity, plus a bright rim where the thin material lights up along the edge. Thin parts glow
brighter than thick parts. Shading is one continuous airbrush gradient per body with neighbouring
steps about three luma apart, plus exactly one small sharply bounded specular per part sitting only
about fifteen percent above its local tone rather than at white. The gradient inside a single
surface spans ten to twenty percent, not half. Each object holds its hue inside a ten degree window
while saturation carries the whole range: pale and desaturated in the light, deep and fully
saturated in the core. The darkest tone in any object is a fully saturated deep version of that
object's own colour, never neutral. Surfaces are perfectly clean, with no grain, no speckle, no
paper and no scratches. One soft light from above and slightly in front, the same angle everywhere.
```

**ASSET-NOTIZEN**

| Asset | Bauform |
|---|---|
| Rahmen | rundes Rohr oder Chromwiege im selben Verlauf; Ecken als Kugeln, nie als Gehrung |
| Hintergrund | **eine** Farbrampe mit einem weichen Lichtkegel in der Mitte und ein paar Silhouetten — das billigste Asset des Pakets |
| Kaufkarte | Rohrrahmen, dessen Innenflaeche eine **Lichtpfuetze** ist: hell wo das Bild sitzt (Y 82), dunkel oben und unten (Y 36–51) — deshalb braucht weisser Text weder Kontur noch Schatten |
| Logo | einziges Asset mit reinem Weiss (bis 20 % seiner Pixel); senkrechter Verlauf, oben heller UND blasser, unten dunkler UND satter |

**Fallen.** Der Kontaktschatten darf nicht schwarz sein. Und: das Feld muss sich fuer eine Richtung
entscheiden (fast weiss **oder** tief satt) — ein mittelhelles Feld macht die Symbole unlesbar,
weil diese Familie keine Kontur hat, die einspringen koennte.

---

## 1.3 HOFWAERME — Cartoon-Casual: schwere Kontur UND satter Verlauf

**Das Register des Auftrags.** Die einzige Familie im Korpus, die beides gleichzeitig fuehrt.

**Imitiertes Medium.** Aufkleber-Cartoon der Supercell-Schule: runde, gegenstaendliche Koerper aus
verwittertem Holz, geflochtenem Seil, angeschlagener Emaille, Gummi, lackiertem Metall, Gemuese —
jeder mit geschlossener schwerer Kontur und darin satter Verlaufs- oder Bandschattierung.

**Linie.** Schwer, geschlossen, **neutral**, nahezu absolut schwarz — und ausschliesslich auf der
Symbolebene. `[GEMESSEN, Wild Storm]` Maske Y < 15 ueber das ganze Bild: 3.30 % aller Pixel, und
diese Pixel sitzen **nur** auf den Walzensymbolen, der Logo-Unterkante und der Plattform-UI —
**null** auf Scheune, Dach, Pfosten, Himmel, Heu, Zaun, Gras und **null auf der Bonus-Buy-Karte**.
Konturfarbe RGB 2–4 / 0–1 / 0–2, Y 1.5–2.3, Kanalspreizung 2.0–6.6.
Die Breite traegt das Licht: **oben 3–4 px, unten 6–10 px, Verhaeltnis 2.0–3.0** (Tomate 4 → 10,
Mais 3 → 6, Giesskanne 3 → 9), links und rechts dazwischen, Farbe auf allen vier Seiten identisch.
Zwei Invarianten ueber acht Titel: der **Rahmen** traegt in 8/8 nie eine Kontur, das **Logo** in
7/7 geprueften immer.

> **Das ist die Regel, die ein Bildmodell bei "cartoon" per Default verletzt.** Es legt die Kontur
> auf alles. Sie gehoert auf genau eine Ebene.

**Schattierung.** Unter der Kontur liegt ein voller Verlauf, kein Flat Fill. Zwei belegte Bauarten:
(a) weicher satter Verlauf (Wild Storm), (b) zwei bis drei flache Stufen mit **harter** Kante plus
separate weisse Glanzflecken — Graffiti Ways Ring: Licht `#FBE089` (Y 206.8) → Koerper `#D27903`
(Y 131.2) → Schatten `#917450` (Y 119.5), also **76 Y-Stufen mit harter Kante** zwischen Licht und
Koerper. Merkregel fuer Cel-Stufen: jede Schattenstufe liegt bei **rund 70 %** der vorigen
(RIP City Wuerfel 222.7 : 157.1 : 119.0 : 74.1 = 100 : 71 : 53 : 33). Dazu harte weisse Glanzflecken
auf der Oberkante und ein vierstrahliger Sternglanz auf glasigen Teilen. Dog House ergaenzt ein
breites horizontales Reflexband quer ueber die Mitte und einen kraeftigen Innenschatten im
Buchstabenloch (`#471654`, Y 43.9).

**Palette.** **Ein Schattenton pro Farbfamilie — und es gibt nur ein bis zwei Familien.**
`[GEMESSEN, Wild Storm ueber zehn Assets]` Hue 345–15 Grad, S 55–70, Y 27–40, geteilt von
Rahmen (62,21,22 / 48,24,17), Walzenfeld (69,28,21), **Bonus-Buy-Karte (34,25,15)**,
Symbolen (67,28,21 / 65,27,19 / 46,26,25), Hintergrund (66,23,23) und Gesamtszene (45,21,18).
Die Ausnahme hat System: Logo (13,23,68 — Hue 229 Grad, S 82) und Dachblech (24,27,67 — 224 Grad,
S 90) bilden die **kalte Zweitfamilie**. Fuellungen laufen voll gesaettigt (Gold bis S 98.6 %).
Das Feld darf zwischen Modi den Farbton komplett wechseln, ohne die Helligkeit anzutasten:
Dog House Tag `#591E1A` (H ~4 Grad, Y 47.2) gegen Nacht `#481555` (H ~288 Grad, Y 43.6) — das Feld
wird **umgefaerbt, nicht umgebaut**, damit dieselben Symbol-PNGs in beiden Modi lesen.

> **Was in keinem Titel vorkommt, ist ein eigener Dunkelton pro Asset.** Genau das produzieren vier
> getrennt erzeugte Generierungen. Das ist der Hauptgrund, warum die Assets des Kunden nicht
> zusammenpassen.

**Textur.** Keine Rauschebene. Struktur kommt aus dem Material — Holzmaserung, Seilgeflecht,
Farbtropfen, Rost — und aus dem **Materialzitat**, dem billigsten Kohaesionsmittel der Familie:
dasselbe geflochtene Seil fasst die Bonus-Buy-Karte ein, liegt als Lasche um die Zaunpfosten im
Hintergrund und als Schnuerung um die Startkarten (Hue 30 Grad zu 69.7 % auf der Karte, 0/30 Grad
zu 100 % am Zaun). Ein Material, drei Ebenen. Gemessenes Korn: hp_std **0.29** verlustfrei gegen
einen Codec-Boden von ~1.8 — also faktisch **kein** Pixelkorn.

**Licht.** Eine weiche Quelle von oben links. Die Lichtrichtung steckt nicht nur in den Glanzlichtern,
sondern in der **Konturbreite** selbst. Zwei Lichttoene, getrennt nach Material: auf Holz, Heu und
Organischem laeuft das hellste 3 % in warmes Creme bei Hue 56–62 Grad aus; reines Weiss ist Metall,
Gel und dem Logo vorbehalten. **Weissbudget gemessen:** Rahmen 0.00 %, Hintergrund 0.00 %,
Symbole 0.00–2.83 %, Logo 19.12 % (verlustfrei 43.44 %) — Faktor 7 bis 270.
Der zu vermeidende Bruch ist gemessen: Graffiti Ways gibt seinem Hintergrund ein eigenes, mit dem
Symbollicht nicht abgestimmtes Tageslicht, trennt weder ueber Wert (Feld Y 49.6 gegen Hintergrund
53–110) noch ueber Saettigung — und muss die Unschaerfe deshalb auf 200–275 : 1 aufdrehen, statt
auf 22 : 1 wie Motor Ways.

**Beispieltitel.** Wild Storm (Pay Lines — der einzige verlustfrei vorliegende Titel des Korpus,
deshalb der Referenztitel dieses Registers) · The Dog House Megaways 1000 (Pragmatic) ·
Graffiti Ways (Aggregator, mit dem dokumentierten Lichtbruch als Gegenbeispiel).

**Themen.** Bauernhof und Ernte, Hunde und Haustiere, Kueche und Food, Comic-Heist, Handwerk und
Werkstatt, Jahrmarkt, Sport-Maskottchen, freundliche Piraten und Cowboys, Street mit Augenzwinkern.
Wirkung: Sympathie bei voller Lesbarkeit auf dem Handy. Niedrigste Einstiegshuerde aller Familien.

**Chroma-Key.** Warme Palette (Holz, Heu, Gemuese, Haut) → **Gruen `#00FF00`**.
Wenn Blattwerk oder gruene Symbole dominieren → **Dunkelblau `#0A1482`**.

**STYLE BLOCK**

```
Sticker cartoon built from real materials: weathered carved wood, braided rope, chipped enamel,
rubber, painted metal, ripe vegetable skin, every body generously rounded. It carries a heavy
closed keyline and full gradient shading at the same time, both, never one without the other. The
keyline is solid near-black and it is asymmetric so that it carries the light: thin along the top
contour and two to three times as thick along the bottom contour, with the sides in between, and
exactly the same colour on all four sides. Inside the keyline lies a saturated gradient, or two to
three flat colour steps with a hard edge between them about seventy-five luma apart, plus separate
hard-edged white glints along the upper edge and a four-point star glint on anything glassy. Every
shaded plane and every cast shadow in the picture resolves to one single warm shadow tone; at most
one cold second family exists, reserved for sky-lit metal. Highlights on wood and organic material
run into warm cream, and pure white appears only on metal, glass and lettering. No grain, no noise,
no halftone and no dirt: the only texture is drawn, such as a paint drip built as a shape with the
same keyline around it. One soft light from ten o'clock, every drop shadow pointing to four o'clock.
```

**ASSET-NOTIZEN**

| Asset | Bauform |
|---|---|
| Rahmen | eine **physische Struktur aus der Welt** (Scheunenwand, U-Bahn-Wagen, Ziegelfassade, Kistenlatten) — **ohne jede Kontur**, nichts darin dunkler als Y 29 |
| Hintergrund | dieselbe Welt in Weitwinkel, **ohne Kontur**, Lichtrichtung identisch, nichts unter Y 29 |
| Kaufkarte | begrenzt durch ein Material, das vom Rahmen geborgt ist (Seilschlaufe, Holzplanke, Emailleschild) — **ohne Kontur** |
| Logo | fast schwarze Aussenkontur **plus** ein farbiges Innenband; einziges Asset mit reinem Weiss |

**Fallen.** (1) Die Kontur wandert auf Rahmen und Hintergrund, wenn man sie nicht ausdruecklich
auf die Symbolebene bindet. (2) "flat colours" kippt sofort ins Malbuch — der Verlauf muss im
Prompt stehen. (3) Vier getrennte Generierungen erzeugen vier verschiedene Schattentoene; der
Farbvertrag aus §2.1 ist bei dieser Familie der wichtigste Einzelposten.

---

## 1.4 WERKSTATT — reduzierter Flachvektor mit hellem Rand

**Imitiertes Medium.** Produkt- statt Bildlook: mattes Spritzgussplastik fuer die Symbole,
airgebrushtes Aluminium fuer den Rahmen, facettierter Flachton fuer den Hintergrund — oder
genaehtes Leder in Chromfassung. Drei Verfahren duerfen nebeneinander stehen, solange die
Formensprache (alles verrundet, keine spitze Ecke) und die Farbdisziplin durchgehalten werden.
Diese Familie erreicht Wertigkeit durch **Weglassen**: weniger Farben, weniger Detail, weicherer
Verlauf, fast leerer Hintergrund, duenner Rahmen.

**Linie.** Keine dunkle. `[GEMESSEN]` Motor Ways Symbol A, Querschnitt y = 220: Zellenhintergrund
`#282828` (Y 50.4, 10 px) → **weisser Keyline `#FDFFFF` (Y 234.5, 5 px, mit Kanten 7 px)** →
Fuellung `#FA4538` → `#FC4A31` (Y 120.5 → 123.1 ueber 98 px, also 2.6 Y-Stufen Schwankung) →
Keyline rechts `#FFFFFF` 6 px → Schlagschattenkante `#0A0A0A` 1 px. Das sind 0.3 % der Bildbreite,
**hell auf dunkel**. Red Strike macht dasselbe mit einem neutralen Chromwulst: Feld Y 34 →
Scheitel `#EFFFFF` Y 230.9 in 3 px = 197 Y-Stufen, und der Wulst hat **S 6.3 %** zwischen einem
Feld bei S 88–100 % und einer Fuellung bei S 84–95 % — getrennt wird ueber **Entsaettigung**,
nicht ueber Verdunklung. Reines Schwarz kommt vor, aber nie als Kante: nur als Schlagschatten und
als UI-Fliesstext. Der Rahmen hat gar keine Linie (Querschnitt stufenlos 161.7 → 150.9 → 140.8 →
135.4, Glanzstreifen 199.8 → 218.7 → 220.4 ueber 3 px, dann 195.5 → … → 43.5). Nur die Typografie
traegt eine Kontur: Logo aussen weiss ~7 px, innen dunkel ~9 px bei Y 37.2–38.9.

**Schattierung.** Zwei Tonwerte pro Symbol, matt, ohne Speculars: die Fuellung schwankt ueber
98 px um ganze 2.6 Y-Stufen, darueber liegt **eine** separat gezeichnete hartkantige Schattenflaeche
plus ein bis zwei winzige abgerundet-rechteckige Glanzflecken. Der Rahmen ist die Ausnahme und
bekommt den vollen Airbrush-Verlauf: Y 43.5 bis 220.4 ueber 125 px (177 Stufen). Das Logo ist
facettiert (diskrete Plateaus bei Y 188.5 / 198.8 / 199.7, Spruenge um ~11 Stufen).

**Palette.** Hoechstens **fuenf** Farben, alle im selben Saettigungs- und Helligkeitsband — und
der Hintergrund praktisch farblos: Wand `#8B8B8B` bei **S 0.0 %**, alle Median-Cut-Toene des oberen
Hintergrunds unter 1 % Saettigung (`#C5C4C4`, `#898787`, `#A6A6A7`, `#D3D3D3`, `#DEDEDF`, `#B3B2B3`).
Farbe existiert an genau **zwei** Stellen im ganzen Bild: in den Symbolen (`#FC4733`, S 79.8 %)
und auf dem Kaufknopf (`#39DBF9`, S 77.1 %). Weitere Anker: Alu-Koerper `#A3A2A5` (Y 155.7),
Glanzkante `#EEEEEE` (220.4), Kernschatten `#202020` (43.5), Zellenfeld `#282828` (50.4),
Logokontur `#1A1A1A` (38.3) auf Logoflaeche `#D6D5DA` (S 2.3 %).
**Wichtige Korrektur an einer alten Regel:** bei neutralem Objekt ist auch die Kontur neutral.
Der Fehler war nie "neutral", der Fehler war **Y = 16**.

**Textur.** Fast keine, aber nicht ganz: ein feines gleichmaessiges Rauschen auf der Symbolfuellung
(numerisch die 2.6-Y-Streuung ueber 98 px flache Flaeche), eine schwache Buerstenrichtung im
Aluminium. Kein Papier, kein Raster, kein Halbton, kein Grunge.

**Licht.** Eine kleine, harte Quelle von oben, leicht links: Glanzstreifen 3 px bei Y ~220 auf der
oberen/linken Flanke, Kernschatten Y ~43 unten, Symbolschlagschatten nach unten rechts in `#000000`.
Die Haerte (Sprung auf 220 innerhalb von 3 px) beschreibt einen Werkstattstrahler, kein weiches
Fenster. Der Hintergrund ist schattenlos flach beleuchtet und zusaetzlich weichgezeichnet
(LapVar 113.9 gegen 2494.0 = **22 : 1**), waehrend die Symbole scharf sind. Bei Gewinnen wird das
gesamte Brett **abgedunkelt** und die Zahl schwebt darueber — keine Partikel, keine Strahlen:
Aufmerksamkeit durch Wegnehmen von Licht.

**Beispieltitel.** Motor Ways (Paperclip) · Red Strike (Valkyrie) · Cygnus 4 (ELK, fuer die
Fassung pro Symbol statt Rahmen ums Gitter).

**Themen.** Motorsport und Werkstatt, Fussball und Sport, Technik und Robotik, Arcade,
Krypto-Hardware und Mining-Rigs, minimalistische Fruechte, Space-Clean. Wirkung: Kontrolle und
Sauberkeit; teuer wirkt es, weil nichts ueberfluessig ist. Spricht ein Publikum an, das Laerm und
Ornament als billig liest — die Gegenrichtung zu "mehr Detail = hochwertiger".

**Chroma-Key.** Graustufen-Hintergrund → jede gesaettigte Farbe funktioniert;
**Gruen `#00FF00`**, ausser die Signalfarbe ist gruen, dann **Magenta `#F60BF3`** (hier
ausnahmsweise unbedenklich, weil es keine roten oder pinken Motive gibt).

**STYLE BLOCK**

```
A product photograph rather than an illustration: matte injection-moulded plastic, brushed
anodised aluminium, faceted flat planes. Every corner is generously rounded and there is no sharp
corner anywhere. There is no dark outline. A free-standing shape is bounded by a thin bright
almost-white keyline of constant width sitting on a much darker ground, with a single dark shadow
edge on its lower side; a metal shape is bounded instead by a neutral desaturated chrome bead far
brighter than both the ground and the fill it separates. Pure black exists only as a cast shadow,
never as an edge. Shading is two tones per object: one nearly flat body tone varying by less than
three luma across the whole fill, plus one separately drawn hard-edged shadow plane and one or two
tiny rounded rectangular glints, matte, with no glossy speculars. Metal rails are the exception and
carry a full stepless cylinder gradient with a narrow specular strip on the upper left flank and a
core shadow below. At most five colours in the whole picture, all in the same saturation and value
band, and everything that is not a subject is a colourless grey study under one percent saturation.
Almost no texture: a faint even micro-grain on the fills and a brushed direction in the metal,
nothing else. One small hard light from above and slightly left.
```

**ASSET-NOTIZEN**

| Asset | Bauform |
|---|---|
| Rahmen | duenne Alu-Schiene mit Zylinderverlauf, runden Schraubenaugen an den Ecken und Querbolzen an den Seiten — **kein Ornament** |
| Hintergrund | facettierte Flachflaechen mit harten Kanten dazwischen, Low-Poly-Papierschnitt, leicht unscharf, unter 1 % Saettigung |
| Kaufkarte | neutrale weisse App-UI: flache weisse Karte, schwarze Grotesk, **ein** flacher Balken ueber die volle Breite; der Stil lebt nur im Vorschaubild oben auf der Karte |
| Logo | **frei auf dem Hintergrund**, nicht auf dem Rahmen, damit die Rahmensilhouette ungebrochen bleibt; facettierte Graustufen, weisser Aussenhalo ~7 px, dunkle Innenkeyline bei Y 38, zwei bis drei Buchstaben durch Themenobjekte ersetzt |

**Fallen.** Diese Familie kippt, sobald Farbe in den Hintergrund kommt. Der graue Hintergrund ist
kein Sparzwang, er ist das Mittel — er macht die zwei gesaettigten Stellen zu Ereignissen.

---

## 1.5 GEMALTE FERNE — weiche Malerei und Matte Painting

**Imitiertes Medium.** Digitale Oel- bzw. Gouachemalerei mit weich geblendeten Kanten, sichtbaren
breiten Pinselbahnen in Himmel, Rauch und Schnee, Tiefenunschaerfe statt Detailverzicht. Jedes
Bildelement ist ein benanntes Material: Zedernholz, Hanfstoff, lackierte Ruestung, Blattgold,
poliertes Eisen, Reispapier.
**Rahmen und Hintergrund sind EIN Bild, nicht zwei Assets:** der Rahmen ist die Architektur, in der
der Hintergrund steht.

**Linie.** Keine, nirgends — weder um Figuren noch um Tafeln noch um Buchstaben. `[GEMESSEN]`
Hazakura: der dunkelste Punkt einer ganzen Holzmuenze ist ein tiefes Gruen `#015837` (Y 66.0), der
Holzrand kommt nie unter **Y 108** — also 70 Y-Stufen ueber dem Pragmatic-Boden von 38. Bushido:
getrennt wird ausschliesslich ueber Tonwert und Kantenschaerfe; ein geschnitzter Goldbuchstabe
laeuft Tafelholz `#89543A`–`#99644A` (Y 97–113) → Schnittfuge `#24120B` (Y 23) → vergoldete
Flaeche `#AE834B`–`#A67543` (Y 126–137), Amplitude 114 Y.
Die Silhouette traegt statt eines Strichs eine **gemalte Fassung**: jedes hohe Symbol sitzt in einem
eigenen gemalten Rahmen (Maeanderecken, Holztafel, Lacktafel), dazu ein weicher Schlagschatten nach
unten rechts und ein **Grosswertabstand von 90–140 Y-Stufen** zwischen Spielfeld und Umfeld
(Hazakura Rollenfeld Y 199–209 gegen Umfeld Y 62–115). Eine Kontur gibt es nur an der **Typografie**,
und dort bei Y 38.0 im Tiefton des Holzes darunter (`#221907`), nie neutral.

**Schattierung.** Kontinuierlicher gemalter Verlauf ohne jede Stufe, voller Tonwertumfang im Objekt.
`[GEMESSEN]` Bushidos Figuren nutzen 1–255 gegen ein Band von nur 83–90 Y bei einem Siebdrucktitel;
der Nachthimmel laeuft Luma 0–96 bei einer Hochfrequenz-p95 von **1**, also ein absolut sauberer
Verlauf. Eine Holzmuenze traegt ~33 Y-Stufen allein im Holz, mit Lichtkante `#FCA371` (Y 173.9) und
Koerperton `#D57D44` (Y 140.4). Keine Cel-Kanten, keine harten Terminatoren, keine Speculars auf
matten Oberflaechen.

**Palette.** Zwei Farbfamilien auf einer **Kalt-Warm-Achse**, hart getrennt: alles Kuenstliche und
Nahe warm bei **16–38 Grad**, Himmel und Stoff kalt bei **213–219 Grad**, beides bei 53–77 %
Saettigung (dieselbe Achse funktioniert auch bei 5–25 %, siehe Tombstone). Anker: Himmel `#254163`
(Y 61–64), Nobori-Banner `#1C2D4C` (Y 43–45), Feuerschein `#D87D60` (Y 141–149), Rahmenpfosten
`#512617` (Y 54.4), Holztafel `#84562A` (Y 95–97), Goldbuchstabe `#AE834B`, Reispapier `#E6D5A9`–
`#EFE2B9` (Y 199–209).
**Der Rahmen ist die Modus-Invariante:** Bushido Basis Y-Mittel 54.4 / Sat p90 76 % gegen
Shogun-Spins 54.3 / 77 % — **0.1 Y Unterschied**, waehrend Himmel (213 → 344 Grad) und Banner
(219 → 3 Grad) komplett umgefaerbt werden. `[GEMESSEN]`

**Textur.** Sichtbare Pinselstruktur und sonst nichts. Hintergrund-Hochfrequenz 0.32–0.34 Y
(Median 0, p95 = 1) gegen gemalte Holzmaserung 4.51 Y — deutlich, aber weich, keine Photo-Textur.
Die Tiefe kommt komplett aus **Unschaerfe und Luftperspektive**, nicht aus Texturverlust.
Kein Korn, kein Papier, kein Raster.

**Licht.** Zwei gegenlaeufige Quellen, beide gemalt: eine kalte Ambient-Quelle (Daemmerungs- oder
Mondhimmel, 211–219 Grad) plus eine warme, tiefstehende Feuer- oder Laternenquelle hinten
(`#D87D60`, Y 141). Die Tafeln und Muenzen sind konsistent von vorne oben beleuchtet — Lichtkante
oben links, Schnittfuge unten rechts, Schlagschatten nach unten rechts. Zustandswechsel laufen ueber
**Abdunkeln statt Farbwechsel**: nicht gewinnende Kacheln fallen auf Y 60–90, gewinnende bleiben auf
voller Helligkeit.

**Beispieltitel.** Bushido Ways xNudge (Nolimit) · Hazakura Ways (Relax) · Stormforged (Hacksaw) ·
Beast Below (Hacksaw) · True Grit Redemption 2 (Nolimit).

**Themen.** Japan und Samurai, Kirschbluete, nordische Wildnis und Winter, Ozean und Tiefsee, Berge,
Jahreszeiten, ruhige High-Fantasy, gemalter Wilder Westen. Wirkung: Andacht und Immersion — das
Spiel wirkt wie ein Ort, nicht wie ein Automat. Traegt lange Sessions; die schwaechste Wahl fuer
laute Werbeclips.

**Chroma-Key.** Kalt-warme Malerei mit viel Blau → **Gruen `#00FF00`**.
Bei Wald-, Bambus- oder Reisfeldthemen → **Dunkelblau `#0A1482`**.

**STYLE BLOCK**

```
Digital oil and gouache painting with softly blended edges, broad visible brush lanes in sky, smoke
and snow, and depth carried by focus falloff rather than by dropping detail. Every element is a
named material: cedar wood, hemp cloth, lacquered armour, gold leaf, polished iron, rice paper, wet
stone. There is no outline anywhere, on anything. The darkest tone inside an object is its own deep
local colour and it stays far above black; a wooden edge never falls into shadow black. What
carries a silhouette instead is a painted mount around each pictorial element, a wooden tablet or a
lacquered panel with ornamented corners, plus a soft drop shadow down and to the right, and a large
value gap between the near plane and the world behind it. Shading is continuous with no steps and
no hard terminators, using the full tonal range inside a single object, smooth enough that the sky
carries no high-frequency detail at all. Matte surfaces take no specular. Colour runs on one
cold-warm axis and nothing else: everything man-made and near stays warm between sixteen and
thirty-eight degrees, sky and cloth stay cold between two hundred thirteen and two hundred
nineteen, both at fifty-five to seventy-seven percent saturation. Texture is visible brushwork and
nothing else, no grain, no paper, no halftone. Two opposed lights: a cold ambient sky, and one warm
low fire or lantern standing inside the scene itself.
```

**ASSET-NOTIZEN**

| Asset | Bauform |
|---|---|
| Rahmen | die **Architektur**, in der der Hintergrund steht (Gebaeude, Torii, Steintor, Geruest) — mit demselben Pinsel im selben Licht gemalt, nicht als Objekt darueber gelegt |
| Hintergrund | derselbe Ort weiter hinten; Tiefe ueber Unschaerfe und Luftperspektive, Himmel absolut glatt |
| Kaufkarte | ein Objekt, das **in der Szene haengt**: Holzschild an einem Balken, Papierrolle, Nobori-Banner — kein Rechteck mit Verlauf |
| Logo | Materialprobe der Weltpalette: ein Wort in kaltem Stahl ueber einem Wort in warmem Gold, also genau die Achse des Spiels; Kontur nur an der Schrift, im Tiefton des Materials darunter |

**Fallen.** Diese Familie vertraegt keine Kontur — kommt eine hinein, kippt sie sofort nach
Familie 8. Und der Rahmen darf sich zwischen Basis und Bonus **nicht** aendern; nur Himmel und
Stoff werden umgefaerbt.

---

## 1.6 PINSELKANTE — hartkantige Pinselmalerei (Comic-Painting)

**Imitiertes Medium.** Digital gemalte Karikatur- und Comic-Illustration mit **sichtbaren eckigen
Pinselfacetten**. Wange, Stirn und Nasenruecken bestehen aus flaechigen, gegeneinander abgesetzten
Tonflaechen statt aus Verblendungen. Gegenstaende ebenso gemalt, mit gezeichneter Binnenlinie.
Der Gegenpol zu Familie 5 bei identischem Werkzeug — die Unterscheidung ist die **Kantenbehandlung**,
nicht das Medium.

**Linie.** Kurz, dunkel und in die Objektfarbe getaucht — kein umlaufender gleichmaessiger Strich.
`[GEMESSEN]` San Quentin: auf der Schattenseite 3 px, Konturkern `#141411` (Y 32.9), erreicht ueber
den tiefsten Hautton `#500D00`; auf der **Lichtseite gar keine Kontur** — dieselbe Silhouette springt
in 2 px direkt von der Symbolplatte `#004038` (Y 53.7) in die Lichtseite der Haut `#F0BCAD` (Y 189.3).
Die Kontur liegt nur dort, wo ohnehin Schatten ist. Wo sie umlaufend gefuehrt wird, ist sie
chromatisch: Hel's Domain `#492000` / `#491700` / `#4E2400`, Y 46.3–54.2, durchgehend **S 100 %**.
The Soapranos hat gar keine, nur ein 1 px Trennhaar `#00040A` (Y 19.0, S 100 %). True Grits Figuren:
`#191413`–`#1A191C` (Y 19–26), Hue 10–13 Grad bei S 24 %, nur an Silhouettenkanten, nie um
Binnendetails.

**Schattierung.** **Sprung, Plateau, Sprung** statt monotoner Rampe — und die Rueckkehr nach oben
ist der Beweis. `[GEMESSEN]` San Quentin ueber ein Gesicht bei y = 825: `#F0BCAD` (189.3) →
`#D04024` (105.2) → `#B54125` (98.9) → `#D65A47` (123.3) → `#92240C` (72.8). Soapranos: 3–5 harte
Tonstufen je Material, Wertumfang eines Portraits `#151A2D` (Y 38.9) bis `#B49D96` (Y 156.1).
Die Symbolplatte selbst ist nicht flach, sondern zum Rand hin abgedunkelt: `#004140` (Y 55.0) auf
`#00090C` (Y 21.7) ueber 17 px, also **minus 33 Y Innenschatten an der Kachelkante**.

**Palette.** Breites Farbrad statt Ein-Ton-Filter. `[GEMESSEN]` San Quentin: staerkste Hue-Klasse
nur 12.7 % aller Pixel, Top-8 zusammen 46.4 % (zum Vergleich Mental: Top-4 bereits 71.4 %);
Blau (220 Grad), Magenta (300) und Rot (0) gleichzeitig praesent, achromatisch 27.4 %, mittlere
Saettigung der chromatischen Pixel 0.557.
**Die Ebenentrennung laeuft ueber Saettigung und darf bei der Helligkeit gegenlaeufig sein:**
Hof-Hintergrund median_sat 0.207 bei Y 115.0, Walzenbereich 0.559 bei Y 71.0 — Verhaeltnis 2.7 : 1,
und der Hintergrund ist **heller** als die Walzen. Soapranos: Zellen bunt (S 58–91 %), die Figuren
darin entsaettigt (S 17–41 %), Gitter Y-Median 50.4 gegen Hintergrund 141.4 = 91 Y-Stufen.

**Textur.** Die Zeichnung selbst ist praktisch rauschfrei — kein Korn, kein Papier, keine
Halbtonpunkte. **Der Schmutz sitzt in den Platten, nicht im Strich:** jede Symbolplatte traegt ihre
eigene Materialtextur (helle gerade Kratzspuren wie auf lackiertem Metall, feine horizontale
Stofflinien, ein gestanztes Sternenmuster in leicht dunklerem Rot, Ziegelfugen). Der Hintergrund
wird unscharf gehalten: Soapranos LapVar Gitter 3802.2 gegen Waschsalon 996.6 und Tuer 546.2 =
3.8 : 1 und 7.0 : 1.

**Licht.** Ein hartes Hauptlicht von vorne plus ein **kaltes Trennlicht als Freistellhilfe**.
`[GEMESSEN]` San Quentin: linke Gesichtshaelfte `#F0BCAD` (Y 189.3) gegen rechte `#92240C` (Y 72.8)
— Faktor 2.6 quer ueber ein Gesicht; dazu ein ~6 px breiter hellblauer Saum `#78A3D7` (Y 150.0)
gegen den Plattenwert `#202D42` (Y 52.9) auf **allen** Metall- und Kunststoffobjekten. Das ist kein
Materialglanz, sondern eine Freistellhilfe, die die Objekte ohne schwarze Outline lesbar macht.
Soapranos ersetzt es durch zweifarbiges Neon: Magenta/Rosa von links (Median Y 141.4, S 41 %),
Cyan/Blau von rechts (`#0A2867`, S 90.3 %) — jedes Portrait traegt **beide** Kantenlichter.
Symbole und Hintergrund teilen sich sonst **kein** Licht, und das ist Absicht.

**Beispieltitel.** San Quentin xWays (Nolimit) · The Soapranos (Peter & Sons) ·
True Grit Redemption 2, Figurenebene (Nolimit).

**Themen.** Gangster und Gefaengnis, Rockabilly und Bar, Waschsalon-Komik mit Kante,
Wildwest-Figuren, Superhelden, Boxen und Kampfsport. Ueberall, wo Charakterkoepfe tragen.

**Chroma-Key.** Breites Farbrad → **Gruen `#00FF00`**, ausser die Szene ist gruen-dominant.
Bei Hauttoenen nie Magenta.

**STYLE BLOCK**

```
Hard-edged digital brush painting, caricature comic illustration. Faces and objects are modelled in
visible angular brush facets: cheek, brow and nose bridge are flat tonal planes set against one
another and never blended. Shading goes step, plateau, step, and it may return upward, so that
across a single face the value can run bright, dark, darker, bright again, dark. Three to five hard
tonal steps per material, spanning about a hundred and twenty luma inside one figure. The contour
is short, dark and dipped into the object's own colour: about three pixels wide on the shadow side,
reached through the deepest local tone, and completely absent on the lit side, where the silhouette
jumps straight from the ground into the highlight. Where a contour does run all the way round it
stays fully saturated and well above black. Colour uses a wide wheel rather than a single filter,
with blue, magenta and red present at once and no single hue owning more than an eighth of the
picture. Separation runs on saturation rather than on value, at about five to two, and the far
plane is allowed to be the brighter of the two. The painting itself is free of grain, paper and
halftone; the dirt sits in the panels behind the subjects, each panel carrying its own material
texture and darkening toward its own edge. One hard light from the front giving a factor of two and
a half across a face, plus a narrow cold rim on all metal and plastic edges that works as a cut-out
aid rather than as gloss.
```

**ASSET-NOTIZEN**

| Asset | Bauform |
|---|---|
| Rahmen | echte abgekantete Stahlschiene mit Nieten, aufgebaut als vier Baender dunkel-hell-dunkel-hell (4-7-9-5 px), Aussenschatten `#181421`, Oberkante-Glanz `#98C2DF`, Koerper `#030C11`, Innenkante-Glanz `#E1F8F3` |
| Hintergrund | derselbe Pinsel, aber breiter und flauer angelegt, deutlich geringere Detaildichte, **eigenes Licht** — er darf heller sein als das Spielfeld |
| Kaufkarte | flacher Traeger mit **Kunstfenster**: Miniatur-Walzenausschnitt oder gemalte Figur in derselben Malweise, plus separate Preis-Pille |
| Logo | zweigeteilt aus zwei Materialien (Chromschrift plus Serifen-Versalien auf ausgefranstem Banner) und **im Hintergrund haengend** als Wandschild, mit dessen Perspektive und Verschmutzung — kein Overlay |

**Fallen.** Wer hier weich verblendet, landet in Familie 5. Die Facetten muessen ausdruecklich
im Prompt stehen, sonst glaettet das Modell.

---

## 1.7 STRASSENDRUCK — Siebdruck, Riso, Halbton, Schablone

**Imitiertes Medium.** Die Drucktechnik selbst ist das Bildmedium: Siebdruck auf zwei Farben mit
sichtbarem Punktraster, Riso-Zweifarbendruck mit Passerfehler, Spraydose durch Schablone,
gestanzter Vinylaufkleber, Kohle auf rauem Papier. Untergrund der niedrigen Symbole ist
eingescanntes Zeitungspapier mit lesbarem Satz.
**Der Vorteil der Familie:** ein Thema, das selbst ein Zeichenverfahren ist, erzwingt Kohaerenz
zwischen Rahmendekor und Symbolen praktisch von allein.

**Linie.** Kein Strich im Sinne einer Kontur — die Zeichnung **ist** die schwarze Platte oder die
Aussparung. `[GEMESSEN]` Chaos Crew: Schwarzanteil pro Symbolausschnitt 32.4–46.3 % (`#070707`,
`#040404`, `#070605`, Saettigung 0). Wo eine duenne Linie existiert, folgt ihre Farbe dem **Objekt**:
Wanted Dead or a Wild, 1 px auf 120 px Symbol (1 %), Premiums `#2A160C` / `#350908` / `#240D0D` bei
Y 20–30 und S 64–86 gegen Spielkarten `#423A23`–`#5C5233` bei Y 57.9–81.7 und S 45–48 — **Faktor 2.8
innerhalb eines Symbolsatzes.** Die Aufkleberebene traegt die Umkehrung: eine **weisse** Stanzkante,
3 px, `#F4FAFC` (Y 229.4). Graffiti Ways fuehrt reines `#000000` bei Y 16.0 ueber 2–6 px — das geht,
weil das Medium ein gezeichnetes ist.

**Schattierung.** Keine Modellierung, sondern **Posterisierung**. Punk Rocker: drei scharfe
Luma-Spitzen (12.7 / 17.3 / 8.0 %) mit leeren Taelern (1.5–2.7 %), Spitze-zu-Tal-Faktor **11.5**
gegen 4.2 bei einer gemalten Rampe. Zwischenstufen entstehen ausschliesslich als Punktraster:
Abstand 12.5 px bei 2114 px Breite (**0.59 %**), Punktdurchmesser 4–5 px, rund 13 Punkte auf ein
Symbol von 165 px. Wanted: Pitch 4 px auf den Symbolplaketten, 7 px im Hintergrund — Faktor 1.6,
**grob hinten, fein vorn**, dieselbe Textur in zwei Tiefenstufen. Innerhalb glatter Koerper
zusaetzlich ein flacher Verlauf von 10–12 %; flaches Material bleibt flach (0.6–1.1 %).
Chaos Crew ersetzt Schattierung durch Plattenversatz (Farbschwerpunkt gelb bei 44.7 / 22.6 gegen
rosa bei 38.0 / 52.1).

**Palette.** Hintergrund entsaettigt und **hart gedeckelt**, Walzen polychrom und gesaettigt:
Chaos Crew hellster Hintergrundpixel **Y 99.6** bei Sat-Median 16 — die haerteste Deckelung des
Korpus. Punk Rocker Mauer S 0.234 bei Y 113.9 gegen Walzenbereich S 0.588 bei Y 78.1 —
Saettigungsgefaelle 2.5 : 1, und der Hintergrund ist **heller** als die Walzen.
Genau **eine** voll gesaettigte Signalfarbe im ganzen Bild, an Logo und Kaufknopf: `#D2FC28`
(Chaos Crew, als UI-Token ausgelesen), `#F70129` (Cash Crew), `#15DA12` (Punk Rocker).
Farbfelder sind nicht ganz flach: **plus/minus 5 Y Streifung ueber 32 px** als Rakelspur.

**Textur.** Der Kitt dieser Familie — und immer an ein Material gebunden, nie global: (1) Punktraster
auf allen Portraits; (2) Zeitungssatz als Untergrund der niedrigen Symbole, im Zoom lesbare Woerter;
(3) Rakelspur im Farbfeld; (4) Sprayrand mit Sprenkeln; dazu Papierkorn und Kohlestaub.
Punk Penguin ist der Extremfall: Hintergrund und Symbolgitter sind mit LapVar 3107.5 gegen 3687.1
(1.19 : 1) praktisch **gleich** detailreich — das funktioniert nur, weil die Flaechenteilung
(regelmaessiges Raster gegen unregelmaessige Kulisse) die Trennung uebernimmt.

**Licht.** **Die gedruckten Bildteile haben ueberhaupt kein Licht** — keine Lichtrichtung, kein
Schlagschatten, kein Volumen, keine Glanzstelle. Ein Siebdruck hat kein Licht, und eine Lichtangabe
im Prompt zieht das Ergebnis sofort Richtung Rendering. Nur die Aufkleberebene traegt ein eigenes
kleines Licht: Glanzkante oben links `#ECFDFF` (Y 229.1), Schattenflaeche unten rechts `#425468`
(Y 85.5), weicher Schlagschatten auf den Zeitungsgrund. Der Hintergrund hat sein eigenes Tageslicht.
**Drei Ebenen, drei unabhaengige Lichtmodelle — und es faellt nicht auf**, weil jede Ebene als
physisch eigenes Objekt gelesen wird (Druck, Aufkleber, Wand). Der wichtigste uebertragbare Befund
zum Thema Licht im ganzen Korpus.

**Beispieltitel.** Punk Rocker (Nolimit) · Chaos Crew (Hacksaw) · Wanted Dead or a Wild (Hacksaw) ·
Punk Penguin (Print Studios) · Cash Crew (Hacksaw).

**Themen.** Graffiti und U-Bahn, Punk und Musik, Skate, Bandenkrieg, Heist, Zine- und Protestkultur,
Streetfood, Degen- und Meme-Coin-Motive, Wildwest-Steckbrief, Propagandaplakat. Wirkung: Trotz und
Subkultur-Zugehoerigkeit; das Bild darf billig und laut wirken, weil es absichtlich gedruckt
aussieht. Genau das Register, das ein junges Krypto-Publikum als "echt" liest.

**Chroma-Key.** Entsaettigter Hintergrund plus wenige Vollton-Druckfarben → die Signalfarbe
bestimmt den Key. Signalfarbe gruen → **Magenta `#F60BF3`**; Signalfarbe rot oder gelb →
**Dunkelblau `#0A1482`**; sonst **Gruen `#00FF00`**.

**STYLE BLOCK**

```
An imitated printing process on a visible substrate. The picture is reduced to a few printing inks,
black plus one or two bright plate colours, and every midtone comes from a visible dot screen
rather than from a gradient, the dots coarser in the far plane and finer in the near plane. There
is no drawn contour: the drawing is the black plate itself, and a third to a half of a subject's
area may be that plate, with the coloured plates knocked out of it and deliberately misregistered
by a few pixels. Where a thin line does exist its colour follows the object, so cream paper takes a
dark olive line and a dark subject takes a saturated near-black one. Tones are posterised into
three flat steps with empty gaps between them. Each colour field is almost but not quite even,
carrying a few luma of vertical squeegee streaking. The substrate is part of the picture: newsprint
with legible type, poster paper, or a sprayed brick wall, with foxing, speckle at the plate edges,
uneven ink coverage and torn corners. Every texture is bound to a named material and none is laid
over the whole picture. The printed elements have no light at all, no direction, no cast shadow, no
volume and no specular. Only a separate layer glued on top, a die-cut vinyl sticker or an enamel
pin with a three pixel white cut edge, carries its own small light: one highlight upper left, one
shadow face lower right, one soft drop shadow onto the paper.
```

**ASSET-NOTIZEN**

| Asset | Bauform |
|---|---|
| Rahmen | gespruehtes Feld oder Plakatkante statt gebautem Objekt — Kern Y ~26–31 mit weichem ausgefranstem Uebergang ueber ~24 px, Mauerwerk scheint durch; **hohe Streuung ist der Punkt** (Y_std 28.47 gegen 0.18 bei einer harten Aussparung) |
| Hintergrund | echte Wand, echtes Papier: Ziegel, Putzabplatzung, Tags, Emailleschilder — entsaettigt, hart gedeckelt, mit eigenem Tageslicht |
| Kaufkarte | Ticketabriss oder gestempeltes Plakat mit Perforation, dieselbe Drucksignatur wie die Symbole; der Feature-Name als **Erpresserbrief** aus drei Schriften auf verschiedenen Grundlinien |
| Logo | mehrere **physisch aufeinandergeklebte** Objekte: ein ausgeblichener Aufkleber, darueber ein gespruehter Schriftzug mit herunterlaufenden Tropfen, darunter ein schraeg angeschraubtes Emailleschild — traegt dieselbe Verwitterung wie die Wand |

**Fallen.** (1) Ein Lichtsatz im Prompt zerstoert das Medium. (2) Ein globales Filmkorn zerstoert
es ebenfalls — die Textur muss an Papier, Platte und Wand gebunden sein. (3) Diese Familie und
Familie 3 duerfen nicht vermischt werden: dort traegt die Kontur das Licht, hier gibt es kein Licht.

---

## 1.8 TUSCHE — Tuschecomic, Holzschnitt, Rubber-Hose

**Imitiertes Medium.** Reine Tuschezeichnung mit geschlossener Kontur, koloriert in flachen Feldern.
Drei Auspraegungen mit demselben Handwerk: die saubere franko-belgische **Ligne claire**
(gleichmaessige Federstaerke, geschlossene Formen, Hintergrund mit derselben Feder gezeichnet wie
die Symbole); der schwere **Pinsel-Holzschnitt** der Metal- und Horrorplakate (dicke Pinseltusche,
geschlossene Schwarzflaechen, weisse Aussparungen, Kreuzschraffur); und der **Rubber-Hose-Zeichentrick**
der 1930er (Wurstarme, Handschuhhaende, Kulleraugen) vor gemalter Kulisse.

**Linie.** Durchgehende Tuschekontur gleichmaessiger Staerke, an den Enden leicht verjuengt, und
**die Farbe folgt der Objektfarbe**. `[GEMESSEN]` Le Bandit — gleiche Helligkeit, voellig
verschiedene Saettigung je nach Material: Kaesestueck `#0D0602` (Y 7.6, S 85), Buchstabe K
`#070702` (6.4, S 71), Mausefalle aus Stahl `#030304` (3.1, S 25), Bierkrug `#050404` (4.3, S 20).
Blood & Shadow 2 — Strichbreite per Laufweitenanalyse: Kontur-Laeufe 3–7 px, geschlossene
Schwarzflaechen 11–23 px bei ~211 px Kachelbreite, also **1.5–3 % der Kachelbreite**, variable
Breite (Pinsel, nicht Feder). Dort ist Schwarz **Lokalfarbe, nicht Konturfarbe**: haeufigster
Farbwert jeder Kachel ist exakt `#000000` (Werwolf 10.7 %, Vampir 21.4 %, Schlange 11.5 %,
Vampirin 13.1 %), der Bereich Y 0–11 macht 37–56 % der Kachelflaeche aus — und die Kontur trennt
Schwarz von Schwarz durch eine **weisse Trennlinie** oder eine Schraffurkante.
**Die eine Ausnahme, in der reines Schwarz richtig ist:** eine farblose Szene. RIP Citys Wuerfel
misst exakt `#000000` bei Y 0.0 mit 16.0 % Konturanteil — das funktioniert nur, weil der
Hintergrund selbst S 2 hat; eine farbige Kontur waere dort der Fremdkoerper.

**Schattierung.** Cel, harte Kanten, **kein Verlauf und kein Raster**. `[GEMESSEN]` Blood & Shadow,
Scanline y = 270: `#000000` (Y 0) → `#746650` (Y 104) → `#D5C19D` (Y 194) → `#F4D3A9` (Y 216) —
vier klar getrennte Plateaus. Das Luma-Histogramm bestaetigt es: Peak bei Y 0–11 (37–56 %), breites
flaches Mittelband Y 12–95, duenner Splitter bei Y 180–215 (1–2 %) fuer Zaehne, Augen und Glanzkanten.
Merkregel fuer die Stufenfolge: **jede Schattenstufe liegt bei rund 70 % der vorigen**
(RIP City Banane 227.7 : 164.3 : 106.4 = 100 : 72 : 47). Die feinere Variante nutzt mehr Stufen,
aber weiter hart: Le Bandit Kaese von Spitzlicht 118 % (`#FDFAA5`, Y 241.2) bis Tiefschatten 29 %
(`#573703`, Y 58.6) des Grundtons.

**Palette.** Zwei belegte Bauarten. (1) **Duotone**: alle hellen Toene warm (`#F3BE96`, `#F5CDA8`,
`#E4AD7E`, `#F1DFBE` — R > G > B), alle dunklen kalt (`#1A1B24`, `#2B2C30`); Hintergrund-Median
Y 95.0 bei S-Median 27, Tiefe ueber einen Sprung von Y 40 vorn auf 219 hinten. (2) **Gleichwertige
Farbfelder**: fuenf Symbolfelder ueber den Farbkreis verteilt bei **gleichem Tonwert** —
`#6C180C` (8 Grad), `#183054` (225), `#304818` (90), `#482454` (285), Ocker plus `#C01800` (8–30) —
alle bei Y 30–60 und S 50–90 %. (3) Bei Rubber Hose: **Graustufen-Buehne** mit Vollton-Symbolen,
Hintergrund Y-Median 50.3 / p95 126.6 / max 150.1, S-Median 2 — also 97 % der Flaeche ohne Farbe,
und die Symbolfarben kommen dort nur als Graffiti-Zitat vor (`#F401D3`, `#01F301` bei S 100 auf
~3 % der Flaeche).
Moduswechsel machen das Bild **dunkler UND satter** (Hintergrund-Median Y 38 → 25, S 27 % → 55 %):
kein Lichtzuwachs, nur ein Farbwechsel der Ambient-Quelle.

**Textur.** Schraffur und Punktierung — gezeichnet, nicht gefiltert. Keine Papierstruktur, kein Korn,
keine Rauschebene. **Le Bandit ist der glatteste Titel des ganzen Korpus** (nur ein leichtes
Papierrauschen ueber dem Hintergrund) und belegt damit, dass sich sichtbare Tuschekontur und
Glaette **nicht** ausschliessen — der wichtigste Beleg fuer "nicht gezeichnet wirkend, aber smooth".
Der Rahmen wird mit **handgezogener, sichtbar nicht gerader Aussenlinie** gezeichnet; genau deshalb
liest er nicht als UI-Element.

**Licht.** Eine Quelle als **Bildtiefe, nicht als Modellierung**. Le Bandit: Tageslicht hoch und
hinten im Fluchtpunkt, alle Gegenstaende dagegen gestellt und zum Betrachter hin dunkel auslaufend;
Bodenschatten sind flache, harte Formen ohne Weichzeichnung in derselben kalten Dunkelfamilie
`#2B2C30`. Blood & Shadow: viele kleine Kerzen-Punktquellen, keine Hauptquelle — Spitzen `#E2E0DE`
(Y 224) auf einem Grund von Y 38, praktisch kein Fuelllicht.
**Entscheidend: die Symbole ignorieren dieses Licht komplett.** Sie sind Zeichnungen auf Feldern,
keine Objekte im Raum — kein Schattenwurf, keine Beleuchtungsrichtung, kein Rimlight, ausser im
Gewinnzustand als orange Glutkontur um die Kachel. Beleuchtete Welt plus unbeleuchtete Zeichnung.
Bei der Rubber-Hose-Variante sind es offen **zwei unabhaengige Systeme**: Kulisse weich und diffus
aus dem Fluchtpunkt (Y 40 vorn → 219 hinten), Symbole hart von oben links mit hartem Schlagschatten
nach unten links und ohne Ambient. Die Symbole werfen nichts in die Szene und die Szene nichts auf sie.

**Beispieltitel.** Le Bandit (Hacksaw) · Blood & Shadow 2 (Nolimit) · RIP City (Hacksaw).

**Themen.** Gauner- und Heist-Komoedie, Paris und Europa der Zwischenkriegszeit, Prohibition,
Zirkus und Varieté, Vampire und Werwoelfe, Metal und Okkultes, Maerchen und Fabel, Detektiv- und
Krimigeschichten, Slapstick-Cartoon. Wirkung: Erzaehlung und Schadenfreude — erlaubt makabre Motive
(Tod, Diebstahl, Pruegel), ohne bedrohlich zu werden. Das Gegenstueck zu Familie 9.

**Chroma-Key.** Duotone warm/kalt → **Gruen `#00FF00`**. Graustufen-Buehne → jede Farbe, praktisch
**Gruen**. Holzschnitt mit rotem Ambient → **Dunkelblau `#0A1482`**.

**STYLE BLOCK**

```
Ink comic. Everything is drawn with a closed ink contour of even weight, slightly tapered at the
ends, and filled with flat colour fields. Two variants share the craft: a clear even line, with the
far plane drawn by the same pen as the near plane; or a heavy brush woodcut with thick strokes,
closed black masses, white knock-outs and cross-hatching, the stroke width visibly variable. The
line colour follows the object at constant value but different saturation, so warm yellow material
takes a heavily saturated near-black and steel takes a near-neutral one; only if the whole scene is
colourless may the line be pure black. In the woodcut variant black is a local colour rather than a
line colour: it is the most frequent value in the picture, and black is separated from black by a
white parting line or a hatch edge. Shading is cel with hard edges and no gradient anywhere, each
shadow step landing at about seventy percent of the step above it, and highlights are flat shapes
rather than soft glows. Colour is either a duotone construction with all light tones warm and all
dark tones cold, or several fields spread evenly around the wheel at the same value. No paper
texture, no grain, no noise, no halftone: hatching and stippling only, drawn rather than filtered,
with the coloured areas kept clean and smooth so the line reads against them. One light used for
depth rather than for modelling, daylight far back with everything silhouetted against it, and flat
hard-edged ground shadows in the cold dark family.
```

**ASSET-NOTIZEN**

| Asset | Bauform |
|---|---|
| Rahmen | gezeichnete Steinkante oder Holzkante mit **handgezogener, sichtbar nicht gerader** Aussenlinie — deshalb liest sie nicht als UI |
| Hintergrund | dieselbe Feder wie die Symbole, aber grosszuegiger und ohne Detailkontur; Tiefe ueber einen Helligkeitssprung von vorn nach hinten, nicht ueber Unschaerfe |
| Kaufkarte | Ticketabriss mit Perforation, gerissene weisse Kante (Y 248), Bildflaeche mit **derselben Tuschesignatur** wie die Symbolkacheln |
| Logo | dieselbe Feder, mit doppelter Kontur (weisse Keyline aussen, Tuschelinie innen) |

**Fallen.** Der haeufigste Fehler ist Verlauf. Sobald irgendwo ein Airbrush-Uebergang auftaucht,
kippt der Titel nach Familie 2 oder 3 und die Tuschelinie sieht aufgeklebt aus.

---

## 1.9 ARCHIV — Graphit, Kohle und Tusche auf gealtertem Papier

**Imitiertes Medium.** Ein Dokument aus einer anderen Zeit: Bleistift- oder Kohlestudie auf
gealterter, fleckiger Aktenkarte mit Schreibmaschinen-Unterzeile; Graphit auf Zeitungspapier,
aufgenagelt auf photoreal texturiertes Holz; Kohle auf rauem Papier.
**Die Symbole stehen nie direkt auf dem Hintergrund** — dazwischen liegt immer eine physische
Kachel, und die gehoert zum Symbol, nicht zum Raum. Zwei Medien duerfen koexistieren, weil das eine
(Papier) als Objekt im anderen (Holzgeruest, Korridor) erklaert ist.

**Linie.** Praktisch keine. Die Kontur entsteht als weicher Ton-Uebergang. `[GEMESSEN]` Mental:
Abfall von Y 192 (Papier) auf Y 33 (Konturkern) ueber **9 px bei 2114 px Bildbreite = 0.43 % der
Breite** — ein harter Vektor-Stroke waere 1–2 px. Tombstone: Minimum der Symbolflaeche Y 33
(`#212121`), im K-Glyph Y 30 — **absolutes Schwarz kommt nicht vor**; die einzige Linie im Bild ist
ein 1–2 px duenner dunkelgrauer Kartenrand. Royals sind mit breitem trockenem Tuschepinsel
geschrieben — der Buchstabe **ist** der Strich, mit ausgefransten Enden und Aussetzern; Portraets
haben ueberhaupt keine geschlossene Kontur, sie entstehen aus Schraffur und Tonwert.
**Und kein dunkler Ton ist neutral:** Mentals dunkelster Pixel ist (12, 0, 0) — reiner Rotkanal,
S = 1.00.

**Schattierung.** Kontinuierliche Schraffur bzw. gewischter Verlauf ohne Stufen, mit voller,
**lueckenloser** Tonwertskala. `[GEMESSEN]` Mental: Y von 19.1 bis 220.3 auf einem einzigen Symbol;
das Luma-Histogramm ueber das Motiv ist eine gleichmaessig steigende Rampe **ohne ein einziges
leeres Band**, staerkstes Band 10.6 % gegen Nachbartal 2.5 % (Faktor 4.2) — gegen Faktor 11.5 mit
leeren Taelern beim Siebdruck. Das ist der Test, der Zeichnung von Druck trennt.
Glanzlichter sind **ausgesparter Papierton**, nicht aufgesetztes Weiss. Dazu ein radialer Abdunkler
auf dem Papier hinter dem Motiv.

**Palette.** Zwei Wege mit derselben Wirkung. (1) **Ein einziges enges Hue-Fenster fuer das ganze
Spiel inklusive Hintergrund**: 10–49 Grad fassen 71.4 % aller Pixel und 83.6 % der chromatischen,
der Korridor allein 93.0 %, mittlere chromatische Saettigung 0.739 — praktisch keine zweite Farbe;
getrennt wird dann **allein ueber Helligkeit** (Korridor Y-Median 65.6 gegen Symbolkarte 179.8,
Faktor 2.4). (2) **Praktisch monochrom mit genau einem gesaettigten Wert**: Papierton `#6B6B6B`–
`#787878` (Y 107–120, S 0 %), Tuschestrich `#2B2B2B`–`#333333` (Y 43–52, S 0 %), einzige Farbe
Blutrot `#401C17` bei p90 S 94 %. Hex-Anker: Papier hell `#FDD777` (Y 201.0), Foxing `#C4702B`
(127.0), Kartenrand `#470F06` (42.4), Kontur `#310800` (32.6), Lampenlicht `#EECA80` (191.5).

**Textur.** **Die Stoerung sitzt im Motiv, nicht in einer globalen Rauschschicht.** Drei getrennte
Ebenen auf jeder Karte: (1) **Foxing** — unregelmaessige braune Altersflecken, weichkantig,
15–40 px Durchmesser; (2) **Kratzer und Knicke** — duenne, fast gerade helle und dunkle Linien quer
ueber die Karte, teils als schwaches Karo-Raster des Formulars; (3) **gerissene oder angesengte
Kante** mit dunkelbrauner Verbrennungszone nach innen. Papierkorn streut plus/minus 6 Y um den
Papiermodus bei 0 % Saettigung. Der Rahmen traegt das Gegenteil: harte hochfrequente Holzmaserung,
Splitter, Nagelkoepfe. Der Hintergrund traegt dieselbe Sorte Schmutz (Flecken auf den Fliesen, Rost
am Rohr, Staubschleier) — **kein globales Filmkorn**.

**Licht.** Eine sichtbare, im Bild stehende Quelle. `[GEMESSEN]` Mental: Deckenlampe `#EECA80`
(Y 191.5) gegen Korridorboden `#2B1205` (Y 36.6) = **Faktor 5.2** im selben Bildbereich, kein
Gegenlicht, kein Fuelllicht, alles ausserhalb des Kegels faellt auf Y 30–50. Alternative
(Tombstone): eine sehr weiche Quelle von oben-hinten, bedeckt, ohne harte Schlagschatten und ohne
Spekularlichter — Himmel Y 110–123 gegen Rahmenholz Y 71, also **Gegenlicht-Silhouettierung, die
Welt ist heller als der Vordergrund**.
**Entscheidend: die Symbolkarten uebernehmen die Raumbeleuchtung nicht.** Sie sind frontal und flach
ausgeleuchtet und tragen nur ihr eigenes radiales Vignettieren.
Der Moduswechsel faerbt nur die Welt um, nicht die Kunst: Hintergrund-Median faellt 65.6 → 19.9
(Faktor 3.3), waehrend die Symbollichter mit p95 208.9 gegen 210.1 stehenbleiben — **0.6 %
Unterschied**.

**Beispieltitel.** Mental (Nolimit) · Tombstone R.I.P (Nolimit) · Cash Crew (Hacksaw).

**Themen.** Anstalt und Psychiatrie, Gefaengnis, viktorianische Ermittlung, Wildwest-Steckbrief,
Noir und Detektiv, Archiv und Akte, Beerdigungsinstitut, Sekten. Wirkung: Beklemmung und
Transgression — das Spiel behauptet, ein gefundenes Dokument zu sein. Macht hohe Volatilitaet und
harte Verlustserien erzaehlerisch plausibel. Ungeeignet fuer alles, was Leichtigkeit verkaufen soll.

**Chroma-Key.** Enges warmes Hue-Fenster (Sepia, Braun, Ocker) → **Dunkelblau `#0A1482`** oder
**Gruen `#00FF00`**; nie Magenta (der Rotkanal traegt hier die ganze Palette).
Monochrom-Graustufen → **Gruen `#00FF00`**.

**STYLE BLOCK**

```
Drawing material on a carrier that is itself an object in the picture: a graphite or charcoal study
on a stained, foxed file card with a typewriter caption; a notice on newsprint nailed to weathered
wood; charcoal on rough paper. Two media coexist because the paper is explained as a physical thing
lying inside the other. There is no outline: an edge is a soft tonal fall from paper to core taking
about nine pixels at two thousand pixels wide, where a drawn stroke would take one or two. Letters
are written with a broad dry brush so that the letter is the stroke, with frayed ends and skips,
and faces have no closed contour at all but emerge from hatching and value. Nothing reaches
absolute black; the darkest tone inside a subject sits well above it and is chromatic, the deepest
pixel still one pure channel, never neutral. Shading is a continuous gapless ladder from deep
shadow to near-white inside one subject with no empty band anywhere in between, highlights are
reserved bare paper rather than applied white, and a radial darkening sits on the paper behind the
motif. Colour is near-monochrome or a single narrow hue window covering the whole picture, and if
it is grey it is grey at zero saturation with exactly one saturated colour allowed anywhere. The
disturbance sits inside the motif and never in a layer over it: soft-edged brown foxing blots
fifteen to forty pixels across, thin near-straight scratches and creases, a faint ruled grid from
the printed form, a torn or scorched edge with a dark brown burn zone running inward, and paper
grain scattering a few luma at zero saturation. One very soft overcast light from above and behind
with no hard cast shadows and no speculars, or one visible lamp standing inside the scene about
five times brighter than the floor beneath it, with no fill light at all.
```

**ASSET-NOTIZEN**

| Asset | Bauform |
|---|---|
| Rahmen | das Gegenteil der Karten: photoreal texturiertes Holz, harte hochfrequente Maserung, Splitter, Nagelkoepfe — oder eine reine schwarze Aussparung ohne Ornament (Y_std 0.18, 12 px) |
| Hintergrund | gemalter Raum im selben Hue-Fenster, mit derselben Sorte Schmutz (Rost, Fliesenflecken, Staubschleier), Helligkeit **deutlich unter** den Karten (Faktor 2.4) |
| Kaufkarte | gerissenes, gebranntes Papier mit dunkler Kante — dieselbe Papierwelt wie die Symbole; Preis steht **ausserhalb** der Karte darunter |
| Logo | drei an Ebenen gebundene Schriftsysteme (Schreibmaschinen-Serife in der Karte, Slab-Serife mit ausgebrannter Glutkante fuer Zahlen, neutrale Grotesk fuer UI) — nie eine einzige Schrift fuer alles |

**Fallen.** Ein globales Korn ueber dem fertigen Bild toetet die Familie. Der Schmutz muss als
Foxing, Knick und Brandkante **gezeichnet** sein.

---

## 1.10 NEONNACHT — Farblicht und Eigenleuchten

**Imitiertes Medium.** Weich gerendertes Objekt-Rendering, dessen **Eigenfarben stumpf sind** —
alles Bunte im Bild kommt aus der Beleuchtung oder aus dem Objekt selbst. Zwei Auspraegungen:
von aussen durch **zwei gesaettigte Farbquellen** beleuchtet (mattes Braun, mattes Olivgruen unter
Magenta und Teal), oder **selbstleuchtend** (Kristalle mit weisser Kernhelligkeit und farbigem
Abfall nach aussen — sie strahlen, statt beleuchtet zu werden).
**Der billigste Kohaesionskleber ueberhaupt:** stehen alle vier Assets im selben Zweifarben-Licht,
passen sie zusammen, auch wenn Motiv und Detailgrad voellig verschieden sind — und es laesst sich
in **einem einzigen Satz** festlegen.

**Linie.** Keine am Bildinhalt. `[GEMESSEN]` Cauldron: dunkelstes 0.5 % der Symbolzone `#1A0304`
(Y 24.6) — und das ist ein Schatten **im Motiv** (Spalt unter dem Holzschild), keine Kontur. Die
Silhouette traegt ein cyanfarbenes Rimlight an allen nach oben und hinten zeigenden Kanten plus
einen Wertsprung an den Unterkanten. Phantom Pulse dreht die uebliche Logik um: **die Zellentrennung
ist heller als die Zelle** — ein duennes violettes Gitternetz (`#4E3353`, Y ~69) auf dunkleren
Feldern.
Zwei Linienregime duerfen in **einem** Bild koexistieren, wenn sie zu verschiedenen Rollen gehoeren:
Hel's Domain fuehrt eine getuschte Kulisse bei Y 16.0–17.8 ueber 1 px **und** gerenderte Symbole mit
chromatischer Kontur bei Y 46.3–54.2, S 100 %. Y = 16 und Y = 46 schliessen einander nicht aus.

**Schattierung.** Voller weicher Verlauf, aber das Volumen kommt aus den **zwei gegenfarbigen
Lichtern**, nicht aus dem Eigenwert des Objekts: jedes Objekt hat eine magentafarbene Unterlichtung
und eine cyanfarbene Oberlichtung. Die Kulisse bleibt dagegen tonal flach — Hel's Domain: 132
Y-Stufen in einem Symbol gegen 13 Y-Stufen auf den Buchruecken der Kulisse. Bei der emissiven
Variante laeuft der Verlauf von weisser Kernhelligkeit nach aussen in die Objektfarbe, mit
Innenzeichnung nur als hellere Adern und Kanten.

**Palette.** Genau **zwei** Farbfamilien, keine dritte, **kein einziger neutraler Ton im Bild**.
`[GEMESSEN]` Cauldron: Magenta/Violett unten und aussen — `#55246B` (Y 66.6, S 65.8 %), `#752389`
(77.1, 74.4 %), `#862295` (81.8, 77.5 %); Teal/Cyan oben und hinten — `#26E6B4` (Y 159.5, S 83.4 %),
`#25D8AC` (151.2); die Symbole liegen im Mittelwert **genau dazwischen** (Y 120.6), und der hellste
Punkt des ganzen Bildes ist der Kesselrand `#FFCFFF` (Y 210.8).
Phantom Pulse: Gitter Y 78.6 gegen Hintergrund Y 73.6 — nur **5 Y-Stufen**, praktisch keine
Werttrennung; getrennt wird allein ueber den Farbton und darueber, dass die einzigen Fast-Weiss-Punkte
des Bildes (Y 234.5) **in** den Symbolen sitzen.
Merksatz: **Materialfarben stumpf, Lichtfarben satt.**

**Textur.** Sauber, kein Korn, kein Papier, kein Raster. Struktur entsteht ausschliesslich aus
vorgehaengten Silhouetten (Blattwerk, das von oben links und rechts ins Bild haengt, Buchreihen,
Spinnweben). Das Schaerfeverhaeltnis ist bewusst **moderat**: Cauldron LapVar Hintergrund 678.3
gegen Symbolzone 2456 = 3.6 : 1; Phantom Pulse 1036.9 gegen 2231.9 = 2.2 : 1. Die Trennung laeuft
nicht ueber Schaerfe, sondern ueber Wert und Farbtemperatur.

**Licht.** **Kein weisses Licht, keine Sonne, keine harte Kante** — das ist das definierende
Merkmal. Zwei weiche farbige Quellen, gegenlaeufig: Magenta von unten als Hauptquelle mit dem
hellsten Punkt des Bildes auf dem ihr naechsten Rand, Teal von hinten oben als Umgebungsschein.
Die Objekte werden von der Szene **eingefaerbt**. Alternativ gar keine externe Quelle: jedes Symbol
ist selbst die Lichtquelle und wirft einen farbigen Schein auf sein Feld, waehrend der Hintergrund
von zwei kalten Flaechenlichtern links und rechts aufgehellt wird.

**Beispieltitel.** Cauldron (Peter & Sons) · Phantom Pulse (Print Studios) ·
Hel's Domain (Valkyrie) · The Soapranos (Peter & Sons, als Kantenlichtpaar ueber Familie 6).

**Themen.** Hexenkueche und Okkultes, Cyberpunk und Neon-Asien, Nachtclub und Lounge,
Kristallhoehle und Mine, Mafia bei Nacht, Geister, Tiefsee-Biolumineszenz, Krypto-Nacht und
Trading-Terminal. Wirkung: Verfuehrung und Geheimnis; jeder Treffer ist ein Lichtereignis, ohne
dass das Bild laut werden muss.

**Chroma-Key.** Magenta/Teal-Licht → **Gruen `#00FF00`** ist unbrauchbar, weil Teal daneben liegt.
Nimm **Dunkelblau `#0A1482`** nur, wenn kein Blau im Bild ist; sonst **Reinrot `#FF0000`** oder
**Reingelb `#FFFF00`** — der Farbton, der bei Magenta **und** Cyan am weitesten weg ist.
Diese Familie ist der Fall, in dem die Standardpaare versagen: **hier den Key ausrechnen, nicht
gewohnheitsmaessig setzen.**

**STYLE BLOCK**

```
Softly rendered object painting in which the objects' own colours are dull and all the colour in
the picture comes from the light. Wood, metal, stone and leaf are modelled in muted brown, olive
and grey with smooth volume and clear readable depth, and there is no contour anywhere: the darkest
tone inside a subject is its own deepest shadow rather than an edge. The whole set is then lit by
exactly two saturated coloured sources running against each other: magenta from below as the key,
with the brightest point in the entire picture on the rim closest to that source, and teal or cyan
from above and behind as ambient at eighty percent saturation or more. Every object carries both, a
magenta underlight and a cyan rim along all upward and rearward facing edges. There is no white
light, no sun, no hard edge and no neutral tone anywhere. Colour is two families and no third:
magenta and violet low and outside, teal and cyan high and behind, with the subjects sitting
exactly between them in value. Surfaces are clean, with no grain, no paper and no halftone;
structure comes only from silhouettes held in front, such as foliage hanging in from the upper
corners, and the far plane is only gently softened, about three times less detailed than the near
plane rather than blurred away. Where a set of cells is needed the divider is drawn lighter than
the cell it separates, never darker.
```

**ASSET-NOTIZEN**

| Asset | Bauform |
|---|---|
| Rahmen | darf **ganz entfallen** und durch eine helle Lichtpfuetze in der Hintergrundmitte plus schwache senkrechte Lichtsaeulen an den Walzengrenzen ersetzt werden; wenn vorhanden: stumpfes Material, das nur die zwei Lichter traegt |
| Hintergrund | die Lichtquelle selbst ist Motiv (Kessel, Neonschild, Kristall); vorgehaengte Silhouetten in den oberen Ecken; nur leicht unscharf |
| Kaufkarte | stumpfes Material mit farbigem Schein dahinter statt Rahmen; der Preis sitzt auf der dunkelsten Stelle |
| Logo | aus demselben stumpfen Material wie die Symbole (Holz, Stein), mit farbigem Schein, der von **hinten** herausstrahlt — keine Typografie mit Keyline; Schildtext handgelettert, ungleiche Buchstabenhoehen |

**Fallen.** Ein weisses Licht irgendwo im Prompt zerstoert die Familie sofort. Und: der Key-Farbe
muss man hier Aufmerksamkeit widmen (siehe oben) — Standardgruen kollidiert mit Teal.

---

## 1.11 Zusammenfuehrungsprotokoll — was gestrichen wurde und warum

Die beiden Ausgangstaxonomien hatten 10 und 9 Familien. Zusammengefuehrt sind es 10.

| Ausgangsfamilie A | Ausgangsfamilie B | kanonisch |
|---|---|---|
| Schliffstein, Gold und Fassung | Tempelgold | **1 Tempelgold** |
| Airbrush-Bonbon / Spielzeugplastik | Zuckerrausch | **2 Zuckerguss** |
| Cartoon-Casual schwere Kontur | Hofwaerme | **3 Hofwaerme** |
| Reduzierter Flachvektor | Werkstatt-Reduktion | **4 Werkstatt** |
| Weiche Malerei / Matte Painting | Gemalte Ferne | **5 Gemalte Ferne** |
| Hartkantige Pinselmalerei | *(in B aufgeloest)* | **6 Pinselkante** — behalten |
| Reproduktionsdruck | Strassendruck | **7 Strassendruck** |
| Tuschecomic und Holzschnitt | Retro-Toon + Teile von Tinte & Archiv | **8 Tusche** — verschmolzen |
| Graphit und Kohle auf Papier | Tinte & Archiv | **9 Archiv** |
| Farblicht und Eigenleuchten | Neonnacht | **10 Neonnacht** |

**Drei Streichungen und eine Rettung, je mit Begruendung:**

1. **Retro-Toon ist keine eigene Familie.** B trennte RIP City und Le Bandit als "Zeichentrick vor
   gemalter Kulisse" ab. Aber ihre Linienregel ist identisch mit dem Tuschecomic (geschlossene
   Kontur gleichmaessiger Staerke, Farbe folgt dem Objekt) und ihre Schattierungsregel ebenfalls
   (Cel, ~70 % pro Stufe). Der Unterschied ist Epoche und Motiv, nicht Verfahren — also eine
   Auspraegung, kein eigener Eintrag. **In 8 aufgegangen.**
2. **Blood & Shadow 2 gehoert zu Tusche, nicht zu Archiv.** B hatte es unter "Tinte & Archiv"
   gefuehrt. Gegenrechnung: Archiv hat eine **lueckenlose Rampe** (Faktor 4.2 Spitze-zu-Tal, kein
   leeres Band), Blood & Shadow hat **vier getrennte Plateaus** mit leerem Mittelband — das ist Cel,
   nicht Zeichnung. Verschoben nach **8**.
3. **The Soapranos gehoert zu Pinselkante, nicht zu Neonnacht.** B hatte es unter der Lichtfamilie
   gefuehrt. Das ist ein Kategorienfehler: die Familien sind nach **Medium und Linienregel**
   sortiert, und Soapranos ist hartkantige Pinselmalerei, die zufaellig zweifarbig beleuchtet ist.
   Das Neonlicht ist ein **Modifikator**, der auf jede Familie gelegt werden kann. Steht jetzt in
   **6**, mit Querverweis.
4. **Pinselkante bleibt eigenstaendig.** B hatte sie auf zwei andere Familien verteilt. Sie hat aber
   die einzige Linienregel im ganzen Korpus, die **halb** ist (3 px auf der Schattenseite, null auf
   der Lichtseite) — das ist eine eigene Produktionsanweisung und laesst sich nicht aus "weiche
   Malerei" oder "Neonlicht" ableiten. **Behalten.**

**Cross-Membership, ausdruecklich erlaubt.** Manche Titel sitzen in zwei Familien, weil sie zwei
Ebenen mit verschiedenen Verfahren fahren. Das ist kein Fehler der Taxonomie, sondern die
gemessene Realitaet:

| Titel | Ebene A | Ebene B |
|---|---|---|
| Wanted Dead or a Wild | Hintergrund = 7 Strassendruck | Symbole = 7 (Halbton) mit Anleihen bei 3 |
| Punk Rocker | Portraits = 7 | Sachsymbole = 4 (Vinylaufkleber mit hellem Rand) |
| Mental | Symbolkarten = 9 Archiv | Korridor = 5 Gemalte Ferne |
| Hel's Domain | Kulisse = 8 Tusche | Symbole = 6 Pinselkante / 10 Neonnacht |
| True Grit Redemption 2 | Royals = 1 Tempelgold | Figuren = 6 Pinselkante |

**Regel dafuer:** Zwei Verfahren duerfen koexistieren, **wenn das eine als physisches Objekt im
anderen erklaert ist** — Papier auf Holz, Aufkleber auf Zeitung, Kachel im Raum. Ohne dieses
erklaerende Zwischenobjekt liest es als Stilbruch.

---

# TEIL 2 — DIE KOHAESIONSREGELN

Was ein Set zusammenhaelt. Drei Spalten, weil drei verschiedene Werkzeuge zustaendig sind, und die
haeufigste Fehlerquelle ist, eine Aufgabe im falschen Werkzeug zu loesen.

| Spalte | Werkzeug | Kennzeichen |
|---|---|---|
| **P** | Prompt-Text | wiederholbar, kostenlos, wirkt auf Material und Aufbau |
| **R** | Referenzbild | wirkt auf Look, **nicht** auf Geometrie |
| **C** | Post-Processing / Renderer | alles, was eine exakte Zahl haben muss |

---

## 2.1 Der Kohaesionsvertrag — die sechs Groessen, die identisch sein muessen

Das ist der Kern. Diese sechs Angaben stehen **wortgleich in allen vier Prompts**. Alles andere
darf und soll sich unterscheiden.

| # | Groesse | Wie sie festgelegt wird | Beleg |
|---|---|---|---|
| 1 | **Das imitierte Medium** | ein Satz, der ein reales Verfahren nennt (nicht ein Gefuehl) | 14 Titel / 14 Medien; Studio-Stil an vier Haeusern widerlegt |
| 2 | **Die Konturregel, dreizeilig** | Symbolebene: laut Familie · Rahmen und Hintergrund: **keine** · Typografie: **immer**, chromatisch | Rahmen 8/8 ohne, Logo 7/7 mit |
| 3 | **Der Schattenton, EINER pro Farbfamilie** | ein Hex, geteilt von allen vier Assets; hoechstens **zwei** Familien | Wild Storm ueber 10 Assets: Hue 345–15, S 55–70, Y 27–40 |
| 4 | **Die Texturregel** | an welches **Material** die Stoerung gebunden ist — nie eine Ebene ueber dem Bild | Korn ist bei Hacksaw eine eigene Datei (noise64.png) |
| 5 | **Das Hue-Fenster des Hintergrunds** | Grad-Spanne plus Saettigungsband | Mental: 40-Grad-Fenster = 71.4 % aller Pixel |
| 6 | **Das Licht: Richtung und Farbe** | ein Satz Richtung ("zehn Uhr, Schlagschatten auf vier Uhr"), ein Satz Farbe | Wild Storm; Cauldron zwei Farbquellen |

**Was ausdruecklich unterschiedlich sein DARF:**

- **Helligkeit** je Ebene (Mental: Symbolkarte 2.4x heller als der Korridor)
- **Saettigung** je Ebene (San Quentin 2.7 : 1, Punk Rocker 2.5 : 1)
- **Detaildichte** (Puffer Stacks 808 : 1 zwischen Symbol und Hintergrund)
- **Das Lichtmodell je Ebene** — Punk Rocker faehrt drei voellig unabhaengige nebeneinander, und es
  faellt nicht auf, weil jede Ebene als eigenes physisches Objekt lesbar ist

> **Die Kernaussage in einem Satz:** Kohaerenz entsteht nicht dadurch, dass alles gleich aussieht,
> sondern dadurch, dass **scharf festgelegt ist, was zur Welt gehoert und was zur Plattform** —
> und dass die Weltschicht sechs Groessen teilt, die Plattformschicht dagegen auf eine Farbe, zwei
> Tonwerte und eine Kantenbreite eingedampft ist. `[GEMESSEN, nolimit-b.md]`

### 2.1b Die Zwei-Schichten-Regel

Der staerkste Einzelbefund des ganzen Korpus, unabhaengig zweimal nachgemessen:

- **Weltschicht** (Hintergrund, Rahmen, Symbole, Logo) — komplett themenspezifisch, zwischen Titeln
  nie wiederverwendet.
- **Plattformschicht** (Kaufkarten-Traeger, Preis-Pille, Bedienkonturen, Kaufknopf) — **byteweise
  identisch ueber Titel hinweg**: `#EA2048` exakt x = 1804..1819, `n_unique_colours = 1`,
  `Y_std = 0.0000`, bis in das Antialiasing-Pixel der abgerundeten Ecke hinein, das in beiden
  Spielen auf derselben Spalte denselben Mischwert `#AA3255` trifft. Der dunkle Saum `#8F173A` ist
  in allen drei geprueften Nolimit-Titeln gleich. Der Kaufknopf ist in Tombstone, Bushido und
  Blood & Shadow dasselbe Asset (rote Scheibe `#EB2147` / `#B31D45` mit gelbem Blitz `#FEEA00`,
  132 px = 6.2 % der Bildbreite, Y-Mittel 138.9 / 139.2 / 141.3).
- Hacksaw geht noch weiter: die Bonus-Buy-Karte ist **ueberhaupt kein Bild-Asset**, sondern eine
  DOM-Ebene ueber dem Canvas. Karte `#FFFFFF`, `border-radius: 5px`, kein Rahmen, Schatten
  `rgba(0,0,0,.35) 0 14px 15px`, Kaufbalken `#47B04B` 24px/700. Ueber vier Titel ist von 14
  geprueften UI-Tokens genau **einer** spielabhaengig: `--hg-bg-accent`.

**Konsequenz fuers Prompten:** Traeger, Preis-Pille und Bedienkonturen sind flache Vektorwerte, die
man **hinterher darueberlegt**. Wer ein Bildmodell nach einer "hochwertigen Bonus-Buy-Karte" fragt,
bekommt genau den texturierten Kitsch, den die Referenztitel an dieser Stelle vermeiden.
**Das Vier-Asset-Paket ist real ein Drei-Asset-Paket plus ein Kunstfenster.**

---

## 2.2 Spalte P — was man dem Modell vorschreiben kann

Nummeriert, mit Zahl wo es eine gibt. Alles hier gehoert in den Prompt.

**P1 — Ein Medium, ein Satz.** "cast gold and cut gemstone", "screen print on newsprint",
"weathered carved wood and braided rope". Nie ein Gefuehl, nie ein Studio-Name.

**P2 — Die Konturregel in drei Zeilen.**
Symbolebene laut Familie · Rahmen und Hintergrund **keine** · Typografie **immer**, chromatisch,
Breite 30–55 % der Strichstaerke. Die dritte Zeile ist die, die am haeufigsten fehlt.

**P3 — Ein Schattenton, als Hex, in allen vier Prompts.**
Formulierung, die funktioniert: `every shaded plane and every cast shadow in the picture resolves
to <HEX>`. Bei zwei Familien: die zweite explizit auf ein Material begrenzen ("reserved for sky-lit
metal and lettering").

**P4 — Der dunkelste Ton der ganzen Serie, als Zahl.**
Zwei Register, die sich ausschliessen:
- **Neutral-Register** (nur Familie 3, Familie 8 in farbloser Szene, Familie 7): Kontur
  Y 1.5–2.3, Kanalspreizung unter 7. Nichts anderes im Bild darf dorthin.
- **Chromatisch-Register** (alle uebrigen sieben): tiefster Ton **Y ≥ 27** und **S ≥ 0.47**,
  immer ein tiefer Ton der Objektfarbe. Pragmatic geht in fuenf von fuenf Feldern nicht unter
  Y 27.8 und nie unter S 0.60.
Mischen erzeugt genau den Eindruck "aus verschiedenen Spielen zusammengesucht".

**P5 — Weissbudget, als Prozentangabe pro Asset.** `[GEMESSEN, Wild Storm]`
Rahmen 0.00 % · Hintergrund 0.00 % · Symbole 0.00–2.83 % · Logo 19.12 %.
Faustregel: **reines Weiss gehoert dem Logo, dem Metallglanz und sonst nichts.**

**P6 — Der Trennkanal, ausdruecklich benannt.** Genau **einen** waehlen und ihn in allen vier
Prompts konsistent bedienen. Sieben belegte Kanaele:

| Kanal | gemessenes Verhaeltnis | Titel |
|---|---|---|
| Helligkeit | 2.4x (Symbolkarte gegen Hintergrund) | Mental |
| Helligkeit, umgekehrt | Feld halb so hell wie Hintergrund | Wanted (13.9 gegen 27.8) |
| Saettigung | 2.5–2.7 : 1, Hintergrund darf heller sein | San Quentin, Punk Rocker |
| Grosswert | 90–140 Y-Stufen zwischen Feld und Umfeld | Hazakura, Bushido |
| Detaildichte | 22 : 1 bis 808 : 1 (LapVar) | Motor Ways, Puffer Stacks |
| Farbtemperatur | 220 Grad Abstand bei identischer Helligkeit | True Grit (Y 65 gegen 64) |
| Material / Fassung | Metallring, 176 Grad komplementaer, +99 Luma | Starlight Princess |

**Das Gegenbeispiel steht ebenfalls fest:** Graffiti Ways bedient **keinen** dieser Kanaele — Feld
Y 49.6 gegen Hintergrund 53–110, Saettigung beidseitig hoch — und muss deshalb die Unschaerfe auf
200–275 : 1 aufdrehen. Es sieht billig aus, und der Grund ist messbar.

**P7 — Textur an ein Material binden.**
Formulierung: `every texture is bound to a named material and none is laid over the whole picture`.
Nie "grain", "grunge", "noise", "film grain", "vintage texture" als freistehendes Wort — ein
Bildmodell haelt eine Rauschcharakteristik ueber vier Generierungen **nicht** konstant. Korn gehoert
in den Renderer (siehe C6).

**P8 — Licht: Richtung UND Farbe, je ein Satz.**
Richtung: `one soft light from ten o'clock, every drop shadow pointing to four o'clock`.
Farbe: entweder eine warme Quelle plus kalte Ambient, oder zwei gesaettigte Gegenfarben, oder —
bei Familie 7 — ausdruecklich **gar keine**.

**P9 — Der Aufbau positionsweise, nicht als Stimmung.**
`LEFT FOREGROUND: … RIGHT FOREGROUND: … UPPER CORNERS: … CENTER: … GROUND: …` Figuren und
Gegenstaende **benennen**. Adjektiv-Prompts liefern durchgehend Generisches. `[BEOBACHTET]`

**P10 — Leere Zonen in Grossbuchstaben deklarieren**, weil dort die Walzen liegen.
`THE ENTIRE WIDE MIDDLE OF THE IMAGE IS EMPTY SKY WITH NO OBJECTS.`

**P11 — Verbote nur mit konkretem Konkurrenzobjekt.**
"nicht flach" wirkt nicht. "no planks, no boards, no wood, nothing drawn on it at all" wirkt, weil
das Modell genau Planken zeichnen wollte. **Regel: ein Verbot muss das Objekt benennen, das das
Modell sonst zeichnet.**

**P12 — Wortverbote der Pipeline** (Higgsfield-Hausregeln, gelten weiter):
nie `casino`, `slot`, `game`, `asset`; keine Render- oder Engine-Woerter; keine Stil-Adjektive
(`premium`, `cinematic`, `stunning`, `glossy`, `epic`). `glossy` transportiert genau die Angabe
nicht, auf die es ankommt — **die Saettigung des Glanzlichts** trennt Chrom (S 6 %) von Kunststoff
(S 41 %). Das muss man hinschreiben.

**P13 — Was man NICHT prompten kann, aber trotzdem hinschreibt.**
Der Proportionsabsatz im Rahmen-Prompt. Er wird ignoriert (16.4 % ueber sieben Versuche, Bewegung
unter 0.1 Prozentpunkte), haelt den Entwurf aber sichtbar zurueckhaltend. **Kostet nichts, aber
niemals einen zweiten Versuch darauf verwenden.**

---

## 2.3 Spalte R — was nur ein Referenzbild loest

**R1 — Stiltransfer schlaegt Stilbeschreibung, entschieden.**
Sechs Wortversuche verfehlten das Ziel (painterly storybook, dark graphic neon, glossy 3D,
animated-feature painting, coloring book, over-rendered), jeder eine Korrektur der vorigen
Ueberkorrektur. Was sofort funktionierte: **das eigene Symbolblatt als Referenzbild.** `[BEOBACHTET]`

**R2 — Die Referenz steuert Look, nicht Geometrie.** Direkt getestet: Referenz entfernt →
Randstaerke 16.4 % → 16.5 %. `[GEMESSEN]` Also: Referenz fuer Konturstaerke, Schattierungsverfahren,
Palette und Glanzbehandlung; Geometrie im Text, und die bleibt naeherungsweise.

**R3 — Der Satz, der dazugehoert, ist Pflicht:**

```
Use the reference image only for ART STYLE — outline weight, shading method, saturation,
highlight treatment. Ignore its layout and proportions entirely.
```

Ohne "ignore its layout" kopiert das Modell die Geometrie der Referenz.

**R4 — Verkettung ueber `job_id`.** `nano_banana_pro` nimmt mehrere `image`-Referenzen inklusive
frueherer Job-IDs. Damit erbt jedes Folgeasset Palette und Licht des Ankers — **das ist der
technische Kern der Kohaerenz und billiger als jede Prompt-Formulierung.**

**R5 — Die Falle: Prior-Kollaps.** Wird ein Objekt im Prompt entkernt (Ornament entfernt, Flaeche
geleert), **waehrend** eine Referenz anliegt, springt das Modell auf den naechsten Nachbarbegriff —
der Rahmen wurde zum Holzschild und die Mitte voller Planken. Gegenmittel: das fehlende Merkmal in
einem **eigenen Absatz vor** der Dekoration als physische Tatsache deklarieren (siehe "THE MIDDLE
IS A HOLE" in §3.1).

**R6 — Wenn noch gar nichts existiert.** Dann ist der Anker der **Rahmen** (Begruendung §2.5), und
der Style Block aus §1 muss die Arbeit alleine machen. Ab dem zweiten Asset gilt wieder R1.

---

## 2.4 Spalte C — was hinterher gerechnet werden muss

**C1 — Randstaerke und Oeffnungsverhaeltnis: 9-Slice.**
Erwarteter Defekt: 16.4 % bei 5:4, **22–26 % bei 1:1** — das quadratische Format macht den Prior
schlechter, nicht besser. `[GEMESSEN]` Prompten hilft nicht, Zuschneiden zerstoert Ornamente.

```powershell
Add-Type -Path "<skill>\tools\FrameSlice9.cs" -ReferencedAssemblies System.Drawing
[FrameSlice9]::Go("in.png", "out.png", 3270, 3001, 190)   # Breite, Hoehe, Randstaerke px
```

Ergebnis Vice Heat, sieben Rahmen: Oeffnung exakt 3270 × 3001 = 1.0896 (0.006 % daneben),
Rand 190 px = 5.8 %, aus Quellen mit 22–26 %.
**Und: das Zielverhaeltnis kommt aus dem Build, nie aus der Rasterangabe.** Ein 5×5-Raster bedeutet
keine 1:1-Oeffnung — Vice Heat ist 5×5 und misst 1.0897.

**C2 — Key-Farbe beidseitig flachziehen.** Flood Fill von der Mitte **und** von allen vier Ecken,
**nie** eine Farbregel (die frisst angehaengtes Blattwerk). Praedikate, die funktioniert haben:
`interior: g>90 && g>r+35 && g>b+35` · `exterior: r>195 && g>195 && b>195`.

**C3 — Ornament-Schnitt, wenn Ornamente in die Oeffnung haengen.** Morphologisch, nicht farblich:
Dicke ist der Diskriminator (Blaetter 200–500 px, Ranken 15–25 px). Details in
`../ux/04-frame-asset-recipe.md` §3.2b. **Aber zuerst §3.2 pruefen:** das Ornament, das man nicht
kontrollieren kann, ist selten das, das das Thema traegt — Weglassen kostet eine Generierung statt
vier.

**C4 — Key nach jedem Resample zurueckschnappen** (±10/±10/±12), sonst kriecht der Flood Fill in
den Lanczos-Saum und die Oeffnung misst 24 px zu breit.

**C5 — Verifikation: Flood-Fill-Bbox PLUS Median-Kanten.** Nie eine einzelne Scanlinie — das hat
einmal einen falschen Rahmen ausgeliefert. Rechteckigkeit unter 99.5 % heisst: da haengt noch was
in der Oeffnung.

**C6 — Korn ist eine Renderer-Ebene, kein Bildmerkmal.** Hacksaw fuehrt `noise64.png`: 64 × 64,
exakt neutralgrau (S 0.0), Y-Mittel 152.4, Streuung 62.9, 18 Stufen. Genau deshalb ist es als
Kohaerenzmittel **ueberlegen** — ein Bildmodell haelt Korn ueber vier Generierungen nicht gleich,
eine 64×64-Kachel schon.
Kalibrierung fuer die Pruefung: verlustfreies Standbild hp_std **0.29**, dieselbe Kunst durch H.264
**1.75–2.00** → **Codec-Boden ≈ 1.8**. Alles darueber ist echtes Korn (Punk Rocker 5.88 = 3.3x
Boden), alles am Boden ist keins (Bushido 2.31 / 2.42, Gates 2.11).

**C7 — Die Plattformschicht wird darueber gelegt, nicht generiert.** Traeger, Preis-Pille,
Kaufknopf, Bedienkonturen, Schliessen-X. Konventionswerte aus dem Korpus:
Traeger `#EA2048` · Pille `#EB294A` · Pillenkontur `#FFE62B` · Knopfkontur `#FFFFFF` (3 px, ohne
eigene Fuellung) · Kaufbalken gruen `#47B04B` = "du kaufst die Runde", orange `#FF5E00` = "erhoehter
Einsatz". Ticket-Kachel Gold mit Verlauf `#F4E47E` (Y 205.9) → `#AF5D23` (111.2).

**C8 — Renderer-Arbeit ohne Generator** (groesster Gewinn pro Aufwand):
Symbol-Schlagschatten (Offset ~4 % der Zellgroesse, Blur ~6 %, Deckung ~0.35 — `[SCHAETZUNG]`),
Board-Innenschatten und Vignette, Walzentrenner (2–4 % der Zellbreite).

**C9 — Geometrie generell.** Bildmodelle koennen Proportionen nicht befolgen. Alles, was eine exakte
Zahl braucht, wird als **Stueck** generiert (eine Planke, eine Ecke, eine Ranke) und als 9-Slice
zusammengesetzt. Ein Modell, das eine Planke zeichnen soll, zeichnet eine Planke — der
"Rahmen"-Prior feuert gar nicht erst.

---

## 2.5 Reihenfolge und Verkettung — welches Asset zuerst

**Antwort: der RAHMEN.** Dann Hintergrund, dann Bonus-Buy-Karte, dann Logo.

```
[Symbolblatt, falls vorhanden]  ──R1──►  alle vier
        │
        ▼
   1. RAHMEN  ──job_id──►  2. HINTERGRUND  ──job_id──►  4. LOGO
        │                        │                          ▲
        └────────job_id──────►  3. BONUS-BUY-KARTE          │
                                                     (braucht beide)
```

**Warum der Rahmen der Anker ist — fuenf Gruende, alle belegt:**

1. **Er ist das einzige Asset mit harter Geometrie.** Randstaerke und Oeffnungsverhaeltnis muessen
   ohnehin nachgerechnet werden, und er braucht die meisten Versuche. Den Stil an ihm zu finden
   kostet also nichts zusaetzlich.
2. **Er traegt die meiste Materialinformation auf der kleinsten Flaeche.** Eine Rahmenschiene zeigt
   Material, Linienregel, Lichtrichtung, Schattenton und Glanzton gleichzeitig, und zwar gross.
   Ein Hintergrund zeigt davon fast nichts (Puffer Stacks LapVar 2.2).
3. **Er hat keinen Text.** Logo und Karte tragen Schrift; fehlgeschlagene Buchstaben verunreinigen
   den Stil-Read einer Referenz.
4. **Er ist die gemessene Modus-Invariante.** Bushido: Basis Y 54.4 / S p90 76 % gegen
   Shogun-Spins 54.3 / 77 % — 0.1 Y Unterschied, waehrend Himmel und Banner komplett umgefaerbt
   werden. Wer die Palette an etwas verankert, verankert sie am stabilsten Teil.
5. **Die Kaufkarte ist in 6/6 Pragmatic-Titeln aus dem Rahmenmaterial**, nie aus dem Symbolmaterial.
   Sie muss also nach dem Rahmen kommen, nicht davor.

**Warum Hintergrund vor Logo:** das Logo muss gegen den Hintergrund lesen und liegt in mehreren
Familien **im** Hintergrund (Motor Ways: frei auf dem Hintergrund, damit die Rahmensilhouette
ungebrochen bleibt; San Quentin: als Wandschild mit der Perspektive und Verschmutzung der Wand).

**Wenn ein Symbolblatt existiert, ist es die Referenz fuer alle vier** — der Rahmen bleibt trotzdem
das erste generierte Stueck, weil er die Geometrieschleife startet.

---

## 2.6 Abnahme-Checkliste

Vor dem Compositing. Was mit `[C]` markiert ist, wird gemessen, nicht angeschaut.

**Kohaesionsvertrag**
- [ ] Alle vier Prompts enthalten denselben STYLE BLOCK, **Zeichen fuer Zeichen**
- [ ] Alle vier enthalten dieselbe PALETTE-Zeile und dieselbe LICHT-Zeile
- [ ] Es gibt genau einen (hoechstens zwei) Schattenton im ganzen Set `[C]` — Hue-Spanne unter
      30 Grad, S 55–70, Y 27–40 im chromatischen Register
- [ ] Der Trennkanal ist benannt und in allen vier Assets bedient `[C]`
- [ ] Weissbudget eingehalten: Rahmen und Hintergrund 0 %, Symbole unter 3 %, Logo bis 20 % `[C]`

**Kontur**
- [ ] Rahmen traegt **keine** Kontur `[C]` — Maske Y < 15 ueber dem Rahmenbereich = 0 Pixel
- [ ] Hintergrund traegt **keine** Kontur `[C]` — dito
- [ ] Bonus-Buy-Karte traegt **keine** Kontur `[C]` — dito
- [ ] Logo traegt eine, chromatisch bzw. laut Register
- [ ] Chromatisches Register: kein Symbolpixel unter Y 27 bei S unter 0.47 `[C]`
      → `ffmpeg -i x.png -vf signalstats -f null -` oder eigener Sampler

**Geometrie**
- [ ] Oeffnungsverhaeltnis aus dem **Build** genommen, nicht aus der Rasterangabe
- [ ] 9-Slice gelaufen, Rand auf Zielstaerke `[C]`
- [ ] Rechteckigkeit ≥ 99.5 % `[C]`, gemessen per Flood-Fill-Bbox **und** Median-Kanten
- [ ] Nichts haengt in die Oeffnung

**Key**
- [ ] Key-Farbe pro Thema gewaehlt, nicht global
- [ ] Innen und aussen flachgezogen, per Flood Fill
- [ ] Nach dem Resample zurueckgeschnappt
- [ ] Despillt, kein Farbsaum an irgendeiner Kante
- [ ] Kein Motivteil beruehrt den Key-Rand

**Szene**
- [ ] Bildmitte des Hintergrunds ist leer
- [ ] Vordergrund-Requisiten werden vom Bildrand **angeschnitten** (sonst lesen sie als Aufkleber)
- [ ] Requisitenlicht zeigt zur Mitte
- [ ] Mindestens zwei Ornamente ueberlappen den Rahmen nach innen, mindestens eins nach aussen
- [ ] Korn kommt aus der Renderer-Ebene, nicht aus den Bildern `[C]` — hp_std der Assets am
      Codec-Boden (~1.8) oder darunter

---

# TEIL 3 — DAS PAKET-TEMPLATE

Vier Prompts. **Drei Bloecke darin sind in allen vier wortgleich** — `{STYLE_BLOCK}`,
`{PALETTE}`, `{LICHT}`. Genau das erzeugt die Kohaerenz; alles andere ist Motiv.

## 3.0 Die Platzhalter — wie man sie fuellt

| Platzhalter | Was hineinkommt | Beispiel | Woher |
|---|---|---|---|
| `{THEMA}` | Ein bis drei Woerter, das Sujet | `weathered farm at harvest` | Kunde |
| `{STYLE_BLOCK}` | Der komplette Absatz aus §1.x, unveraendert | siehe §1.3 | Familienwahl |
| `{PALETTE}` | **Eine** englische Zeile mit: Schattenton-Hex, zweite Familie (optional), Highlight-Ton, Weissbudget | siehe unten | §2.1 #3, #5 |
| `{LICHT}` | **Eine** englische Zeile: Richtung + Schattenrichtung + Lichtfarbe | siehe unten | §2.1 #6 |
| `{MATERIALIEN}` | 3–5 benannte reale Stoffe, Komma-Liste | `weathered pine planks, braided hemp rope, chipped enamel, galvanised sheet metal` | §2.1 #1 |
| `{ORT}` | Der Schauplatz als Ort, nicht als Stimmung | `a barnyard at the end of a summer afternoon` | Thema |
| `{SCHLUESSELOBJEKTE}` | Die 4–8 Gegenstaende, positionsweise verteilbar | `hay bales, a leaning fence, a tin watering can, a windmill` | Thema |
| `{KEY_HEX}` | Chroma-Key, **pro Thema gewaehlt** | `00FF00` | §1.x pro Familie |
| `{SPIELNAME}` | Der Wortlaut des Logos | `GOLDEN HARVEST` | Kunde |
| `{FEATURE}` | Name des gekauften Features | `HARVEST SPINS` | Math |

**Bauform von `{PALETTE}`** — eine Zeile, immer nach demselben Muster:

```
PALETTE: every shaded plane and every cast shadow in the picture resolves to <SCHATTEN_HEX>;
<ZWEITE_FAMILIE_HEX> appears only on <MATERIAL>; highlights on <MATERIALKLASSE> run into
<HIGHLIGHT_HEX>; pure white appears only on <MATERIAL> and lettering and nowhere else.
```

**Bauform von `{LICHT}`** — eine Zeile:

```
LIGHT: one <HAERTE> light from <UHRZEIT>, every drop shadow pointing to <GEGEN_UHRZEIT>;
<FARBAUSSAGE>.
```

**Bauform von `{KEY_HEX}`** — pro Thema, nie global:

| Palette des Themas | Key |
|---|---|
| warm (Obst, Feuer, Holz, Haut, Blut) | `00FF00` |
| gruen-dominant (Blattwerk, Dschungel, Bambus) | `0A1482` |
| Magenta/Teal-Licht (Familie 10) | `FF0000` oder `FFFF00` — ausrechnen |
| Graustufen-Buehne (Familie 4, RIP-City-Variante) | `00FF00` |
| gemischt | der Farbton mit dem groessten Abstand zu **jeder** wichtigen Motivfarbe |

`F60BF3` ist **kein** guter Standard: es liegt neben Rot, Pink und Violett, und sein
Antialiasing-Saum mischt **warm** (Blattkante gegen Magenta landet bei ~137,107,83, in jeder
farbbasierten Maske ununterscheidbar von Holz). Wenn ein Modell auf Magenta am saubersten fuellt:
auf Magenta generieren und als **ersten** Post-Schritt auf den echten Key flood-fillen.

---

## 3.1 PROMPT 1 — RAHMEN (zuerst generieren, er ist der Anker)

`aspect_ratio` nahe am Zielverhaeltnis der Oeffnung, sonst `5:4`. `resolution: 4k`, `count: 1`.

```
Use the reference image only for ART STYLE — outline weight, shading method, saturation,
highlight treatment. Ignore its layout and proportions entirely.

Draw a rectangular border made of {MATERIALIEN}, built as a real physical structure that
belongs to {ORT}: {RAHMEN_BAUFORM}.

THE MIDDLE IS A HOLE. You look straight through the border. The middle is one single large
empty rectangle of plain solid flat {KEY_NAME} hex {KEY_HEX} — no planks, no boards, no
{MATERIAL_1}, no texture, nothing drawn on it at all. The material forms only a narrow band
around the outside of the picture. Do not fill the middle.

PROPORTIONS — this is the whole point of the image:
- The band is EXTREMELY THIN, about one fortieth of the image width.
- The {KEY_NAME} opening inside it is ENORMOUS and fills almost the entire picture.
- Imagine a {KEY_NAME} screen with a pencil-thin edging around the very outside. The
  {KEY_NAME} must dominate overwhelmingly.
- The band is equally thin on all four sides.
- The opening is {RATIO} times as wide as it is tall.

DECORATION — SMALL pieces sitting ON the band, each only a little larger than the band is
thick: {ECK_ORNAMENTE}. They stay close to the material. There are no broad leaves and no
wide ornaments anywhere; anything that reaches away from the band is thin, like fine wire.

The border itself carries NO OUTLINE and NO KEYLINE of any kind. Its edges are made of
material meeting material.

{STYLE_BLOCK}

{PALETTE}

{LICHT}

Crisp clean edges, high detail, no text and no lettering anywhere.
Everything except the thin band and its small decorations is plain solid flat {KEY_NAME}
hex {KEY_HEX}, empty.
```

**Danach, verpflichtend:**

1. Key innen und aussen flachziehen (Flood Fill, nie Farbregel).
2. `FrameSlice9.Go(in, out, ZielbreitePx, ZielhoehePx, RandstaerkePx)`.
3. Key zurueckschnappen (±10/±10/±12).
4. Verifizieren: Flood-Fill-Bbox **und** Median-Kanten, Rechteckigkeit ≥ 99.5 %.

**Was schiefgehen wird und wogegen man nicht anschreibt:** Randstaerke 16.4 % (5:4) bzw.
22–26 % (1:1); Oeffnungsverhaeltnis 1.365–1.47 statt der gewuenschten Zahl; Aussenflaeche
**weiss** statt Key; Innenflaeche fleckig. Alles vier ist Post-Processing, kein Prompt-Problem.

**Wenn ein Ornament vier Versuche lang in die Oeffnung haengt:** nicht umformulieren — die
Ornamentklasse aus dem Entwurf streichen. Vier Versuche Eindaemmung gegen einen Versuch Weglassen.
`[GEMESSEN]`

---

## 3.2 PROMPT 2 — HINTERGRUND (verkettet auf den Rahmen-Job)

`aspect_ratio: 16:9`, `resolution: 4k`, `count: 1`, `medias: [{role:"image", job_id: <RAHMEN>}]`.

Der Hintergrund ist das **billigste** Asset des Pakets — die Detaildichte liegt gemessen um Faktor
22 bis 808 unter der Symbolebene. Wer ihn zum Hauptbild macht, zerstoert die Lesbarkeit.

```
Use the reference image only for ART STYLE — material, outline rule, shading method,
palette, light direction. Ignore its layout and proportions entirely.

A wide view of {ORT}.

COMPOSITION, position by position:
- LEFT FOREGROUND: {OBJEKT_L}, seen up close so it is large and detailed, cut off by the
  left edge of the picture, lit from the upper right.
- RIGHT FOREGROUND: {OBJEKT_R}, seen up close so it is large and detailed, cut off by the
  right edge of the picture, lit from the upper left.
- UPPER CORNERS: {OBJEKT_OBEN} hanging in from above, only partly visible.
- FAR BACKGROUND: {OBJEKT_FERN}, seen from far away so the colours are pale and cool and
  the shapes are simple, with soft haze between them.
- GROUND: {BODEN}.

THE ENTIRE WIDE MIDDLE OF THE IMAGE IS EMPTY {HIMMEL_ODER_WAND} WITH NO OBJECTS. It stays
quiet and uncluttered across the whole centre, from side to side and from top to bottom.
Nothing is drawn there.

DEPTH: things further away are lighter, cooler, less saturated and less contrasty than
things near; near things overlap far things; the far plane is softly out of focus while
the near objects stay sharp.

Nothing in this picture carries an outline or a keyline of any kind. Nothing in it is
darker than the darkest tone named in the palette below.

{STYLE_BLOCK}

{PALETTE}

{LICHT}

No text and no lettering anywhere.
```

**Zwei Regeln, die den Tiefeneindruck tatsaechlich erzeugen** (und ohne die er ausbleibt):

> Vordergrund-Requisiten **muessen vom Bildrand angeschnitten** werden. Der Anschnitt ist das,
> was eine Welt jenseits des Rahmens behauptet. Ein Objekt, das komplett ins Bild passt, liest
> als Aufkleber.

> Die Lichtrichtungen der linken und rechten Requisite werden **gespiegelt**, damit beide zur
> Mitte hin beleuchtet sind. Dieses eine Detail macht aus Einzelstuecken eine Szene.

**Ausbaustufe.** Wer mehr Tiefe braucht, generiert statt eines Bildes drei: Himmel (opak,
kein Key), Mittelgrund (Key, oben Key-Flaeche), zwei Vordergrund-Requisiten (Key). Vollstaendige
Ebenenliste in `../feel/10-background-layer-asset-spec.md` §1. Ebene 1 braucht **keinen** Key.

---

## 3.3 PROMPT 3 — BONUS-BUY-KARTE (verkettet auf den Rahmen-Job)

> **KORREKTUR 2026-08-14 — dieser Prompt ist in der unten stehenden Form ueberholt.**
>
> Die adversarische Pruefung hat einen direkten Widerspruch zu `02-BUY-MENU.md` gefunden:
> dort erzeugt §5.1 ein **quadratisches Emblem, randabfallend, ohne Traeger, ohne Rahmen,
> das alle vier Bildkanten beruehrt**. Hier unten steht das genaue Gegenteil — eine
> aufrechte Karte MIT Traeger, die frei im Key schwebt. Beides fuer dieselbe Stelle im Paket.
>
> **Es gilt `02-BUY-MENU.md`.** Der Kartentraeger wird ueberhaupt nicht generiert: er ist in
> allen gemessenen Titeln eine flache UI-Ebene, bei Hacksaw sogar reines DOM. Generiert wird
> nur das **Emblem** nach `02-BUY-MENU.md` §5.1, quadratisch und randabfallend; der Traeger
> wird nach §6.1 gebaut, einmal, und fuer jedes Spiel wiederverwendet.
>
> Zwei Faelle sparen sogar das Emblem: hat das Feature einen eigenen Walzenstand, nimmt man
> ein Standbild der eigenen Walzen (`02` §5.0). Und die teure Kaufstufe zeigt **dasselbe
> Objekt in groesserer Menge**, nie ein zweites Motiv (`02` §5.3).
>
> Der Prompt unten bleibt nur als Beleg stehen, wie die Fassung vor der Korrektur aussah.
> **Nicht verwenden.**

`aspect_ratio: 3:4`, `resolution: 4k`, `count: 1`, `medias: [{role:"image", job_id: <RAHMEN>}]`.

**Der wichtigste Satz des ganzen Teils:** generiert wird **nur das Kunstfenster und sein Traeger**.
Preis, Feature-Name, Volatilitaetsangabe, Kaufbalken und Preis-Pille werden **hinterher als flache
Vektorwerte darueber gesetzt** (§2.4 C7). In allen gemessenen Referenztiteln ist genau das der
Aufbau — bei Hacksaw ist die Karte sogar eine DOM-Ebene und ueberhaupt kein Bild.

```
Use the reference image only for ART STYLE and MATERIAL — the same substance the border is
made of. Ignore its layout and proportions entirely.

A single upright rectangular {KARTEN_TRAEGER} standing alone against plain solid flat
{KEY_NAME} hex {KEY_HEX}, made of {MATERIAL_VOM_RAHMEN} — the same material as the border,
in the same light.

Inside it, filling most of its area, one recessed picture window showing {FEATURE_MOTIV},
drawn in exactly the same manner as everything else.

THE INNER FACE IS A POOL OF LIGHT, not a flat fill: it is brightest across the middle where
the picture sits and falls away into shadow along the top edge and along the bottom edge, so
that a bright word placed on those darker bands would read on its own without any outline
behind it. Leave those two bands empty.

The card carries NO OUTLINE and NO KEYLINE of any kind — it is bounded by material, by its
own edge and by a soft shadow, exactly like the border.

No text, no lettering, no numbers, no symbols and no writing anywhere in the picture.

{STYLE_BLOCK}

{PALETTE}

{LICHT}

Nothing touches the edge of the picture; the card floats with clear {KEY_NAME} all around it.
```

**Warum "no text" so ausfuehrlich dasteht:** ein Bildmodell setzt auf eine Karte reflexhaft Schrift,
und generierte Schrift ist unbrauchbar (falsche Buchstaben, keine Lokalisierbarkeit, keine
Preisformatierung). Die Textzone wird stattdessen durch die **Lichtpfuetze** vorbereitet — hell wo
das Bild sitzt (Y 82), dunkel wo der Text hinkommt (Y 36–51), 46 Y-Stufen in einer Karte.
`[GEMESSEN, Puffer Stacks]`

**Was hinterher darauf kommt** (Konventionswerte aus dem Korpus):

| Element | Wert | Bemerkung |
|---|---|---|
| Traeger / Sektionspille | `#EA2048` | ueber Titel hinweg byteweise identisch |
| Preis-Pille | `#EB294A`, Kontur `#FFE62B` 2 px | Preis steht oft **ausserhalb** der Karte darunter |
| Kaufbalken "du kaufst die Runde" | `#47B04B` gruen, 24px/700 | Hacksaw-Konvention |
| Kaufbalken "erhoehter Einsatz" | `#FF5E00` orange | Ante / FeatureSpin — andere Klasse |
| Aktivieren-Knopf | 3 px `#FFFFFF` Kontur ohne eigene Fuellung | Nolimit |
| Gold-Ticketkachel | Verlauf `#F4E47E` (Y 205.9) → `#AF5D23` (Y 111.2) | wenn eine Kachel gebraucht wird |
| Rangkennzeichnung | ueber **Saettigung**, nicht ueber Helligkeit | True Grit: Bonus Gold S 77 % gegen Booster Grau S 0 %, bei identischer Kantenbreite 9 px und identischer Helligkeit Y 178/179 |

**Preisleiter** (echte Branchenkonvention, im Gegensatz zur Optik): Einstieg **75–100x** Gesamteinsatz
in 7 von 8 gemessenen Titeln, Sprung zur naechsten Stufe **multiplikativ** mit Faktor 2–5 (am
haeufigsten **x5**), zwei bis drei Stufen der Normalfall, vier die Obergrenze. Die Ante-Bet-Option
ist **nie** in derselben Leiter und wird optisch abgesetzt.

---

## 3.4 PROMPT 4 — LOGO (verkettet auf Rahmen und Hintergrund)

`aspect_ratio: 16:9` bei einzeiligem Wortlaut, `4:3` bei zwei gestapelten Woertern.
`resolution: 4k`, `count: 1`, `medias: [{job_id: <RAHMEN>}, {job_id: <HINTERGRUND>}]`.

Das Logo ist das **einzige** Asset mit einer echten mehrlagigen Kontur (7/7 geprueften Titeln) und
das einzige mit reinem Weiss (bis 20 % seiner Pixel).

```
Use the reference images only for ART STYLE, MATERIAL and PALETTE. Ignore their layout and
proportions entirely.

The words {SPIELNAME} as a single wordmark standing alone against plain solid flat
{KEY_NAME} hex {KEY_HEX}.

CONSTRUCTION, from back to front:
- a coloured glow radiating outward from behind the letters,
- a solid extrusion under the letters, giving them thickness downward and slightly right,
- an outer keyline in a deep saturated tone of the letters' own colour, never neutral black,
- a second, narrower inner band in a contrasting colour just inside that keyline,
- the letter faces themselves in {LOGO_MATERIAL}, carrying a vertical gradient that is
  lighter AND paler at the top and darker AND more saturated at the bottom,
- a hard specular along the upper edge of each letter.

The letters sit at slightly uneven heights and the word is not perfectly level, as if the
sign were built by hand. {LOGO_ORNAMENT}

Two or three letters may be replaced by small objects from {SCHLUESSELOBJEKTE}, drawn at the
same size as the letters they stand in for.

This is the ONE place in the whole set where a keyline belongs and where pure white is
allowed.

{STYLE_BLOCK}

{PALETTE}

{LICHT}

Nothing touches the edge of the picture; clear {KEY_NAME} all around the wordmark.
```

**Die Logo-Formel ist an vier Studios bestaetigt** (Massive-Stapel): sechs Schichten, davon der
weisse Aussenrand **optional**, der senkrechte Verlauf **nicht** — und er geht immer mit einer
Saettigungsbewegung einher: oben heller UND blasser, unten dunkler UND satter.

**Korrektur, die man kennen muss:** es gibt **zwei** Logo-Assets, nicht eins. In der Lobby laeuft
schmucklose weisse Fettgroteske (Y 235, S 0 % auf Grund Y 74, S 93.5 % — 161 Y-Stufen ohne ein
einziges Dekorelement), im Spiel der volle Stapel. Wer nur den Stapel baut, hat kein Lobby-Asset.

**Wohin das Logo gehoert** — familienabhaengig, und das entscheidet ueber den Prompt-Kontext:

| Familie | Ort |
|---|---|
| 4 Werkstatt | **frei auf dem Hintergrund**, damit die Rahmensilhouette ungebrochen bleibt |
| 6 Pinselkante, 7 Strassendruck | **im** Hintergrund haengend, mit dessen Perspektive und Verschmutzung |
| 1, 2, 3, 5 | auf der Rahmenoberkante, die Silhouette bewusst durchbrechend |
| 10 Neonnacht | aus stumpfem Material, mit Schein von hinten |

---

## 3.5 Ausgefuelltes Beispiel — Familie 3 Hofwaerme, Thema Erntehof

Alle Werte aus dem verlustfrei gemessenen Referenztitel des Registers.

```
{THEMA}              weathered farm at harvest
{FAMILIE}            3 Hofwaerme
{MATERIALIEN}        weathered pine planks, braided hemp rope, chipped enamel,
                     galvanised sheet metal, ripe vegetable skin
{ORT}                a barnyard at the end of a summer afternoon
{SCHLUESSELOBJEKTE}  hay bales, a leaning fence, a tin watering can, a windmill,
                     crates of tomatoes, corn cobs
{KEY_HEX}            00FF00   (warme Palette)
{SPIELNAME}          GOLDEN HARVEST
{FEATURE}            HARVEST SPINS
{RATIO}              1.31
```

`{PALETTE}` — eine Zeile, in allen vier Prompts identisch:

```
PALETTE: every shaded plane and every cast shadow in the picture resolves to hex 411B14, a
warm deep red-brown at about seventy percent saturation; a single cold family, hex 0D1744,
appears only on sheet metal and on lettering; highlights on wood, hay and organic material
run into warm cream rather than white; pure white appears only on metal, on glass and on
lettering, nowhere else; fills run fully saturated.
```

`{LICHT}` — eine Zeile, in allen vier Prompts identisch:

```
LIGHT: one soft light from ten o'clock, every drop shadow pointing to four o'clock; the light
is warm and there is exactly one source, with no second coloured source anywhere.
```

`{STYLE_BLOCK}` = der Absatz aus §1.3, unveraendert.

**Prompt 1, fertig eingesetzt** (der Rahmen; die anderen drei nach demselben Muster):

```
Use the reference image only for ART STYLE — outline weight, shading method, saturation,
highlight treatment. Ignore its layout and proportions entirely.

Draw a rectangular border made of weathered pine planks, braided hemp rope, chipped enamel
and galvanised sheet metal, built as a real physical structure that belongs to a barnyard at
the end of a summer afternoon: two upright barn posts at the sides carrying a plank lintel
above and a plank sill below, with rope lashings at the joints and a strip of galvanised
sheet metal capping the top edge.

THE MIDDLE IS A HOLE. You look straight through the border. The middle is one single large
empty rectangle of plain solid flat green hex 00FF00 — no planks, no boards, no wood, no
texture, nothing drawn on it at all. The wood forms only a narrow band around the outside of
the picture. Do not fill the middle.

PROPORTIONS — this is the whole point of the image:
- The band is EXTREMELY THIN, about one fortieth of the image width.
- The green opening inside it is ENORMOUS and fills almost the entire picture.
- Imagine a green screen with a pencil-thin wooden edging around the very outside. The green
  must dominate overwhelmingly.
- The band is equally thin on all four sides.
- The opening is 1.31 times as wide as it is tall.

DECORATION — SMALL pieces sitting ON the band, each only a little larger than the band is
thick: a coil of rope in the top left corner, a small enamel number plate bolted to the top
right, three corn cobs tied to the lower left post, a bent horseshoe on the sill. They stay
close to the wood. There are no broad leaves and no wide ornaments anywhere; anything that
reaches away from the band is thin, like fine wire.

The border itself carries NO OUTLINE and NO KEYLINE of any kind. Its edges are made of
material meeting material.

Sticker cartoon built from real materials: weathered carved wood, braided rope, chipped
enamel, rubber, painted metal, ripe vegetable skin, every body generously rounded. It carries
a heavy closed keyline and full gradient shading at the same time, both, never one without
the other. The keyline is solid near-black and it is asymmetric so that it carries the light:
thin along the top contour and two to three times as thick along the bottom contour, with the
sides in between, and exactly the same colour on all four sides. Inside the keyline lies a
saturated gradient, or two to three flat colour steps with a hard edge between them about
seventy-five luma apart, plus separate hard-edged white glints along the upper edge and a
four-point star glint on anything glassy. Every shaded plane and every cast shadow in the
picture resolves to one single warm shadow tone; at most one cold second family exists,
reserved for sky-lit metal. Highlights on wood and organic material run into warm cream, and
pure white appears only on metal, glass and lettering. No grain, no noise, no halftone and no
dirt: the only texture is drawn, such as a paint drip built as a shape with the same keyline
around it. One soft light from ten o'clock, every drop shadow pointing to four o'clock.

PALETTE: every shaded plane and every cast shadow in the picture resolves to hex 411B14, a
warm deep red-brown at about seventy percent saturation; a single cold family, hex 0D1744,
appears only on sheet metal and on lettering; highlights on wood, hay and organic material
run into warm cream rather than white; pure white appears only on metal, on glass and on
lettering, nowhere else; fills run fully saturated.

LIGHT: one soft light from ten o'clock, every drop shadow pointing to four o'clock; the light
is warm and there is exactly one source, with no second coloured source anywhere.

Crisp clean edges, high detail, no text and no lettering anywhere.
Everything except the thin band and its small decorations is plain solid flat green hex
00FF00, empty.
```

**Der scheinbare Widerspruch im STYLE BLOCK ist beabsichtigt.** Er beschreibt die Konturregel des
Registers (schwere Kontur), waehrend der Rahmen-Absatz sie fuer **dieses** Asset ausdruecklich
aufhebt. Genau so ist es gemessen: 3.30 % aller Pixel unter Y 15, davon null auf dem Rahmen. Die
Reihenfolge im Prompt sorgt dafuer, dass die Ausnahme gewinnt — asset-spezifische Anweisungen
stehen **vor** dem Style Block, weil das Modell fruehe Absaetze staerker gewichtet. `[VERMUTET]`

---

## 3.6 Build-Parameter

```json
{
  "model": "nano_banana_pro",
  "resolution": "4k",
  "count": 1,
  "order": ["frame", "background", "buyCard", "logo"],
  "chaining": "pass the frame job_id as an image reference to all three followers",
  "styleReference": "the game's own symbol sheet if it exists, always with 'ignore its layout'",
  "aspectRatio": {
    "frame": "closest to the grid opening ratio, else 5:4",
    "background": "16:9",
    "buyCard": "3:4",
    "logo": "16:9 single line, 4:3 stacked"
  },
  "sharedVerbatim": ["{STYLE_BLOCK}", "{PALETTE}", "{LICHT}"],
  "keyColour": {
    "warm": "#00FF00",
    "greenDominant": "#0A1482",
    "magentaTealLight": "compute — #FF0000 or #FFFF00",
    "neverDefault": "#F60BF3"
  },
  "expectedDefects": {
    "borderThicknessPctOfOpening": { "5:4": 16.4, "1:1": [22, 26] },
    "openingRatioDelivered": [1.365, 1.47],
    "outsideArea": "white, not the key colour",
    "insideArea": "non-uniform, muddy patch in the centre",
    "buyCard": "the model will place invented lettering unless forbidden three times"
  },
  "postProcess": [
    "flattenKey (flood fill, never a colour rule)",
    "cutIntrudingOrnament (morphological, thickness discriminator)",
    "FrameSlice9 (thickness + ratio in one step)",
    "snapKey (+-10/+-10/+-12)",
    "despill",
    "verify (floodFillBbox + medianEdges, rectangularity >= 0.995)",
    "overlay platform layer (carrier, price pill, buy bar, close X)",
    "renderer: grain tile, symbol drop shadow, board inner shadow, vignette, reel separators"
  ],
  "forbiddenWords": ["casino", "slot", "game", "asset", "premium", "cinematic", "stunning",
                     "epic", "glossy", "grain", "grunge", "noise", "vintage texture"],
  "verifyMetrics": {
    "keylineMaskThreshold": "Y < 15",
    "keylineAllowedOn": ["symbols", "logo"],
    "keylineForbiddenOn": ["frame", "background", "buyCard"],
    "chromaticRegisterFloor": { "Y": 27, "S": 0.47 },
    "neutralRegisterCeiling": { "Y": 2.3, "channelSpread": 7 },
    "whiteBudgetPct": { "frame": 0, "background": 0, "symbols": 3, "logo": 20 },
    "grainCodecFloorHpStd": 1.8,
    "lumaConvention": "BT.601 studio range, #000000 = 16.0"
  }
}
```

---

## 4. GAPS — was dieses System noch nicht kann

- **Die Style Blocks sind nicht gegen den Generator getestet.** Sie sind aus Messungen an fertigen
  Spielen abgeleitet, nicht aus Generierungen zurueckgerechnet. Erste Runde: eine Generierung pro
  Familie, dann die Bloecke gegen das Ergebnis nachziehen. Erwartungswert nach Erfahrung mit
  vergleichbaren Prompts: zwei bis drei Versuche je Asset.
- **Die Behauptung "asset-spezifische Anweisung vor dem Style Block gewinnt" ist `[VERMUTET]`.**
  Sie folgt aus Beobachtungen zur Absatzreihenfolge, ist aber nicht kontrolliert gemessen. Test:
  denselben Prompt mit vertauschter Reihenfolge, Konturmaske Y < 15 auf dem Rahmen vergleichen.
- **Familie 10 hat keine gemessene Key-Farbe.** Magenta/Teal-Licht kollidiert mit Gruen und mit
  Magenta; Rot und Gelb sind hergeleitet, nicht erprobt.
- **Die Kaufkarten-Geometrie ist ungemessen.** Kartenbreite im Verhaeltnis zur Bildbreite, Abstand
  der Karten untereinander, Position der Preiszone — alles nur qualitativ erfasst.
- **Das Verhaeltnis Strichstaerke zu Versalhoehe fuer Logo gegen Kartenwerte ist `[NICHT GEMESSEN]`**
  (die automatische Messung erfasst die Zellgroesse, nicht den Buchstaben).
- **Die Gleichverteilung des Korns ueber alle vier Assets ist nicht belegt** — die verfuegbaren
  Messboxen enthielten Struktur statt ebener Flaeche.
- **Mobile-Layouts fehlen komplett**, sowohl fuer den Rahmen als auch fuer das Kaufmenue.
- **Nur `nano_banana_pro` ist fuer diesen Zweck erprobt.** Ob `recraft_v4_1` (echter
  `background_color`-Parameter, spart das Key-Flachziehen) einen duenneren Rand liefert, ist einen
  Versuch wert und wurde nie unternommen.
