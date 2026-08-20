# The Crypt 2 — Nolimit City, 2026-03-03

Demo 2026-02-25, allgemeiner Release 2026-03-03. `[BELEGT, NLC-DB]`
Demo: `https://nolimitcity.com/demo?game=TheCrypt2` — tableId `TheCrypt2` `[BELEGT]`

---

## Steckbrief

| | |
|---|---|
| Raster | 6 Walzen zu je **7 Positionen**, davon 4 aktiv (4-4-4-4-4-4); **die oberen drei Reihen sind gesperrt** `[BELEGT]` |
| Auszahlungsmodell | ways — 4.096 Standard, bis **531.441** bei voller Expansion `[BELEGT]` |
| RTP | 96,10 % `[BELEGT, beide Quellen]` |
| Volatilität | bigwinboard **10/10** · Varianzindex 21.68 · Hit **20,26 %** `[BELEGT]` |
| Max Win | 31.248× `[BELEGT]` |
| Freispielfrequenz | **1 zu 265** `[BELEGT]` |
| Einsatzspanne | 0,20 bis 100 `[BELEGT]` |
| Bonuskauf | Bonus Booster 2× · Forsaken Fingers 20× · xWays +7 Rows 30× · Eye Collector + 7 Rows **199×** · Bonuskäufe 80× / 200× / 210× / 500× `[BELEGT]` |

531.441 = 9⁶ `[BELEGT durch Rechnung]` — bei voller Expansion trägt also **jede** der sechs
Walzen 9 Positionen, obwohl das sichtbare Raster nur 7 hoch ist. Die xWays-Symbole ziehen die
Walze über die Rasterhöhe hinaus.

## Mechanik

Der Kniff ist das **vertikale Wachstum eines gesperrten Felds** `[BELEGT]`:

- Das Feld hat 7 Positionen je Walze, aber **nur 4 sind aktiv**. Die oberen drei Reihen sind
  gesperrt.
- **Forsaken Fingers** schalten gesperrte Reihen frei.
- **xWays** ziehen eine Walze auf bis zu **9 Positionen** Höhe auf.

Das Feld wächst also **in der Senkrechten**, und zwar auf zwei getrennten Wegen: durch
Freischalten (Forsaken Fingers, dauerhaft) und durch Aufziehen (xWays, pro Spin).

Weitere Features `[BELEGT]`:

| Feature | Wirkung |
|---|---|
| **xNudge Wild** | wird bis zur untersten Reihe geschoben, jede Verschiebung gibt einen additiven Multiplikator |
| **Eye Collector** | pro 5 gesammelte Augen +1 Gesamtmultiplikator, wird danach selbst zum Wild |
| **Spider** | erzeugt 4 bis 12 Augen |

**Was das besonders macht.** Die gesperrten Reihen sind sichtbar. Der Spieler sieht dauerhaft
drei Reihen, die er nicht benutzen kann — das ist eine **permanente visuelle Schuld**. Jeder
Spin findet vor einem Feld statt, das größer sein könnte.

Das ist psychologisch das Gegenteil einer Fortschrittsleiste. Eine Leiste zeigt, wie weit man
gekommen ist; ein gesperrtes Feld zeigt, was fehlt. Nolimit City benutzt dieses Verfahren
systematisch (Bangkok Hilton hat gesperrte Enhancer Cells, Fire in the Hole 3 hat gesperrte
Reihen unter Eis).

**Für uns ist das der wichtigste NLC-Gedanke überhaupt**: der teuerste Teil eines Spiels ist
nicht das, was der Spieler bekommt, sondern das, was er **sieht und nicht bekommt**. Ein
gesperrter Bereich kostet ein Overlay-Asset und trägt die gesamte Motivation der Runde.

Der **Eye Collector** ist die zweite Idee: Augen sammeln → Multiplikator → das Sammelsymbol wird
selbst zum Wild. Das Objekt hat also zwei Leben. Auch das ist billig — ein Symbol, zwei
Zustände — und erzeugt eine kleine Erzählung.

## Bonusrunden

| Runde | Auslöser | Kaufpreis | Spins | Was sich ändert |
|---|---|---|---|---|
| **Entombed Spins** | 3+ Scatter | 80× / 200× / 210× / 500× `[UNSICHER]` welche Stufe was ist | **+2 Spins je Scatter, +3 je Red-Moon-Scatter** | Stufensystem: je 4 gesammelte Augen = eine Stufe; **jede Stufe verdoppelt die Augenzahl des Dead-Legend-Symbols und gibt +2 Spins** |

