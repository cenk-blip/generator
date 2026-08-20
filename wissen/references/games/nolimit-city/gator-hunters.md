# Gator Hunters — Nolimit City, 2025-08-19

Demo seit 2025-08-11. tableId `GatorHunters`.
Demo: `https://nolimitcity.com/demo?game=GatorHunters`

## Steckbrief

| Feld | Wert | Beleg |
|---|---|---|
| Raster | 6×5 (5-5-5-5-5-5) | `[BELEGT]` bigwinboard + NLC-Datenbank |
| Auszahlung | **Scatter Pays** — 8 oder mehr gleiche irgendwo im Feld | `[BELEGT]` bigwinboard |
| RTP | 96,11 % / 95,31 % / 94,05 % / 92,09 % | `[BELEGT]` bigwinboard |
| Volatilität | hoch, 10/10; Varianzindex 20,04 | `[BELEGT]` bigwinboard |
| Max Win | 25.000× | `[BELEGT]` NLC-Datenbank |
| Trefferquote | 17,23 % | `[BELEGT]` NLC-Datenbank |
| Freispielfrequenz | 1 zu 236 | `[BELEGT]` bigwinboard |
| Einsatzspanne | 0,20 – 100 | `[BELEGT]` bigwinboard |

### Kaufmenü `[BELEGT]` bigwinboard

| Typ | Position | Preis |
|---|---|---|
| Booster | Scatter-Garantie | 2,5× |
| Booster | Super Revolver aktiv | 90× |
| Booster | Super Fire Spins | 400× |
| Booster | Massacre Spins | **1.200×** |
| Buy | Swamp / Frenzy / Gator / Lucky Draw | 70× bis 500× |

## Mechanik

**Der eine Kniff: der Revolver als Multiplikator-Trommel.**

Ein Revolver-Symbol dreht eine **Trommel**, die entweder eine Kugel oder eine Leerstelle zeigt.
Kugeln tragen Werte; sie **füllen einen Gesamtmultiplikator**, der über Spins hinweg wächst.
Bis zu **6 Revolver gleichzeitig**. `[BELEGT]` bigwinboard.

Die Kugelfarben `[BELEGT]` bigwinboard:

| Kugel | Wert |
|---|---|
| Lila | ×2 – ×8 |
| Blau | ×10 – ×20 |
| Orange | ×30 – ×75 |
| Rot | ×100 – ×500 |
| Weiß | ×1.000 – ×2.000 |

Fünf Farben, fünf Bänder, **jedes Band eine Größenordnung über dem vorigen**, ohne Überlappung.
Das ist die sauberste Farbwertleiter im ganzen Bestand von 30 Spielen — sauberer als Paperclips
Gacha-Kugeln, wo Pink und Gold überlappen.

**Warum der Revolver besser ist als ein Zähler:** die Trommel kann auch **leer** sein. Ein
Revolver landet, dreht — und zeigt nichts. Das gibt jedem Auslöser einen eigenen kleinen
Spannungsbogen, den ein Symbol mit aufgedrucktem Wert nicht hat. Der Wert wird nicht gezeigt,
sondern **gezogen**.

Für den Nachbau: ein zweistufiger Auslöser (Symbol landet → Ziehung) kostet nur eine
zusätzliche Animation, verdoppelt aber die Zahl der Spannungsmomente pro Spin.

**Das Eater-Symbol.** Bei einer Nullrunde räumt es zufällige Symbole und wird danach zum Wild.
Der **Super Eater** bekommt dabei ×2, ×3 oder ×10. `[BELEGT]` bigwinboard + `_catalog/nolimit.md` §21.
Ein Rettungssymbol für den Fehlspin — auch das ein Spannungsbaustein, der nichts kostet.

## Bonusrunden

**Vier Stufen** — der einzige Titel im 45er-Nolimit-Katalog mit vier
(`_catalog/nolimit.md` §Anzahl der Bonusrunden).

| Runde | Trigger | Spins | Upgrades |
|---|---|---|---|
| **Swamp Spins** | 3 Scatter | 10 | 1 |
| **Frenzy Spins** | 4 Scatter | 12 | 2 |
| **Gator Spins** | 5 Scatter | 15 | 3 |
| **Apex Predator Spins** | **6 Scatter** | 18 | 4 |

Die vier Upgrades `[BELEGT]` bigwinboard + `_catalog/nolimit.md` §21:
1. Extra Bullet ×2
2. Extra Bullet ×10
3. Super Eaters
4. Super Revolvers (in *Apex Predator* zusätzlich **Super Fire Revolvers**)

Nachtriggern: 2/3/4/5/6 Scatter in der Runde geben **+3/+5/+7/+10/+15** Spins.
`[BELEGT]` `_catalog/nolimit.md` §21.

**Dieselbe Architektur wie bei *Duck Hunters: Happy Hour*** — eine Runde, n Modifikatoren,
Stufe = Anzahl aktiver Modifikatoren. Hier mit vier statt drei Schaltern und mit gestaffelter
Spinzahl obendrauf.

Ein **Sechs-Scatter-Trigger** ist die härteste Stufe im ganzen Bestand. Bei 6 Walzen heißt das:
auf jeder Walze genau ein Scatter. Das ist ein Ereignis, das der Spieler vermutlich nie sieht —
und genau darin liegt sein Wert als Legende.

## Paytable

`[BELEGT]` bigwinboard.

