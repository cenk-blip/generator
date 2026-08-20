# Zustandsdesign — Basisspiel gegen Freispiele als Rezept

Arbeitsgrundlage fuer den zweiten Zustand jedes Spiels. Beantwortet die Frage "was aendert sich,
wenn das Spiel in die Freispiele geht" nicht als Geschmacksfrage, sondern als Bauanleitung mit
Zahlen und mit einer Kostenrechnung.

Quellen — 17 Titel aus sechs Haeusern, alle Zahlen dort nachrechenbar:
`_evidence/zustand-pragmatic-a.md` (Gates of Olympus 1000, Sugar Rush 1000) ·
`zustand-pragmatic-b.md` (Dog House Megaways 1000, Zeus vs Hades, Sweet Bonanza 1000,
Starlight Princess 1000) · `zustand-nolimit-a.md` (Mental, San Quentin, Punk Rocker) ·
`zustand-nolimit-b.md` (Tombstone R.I.P, True Grit Redemption 2, Blood & Shadow 2, Bushido) ·
`zustand-modern.md` (Hazakura Ways, Motor Ways, Graffiti Ways) ·
`zustand-hacksaw-live.md` (Wanted Dead or a Wild, live gekauft) ·
`kohaesion.md` (die Schwellen) · `00-ARTSTYLE-SYSTEM.md` (die Stil-Familien).

Kennzeichnung: **[GEMESSEN]** aus Pixeln oder woertlich aus dem Regeltext ·
**[BEOBACHTET]** im Frame gesehen, nicht numerisch belegt · **[VERMUTET]** Schluss daraus.

Alle Zeitangaben sind **PTS-Sekunden aus dem Container**, nie Framenummern — der Korpus ist
durchgehend VFR. Jeder Zustandsvergleich benutzt **dieselbe Box in beiden Zustaenden**, jede
Pixeldifferenz hat ein **Kontrollpaar** aus zwei Frames desselben Zustands.

---

## 0. Die Kurzfassung — sieben Saetze

1. **Es aendert sich die Welt, nicht das Geraet.** In **14 von 17** Titeln bleiben Rahmen,
   Walzenfeldgeometrie, Symbolfarben und Logo vollstaendig stehen, waehrend der Hintergrund um bis
   zu 90 % Helligkeit oder 142 Grad Farbton wandert. In **drei** Titeln mit benannter Erweiterung:
   Tombstone malt die Rahmenoberflaeche neu (r = −0.25), Sky Bounty montiert eine Sammelleiste auf
   die **obere Schiene** (r = 0.33 bei ΔY −16.6 %, waehrend die Pfosten mit r = 0.92–0.96 halten),
   und Wanted / Great Train Robbery laesst Rahmen **und** Walzenfeld ganz verschwinden.
   `[KORRIGIERT 2026-08-14 — die urspruengliche Fassung „17 von 17 ohne eine einzige Ausnahme"
   war im eigenen Dokument dreifach widerlegt.]`

   **Daraus ein nutzbares Rezept:** die Rahmen**pfosten** halten, die **obere Schiene ist der
   Montageplatz**. Dieselbe Stelle traegt bei Sky Bounty die Sammelleiste, bei Blood & Shadow die
   Kerze auf dem Giebel, bei Tombstone die Kette. Wer im Bonus etwas am Rahmen ergaenzen will,
   setzt es auf die obere Schiene und laesst die Pfosten unangetastet.

   **Pruefung deshalb getrennt:** `r ≥ 0.95` auf Pfosten **und** Schiene einzeln messen. ΔY und ΔH
   allein erkennen Tombstones Neubemalung nicht — der Titel liegt bei ΔY ±1 % und besteht die
   Abnahme, obwohl er genau das tut, was hier als teuerste Position gefuehrt wird.
2. **Der teuerste Weg ist nicht der wirksamste.** Bushido faerbt zwei Stoffbahnen um — rund 6 % der
   Bildflaeche — und fuehlt sich beim Spielen genauso wie ein Ereignis an wie Tombstone, das
   Hintergrund und Rahmenoberflaeche komplett neu malen laesst. Der Unterschied ist nicht
   Qualitaet, sondern Preis. `[GEMESSEN, nolimit-b.md]`
3. **Eine Achse geht ganz durch, nie zwei halbe.** Entweder der Farbton dreht um 55–142 Grad, oder
   die Helligkeit geht auf 0.10–0.45, oder die Saettigung um Faktor 4–11 — aber nur eine davon
   fuehrt. Zwei halbherzige Aenderungen lesen als Fehler, nicht als Ereignis.
4. **Unter 12 Grad Farbton und 10 % Helligkeit passiert nichts.** Das ist exakt die
   Kohaesionsbreite aus `kohaesion.md` — also genau das Band, in dem etwas als *dieselbe Szene*
   liest. Wer darunter bleibt, hat definitionsgemaess keinen zweiten Zustand gebaut.
5. **Umgeschaltet wird unter einer Deckung, nie als Ueberblendung der Welt.** Kurz vor dem
   Umschalten ist der alte Zustand noch messbar (Gates bei PTS 17.2500 noch der Basisspiel-Himmel,
   Sugar Rush bei 12.0000 noch das blaue Basisfeld). Wie stark gedeckt wird, ist frei — von
   einem einzigen Schwarzframe (33 ms) bis zu 2.2 s Cutscene.
6. **Der Rueckweg ist deutlich kuerzer als der Hinweg — mindestens Faktor 4.5.** Gemessene
   Verhaeltnisse: **4.5:1** (True Grit), 11:1 (Tombstone), 82:1 (Bushido). Niemand baut den
   Rueckweg symmetrisch. `[KORRIGIERT 2026-08-14 — die Fassung „mindestens fuenfmal" war durch
   den eigenen Messwert 4.5:1 im selben Dokument widerlegt.]`
7. **Von zwoelf Assetposten eines zweiten Zustands sind zehn ableitbar.** Neu erzeugt werden im
   guenstigsten Fall **null**, im Regelfall **eins** (der zweite Hintergrund). Das ist der ganze
   Punkt dieses Dokuments — Teil 3, Abschnitt 3.1.

### Der eine Satz, den man sich merken muss

> Der zweite Zustand ist kein zweites Spiel, sondern **dieselbe Maschine in einem anderen Raum**.
> Der Raum darf alles. Die Maschine bleibt stehen — **es sei denn, man faerbt den Raum um statt
> ihn zu tauschen; dann faerbt sich die Maschine mit, aber nur zu 45 bis 80 Prozent.**

---

# TEIL 1 — WAS AENDERN

## 1.1 Die Rangliste: Wirkung pro Aufwand

Aufwand in Einheiten: **G** = eine Bildgenerierung · **K** = ein kleines Asset (Plakette, Kachel,
Leuchtelement) · **F** = eine Farbkurve im Renderer, kostet keine Generierung · **R** = reine
Renderer-Arbeit (Partikel, Deckung, Timing).