`[BELEGT]` Katalog und bigwinboard.

**Nur eine Bonusrunde** — bei NLC eine kleine Gruppe (The Crypt 2, Flight Mode, Highway to Hell,
San Quentin 2, Outsourced Payday) `[BELEGT]`.

Die Runde hat dafür ein **Stufensystem mit Rückkopplung**, und das ist die eigentliche
Konstruktion:

1. Augen sammeln → Stufe steigt
2. Stufe steigt → das Dead-Legend-Symbol trägt **doppelt so viele Augen**
3. mehr Augen → schneller die nächste Stufe

Das ist eine **selbstbeschleunigende Schleife**. Wer eine Stufe erreicht, erreicht die nächste
schneller. Deshalb funktioniert die Runde ohne feste Spinzahl: sie endet, wenn die Schleife
abreißt.

Das ist mathematisch anspruchsvoller als alles bei Hacksaw oder Paperclip in dieser Gruppe und
ein guter Kandidat zum Nachbauen — es braucht ein Sammelobjekt, einen Zähler und eine
Verdopplungsregel. **Drei Zahlen, keine neuen Assets.**

Die Spinzahl ist ebenfalls variabel: +2 je Scatter, +3 je Red-Moon-Scatter, +2 je Stufe. NLC
verzichtet fast durchgehend auf feste Freispielzahlen.

Der Booster **Eye Collector + 7 Rows für 199×** ist ein Kuriosum: eine Kombination aus zwei
Verstärkern zu einem ungeraden Preis. Bei Hacksaw sind alle Preise runde Zahlen (50, 100, 200,
250). NLC benutzt 199×, 210×, 212×, 572× — **ungerade Preise als Signal, dass exakt gerechnet
wurde.** Siehe auch Tombstone (Lucky Draw 572×) und Skate or Die (Lucky Draw 210×).

## Paytable

`[BELEGT]` bigwinboard, Werte als Vielfaches des Einsatzes:

| Klasse | Symbole | Wert |
|---|---|---|
| Niedrig | 9, 10, J, Q, K, A | **0,5× bis 0,75×** |
| Hoch | Dead-Legend-Symbole (sechs Zombie-Rocker) | **1× bis 2,5×** |

Wieder sehr flach — Faktor 5 zwischen niedrigstem und höchstem. Bei bis zu 531.441 Wegen und
Multiplikatoren aus xNudge und Eye Collector ist das die notwendige Konsequenz (siehe
Soaked By Seamen: je stärker die Multiplikatormechanik, desto niedriger die Paytable).

Der Niedrigsymbolsatz beginnt bei **9**, nicht bei 10 — also sechs Kartenwerte statt fünf. Das
passt zur Walzenhöhe von 6.

## Thema und Welt

Ein **feuchter, monochromer Friedhof**, bevölkert von **untoten Rockmusikern** `[BELEGT]`.

- **Ort**: Mausoleum, Friedhof, Gruft
- **Figuren**: **sechs Zombie-Rocker** als Hochsymbole, die „Dead Legends". Einer davon ist
  laut Review als Ozzy erkennbar `[BELEGT]`
- **Objekte**: Knochen, Schädel, Augen (Sammelobjekt), Spinne, Roter Mond
- **Referenz**: das Review nennt ausdrücklich **Iron-Maiden-Plattencover** als Bildvorbild
  `[BELEGT]`

Die Verbindung Heavy Metal + Untote + Friedhof ist eine der ältesten Bildwelten der
Populärkultur, und genau darin liegt ihre Stärke: **das Vokabular ist vollständig etabliert.**
Niemand muss erklärt bekommen, was ein Zombie-Rocker ist.

Die Bindung an ein konkretes Bildvorbild (Iron-Maiden-Cover, gezeichnet von Derek Riggs) ist für
uns methodisch interessant: **ein benanntes visuelles Vorbild ist ein promptbarer Anker.**
„Heavy-Metal-Plattencover der frühen 1980er, Tuschezeichnung mit Airbrush" ist eine Anweisung,
die ein Bildmodell versteht; „gruselig und cool" ist keine.

## Visuell — soweit aus Reviewtext erkennbar

**Achtung: aus Reviewtext, nicht aus Screenshots und nicht aus dem laufenden Spiel.**

- **Palette** **monochrom** und dunkel `[BELEGT]` — das Review nennt es ausdrücklich „dark,
  monochromatic tones". Das ist die härteste Palettenaussage unter den NLC-Titeln dieser Gruppe.
