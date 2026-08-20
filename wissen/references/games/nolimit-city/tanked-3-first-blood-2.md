# Tanked 3: First Blood 2 — Nolimit City, 2026-06-09

> Demo bereits ab 2026-05-26 verfuegbar. Nolimit veroeffentlicht die Demo regelmaessig
> ein bis zwei Wochen vor dem Livegang — nuetzlich fuer die Live-Analyse.

## Steckbrief

| Feld | Wert | Beleg |
|---|---|---|
| Raster | Start **4-5-6-5-6-5-4**, in 3 Stufen bis **9-10-11-12-13-12-11-12-13-12-11-10-9** | [BELEGT] NLC-DB, bigwinboard |
| Auszahlungsmodell | **collect / eater (xLoot™)** — keine Linien, keine Ways | [BELEGT] |
| RTP | 95,99 % | [BELEGT] |
| Volatilitaet | Varianzindex **11.84** (niedrig fuer NLC); bigwinboard „highly volatile" ohne Note | [BELEGT] |
| Max Win | **25.584×** — Chance 1 zu 21.000.000 | [BELEGT] NLC-DB |
| Hit Rate | **20,24 %** | [BELEGT] NLC-DB |
| Einsatzspanne | **0,20 bis 100** | [BELEGT] bigwinboard |
| Demo | `https://nolimitcity.com/demo?game=Tanked3` — tableId `Tanked3` | [BELEGT] |

**Mechaniken laut Datenbank:** xLoot™, xGOD®, xGlitch™, xTra™

**Bonuskauf** `[BELEGT]` NLC-DB und bigwinboard

| Position | Preis |
|---|---|
| Bonus Blitz | 2× |
| Guaranteed Coinburst | 50× |
| Thresher Spins | 100× |
| Maxed Out (max. Gitter + hoechste Edelsteinstufe) | 200× |
| Reaper Spins | 300× |
| Lucky Dip | 325× |
| The Dead Pay Well | 800× |
| **God Mode** | **4.000×** |