| # | Aenderung | Aufwand | Gemessene Wirkung | Beleg |
|---|---|---|---|---|
| **1** | **Hintergrund graden statt tauschen** | **F** | 40 % aller Pixel bewegen sich um mehr als 30 Stufen (Kontrolle 4 %) | Sugar Rush, Punk Rocker, True Grit, Bushido |
| **2** | **Statusebene tauschen** — Kaufplakette raus, Zaehlerplakette rein | **1 K, ableitbar** | der einzige Ort, an dem der Spieler den Zustand *liest*; in 17/17 Titeln vorhanden | Dog House, alle Nolimit-Titel |
| **3** | **Feld-Farbton drehen, Helligkeit sperren** | **F** | kehrt den Symbolkontrast um, ohne ein einziges Symbol anzufassen | Dog House `#591E1A` Y 47.2 → `#481555` Y 43.6: ΔH 284 Grad bei ΔY 3.6 |
| **4** | **Eine Lichtquelle einschalten** | **1 K** (klein, selbstleuchtend) | traegt die ganze Stimmungsumkehr auf 0.3 % der Bildflaeche | True Grit Laterne Y +65 % bei Umfeld −32 %; Bushido Kerben Ymed +3 % aber **Yp95 +56 %** |
| **5** | **Eine Vordergrund-Silhouettenebene** | **1 K** | erzeugt −58 % Luma unten, waehrend das Gemaelde dahinter nur −11 % macht | San Quentin, Publikumssilhouetten (Y-p05 = 0.0) |
| **6** | **Dauerpartikel** | **R** | traegt Bewegung, kostet nichts, faellt aber allein nicht als Zustand auf | Gates Blitzfunken, Sugar Rush Bonbonfall |
| **7** | **Uebergangsdeckung** | **R** oder **1 K** | ohne sie ist der Wechsel kein Ereignis, egal wie gross die Aenderung ist | Graffiti Stroboskop (0 Assets), Sweet Bonanza Kachel (1 K) |
| **8** | **Zweiter Hintergrund als eigenes Gemaelde** | **1 G** | groesster Einzelbeitrag: MAD 42.7–68.2 gegen Kontrollen 0.16–10.1 | Gates, Mental, Hazakura, Motor Ways, Graffiti |
| **9** | **Bonus-Intro-Karte** | **1 G** | frisst 60–90 % der Uebergangszeit, traegt aber am wenigsten zum *Zustandsgefuehl* bei, weil sie danach verschwindet | Gates 5.75 s von 6.35 s; Tombstone zwei Karten, 10.9 s von 12.4 s |
| **10** | **Zweiter Rahmen / neue Rahmenoberflaeche** | **1 G** | schlechtestes Verhaeltnis im ganzen Korpus: teuerste Position, und sie greift genau den Anker an, der die Wiedererkennung traegt | nur Tombstone macht das (r = −0.25 auf dem Rahmenpfosten) |

**Die Rangliste in einem Satz:** Position 1–3 kosten zusammen **keine einzige Generierung** und
liefern in vier gemessenen Titeln (Sugar Rush, Punk Rocker, True Grit, Bushido) einen vollstaendigen
Zustandswechsel. Erst wenn die Zeit da ist, kommt Position 8 dazu.

**Was nicht in der Liste steht, weil es nicht funktioniert hat:** Graffiti Ways bedient keinen der
Trennkanaele aus `00-ARTSTYLE-SYSTEM.md` §2.2 P6 — Feld Y 49.6 gegen Hintergrund 53–110,
Saettigung beidseitig hoch — und muss die Unschaerfe deshalb auf 200–275 : 1 aufdrehen statt auf
22 : 1 wie Motor Ways. Es sieht billig aus, und der Grund ist messbar. `[GEMESSEN, kohaesion.md]`

---

## 1.2 Wie viel Aenderung ist richtig

Zwei getrennte Baender. Die **Welt** darf sehr weit gehen, das **Geraet** praktisch gar nicht.
Beides gilt gleichzeitig, und das Verhaeltnis zwischen beiden ist die eigentliche Groesse.

### Band A — die Welt (Hintergrund, Requisiten, Licht)

| Band | Aenderung in der Box | Was der Spieler merkt | Belegtitel |
|---|---|---|---|
| **tot** | ΔH ≤ 12 Grad · ΔY ≤ 10 % · ΔS ≤ 5 Punkte | **nichts.** Das ist die Kohaesionsbreite: exakt das Band, in dem etwas als *dieselbe Szene* liest | Zeus Rahmen 4.5 Grad; Symbolpaletten aller Titel 1–5 Grad |
| **Randbereich** | ΔH 20–40 Grad **oder** ΔY 10–25 % | "irgendwas ist anders" — kein Ereignis. Reicht nur zusammen mit einem Motivtausch | Graffiti BG_LEFT Y +2 %, Hue −20 Grad — traegt nur, weil 0 % der Pixel identisch sind |
| **Arbeitsbereich** | ΔH **40–75 Grad** · ODER ΔY auf **0.35–0.65** · ODER voller Motivtausch bei gleichem Licht | liest sauber als Ereignis. **Hier sollte der Regelfall liegen.** | Sweet Bonanza +40…53 Grad · True Grit +59.7 Grad · Sugar Rush +55 Grad · Dog House Y ×0.31 · Hazakura Y ×0.20 |
| **oberes Ende** | ΔH **125–142 Grad** · ODER ΔY auf **0.10** · ODER ΔS ×**4–11** | Weltwechsel. Haelt noch, wenn Band B eingehalten wird | Blood & Shadow +126 Grad · Bushido +142 Grad · Mental Y ×0.10 · Tombstone S ×10.6 |
| **darueber** | Rahmen und Feld fallen ganz weg | **anderes Spiel.** Nur zulaessig, wenn die Lesbarkeit ins Symbol wandert | Wanted / Great Train Robbery: kein Rahmen, kein Feld, dafuer farbige Kontur plus Glow **pro Symbol** |

**Die Regel dazu:** eine Achse geht ganz durch, keine zwei halben.
Dog House faehrt reinen **Wert** (Himmel Hue 218.3 → 217.4 Grad, also ΔH 0.9 Grad = Messrauschen,
bei Y ×0.31). Tombstone faehrt reine **Saettigung** (S 8.1 → 86.0 %, ×10.6, bei ΔH nur −11 Grad).
True Grit faehrt reinen **Farbton** (+59.7 Grad, bei fallender Saettigung). Wer beide Achsen halb
bedient, bekommt kein Ereignis, sondern einen Grading-Fehler. `[GEMESSEN, nolimit-b.md]`

**Und noch eine Groesse, die man messen kann statt zu raten:** der Sprung im Verhaeltnis
Feld : Umgebung.

| Titel | Basisspiel | Freispiele | Faktor |
|---|---|---|---|
| Mental | 1.44 : 1 (linke Wand) / 1.82 : 1 (rechts) | 15.3 : 1 / 14.9 : 1 | **×10.6 / ×8.2** |
| Punk Rocker | 0.77 : 1 | 2.24 : 1 | **×2.9** |
| San Quentin | 0.74 : 1 | 0.45 : 1 | **×0.61 — gegenlaeufig** |

San Quentin ist der Beleg, dass die *Richtung* frei ist: dort wird das Feld relativ **dunkler**, und
die Aufmerksamkeit kommt stattdessen aus 180 Grad Farbtemperaturdrehung (Medianhue 228 → 47 Grad)
plus einer neuen Silhouettenebene. **Faustregel: entweder das Kontrastverhaeltnis bewegt sich um
Faktor ≥ 2.5, oder die Farbtemperatur um ≥ 130 Grad. Irgendetwas muss weit gehen.**

### Band B — das Geraet (Rahmen, Feld, Symbole, Logo)

| Element | Zulaessige Spanne | Gemessene Werte im Korpus |
|---|---|---|
| **Rahmen** | **konditional, siehe unten** | Bushido **0 %** (RGB-Median stimmt auf die Einerstelle, r = 0.998) · Motor Ways **0 %** (meanabs 0.56 gegen Kontrolle 0.53) · Tombstone **1 %** · San Quentin **1.8 %** (r = 0.998) · Gates ΔY 0.9, ΔS 0, ΔH 6 Grad · Hazakura **−8 %** bei Hue 12 → 12 Grad · Blood & Shadow **+11 %** |

