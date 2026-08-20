# Army of Ares — Hacksaw Gaming, 2025-12-04

## Steckbrief

| Feld | Wert | Beleg |
|---|---|---|
| Raster | 5×4 | `[BELEGT]` bigwinboard |
| Auszahlung | 14 Gewinnlinien | `[BELEGT]` bigwinboard |
| RTP | 96,26 % / 94,34 % / 92,28 % / 86,22 % | `[BELEGT]` bigwinboard |
| Volatilität | hoch, 4/5 | `[BELEGT]` bigwinboard |
| Max Win | 15.000× | `[BELEGT]` bigwinboard |
| Trefferquote | 24,98 % | `[BELEGT]` bigwinboard |
| Einsatzspanne | 0,10 – 50 | `[BELEGT]` bigwinboard |
| gameid | **1977** | `[BELEGT]` bigwinboard-iframe |

### Kaufmenü `[BELEGT]` bigwinboard

| Position | Preis | Was sie kauft |
|---|---|---|
| BonusHunt FeatureSpins | 3× | fünffache Trigger-Wahrscheinlichkeit |
| Carnage FeatureSpins | 60× | mindestens 1 Wrath Reel, erhöhte Wild-Chance |
| Fear and Flame | 100× | Bonusrunde 1 |
| Wrath and Ruin | 200× | Bonusrunde 2 |

Der reine Vier-Platz-Standard.

## Mechanik

**Wrath Reels.** Landet ein Wrath-Symbol, **expandiert** es über die ganze Walze und deckt
dabei zweierlei auf: einen Multiplikator von **×2 bis ×300** und **0 bis 5 zufällig gesetzte
Wilds** auf dem übrigen Feld. Mehrere Wrath Reels kombinieren ihre Multiplikatoren.
`[BELEGT]` bigwinboard.

Das expandierende Wild mit Multiplikator ist Hacksaw-Standardware — dieselbe Grundfigur läuft
in *Hot Ross*, *Grug Make Fire*, *The Count*, *Miami Mayhem*, *Steamrunners*, *Fighter Pit*,
*Jaws of Justice*, *Life and Death* (`_catalog/hacksaw.md`).

**Der Kniff liegt nicht im Basisspiel, sondern in Runde 2.** *Wrath and Ruin* ersetzt den
Freispielzähler durch ein **Lebenssystem** und baut darüber ein zweistufiges Multiplikator-
gebäude auf, das im Basisspiel gar nicht vorkommt:

```
Walzenmultiplikator, je Walze einer, Start ×1
  ← Grüne Disc      addiert  1× bis 100×   auf EINE Walze
  ← Epic Grüne Disc addiert                auf ALLE Walzen
  ← Rote Disc       multipliziert ×2–×10   auf EINE Walze
  ← Epic Rote Disc  multipliziert          auf ALLE Walzen
```

`[BELEGT]` bigwinboard. Dazu **Battle Horses**, die eingesammelt werden und am **Rundenende**
Multiplikatoren von ×2 bis ×20 aufdecken.

Das ist eine saubere Zwei-Operatoren-Architektur: **grün addiert, rot multipliziert**, und jede
Farbe hat eine „Epic"-Version, die statt einer Walze alle trifft. Vier Symbole, zwei
Rechenarten, zwei Reichweiten — vollständig kombiniert. Der Spieler lernt eine Farbregel statt
einer Zahlenliste.

**Für den Nachbau ist das die übertragbarste Struktur in dieser Gruppe.** Sie ist rein
kombinatorisch, braucht kein neues Layout und skaliert über die Walzenzahl. Vier Asset-Varianten
(grün, grün-epic, rot, rot-epic) erzeugen die gesamte Progression.

## Bonusrunden

### Fear and Flame — 3 Scatter, 10 Freispiele, Kauf 100×
Wilds tragen Multiplikatoren **×2 bis ×100**. Mehrere Wilds im selben Gewinn **addieren** ihre
Multiplikatoren. `[BELEGT]` bigwinboard.
Die Basisstufe. Ein Rechenweg, ein Symboltyp.

### Wrath and Ruin — 4 Scatter, Kauf 200×
**3 Leben**, wieder auf 3 auffüllbar durch eine Disc oder ein Battle Horse. Dazu das
Disc-System und die Battle Horses wie oben. `[BELEGT]` bigwinboard.
Struktureller Bruch zu Runde 1: Leben statt Spins, Walzenmultiplikatoren statt Symbolmultiplikatoren,
zwei Rechenarten statt einer, Auszahlung teils erst am Rundenende.

### Ares Ascends (Hidden Epic) — 5 Scatter, nicht kaufbar
Dieselbe Mechanik wie *Wrath and Ruin*, aber mit **vollem Disc-Feld** und **einem Battle Horse
zum Start**. `[BELEGT]` bigwinboard.