| Rang | Symbole | Werte |
|---|---|---|
| Low | Stiefel, Ferngläser, Schnapsflaschen, Fallen, Baby-Alligatoren | 0,15× – 2,5× bei 8–9 Symbolen |
| High | **vier Figurensymbole** | 5× – 60× bei 14+ Symbolen |

Die Struktur ist bei Scatter-Pays anders zu lesen als bei Linien: es zählt die **Menge**.
8–9 Symbole zahlen fast nichts, 14+ zahlen bis 60×. Der Sprung ist steil und liegt genau da,
wo die Kaskadenkette anfängt zu tragen.

Vergleich mit *Duck Hunters: Happy Hour* (0,1–0,3× bei 8–9, 1–5× bei 12+): Gator Hunters zahlt
deutlich mehr aus der Paytable, weil der Multiplikator hier **nicht** exponentiell wächst
(Revolver-Gesamtmultiplikator gegen Positionsverdopplung bis ×8.192). Dieselbe
Kalibrierungsregel wie bei Hacksaw: **je stärker der Multiplikator, desto kleiner die Paytable.**

## Thema und Welt

Alligatorenjagd im Sumpf der US-Südstaaten. `[BELEGT]` bigwinboard: „back country".

Objekte: Stiefel, Ferngläser, Schnapsflaschen, Fallen, Baby-Alligatoren, Revolver, Kugeln.
Figuren: vier Jägertypen.

Bonusnamen: *Swamp* → *Frenzy* → *Gator* → *Apex Predator*. Eine Steigerung über die Rolle im
Nahrungsnetz — Ort, Zustand, Tier, Spitzenräuber. Vier Stufen brauchen ein Namensschema mit
vier Sprossen, und das hier ist eines der wenigen, das das trägt.

Der Titel hat mit *Gator Hunters 2* (angekündigt 2026-10-06, tableId `GatorHunters2`) bereits
einen Nachfolger — Nolimit baut also auch Reihen.

## Visuell — soweit aus Bildern erkennbar

**Quelle: Review-Text von bigwinboard, nicht aus dem laufenden Spiel.**

- **Register** `[BELEGT]` **ungewöhnlich zurückgenommen für Nolimit.** bigwinboard hebt
  ausdrücklich hervor, dass die audiovisuelle Gestaltung ruhiger ist als beim Studio üblich,
  besonders die Musik („low-key").

  Das ist der interessante Punkt: Nolimit ist für aggressive, laute Präsentation bekannt.
  Dass ein Titel bewusst leiser gefahren wird, zeigt, dass auch dieses Haus mit
  **Lautstärkeregistern** arbeitet und sie pro Titel setzt. Vgl. Paperclips *Konbini*
  („ASMR style audio") — dasselbe Prinzip in einem anderen Haus.
- **Ort** Sumpf, Hinterland. `[BELEGT]`
- **Palette** unbekannt. Bei Sumpf wahrscheinlich Grün-Braun, entsättigt — nicht gemessen.
- **Medium, Linie, Rahmen, Walzenfeld, Logo, Textur** unbekannt.

## QUELLEN

- bigwinboard.com/gator-hunters-nolimit-city-slot-review/ (2025-08-12) — Raster, Scatter-Pays,
  RTP-Stufen, Volatilität, Max Win, Freispielfrequenz, Einsatzspanne, **vollständige
  Kugelfarbleiter**, alle vier Runden mit Spins und Upgrades, alle Booster- und Buy-Preise,
  Paytable, Eater-Mechanik, Hinweis auf die zurückgenommene Präsentation
- `references/games/_catalog/nolimit.md` §21 — tableId, Trefferquote, Varianzindex,
  Nachtrigger-Werte, Upgrade-Liste, Einordnung als einziger Vier-Runden-Titel

## OFFEN — was nur im laufenden Spiel zu klären ist

1. **Die Revolvertrommel.** Wie groß ist sie, wo sitzt sie, wie dreht sie? Bis zu **sechs
   gleichzeitig** — passen sechs Trommeln auf ein 6×5-Feld, ohne es zu verdecken? Das ist eine
   Layoutfrage, die kein anderer Titel in dieser Gruppe stellt.
2. **Die fünf Kugelfarben als Assets.** Fünf Farben mit klar getrennten Wertbändern sind das
   sauberste Farbsystem im Bestand — wie sind sie tatsächlich unterschieden? Nur Farbe, oder
   auch Glanz und Form? Hex-Werte messen. **Dieses System ist direkt kopierbar und lohnt
   deshalb die genaueste Messung.**
3. **Die Leerstelle in der Trommel.** Wie wird ein Fehlschlag inszeniert? Das ist der Moment,
   der die Mechanik trägt, und er darf nicht als Enttäuschung wirken.
4. **„Low-key" verifizieren.** Was genau ist leiser — Musik, Effekte, Animationstempo,
   Farbsättigung? Gegen `references/feel/` halten und mit einem lauten Nolimit-Titel
   (*Tanked*, *Apocalypse*) vergleichen.
5. **Gesamtmultiplikator-Anzeige** — wo, wie thematisiert?
6. **Vier-Stufen-Kaufmenü** plus vier Booster: acht Positionen. Gegen
   `kaufmenue-konvention.md` halten.
7. **Sechs-Scatter-Trigger** — wird die Stufe im Menü überhaupt angezeigt, oder ist sie wie
   Hacksaws Hidden Epic versteckt?
8. **Paytable vollständig** aus der In-Game-Infoseite; bigwinboard gibt nur Randwerte.