> **KORREKTUR 2026-08-14 — der Rahmenwert ist konditional, nicht absolut.**
>
> Die urspruengliche Fassung „Rahmen ΔH ≤ 6 Grad, ΔY ≤ ±12 %" wird von genau den Titeln
> widerlegt, die das hier empfohlene Rezept fahren: **Sugar Rush** dreht die Bedienkonsole um
> **+56 Grad** und die Gehaeusesaeule um **+26 Grad**, **True Grit** den Rahmen um **+45.1 Grad**
> bei **−24 % Y**. Beide Vollfilter-Titel fielen durch die eigene Abnahmecheckliste — und
> Vollfilter ist die Empfehlung fuer Familie 2 und Familie 3.
>
> Die Bedingung stand schon in der Quelle und ging beim Uebertragen verloren
> (`zustand-nolimit-b.md`): *„Wer den Hintergrund nicht tauscht, darf den Rahmen mitziehen.
> Wer ihn tauscht, darf nicht."*
>
> | Fall | Rahmen darf |
> |---|---|
> | Hintergrund **getauscht** (neues Bild, r < 0.3) | ΔH ≤ 6 Grad · ΔY ≤ 12 % — **er muss stehen** |
> | Hintergrund **gegradet** (gleiches Bild umgefaerbt, r > 0.9) | **derselben Kurve folgen**, mit Faktor **0.45–0.80** |
>
> Der Faktor faellt mit dem Abstand zum Walzenfenster: Sugar-Rush-Konsole direkt am Fenster
> 56/56 = **1.00**, Gehaeusesaeule weiter aussen 26/56 = **0.46**, True Grit 45.1/59.7 = **0.76**.
> Also: je naeher am Spielfeld, desto mehr zieht der Rahmen die Farbdrehung mit.
| **Walzenfeld** | ΔY ≤ ±12 % · ΔH **frei** | Mental +8.6 % · Tombstone +8 % · True Grit +12 % · Gates **MAD 0.63 auf zwei Leerfeld-Frames** (= JPEG-Rauschen) · Motor Ways Zellfarbe **exakt RGB 39/39/39 in beiden Zustaenden** |
| **Symbole** | ΔH ≤ 5 Grad · ΔS ≤ 5 Punkte | Sweet Bonanza Banane 222,208,13 → 223,209,13 · Herz 241,13,35 → 241,12,35 · Mental Medianhue 28.2 → 27.1 Grad · Hazakura Papierfleck RGB 171,2/133,7/92,0 **in beiden** |
| **Logo** | **0** | Zeus 250,247,252 → 250,247,253 · Dog House Spitzlicht-Y 234.5 → 234.6 · Sugar Rush "1000" RGB 243,220,142 **in beiden** |

**Die zwei belegten Ausnahmen und warum sie erlaubt sind:**

- **True Grit** laesst den Rahmen um −24 % mitdunkeln (Hue +45.1 Grad gegen +59.7 Grad der Welt).
  Erlaubt, weil dort das *ganze Bild* eine einzige Farbabstimmung ist — Hintergrund r = 0.999,
  es wird kein einziges Pixel getauscht. Wenn nichts ausgetauscht wird, darf alles mitgehen.
- **San Quentin** laesst das Feld um −46.5 % fallen. Erlaubt, weil die Trennung dort ueber
  Farbtemperatur laeuft (Rahmen bleibt bei 215 gegen 213 Grad stehen, waehrend die Umgebung
  180 Grad dreht).

**Warum Band B so eng ist — die Begruendung steht in `kohaesion.md`:** 4–12 Grad Hue-Streuung ueber
acht Assets ist das Mass fuer "gehoert zu einer Szene". Zeus vs Hades fuehrt denselben Steinrahmen
in zwei Modi mit **4.5 Grad Abstand** (Olymp 209.6 gegen Hades 214.1) bei Y −39 % — ein Asset, zwei
Lichtsetzungen, nicht zwei Assets. Wer den Rahmen weiter bewegt, verliert genau die Groesse, an der
das Auge "dasselbe Spiel" festmacht.

---

## 1.3 Was IMMER gleich bleibt

Die harte Liste. In 17 von 17 Titeln unangetastet:

1. **Die Geometrie des Walzenfensters.** Zellenaufteilung, Zellgroesse, Spaltentrenner, Fensterlage.
   Das ist nicht nur Stilregel, sondern methodische Voraussetzung: waeren die Fenster verschieden,
   waere der ganze Boxvergleich unmoeglich gewesen. Gates: Leerfeldbox (700,250,700,400) liefert in
   beiden Zustaenden RGB-Median 84,31,71 und Y 51.9. Motor Ways: Zellfarbe RGB 39/39/39 in beiden.
2. **Die Symbolpalette.** Farbtondrift 1–5 Grad, Saettigungsdrift 0–5 Punkte ueber alle Titel.
   Sweet Bonanza und Zeus liefern die Symbole **bitgleich**. Nur Dog House dimmt um 5–23 % Luma —
   ein globaler Multiply 0.8–0.95, keine Umfaerbung.
3. **Das Logo.** Ohne Ausnahme, ohne Abdunklung, ohne Umfaerbung. Auch dann nicht, wenn die ganze
   Szene um 90 % dunkler wird: Punk Rocker legt einen Schleier ueber alles (Wand auf 38 %) und
   nimmt das Logo ausdruecklich aus (**84 % Helligkeit, 93 % Saettigung erhalten**).
4. **Der Rahmen** — als Asset. Er darf mitgegradet werden (True Grit, Hazakura), er darf **nicht**
   getauscht oder ergaenzt werden.
5. **Die Kopfzeile und der HUD-Balken.** Der *Inhalt* wechselt (Ways 144 → 384, Tumble-Banner-Text),
   die *Leiste* nicht. Gates: Tumble-Banner-Box (950,25,300,80) misst 40,2,3–4 in beiden Zustaenden.
6. **Die Auszahlungstafel.** Gates Box (20,700,300,300): 32,9,15 / Y 16.6 in beiden.

**Und ein Befund, der aus der Reihe faellt, weil er die Regel nach oben verlaengert:** der
Freispielzaehler ist in Mental, San Quentin und Punk Rocker **dieselbe Komponente** —
x 1917..2077, 160 px breit, 128–134 px hoch, nur die Hoehe der Aufhaengung wechselt (y 825 / 801 /
831). Drei verschiedene Spiele, ein Bauteil. Das ist die Plattformschicht aus
`00-ARTSTYLE-SYSTEM.md` §2.1b, und sie gilt auch fuer den zweiten Zustand.

**Der Gegenbeleg, der die Grenze markiert:** Hacksaws `THE GREAT TRAIN ROBBERY` laesst Rahmen **und**
Walzenfeld ganz weg, die Symbole schweben auf der Szene. Konstant bleiben nur noch **Logo,
Typografie und Symbolvokabular**. Das funktioniert, aber nur weil jedes Symbol dort eine eigene
farbige Kontur mit leichtem Gluehen bekommt, die die Trennarbeit des Feldes uebernimmt. **Man darf
das Feld weglassen — aber nur, wenn man dafuer die Kontur einfuehrt. Eins von beidem muss die
Trennung leisten.** `[GEMESSEN, zustand-hacksaw-live.md]`

---

## 1.4 Die fuenf Rezepte

Jedes Rezept ist an mindestens drei Titeln gemessen. Sie unterscheiden sich im Preis um Faktor 10,
nicht in der Wirkung.

### Rezept 1 — TEILFILTER (billigstes belegtes Verfahren)

**Was passiert:** ein oder zwei benannte Flaechen werden umgefaerbt, sonst nichts.

**Beleg Bushido.** Zwei Noren-Stoffbahnen drehen von Indigo auf Zinnober: Banner links
Hue 219.3 → 1.1 Grad (**+141.8 Grad**), S 60 → 81.5, Y +8 %. Banner rechts 215.3 → 344.7 Grad.
Der Himmel geht 29 Grad mit und verliert 39 % Saettigung. Der Rahmenpfosten: RGB-Median 86,42,25 in
**beiden** Zustaenden, r = 0.998. Das brennende Dorf im Hintergrund aendert sich gar nicht
(Ymed 107.7 → 111.8) — es war schon im Basisspiel da und ist der gemeinsame Nenner.

**Der Trick dabei:** ein **Farbrollentausch**. Im Basisspiel sind die Weltbanner blau; in den
Freispielen sind die Weltbanner rot, und der **neue** Zaehler haengt auf einem **blauen** Banner.
Grundton und Akzent tauschen die Rollen. Kostet nichts und liest sofort.

**Kosten:** 0 G · 1 K (das Zaehlerbanner) · 1 F.
**Wann:** immer als Erstes probieren. Wenn die Kulisse eine erkennbare grosse Farbflaeche hat
(Stoff, Wand, Himmel, Wasser, Lack), reicht das.