**Acht Kaufplaetze.** Zum Vergleich: Hacksaw fuehrt vier, Paperclip drei bis vier. Nolimit
trennt in zwei Ebenen — **Booster** (billig, erhoehen Wahrscheinlichkeiten) und **Bonus Buy**
(teuer, kaufen die Runde). Dazu ein Zufallskauf („Lucky Dip") und ein God Mode ganz oben.
`[BELEGT]` `_catalog/nolimit.md`

Das Kaufmenue ist bei Nolimit ein eigenes Produkt mit eigener Preisarchitektur, nicht ein
Anhang. Fuer den Kunden relevant, weil das Kaufmenue der Ort ist, an dem die Spielerentscheidung
faellt — und acht Plaetze brauchen acht Embleme.

## Mechanik

**Der Kniff: es ist kein Slot mit Zusatzmechanik, sondern ein Brettspiel im Slot-Gehaeuse.**

Es gibt **keine Linien und keine Ways**. Stattdessen:

1. **Vier Figuren** bewegen sich ueber das Gitter.
2. Sie **sammeln gleichfarbige Edelsteine und Coins ein**.
3. Sie **toeten sich gegenseitig**.
4. **Jeder Kill hebt die Auszahlungsstufe des zugehoerigen Edelsteins um +1** — sieben Stufen,
   von 0,05×–0,15× bis 3×–10×.
5. Explosionen **vergroessern das Gitter** (drei Stufen).

Das Vorbild ist ELKs *Pirots* — Nolimit nennt das System `xLoot™`. `[BELEGT]` `_catalog/nolimit.md`

**Warum das fuer den Kunden wichtig ist:** in diesem Modell ist die Paytable **kein fester
Wert, sondern ein Spielzustand**. Ein Edelstein ist zu Beginn 0,05× wert und am Ende 10× —
Faktor 200, ohne dass sich das Symbol aendert. Das ersetzt Multiplikator-Wilds, Freispiel-
Multiplikatoren und Kaskadenzaehler in einem, und es erzeugt eine Fortschrittserzaehlung
ueber die ganze Sitzung.

Preis dafuer: **das Feld ist unregelmaessig und wird groesser.** Von 35 Zellen (4-5-6-5-6-5-4)
auf bis zu 148 Zellen in der Endstufe. Ein Layout, das in beiden Zustaenden funktionieren
muss, ist deutlich teurer als ein festes 5×4.

Weitere Ebenen laut Datenbank: Coins (1× bis 5.000×), Coinburst, fuenf Tank Boosters
(Rocket, Loot Rocket, Grenade, Hatchet, Airstrike), Bomb / Three Way Bomb, Pickpocket,
Small/Big Boom, xGlitch, Kill Drop, Ante Bets. **Das ist ein sehr grosses Feature-Inventar** —
und der Grund, warum ein Nolimit-Titel nicht in derselben Taktung entsteht wie ein
Paperclip-Titel.

## Bonusrunden

Drei Runden, 3/4/5 Scatter, **alle drei mit 7 Spins.** `[BELEGT]` `_catalog/nolimit.md`

### Thresher Spins — 3 Scatter, Kauf 100×
7 Spins. **Edelsteinstufe und Gittergroesse aus dem Basisspiel bleiben erhalten.**
Also: was man vorher aufgebaut hat, nimmt man mit.

### Reaper Spins — 4 Scatter, Kauf 300×
7 Spins. **Coins bleiben klebrig, bis sie eingesammelt werden.**

### The Dead Pay Well — 5 Scatter, Kauf 800×
7 Spins. **Eingesammelte Coins werden ausgezahlt UND von der Figur weiter mitgetragen.**
Ein Coin zahlt also mehrfach.

**Die Staffelung laeuft ausschliesslich ueber die Regelverschaerfung, nicht ueber die
Spinzahl** — dreimal 7 Spins. Dieselbe Entwurfsentscheidung wie bei Paperclip und Hacksaw,
in einem voellig anderen Studio. **Feste Spinzahl plus gestaffelter Zustand ist offenbar der
Branchenstandard 2025/26.**

Und die drei Regeln bauen aufeinander auf: Stufe 1 *behaelt* den Zustand, Stufe 2 *haelt*
die Coins, Stufe 3 *verdoppelt* ihre Nutzung. Jede Stufe ist eine Aufhebung einer
Einschraenkung.

## Paytable

`[BELEGT]` bigwinboard und NLC-DB:

| Objekt | Wert |
|---|---|
| **Edelsteine** — 7 Auszahlungsstufen je Stein | **niedrigste Stufe 0,05×–0,15×**, hoechste Stufe **3×–10×** |
| **Coins** | **1× bis 5.000×** |

**Das ist eine dynamische Paytable.** Sie steht nicht fest, sondern wird im Spiel
hochgestuft. Sieben Stufen, Faktor rund 200 zwischen unterster und oberster.

Der Coin-Bereich (1× bis 5.000×) ueberlappt den Edelsteinbereich nicht — Coins sind eine
eigene Waehrung, keine bessere Steinsorte.

Es gibt **keine Kartenwerte, keine Fruechte, keine klassischen Zahlsymbole.** Der gesamte
Symbolsatz besteht aus farbigen Edelsteinen plus Coins plus Figuren plus Werkzeugen.
Fuer die Asset-Erzeugung ist das billig: farbige Steine sind eine Form in n Farben.

## Thema und Welt

Militaer und Zerstoerung, als 1980er/90er-Arcade zitiert.

Ort: Basisspiel ist eine **Strandinvasion** — „a beach assault taking place in a peaceful area
of jungle, rock, and sea". [BELEGT] bigwinboard
Freispiele: **Vulkan-Innenraum** und eine **Goldkammer** — „rocky, middle-of-a-volcano-type
locations, as well as a treasure room covered in gold". [BELEGT]

**Also drei Welten in einem Spiel** — genau das Muster aus `zustand-hacksaw-live.md`, hier bei
einem anderen Anbieter bestaetigt: jede Bonusrunde ist eine eigene Umgebung.

Figuren: vier Kaempfer, farblich unterschieden (jede Figur sammelt „ihre" Edelsteinfarbe).
Objekte: Sprengstoff, Raketen, Granaten, Beile, Luftangriffe, Muenzen, Edelsteine.

Bonusnamen: *Thresher Spins*, *Reaper Spins*, *The Dead Pay Well*. Zwei Erntewerkzeuge
(Dreschmaschine, Sense) und eine Redewendung. „Reaper" traegt beide Bedeutungen — Schnitter
und Sensenmann. **Ein Wort, das zwei Register verbindet**, dieselbe Technik wie bei Dynasty of
Death (King/Queen fuer Schach und Unterwelt).

Der Titel selbst ist ein doppelter Sequel-Witz: *Tanked 3: First Blood 2* — zwei
Fortsetzungszahlen in einem Titel, plus eine Anspielung auf *First Blood* (Rambo, 1982).

## Visuell — soweit aus Bildern erkennbar

> **Aus Screenshots und Review-Text, nicht aus dem laufenden Spiel.**

- **Register** „an 80s/90s coin-up" mit „rockin' tunes"; das Spiel „blurs the lines between
  online slot and video game". [BELEGT] bigwinboard
  **Arcade-Automat als Vorbild** — also vermutlich Pixel- oder Sprite-Anmutung, kraeftige
  Flaechenfarben, harte Kanten. Das ist eine Vermutung aus dem Zitat, nicht belegt
  `[UNSICHER]`.
- **Basisspiel-Ort** Dschungel, Fels, See — „peaceful", das Gewaltsame kommt durch die
  Figuren hinein.
- **Bonus-Orte** Vulkaninneres (Fels, vermutlich Rot/Orange) und Goldkammer (Gold).
  **Drei klar getrennte Farbwelten** ueber die drei Zustaende.
- **Gitterform** unregelmaessig, mit gewoelbten Raendern (4-5-6-5-6-5-4 ergibt eine
  Rautenform). Nolimit nennt das selbst ein Erkennungsmerkmal des Hauses
  (`_catalog/nolimit.md`). **Ein nicht-rechteckiges Raster ist das billigste
  Wiedererkennungsmerkmal, das ein Studio haben kann** — es kostet nur Layoutarbeit, kein
  Asset.
- **Rahmen, Kontur, Palette im Detail, Logo, Textur** unbekannt.

## QUELLEN

- bigwinboard.com/tanked-3-first-blood-2-nolimit-city-slot-review/ (2026-05-25) — Paytable-
  Spannen, Einsatzspanne, Kaufpreise, Beschreibung von Orten und Register
- `references/games/_catalog/nolimit.md` §4 und „Was strukturell konstant ist" — Mechanik,
  Bonusregeln, Feature-Inventar, Kaufebenen, tableId
- `references/art/_evidence/zustand-hacksaw-live.md` — Gegenprobe „eigene Welt pro Bonusrunde"

## OFFEN — was nur im laufenden Spiel zu klaeren ist

Demo: `https://nolimitcity.com/demo?game=Tanked3`
(Bonus-Buys sind in der Demo verfuegbar — `featureBuyIn: true`.)

1. **Wie sieht das Raster in beiden Extremzustaenden aus?** 35 Zellen gegen 148. Das ist die
   groesste Layout-Spanne im ganzen Bestand. Konkret: wird die Zelle kleiner, oder das Feld
   groesser? Wo geht der Platz her? Was passiert mit Hintergrund und Rahmen? **Wenn wir je
   ein expandierendes Raster bauen wollen, ist das die Referenz.**
2. **Wie wird die Edelsteinstufe angezeigt?** Sieben Stufen pro Farbe, vier Farben. Der
   Spieler muss jederzeit wissen, was ein Stein gerade wert ist. Eigene Leiste? Zahl am
   Stein? Farbsaettigung? **Das ist die schwierigste Anzeigeaufgabe in dieser ganzen Sammlung**
   und die Loesung ist fuer jedes Collect-Spiel brauchbar.
3. **Sehen die sieben Stufen desselben Steins verschieden aus**, oder aendert sich nur eine
   Zahl? Sieben Varianten × vier Farben waeren 28 Assets — falls Nolimit das wirklich tut, ist
   es ein Aufwandsmassstab.
4. **Wie bewegen sich die vier Figuren?** Schrittweise, gleichzeitig, nacheinander? Und wie
   wird ein Kill gezeigt? Das ist der Belohnungsmoment, weil ein Kill die Paytable hebt.
5. **Arcade-Anmutung pruefen.** Pixel, Sprites, oder nur die Musik? Der Review-Satz laesst
   das offen, und der Unterschied ist fuer unsere Prompts erheblich.
6. **Die drei Welten vergleichen** (Strand, Vulkan, Goldkammer): Farbe, Rahmen, Walzenfeld,
   Uebergangsbild. Erwartung nach `zustand-hacksaw-live.md`.
7. **Acht Kaufplaetze ansehen.** Wie ordnet Nolimit sie an, wie unterscheidet es Booster von
   Bonus Buy visuell, und wie wird ein 4.000×-God-Mode praesentiert? **Gegenprobe zu Hacksaws
   nuechternem Vier-Karten-Menue** (`hacksaw-live.md` §1) — das ist der aufschlussreichste
   Vergleich, den dieses Spiel hergibt.
8. **Ist das Kaufmenue thematisiert oder neutral?** Bei Hacksaw ist es neutral. Nolimit gilt
   als Studio mit starker Handschrift — wenn es hier thematisiert ist, gilt die
   Hacksaw-Regel nicht branchenweit.
9. **Paytable-Overlay abschreiben** — die vollstaendige Sieben-Stufen-Tabelle je Farbe.
10. **Timing** eines Zuges: wie lange braucht eine Figur fuer ein Feld, und wie lange dauert
    ein kompletter Spin bei vollem Gitter? Bei 148 Zellen koennte das lang werden.