- **Farbakzent** **violetter Nebel** färbt den unteren Bildbereich `[BELEGT]` — also eine
  monochrome Szene mit **einer** Akzentfarbe in **einer** Bildzone. Sehr sauberer Aufbau.
- **Bewegtes Element** ein **Augapfel oben am Bildrand**, der Symbole beschießt `[BELEGT]` —
  ein animierter Blickfang außerhalb des Felds
- **Material** „flesh-dripping" Kreaturen, Knochen, Schädel `[BELEGT]`
- **Ton** „intentionally grim and gothic" `[BELEGT]`
- **Rahmen** unbekannt
- **Feld hell oder dunkel** unbekannt, bei monochrom-dunkler Palette eher dunkel `[UNSICHER]`
- **Logo-Behandlung** unbekannt

Der Aufbau **monochrome Szene plus eine Akzentfarbe in einer Zone** ist direkt übernehmbar und
löst genau das Problem, das `_evidence/kohaesion.md` beschreibt: eine sehr kleine Palette ohne
Ausnahme. Hier ist die Palette faktisch zweifarbig (Graustufen plus Violett), und der Violettton
ist zusätzlich örtlich begrenzt.

Der Augapfel oben ist das zweite Bauteil: **ein animiertes Objekt außerhalb des Spielfelds, das
in das Feld hineinwirkt.** Dasselbe Prinzip wie Zeus am rechten Rand bei Epic Ze Zeus, nur mit
Wirkung statt nur Präsenz.

## QUELLEN

- `references/games/_catalog/nolimit.md` §10 — Raster mit gesperrten Reihen, Ways-Zahlen,
  Forsaken Fingers, xWays, Entombed Spins mit Stufensystem, Booster, Max Win, RTP,
  Varianzindex, tableId
- bigwinboard.com/the-crypt-2-nolimit-city-slot-review/ — Paytable, Einsatzspanne, Hit 20,26 %,
  Freispielfrequenz 1 zu 265, Boosterpreise 2× bis 199×, Bonuskäufe 80×/200×/210×/500×,
  monochrome Palette, violetter Nebel, Augapfel, Iron-Maiden-Bezug, sechs Zombie-Rocker
- `references/art/_evidence/kohaesion.md` — Palettenregel

## OFFEN — was nur im laufenden Spiel zu klären ist

1. **Wie sehen die gesperrten Reihen aus?** Die zentrale Frage. Drei von sieben Reihen sind
   dauerhaft sichtbar gesperrt. Gitter, Stein, Dunkelheit, Ketten? **Das ist das wichtigste
   einzelne Asset des Spiels** und der Kern des NLC-Verfahrens „zeige, was fehlt".
2. **Das Freischalten.** Forsaken Fingers öffnen eine Reihe — Animation, Dauer, Geräusch?
3. **xWays-Expansion über die Rasterhöhe hinaus.** Bei 9 Positionen auf einem 7 hohen Raster
   muss die Walze über den Rahmen hinauswachsen oder die Symbole müssen schrumpfen. **Wie
   lösen sie das?** Das ist ein hartes Layoutproblem und die Lösung ist für uns wertvoll.
4. **Der Augapfel.** Position, Größe, Animation, wie er Symbole „zappt". Ein wirkendes Objekt
   außerhalb des Felds wollen wir genau verstehen.
5. **Violetter Nebel.** Wie hoch reicht er, ist er animiert, wie verhält er sich zum Feld?
6. **Monochromie messen.** Hex-Werte über Hintergrund, Feld, Symbole. Wenn die Szene wirklich
   monochrom mit einem Akzent ist, ist das unser bestes Palettenbeispiel.
7. **Augen-Sammelanzeige.** Wo werden gesammelte Augen gezeigt, und wie wird der Stufenaufstieg
   signalisiert? Die selbstbeschleunigende Schleife muss lesbar sein, sonst wirkt sie nicht.
8. **Dead-Legend-Symbol mit verdoppelten Augen** — ändert sich das Symbolbild je Stufe, oder
   nur eine Zahl?
9. **Zuordnung der vier Bonuskaufpreise** (80×, 200×, 210×, 500×) zu konkreten Optionen.
10. **Die sechs Zombie-Rocker** als Bilder aufnehmen — sechs Figuren als Hochsymbole ist
    dasselbe Format wie Miami Mayhems fünf Crew-Mitglieder und wir wollen beide vergleichen.
11. **Rahmen und Walzenfeld** bestimmen.