### Rezept 2 — VOLLFILTER auf demselben Bild

**Was passiert:** derselbe Bildinhalt, eine Farbkurve darueber. Kein Objekt verschwindet, keines
kommt dazu.

**Beleg Sugar Rush.** Der ganze Farbkreis dreht um rund **+55 Grad** bei gehaltener Helligkeit:
Feldmitte ΔH +56 Grad bei **ΔY +0.5**, Bedienkonsole +56 Grad bei ΔS −1, Himmel +61 Grad,
Gehaeusesaeule +26 Grad. MAD 58.16 gegen Kontrolle 0.38.

**Beleg Punk Rocker.** Dasselbe Gemaelde (r = 0.958), Luma ×0.28–0.45, Saettigung ×0.51–0.59,
Farbwinkel **innerhalb von 3.2 Grad gehalten**. Die Ungleichmaessigkeit (Decke −72 %,
Telefonzelle −55 %) ist eine zusaetzliche Vignette, die nach aussen und oben zunimmt.

**Beleg True Grit.** r = 0.999 auf dem Himmel, r = 0.985 auf dem Holzturm — pixelgenau dasselbe
Bild, nur Hue +59.7 Grad von Blau nach Violett, Luma −32 %, Saettigung −28 %.

**Die vier Ausnahmen vom Filter, alle vier gemessen:**
| ausgenommen | Beleg |
|---|---|
| **Logo** | Sugar Rush "RUSH" MAD 2.39 gegen Kontrolle 0.75 |
| **Symbole** | Hue-Histogramm bei S ≥ 78 deckungsgleich auf 1–2 Prozentpunkte |
| **Reines Weiss** | Sugar Rush Zuckerguss S 1 → S 1; Starlight Kleid 251,241,234 → 251,242,234 |
| **Der Grundton, gegen den die Symbole gelesen werden** | Sugar Rush unterster Feldstreifen ΔH nur −8 Grad, waehrend die Feldmitte +56 Grad dreht |

Die letzte Zeile ist die wichtigste und die am leichtesten zu uebersehende: **der Streifen direkt
unter den Symbolen bleibt liegen.** Sonst kippt die Lesbarkeit.

**Kosten:** 0 G · 1–2 K · 1 F.

### Rezept 3 — KONTRASTHEBEL: Welt ausschalten, Geraet stehen lassen

**Was passiert:** die Umgebung wird auf 10–15 % gedrueckt und defokussiert, das Feld bleibt, wo es
ist. Das Verhaeltnis macht die Arbeit.

**Beleg Mental.** Anderes Hintergrundgemaelde (Strukturkorrelation r = 0.191 bzw. −0.185 gegen
r = 0.999 zwischen zwei Basisframes), Umgebung Y 69.5 → 7.1 (**−89.8 %**), Blaukanal exakt auf null
gedrueckt (B-Max 110 → 4, Anteil Pixel mit B > 8: 84.7 % → **0.0 %**), Detailkontrast 2.71 → 0.12
— der Freispielhintergrund ist **defokussiert**. Feld unangetastet: Y 100.3 → 108.9 (**+8.6 %**).
Verhaeltnis Feld : Umgebung springt von 1.6 : 1 auf **15 : 1**.

Ein einziger Anker ueberlebt: die Deckenlampe, Boxkorrelation r = 0.833, gleiche Position, nur
dunkler plus roter Halo-Ring. Ein wiedererkennbares Objekt im ausgeschalteten Raum reicht.

**Kosten:** 1 G (der zweite Hintergrund) · 1–2 K · 1 F.
Der Defokus kommt aus dem Renderer, nicht aus dem Bild.

### Rezept 4 — LICHTUMKEHR

**Was passiert:** der zweite Zustand wird **heller** statt dunkler. Wird selten gemacht und wirkt
genau deshalb.

**Beleg Motor Ways.** Werkstatt wird Showroom: Y 108.2 → 194.2 (**+80 %**), Saettigung 17.7 → 1.0,
Anteil farbiger Pixel 34.1 % → **0.5 %**. Der Hintergrund wird nicht nur heller, sondern praktisch
farblos. Links dazu ein Hue-Sprung 23 → 188 Grad (fast der Gegenpunkt im Farbkreis).
Die Komposition bleibt deckungsgleich gehalten: links ein Objekt, rechts ein Objekt, und das rechte
aendert seine Helligkeit nur um +4 %.

**Beleg Zeus vs Hades.** Hintergrund **+47 %** links, Spitzlichter **+56 %**, dazu eine zweite
Farbfamilie (eine Box dreht +283 Grad von Rot auf Violett). Die linke UI-Leiste faellt weg und gibt
Obsidiansaeulen, Lavafluss und Treppe frei, die im Basisspiel verdeckt waren — **ein Teil des
"neuen" Hintergrunds war schon da und wurde nur verdeckt.** Das ist die billigste Variante dieses
Rezepts. `[GEMESSEN, zustand-pragmatic-b.md]`

**Kosten:** 1 G · 1 K · 1 F — oder **0 G**, wenn man wie Zeus den Hintergrund von Anfang an so
baut, dass die UI-Leiste etwas verdeckt, das spaeter freigegeben wird.

### Rezept 5 — ZWEITES GEMAELDE (teuerste Stufe)

**Was passiert:** ein komplett anderer Ort, gleiche Komposition.

**Beleg Gates of Olympus.** Vier identische Boxen: Himmel oben links 158,94,142 (Y 118.0, S 42,
H 318) → 93,128,184 (Y 123.9, S 50, H 211) — also **ΔH −107 Grad bei ΔY nur +5.9**. Boden unten
mitte S 98 → **9** bei ΔY +51. MAD gegen Kontrolle: 42.69 / 0.16, 59.03 / 10.13, 68.15 / 0.56.
Requisiten wechseln: zwei Feuerschalen gegen Mond, Sternenfeld und Nebel.

Und das Entscheidende daneben: **das Spielbrett wird eingefroren.** Leeres Walzenfeld MAD 0.63,
Goldrahmen MAD 4.41 gegen Kontrolle 1.60, Logo MAD 4.09 gegen 1.26, die Charakterfigur Zeus nicht
neu ausgeleuchtet (MAD Basis↔FS 53.47 gegen Kontrollen 46.02 und 45.39 — der Unterschied liegt
vollstaendig in der Animationsstreuung).

**Beleg Graffiti Ways** als billigste Bauart dieses Rezepts: Ortstausch bei **gleichem Licht**.
Bahnsteig wird Tunnel, Y +2 bis +24 %, Hue hoechstens 20 Grad, aber **0.0 % identische Pixel**.
Das violett-blaue Kunstlicht bleibt, gleiche Malweise, gleiche Unschaerfe (hf 1.70 → 1.63) — also
derselbe Prompt, anderes Motiv. Kein neues Lichtmodell noetig.

**Kosten:** 1 G · 1–2 K · optional 1 G fuer die Intro-Karte.

---

## 1.5 Empfehlung pro Stil-Familie

Familien nach `00-ARTSTYLE-SYSTEM.md` §1. Wo im Korpus ein Titel dieser Familie gemessen ist, steht
das Rezept mit seinen Zahlen dabei; sonst `[VERMUTET]` aus der Linienregel abgeleitet.