Der Aufbau ist also nicht dreistufig, sondern **1 + 2**: eine einfache Runde und zwei Fassungen
derselben komplexen Runde. Das ist billiger zu bauen als drei verschiedene Runden und liefert
trotzdem drei Einträge in der Feature-Liste.

## Paytable

`[BELEGT]` bigwinboard, nur 5er-Werte.

| Rang | Symbol | 5 gleiche |
|---|---|---|
| Wild | Wild | 10× |
| Premium | **Ares** | 4× bis 10× |
| Low | 10–A Kartenwerte, Schilde, Äxte, Speere, Pferde | 1× |

Die Review fasst Schilde, Äxte, Speere und Pferde mit den Kartenwerten zusammen — die
eigentlichen Thema-Objekte sind also **Low-Symbole**, und nur Ares selbst ist Premium. Das ist
eine sehr flache Wertigkeitsleiter. `[UNSICHER]`, ob die Review hier vereinfacht; die
Zwischenstufen sind **unbekannt**.

Wieder gilt: Paytable klein, Multiplikator groß. ×300 im Basisspiel gegen 10× für fünf Wilds.

## Thema und Welt

Ares, griechischer Kriegsgott, plus Krieger. Kein Olymp, kein Tempel — **Schlachtfeld**.

Der Ortswechsel ist belegt und mechanisch verknüpft: **Basisspiel auf offenem Schlachtfeld,
Bonusrunden in einer brennenden Stadt.** `[BELEGT]` bigwinboard. Das ist ein direkter Beleg
für den Befund aus `zustand-hacksaw-live.md`, dass der Hintergrund pro Bonusrunde frei ist und
wechseln darf.

Objekte: Schilde, Äxte, Speere, Streitrosse, Discs (Wurfscheiben), Ares in Rüstung.

Bonusnamen: *Fear and Flame*, *Wrath and Ruin*, *Ares Ascends*, *Carnage*. Zwei Alliterationen,
eine Alliteration mit dem Gottesnamen, ein Einzelwort für den Kaufspin. Sehr klar konstruiert:
**Alliteration als Namensschema für die Runden, Einzelwort für den Kaufspin.**

## Visuell — soweit aus Bildern erkennbar

**Quelle: Review-Text von bigwinboard, nicht aus dem laufenden Spiel.**

- **Atmosphäre** `[BELEGT]` „oppressive sky" — ein bedrückender Himmel. Das ist eine
  Lichtaussage: tiefliegende, schwere Bewölkung, wahrscheinlich Gegenlicht.
- **Qualität** bigwinboard nennt Hintergründe, **Cutscenes** und Symbole ausdrücklich auf
  hohem Niveau. Das Wort **Cutscene** ist der interessante Punkt: der Titel hat gerenderte
  Zwischensequenzen, nicht nur Übergangskarten.
- **Ortswechsel** Schlachtfeld → zerstörte Stadt, siehe oben. `[BELEGT]`
- **Palette** unbekannt. Nicht gemessen.
- **Medium, Linie, Textur, Rahmen, Walzenfeld, Logo** unbekannt.

## QUELLEN

- bigwinboard.com/army-of-ares-hacksaw-gaming-slot-review/ — alle Zahlen, Bonusrunden,
  Disc-System, Kaufpreise, Paytable, Themen- und Atmosphärenbeschreibung
- `references/games/_catalog/hacksaw.md` §35 — gameid 1977, Einsatzspanne, Liste der Titel
  mit expandierendem Multiplikator-Wild

## OFFEN — was nur im laufenden Spiel zu klären ist

1. **Die vier Disc-Varianten als Assets.** Grün, grün-epic, rot, rot-epic. Wie unterscheidet
   Hacksaw „epic" optisch von „normal" — Rahmen, Glühen, Größe, Materialwechsel? Diese Frage
   wiederholt sich in jedem Hacksaw-Titel mit Epic-Symbolen und ist eine Systemantwort wert.
2. **Cutscenes.** Wie lang, wie oft, überspringbar? Cutscenes sind Assets, die der Kunde
   bisher nicht einplant, und sie sind der teuerste Posten pro Spiel.
3. **Der Ortswechsel Schlachtfeld → Stadt.** Wird der Rahmen mitgewechselt? Verschwindet er?
   Bleibt das Walzenfeld gleich? Das ist der Kernpunkt aus `zustand-hacksaw-live.md` und hier
   an einem Titel prüfbar, dessen Ortswechsel belegt ist.
4. **Walzenmultiplikator-Anzeige.** Wo steht die Zahl je Walze — über dem Raster, in der
   Walze, unten? Thematisiert oder als HUD-Ziffer?
5. **Battle Horse** — Sammelanzeige wo? Auflösung am Rundenende, wie inszeniert?
6. **Paytable-Zwischenstufen** aus der In-Game-Infoseite auslesen. Die Review vereinfacht.
7. **„Oppressive sky"** in Hex-Werten. Prüfen, ob ein einziger Schattenton nach `kohaesion.md`
   die Szene trägt.