| Familie | Empfohlenes Rezept | Warum, mit Zahl |
|---|---|---|
| **3 Hofwaerme** *(das Register des Auftrags)* | **Rezept 2 Vollfilter**, Feld-Hue drehen bei gesperrter Luma | Dog House ist die gemessene Vorlage: Himmel Hue 218.3 → 217.4 Grad (ΔH 0.9 = Rauschen) bei Y ×0.31, und das Feld dreht `#591E1A` (H 4, Y 47.2) → `#481555` (H 288, Y 43.6). Die schwere Kontur der Symbole traegt die Silhouette in **jedem** Feldton — genau deshalb darf man hier den Feldfarbton frei drehen und muss nur die Luma halten. Billigstes Rezept dieser Familie. |
| **2 Zuckerguss** | **Rezept 2 Vollfilter**, +55 Grad global | Sugar Rush und Sweet Bonanza, beide gemessen. Die Familie hat keine Kontur (3 px Antialiasing plus weicher Schlagschatten), die Symbole lesen also **nur** ueber den Grundton — deshalb hier zwingend die Ausnahmeregel: unterster Feldstreifen bleibt liegen (ΔH −8 Grad gegen +56 Grad im Rest). |
| **1 Tempelgold** | **Rezept 5** bei gehaltener Helligkeit, ODER **Rezept 4** ueber zwei Lichtsetzungen desselben Rahmens | Gates: ΔH −107 Grad bei ΔY +5.9. Zeus: derselbe Steinrahmen, zwei Lichtsetzungen, 4.5 Grad Abstand. Der Fasengrat der Familie braucht Licht, das man nicht wegnehmen darf — also Farbton drehen, nicht abdunkeln. |
| **5 Gemalte Ferne** | **Rezept 5**, Tag → Nacht ueber den Wert | Hazakura: Himmel Y 152.4 → 30.6 (**−80 %**), Hue nur +29 Grad; Holzrahmen bleibt bei Hue 12 → 12 Grad und verliert nur 8 %. Die Familie traegt die Silhouette ueber 90–140 Y-Stufen Grosswertabstand — der bleibt beim Abdunkeln erhalten, solange das Feld nicht mitgeht. |
| **9 Archiv**, **6 Pinselkante** | **Rezept 3 Kontrasthebel** | Mental (×10.6), True Grit, Tombstone. Diese Familien haben keinen ornamentalen Rahmen, sondern eine harte schwarze Ausblutung an den Feldkanten (Mental: Y = 0.0 exakt bei x 446..456 und 1648..1656, **in beiden Zustaenden identisch**). Es gibt also gar nichts umzufaerben — das Verhaeltnis ist das einzige Werkzeug. |
| **7 Strassendruck** | **Rezept 2 Vollfilter** plus **einen** getauschten Streifen | Punk Rocker: Schleier ×0.28–0.45 auf allem, Logolayer ausgenommen (×0.84), und der eigentliche Zustandswechsel steckt in einer **1120×92-px-Leiste = 4.6 % der Bildflaeche**, in der ein gruener LED-Balken zu einer einfahrenden U-Bahn wird (U/V springt 98.3/95.7 → 134.4/147.0, Einfahrt 1.8 s). Die billigste belegte Loesung ueberhaupt. |
| **4 Werkstatt** | **Rezept 4 Lichtumkehr** | Motor Ways: Y +80 %, Saettigung auf 1.0. Die Familie traegt die Silhouette ueber einen hellen Keyline-Rand — der liest auf hellem Grund genauso wie auf dunklem, deshalb darf man hier als einziger nach oben statt nach unten. |
| **8 Tusche** | **Rezept 1 Teilfilter** `[VERMUTET]` | Geschlossene Tuschekontur gleichmaessiger Staerke traegt jeden Untergrund. Bushido (Tuschewelt, Pinselschrift) ist der naechstliegende gemessene Fall: zwei Flaechen, +142 Grad, Rahmen r = 0.998. |
| **10 Neonnacht** | **Rezept 1 Teilfilter** auf den Leuchtquellen `[VERMUTET]` | Die Familie traegt Rimlight aus zwei gegenfarbigen Quellen — man tauscht die zwei Lichtfarben, nicht das Bild. Naechster gemessener Nachbar: San Quentin, Medianhue 228 → 47 Grad bei nur −11 % Luma oben. |

---

# TEIL 2 — DER UEBERGANG

## 2.1 Der Bauplan in vier Takten

Sechzehn der siebzehn Titel folgen demselben Geruest. Nur die Laengen und die Deckform
unterscheiden sich.

**Die eine Ausnahme ist Punk Rocker, und sie ist lehrreich:** dort gibt es gar keinen
Szenenwechsel. Das Bonus-Intro liegt als **Overlay auf der laufenden Welt** — Walzenfeld und
gruene Kopfleiste bleiben dahinter lesbar, darueber ein Erpresserbrief-Schriftsatz vor einem
gezeichneten Tourbus. Mental schneidet die Welt weg, Punk Rocker legt das Ereignis darauf.
Beides funktioniert; die Overlay-Variante kostet keine Deckung und keinen Umschaltpunkt.
`[GEMESSEN, zustand-nolimit-a.md]`

```
  [ letzter Basisspin ]
        │
   ①  DUNKELBLENDE oder Anspannung        33 ms – 9.6 s
        │
   ②  BONUS-INTRO-KARTE                   1.3 s – 6.0 s   (meist klickgesteuert)
        │
   ③  DECKUNG — hier wird umgeschaltet    33 ms – 2.2 s
        │
   ④  EINSCHWINGEN in den neuen Zustand   248 ms – 935 ms
        │
  [ erster Freispin ]
```

**Takt ① — die neutral-dunkle Blende vor der Karte.** In jedem gemessenen Titel vorhanden.
Gates 33 ms (genau ein Bild, Himmelbox Y 118 → 38 bei Ystd 2.5 — also **flaechig neutral**, nicht
farbig). Sugar Rush 183 ms (Y 153 → 63 → 53). True Grit 720 ms. Punk Rocker macht daraus eine ganze
Anspannungsphase: 117 ms auf 57 %, dann 9.6 s langsames Weiterdunkeln, dann zwei rote Fackellichter
mit **538 ms Periode (rund 112 Schlaege pro Minute)**.

**Takt ② — die Karte.** Frisst 60–90 % der Gesamtzeit und wird in fuenf von sieben gemessenen Faellen
**vom Klick des Spielers beendet**, nicht von einem Timer (Hazakura, Motor Ways, Graffiti, Mental,
Tombstone). Wer die Karte timergesteuert baut, muss die Dauer selbst verantworten; wer sie
klickgesteuert baut, nicht.

**Takt ③ — die Deckung. Hier steht der eigentliche Befund.** Umgeschaltet wird **unter** der
Deckung, nie als Ueberblendung der Welt. Nachweis in beide Richtungen:
- Gates zeigt bei PTS **17.2500** — mitten im Blitzwischer — fuer rund 230 ms nochmals den
  Basisspiel-Himmel (Y 117 U 139 V 150).
- Sugar Rush zeigt bei PTS **12.0000** — mitten im Bonbonwischer — noch das **blaue** Basisfeld,
  waehrend die Riesenbonbons schon von unten einfahren.

Wie stark gedeckt wird, ist **frei**:
| Deckungstiefe | Messwert | Titel |
|---|---|---|
| gar nicht, nur ueberstrahlt | Logo-Box Ystd 64.7 → 28.8–39.7 = **−55 % Kontrast**, nie ganz zu | Gates |
| zweimal flaechig zu | Ystd 4.1 fuer 117 ms **plus** Ystd 5.4 fuer 67 ms = **184 ms echte Volldeckung** | Sugar Rush |
| ein einziger Schwarzframe | Ganzbild-Ymean 105.9 → **22.7** → 133.5 in drei Abtastungen zu 50 ms | Dog House |
| harter Schnitt ohne alles | Wand-Y 74.78 → 22.14 **in einem Bild**, ≤ 33.3 ms | Mental, Bushido |

**Takt ④ — das Einschwingen.** Hazakura 248 ms Kreuzblende · Mental 467 ms Kreuzblende mit glatter
Rampe von +2 bis +4 Y pro Bild · Motor Ways 650 ms · Graffiti 550 ms · Tombstone 935 ms.

## 2.2 Die fuenf Deckformen, nach Preis

| # | Form | Dauer | Assetkosten | Beleg |
|---|---|---|---|---|
| 1 | **Harter Schnitt** | ≤ 33 ms | **null** | Mental (Wand-Y 74.78 → 22.14 in einem Bild, U 107.75 → 124.73, V 148.99 → 141.91); Bushido macht **alle vier** Zustandswechsel als harten Schnitt, keine einzige Blende |
| 2 | **Ein Schwarzframe** | 50–80 ms | **null** | Dog House |
| 3 | **Farbstroboskop** | 916 ms | **null** | Graffiti Ways: Blau-minus-Rot springt frameweise zwischen +37 und −81, Helligkeit zwischen 56 und 115, rund **15 Umschlaege in knapp einer Sekunde**. Verkauft das Ereignis ueber **Frequenz statt Kontrast** — es wird nicht dunkler, es flackert. |
| 4 | **Ueberhelligkeit** | 1350 ms | **null** (Partikel/Shader) | Zeus Feuersaeule: Ganzbild-Y 63.4 → **191.5** (das 3.0-fache), 1000 ms Anstieg, 200 ms Abfall. Kein Schwarzframe — der Wechsel wird mit Ueberhelligkeit verdeckt statt mit Dunkelheit. Die Hintergrundbox geht dabei 82.0 → 208.2 → **42.0**, also erst ueberbelichtet und dann **unter** den Ausgangswert gedrueckt, damit das anschliessende Aufhellen auf 96.1 als Aufgehen liest. |
| 5 | **Texturkachel aus dem Topsymbol** | 950–1067 ms | **1 K** | Sweet Bonanza: hunderte Lutscherspiralen als Vollbildmuster bei **konstanter Helligkeit** (Ymean 146 → 137 → 115, Yp95 durchgehend 236–245). Kein Blitz, kein Schwarzframe. Der Wischer ist zugleich Markeninhalt: der Lutscher ist das hoechste Symbol des Spiels und wird 950 ms formatfuellend gezeigt. |
| 6 | **Cutscene mit Irisblende** | 2200 ms | **1 G** | Dog House: vier rennende Hunde, wolkenfoermige Irisblende, Palette heller und ungesaettigter als **beide** Spielzustaende |

**Empfehlung:** Form 3, 4 und 5 kosten null bis ein kleines Asset und liefern das ganze Ereignis.
Form 6 ist der einzige Posten, der eine echte Generierung frisst, und er ist danach weg.

## 2.3 Zeiten — die ganze Tabelle

| Titel | Eintritt gesamt | davon Karte | reine Maschinenzeit | Rueckweg | Verhaeltnis |
|---|---|---|---|---|---|
| Bushido | **2.72 s** | 2.72 s | ~0 (vier harte Schnitte) | **33 ms** | **82 : 1** |
| Dog House | 2.55 s | — (Cutscene 2.2 s) | 2.55 s | — | — |
| Motor Ways | 3.28 s | 2.25 s (Klick) | **1.00 s** (350 ab / 650 auf) | — | — |
| Zeus vs Hades | 3.65 s | 1.90 s | 1.75 s | — | — |
| Graffiti Ways | 3.67 s | 1.30 s (Klick) | 2.25 s (916/434/350/550) | — | — |
| Sugar Rush | 4.73 s | 3.38 s | 1.35 s | 1.05 s | 4.5 : 1 |
| True Grit | 5.20 s | 3.75 s | 1.47 s (720 ab / 750 auf) | **1.05 s** | **5 : 1** |
| Blood & Shadow | 5.50 s | — (Ritual) | 5.50 s | — | — |
| Mental | 5.58 s | 3.12 s (Klick) | **2.46 s** | — | — |
| Hazakura | 5.62 s | 5.15 s (Klick) | **0.53 s** (183/100/248) | — | — |
| Gates of Olympus | 6.35 s | **5.75 s** | 0.60 s | **380 ms** | **17 : 1** |
| Tombstone | **12.40 s** | 10.94 s (zwei Karten) | 1.49 s | **1.15 s** | **11 : 1** |
| Sweet Bonanza | 1.18 s Wischer, Karte danach | 3.70 s | 1.18 s | — | — |

**Vier Regeln aus dieser Tabelle:**

1. **Reine Maschinenzeit liegt zwischen 0.53 s und 2.55 s.** Median rund 1.4 s. Alles darueber ist
   Karte, und Karten warten meist auf Klick.
2. **Der Rueckweg ist immer mindestens fuenfmal kuerzer.** 4.5 : 1 bis 82 : 1. Niemand baut den
   Rueckweg symmetrisch.
3. **Ab- und Aufblende sind asymmetrisch, und zwar in beide belegten Richtungen.** Entweder
   *Eintritt geschnitten, Austritt geblendet* (Mental: ≤ 33 ms rein, 467 ms raus; Dog House:
   1 Schwarzframe rein, 250 ms Abblende raus) oder *schnell wegnehmen, langsam zurueckgeben*
   (Motor Ways 350/650, Graffiti 350/550 — **Faktor 1.6 bis 1.9**).
4. **Vor jeder Karte steht eine neutral-dunkle Blende.** Ohne Ausnahme.

## 2.4 Die Gewinnpraesentation ist kein vierter Zustand

Sie ist eine **Ebene ueber dem laufenden Zustand**. Das Rezept in Zahlen:

- **Umfeld druecken, Farbton nicht anfassen.** Gates: Vollbild-Luma 92 → 53 in 333 ms (**−42 %**),
  Ystd 55 → 29. Sweet Bonanza: Faktor 0.34–0.59 bei **unveraendertem Hue** (257.2 → 258.7 Grad).
  Blood & Shadow geht am weitesten: Umfeld auf **3 %** der Weltluma.
  Bushido am wenigsten: nur auf **66 %**.
- **Nicht die Zahl heller machen, sondern das Umfeld ausschalten.** Zeus: Plakette Ymed 60.7 → 127.3
  (Faktor **2.10**), gleichzeitig Kulisse auf 0.34–0.59.
- **Genau ein Element wechselt pro Stufe.** Zeus faehrt vier Stufen (NICE / SENSATIONAL / SUPERB /
  MEGA) mit **einem** Plakettenasset — ueber alle vier Stufenframes Hue 22.0–25.8 Grad
  (**3.8 Grad Streuung**) — und vier Wortbildern nach demselben Rezept; nur Tint und Flammenfarbe
  wechseln. Dog House macht es umgekehrt: **ein** goldgelbes Wortbild, N Plakettenfarben.
- **Die Schuettung liegt in der Komplementaerfarbe zur Freispielkulisse.** Sweet Bonanza:
  Feld-modeRGB kippt von 170,98,253 (Violett) auf 212,0,0 (Rot).
- **Zaehlrate**, ein Anhaltspunkt: Zeus 56.25 $/s bei 2.00 $ Einsatz = **28.1 × Einsatz je Sekunde**;
  das Wortbild bleibt nach Erreichen des Endwerts noch **1500 ms** stehen.
- **Und der billigste Befund von allen:** True Grit benutzt fuer Bonus-Intro, zwei Gewinnkarten und
  den Abschluss **eine einzige Abdunkelungsebene mit einer einzigen Deckkraft**. Luma-Median
  derselben Box: 17.6 / 17.6 / 17.6 / 17.6 — vier verschiedene Ereignisse, derselbe Wert **auf die
  Zehntelstelle**. Aus Basis 80.6 wird 17.6 (22 %), aus Freispielen 55.0 wird 17.6 (32 %). Eine
  Ebene, ein Wert, alles.

---

# TEIL 3 — WAS DER ZWEITE ZUSTAND KOSTET

## 3.1 Die Assetliste eines zweiten Zustands

Zwoelf Posten. Zehn davon sind ableitbar.

| # | Posten | Neu erzeugen? | Wie man es ableitet | Beleg |
|---|---|---|---|---|
| 1 | **Rahmen** | **nein, 1 : 1 uebernehmen** | nichts tun | Bushido RGB-Median identisch auf die Einerstelle, r = 0.998 · Motor Ways meanabs 0.56 gegen Kontrolle 0.53 · Gates MAD 4.41 gegen 1.60 |
| 2 | **Rahmen bei durchgegradeter Welt** | **nein, mitgraden** | dieselbe Kurve wie die Welt, aber **schwaecher** | True Grit: Rahmen Hue +45.1 Grad gegen Welt +59.7 Grad · Blood & Shadow faehrt ihn sogar **gegen** die Welt: S 20.4 → 16.7 und Y +11 %, waehrend die Welt dunkler und roter wird — genau diese Gegenlaeufigkeit haelt ihn lesbar |
| 3 | **Walzenfeld** | **nein, Hue rotieren, Luma sperren** | HSV-Rotation, V-Kanal festhalten | Dog House `#591E1A` (H 4, Y 47.2) → `#481555` (H 288, Y 43.6): ΔH 284 Grad bei **ΔY 3.6** — damit dieselben Symbol-PNGs in beiden Modi lesen |
| 4 | **Symbole** | **nein, unveraendert** | nichts tun | Sweet Bonanza Banane 222,208,13 → 223,209,13 (Abweichung 1 von 255 in einem Kanal) |
| 5 | **Logo** | **nein, unveraendert** | nichts tun, auch nicht abdunkeln | Punk Rocker: Schleier auf alles, Logo ausgenommen (84 % Y, 93 % S erhalten) |
| 6 | **Hintergrund** | **Rezept 1/2/3/4: nein · Rezept 5: ja, 1 G** | Filter, oder Motivtausch bei **gleichem Prompt** (nur Motiv wechseln, Licht behalten) | Graffiti Ways: 0.0 % identische Pixel, aber hf 1.70 → 1.63 und Hue ≤ 20 Grad — gleiche Malweise, gleiche Unschaerfe |
| 7 | **Zaehlerplakette** | **nein, aus der Kaufplakette** | umfaerben, Text tauschen, gleiche Textur und gleiches Ornament behalten | Dog House: die FS-Tafel benutzt **dieselbe rote Facettentextur und denselben goldenen Knochen** wie der Kaufknopf, den sie ersetzt |
| 8 | **Aufhaengung des Zaehlers** | **nein, vorhandenes Moebel benutzen** | an etwas haengen, das im Basisspiel schon da ist | 4 von 4 Nolimit-Titeln: Kette, Steinraute, Giebelkerze, Bambusstange. **Nie ein UI-Kasten.** |
| 9 | **Uebergangsdeckung** | **nein** (Form 1–4) oder **1 K** (Form 5) | Kachel aus dem Topsymbol, oder Stroboskop/Ueberhelligkeit im Renderer | Sweet Bonanza Lutscherkachel |
| 10 | **Rueckweg-Uebergang** | **nein, dasselbe Asset rueckwaerts** | Frame fuer Frame identisch abspielen | Sugar Rush, nachgewiesen: Y·U·V-Tripel **160·121·151** und **161·94·112** treten am Hinweg (12.5500 / 12.6167) und am Rueckweg (64.2833 / 64.3833) identisch auf |
| 11 | **Abdunkelungsebene fuer alle Karten** | **nein, EINE fuer alles** | einen Wert festlegen und ihn nie wieder anfassen | True Grit: Y-Median **17.6** bei Bonus-Intro, zwei Gewinnkarten und Abschluss |
| 12 | **Abschlusskarte** | **nein, aus der Intro-Karte** | dasselbe Motiv, nur anderer Text | Sugar Rush: identisches Hintergrundmotiv fuer Intro- und Abschlusskarte |
| **+** | **Bonus-Intro-Karte** | **ja, 1 G** — der einzige echte Zusatzposten neben dem Hintergrund | aus dem **Rahmenmaterial** bauen, nicht aus dem Symbolmaterial | Gates: goldgerahmte Tafel im Rahmenmaterial. Gilt in 6/6 Pragmatic-Titeln auch fuer die Kaufkarte. |

### Die Bilanz

| Rezept | Neue Generierungen | Kleine Assets | Renderer |
|---|---|---|---|
| **1 Teilfilter** (Bushido) | **0** | 1 (Zaehlerbanner) | 1 Farbkurve auf zwei Masken |
| **2 Vollfilter** (Sugar Rush, Punk Rocker, True Grit) | **0** | 1–2 | 1 Farbkurve, 1 Vignette, 1 Ausnahmemaske |
| **3 Kontrasthebel** (Mental) | 1 (Hintergrund) | 1–2 | Defokus + Abdunklung |
| **4 Lichtumkehr** (Motor Ways) | 1 — **oder 0**, wenn man wie Zeus etwas verdeckt und spaeter freigibt | 1 | Farbkurve |
| **5 Zweites Gemaelde** (Gates, Graffiti) | 1–2 | 1–2 | Deckung |

**Also: null bis zwei Generierungen fuer einen vollstaendigen zweiten Zustand.** Nicht acht.

## 3.2 Die vier Ableitungen, die man in den ersten Zustand einbaut

Damit spaeter abgeleitet werden **kann**, muss der erste Zustand vier Dinge mitbringen. Kostet beim
Bauen nichts, spart beim zweiten Zustand jeweils eine Generierung.

1. **Getrennte Ebenen, nicht ein flaches Bild.** Himmel, Mittelgrund, Vordergrundrequisiten und
   Lichtquellen als eigene Dateien. Sonst ist Rezept 1 (Teilfilter auf zwei Flaechen) unmoeglich,
   und man landet zwangslaeufig bei Rezept 5.
2. **Mindestens eine grosse, klar begrenzte Farbflaeche** im Hintergrund — Stoff, Wand, Himmel,
   Wasser, Lack. Das ist die Flaeche, die spaeter dreht. Bushido braucht dafuer 6 % der Bildflaeche.
3. **Eine dunkle Lichtquelle, die im Basisspiel aus ist.** Laterne, Kerze, Fenster, Kerbe, Neonrohr.
   True Grits Laterne macht **+65 % Luma** als einziges Element, das heller wird, waehrend alles
   andere um 32 % faellt. Bushidos Kerben: Ymed nur +3 %, aber **Yp95 +56 %** — man sieht solche
   Elemente nicht im Median, nur im 95. Perzentil.
4. **Etwas, das die UI-Leiste verdeckt.** Zeus gibt beim Wegfall der linken Leiste Obsidiansaeulen,
   Lavafluss und Treppe frei, die vorher da waren. Der "neue" Hintergrund war zur Haelfte schon
   bezahlt.

## 3.3 Umsetzung: was gebacken wird und was zur Laufzeit laeuft

`[VERMUTET]` fuer die Engine-Zuordnung, `[GEMESSEN]` fuer die Werte.

| Aufgabe | Wo | Warum |
|---|---|---|
| Hintergrund-Grading | Laufzeit, Farbmatrix pro Ebene | erlaubt spaeter eine dritte Stufe ohne neues Asset — Blood & Shadow macht genau das: Stufe 2 ist eine **Ein-Parameter-Steigerung** von Stufe 1, Gruen und Blau auf exakt 0, Rot angehoben (Fenster 22,3,5 → 36,0,0, S 84 → 100) |
| Feld-Hue | Laufzeit, HSV-Rotation mit gesperrtem V | Symbol-PNGs bleiben dieselben |
| Ausnahmemasken (Logo, Symbole, Weiss, unterster Feldstreifen) | gebacken als Maske | vier Masken, einmal pro Spiel |
| Abdunkelungsebene | **eine** Sprite-Ebene, eine Deckkraft | True Grit 17.6 viermal |
| Defokus | Laufzeit | Mental: Detailkontrast 2.71 → 0.12, normiert 0.039 → 0.016 |
| Partikel | Laufzeit | kostet kein Asset |
| Uebergangsdeckung Form 3/4 | Laufzeit (Shader/Tint) | Graffiti: 15 Umschlaege in 916 ms |
| Korn | Renderer-Ebene, **nie** im Bild | `00-ARTSTYLE-SYSTEM.md` §2.2 P7; alle gemessenen Assets liegen am Codec-Boden |

---

## 4. Abnahme-Checkliste

Vor der Uebergabe. `[C]` = wird gemessen, nicht angeschaut. Alle Messungen mit **derselben Box in
beiden Zustaenden** und einem **Kontrollpaar** aus zwei Frames desselben Zustands.

**Band B — das Geraet haelt**
- [ ] Rahmen, **konditional** `[C]`: Hintergrund getauscht → ΔY ≤ 12 %, ΔH ≤ 6 Grad ·
      Hintergrund gegradet → Rahmen folgt derselben Kurve mit Faktor 0.45–0.80
- [ ] Rahmen**pfosten** und **obere Schiene** GETRENNT messen, je `r ≥ 0.95` `[C]` —
      die Schiene ist der zulaessige Montageplatz fuer Bonus-Anbauten, die Pfosten nicht
- [ ] Walzenfeld: ΔY ≤ 12 % `[C]` (Farbton darf frei drehen)
- [ ] Feldgeometrie pixelgleich `[C]` — MAD auf einem Leerfeld-Frame unter 1.0
- [ ] Symbole: ΔH ≤ 5 Grad, ΔS ≤ 5 Punkte `[C]` — am **selben Symbol** messen, nie am ganzen Feld
- [ ] Logo: unveraendert `[C]`

**Band A — die Welt geht weit genug**
- [ ] Eine Achse liegt im Arbeitsbereich: ΔH 40–75 Grad **oder** ΔY auf 0.35–0.65 **oder** ΔS ×4+ `[C]`
- [ ] Die zweite Achse folgt hoechstens halb — keine zwei halben Aenderungen `[C]`
- [ ] Verhaeltnis Feld : Umgebung bewegt sich um Faktor ≥ 2.5, **oder** Farbtemperatur ≥ 130 Grad `[C]`
- [ ] Bei Vollfilter: Logo, Symbole, reines Weiss und der unterste Feldstreifen sind ausgenommen `[C]`

**Der Uebergang**
- [ ] Vor der Karte steht eine neutral-dunkle Blende (Ystd unter 8) `[C]`
- [ ] Es gibt ein Deckungsfenster, und der Umschaltpunkt liegt darin `[C]` — im Frame davor ist der
      alte Zustand noch messbar
- [ ] Reine Maschinenzeit zwischen 0.5 s und 2.5 s `[C]`
- [ ] Der Rueckweg ist mindestens **4.5×** kuerzer als der Hinweg `[C]`
- [ ] Ab- und Aufblende sind asymmetrisch (Faktor 1.6–1.9, oder Schnitt rein / Blende raus)
- [ ] Derselbe Uebergangseffekt wird in beide Richtungen benutzt

**Die Zustandsanzeige**
- [ ] Der Zaehler haengt an einem Moebel, das im Basisspiel schon da war — nicht in einem UI-Kasten
- [ ] Die Zaehlerplakette benutzt Textur und Ornament der Kaufplakette, die sie ersetzt
- [ ] Es gibt genau **eine** Abdunkelungsebene mit **einer** Deckkraft fuer alle Karten `[C]`

**Kosten**
- [ ] Nicht mehr als **zwei** neue Generierungen fuer den ganzen zweiten Zustand
- [ ] Rahmen, Symbole und Logo sind uebernommen, nicht neu erzeugt

---

## 5. Messwerkzeuge

Alle unter `_evidence/tools/`, alle wiederverwendbar:

| Werkzeug | Aufgabe |
|---|---|
| `si.py` | showinfo-Zeitverlauf mit exakten PTS, **ohne Bilder zu schreiben** — der Weg, Uebergaenge in Millisekunden zu messen |
| `cmp.py` | Boxstatistik ueber mehrere Zustaende (Modalfarbe, Dunkelviertel) |
| `mad.py` | Pixeldifferenz **mit Kontrollpaar** |
| `znb_corr.py` | Pearson-Korrelation der Luma-Struktur derselben Box — **das entscheidende Werkzeug**: r ≈ 1 = dasselbe Bild nur umgefaerbt, r ≈ 0 = anderes Bild, r < 0 = dieselbe Zeichnung mit invertierter Hell-Dunkel-Verteilung |
| `pal.py` | Hue-Histogramm der Symbolpixel ueber viele Frames |
| `probe.py`, `sig.py`, `light.py`, `shadow.py`, `sepa.py` | Palette, Signatur, Licht, Schattenton, Trennkanal |

**Kommandomuster fuer Zeitverlaeufe** (der ganze Grund, warum die Millisekundenwerte oben belegbar
sind):

```
ffmpeg -ss <t> -copyts -i <datei> -vf "crop=<w>:<h>:<x>:<y>,showinfo" -f null -
```

Gibt pro Frame exakte `pts_time` plus Y/U/V-Mittel der Box, ohne ein Bild zu schreiben.
**Achtung: mit `-copyts` wirkt `-t` als End-Zeitstempel, nicht als Dauer.**

**Vier methodische Fallen, alle im Korpus aufgetreten:**
1. Korrelationen nie ueber zwei Aufnahmen hinweg rechnen — Tombstone Teil 1 und 2 sind um rund
   16 × 20 px versetzt, Kontrolltest ergab r = 0.03 statt 0.93.
2. Boxen duerfen sich nicht ueberlappen — eine Fensterbox mit Logo darin meldete r = 0.91 fuer einen
   komplett getauschten Hintergrund.
3. **Das Walzenfeld gesamt ist kein Symbolmass.** Blood & Shadow sah ueber das ganze Feld gemessen
   nach Umfaerbung aus (bunte Pixel 2.0–10.4 % → 7.6–29.0 %), war aber am **selben Symbol**
   gemessen unveraendert (S 35.9 gegen 34.7). Der Anstieg kam vom roten Hintergrund, der durch
   leere Zellen scheint.
4. Selbstleuchtende Details sieht man nicht im Median, nur im 95. Perzentil (Bushido: Ymed +3 %,
   Yp95 +56 %).

**Leerfeld-Frames finden** — die einzigen Frames, in denen der Feldgrund selbst messbar ist: ueber
das **Minimum der Luma-Streuung** in der Feldbox ueber alle 1-fps-Miniaturen suchen.

---

## GAPS

- **Kein Ton gemessen.** Der Uebergang hat mit Sicherheit eine Audioseite, und die Deckungsfenster
  sind vermutlich daran ausgerichtet. Nicht geprueft.
- **Die Gewinnstufen-Schwellen lassen sich aus den Aufnahmen nicht ableiten** und wurden nicht
  geraten: Zeus zeigt SUPERB bei 105,99 $ und SENSATIONAL bei 119,63 $ **im selben Lauf**.
- **Dritte und vierte Zustaende nur zweimal erfasst** (Blood & Shadow Stufe 2, Graffiti SUPER).
  Graffiti liefert dafuer den billigsten Befund des Korpus: zwei Bonusstufen, **ein einziges
  Freispiel-Artwork** — alle sechs Vergleichsboxen zwischen normalen und Super-Freispielen liegen
  auf Kontrollniveau (meanabs 0.53–0.82 bei 88–95 % identischen Pixeln). Der Stufenunterschied wird
  **nur im Intro** erzaehlt, ueber einen Toenungsfilter: Hue 205 Grad tuerkis gegen Hue 28 Grad
  orange, **177 Grad auseinander bei fast gleicher Helligkeit** (+7 %). Direkt uebertragbar.
- **Mobile/Hochkant nirgends erfasst.**
- **Starlight Princess** ist nur als Gegenprobe vermessen, der Uebergang nicht in Millisekunden.
- **Fehler im Korpus, dokumentiert:** `zeus-vs-hades_aufnahme_moduswechsel-olymp-hades.mov` enthaelt
  keinen Moduswechsel, sondern eine SENSATIONAL-Gewinnpraesentation;
  `zeus-vs-hades_aufnahme_olymp-basegame-lang.mov` zeigt die Hades-Kulisse. Die Zeus-Aufnahmen
  `olymp-freispiele.mov` und `super-bonuskauf-freispiele.mov` liegen in 2120×1182 bei
  Seitenverhaeltnis 1.794 gegen 1.766 der uebrigen und sind **nicht boxvergleichbar**.
