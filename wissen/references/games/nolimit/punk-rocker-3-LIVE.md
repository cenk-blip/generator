# Punk Rocker 3 — Live-Analyse

Nolimit City · Raster **variabel**, Basis 6 Walzen · Modell **xWays + xTra**
**Volatility: `EXTREME`** · Multiplikatoren bis **x1000** im Basisspiel, Booster bis **x10000**

Zugang: `https://nolimitcity.com/demo?game=PunkRocker3`
Aufgenommen: 2026-08-14. Intro-Karussell, Basisspiel, **vollständiges Kaufmenü**,
`Blitzkrieg Spins` gekauft und gespielt, **zwei Extraspins nachgekauft**.

Tags: `[GEMESSEN]` am Bild abgelesen · `[OFFEN]` nicht geprüft.

---

## 0. Der wichtigste Befund: Kauf MITTEN in der laufenden Runde

`[GEMESSEN]` Während der Bonusrunde erscheint nach jedem Spin:

> **`Buy Extra Spin!`** — Preis — `YES` / `NO`

**Man kann die Bonusrunde beliebig oft verlängern.** Das gibt es bei Hacksaw nirgends — dort
endet die Runde, wenn die Spins aufgebraucht sind.

### Der Preis skaliert mit dem gesammelten Zustand

`[GEMESSEN]` Drei Angebote in einer Runde bei 1 € Einsatz:

| Angebot | Preis | Stand der Sammelleiste |
|---|---|---|
| 1. | **€16,00** | fünf Einträge, höchster `x5` |
| 2. | **€17,00** | sieben Einträge |
| 3. | **€32,00** | höchster Eintrag `x30` |

**Der Preis verdoppelte sich, als der Zustand doppelt so wertvoll wurde.**

**Die Preislogik ist sauber:** der Extraspin kostet den Erwartungswert, den ein weiterer Spin
**in diesem konkreten Zustand** hat — nicht einen Pauschalbetrag.

**Für unser Projekt sehr relevant:**
1. Es ist ein **eigener Umsatzkanal** neben dem Bonuskauf.
2. Es ist eine **echte Spielentscheidung** — der Spieler wägt ab.
3. Die Preisformel ist dieselbe wie beim Bonuskauf, nur auf den laufenden Zustand angewandt.

## 1. Beide Zonen um das Feld sind Mechanikflächen

`[GEMESSEN]` **Der klarste Beleg für den Nolimit-Grundbefund.**

| Zone | Was dort ist | Im Bonus |
|---|---|---|
| **über dem Feld** | ein **fahrender U-Bahn-Wagen** mit Symbolen | trägt die Multiplikatoren `x2`, `x2`, `x3` |
| **unter dem Feld** | drei **Totenkopf-Plaketten** (`x20`, `x3`, `x1000`) | **Sammelleiste**, füllt sich mit Wilds und Multiplikatoren bis `x30` |
| links und rechts | **Lautsprecherboxen** statt Flankenfiguren | unverändert |

**Die Bonusleiste ist ein Fahrzeug.** Das ist die stärkste Weltobjekt-Anzeige im gesamten
Korpus — sie bewegt sich und zieht dadurch natürlich Aufmerksamkeit.

| Spiel | Anzeige als Weltobjekt |
|---|---|
| San Quentin | gelbes Verkehrsschild auf einem Mast |
| Fire in the Hole | Holzschild am Stollenrahmen |
| Tombstone R.I.P. | fünf Schilder am Galgenrahmen |
| **Punk Rocker 3** | **eine fahrende U-Bahn über dem Feld** |

## 2. Das Feld wird gesprengt

`[GEMESSEN]` Im Bonus schoss ein **Feuerstrahl** von unten hoch und **sprengte zwei Löcher in
die Betonmauer** — durch die Löcher sieht man den Himmel dahinter.

**Das Feld selbst wird zerstört und gibt die Welt dahinter frei.**

Narrativ perfekt: Berliner Mauer, Mauerfall, Löcher in der Mauer. Die Mechanik **ist** das
historische Ereignis.

Verwandt mit Dark Summonings zerbrechendem Rahmen — aber dort war es der Rahmen, hier ist es
**das Spielfeld**.

## 3. Kaufmenü — die Preislogik ist ablesbar

`[GEMESSEN]` Bei 1 € Einsatz:

### `Nolimit Bonus` — Preis in Euro, **Spinzahl** auf dem Bild

| Option | Preis | Spins |
|---|---|---|
| **Blitzkrieg Spins** | **€70** | 6 |
| Die Wende Spins | €200 | 8 |
| Mauerfall Spins | €800 | 10 |
| **Lucky Draw** | €285 | **50% / 25% / 25%** auf die drei Runden |

### `Nolimit Booster` — Preis in Euro, **Multiplikator-Deckel** auf dem Bild

| Option | Preis | Deckel |
|---|---|---|
| Bonus | €3,00 | — |
| Punk Spin | €20 | **x100** |
| Punker Spin | €230 | **x1000** |
| Punkest Spin | €1 989 | **x10000** |

### Der Multiplikator-Deckel wird annähernd linear bepreist

| Sprung | Deckel | Preis | Verhältnis |
|---|---|---|---|
| Punk → Punker | ×10 | €20 → €230 | **×11,5** |
| Punker → Punkest | ×10 | €230 → €1 989 | **×8,6** |

**Faktor 10 mehr Deckel kostet Faktor 8,6 bis 11,5 mehr Geld.** Das ist eine sehr saubere,
nachvollziehbare Preisformel — und sie zeigt, dass der Deckel selbst der Wertträger ist.

**Zweiter Beleg für die kaufbare Lotterie** nach Mental II — hier mit 50/25/25 statt 50/10/40.

## 4. KORREKTUREN an meinen früheren Nolimit-Befunden

Dieser Titel widerlegt zwei Aussagen aus dem Mental-II-Dossier. Beide waren zu stark.

### Korrektur 1: Die Zahlen im Intro sind PREISE, nicht Max Wins

Ich hatte nach Mental II geschrieben, Nolimits Kaufkarten zeigten den **Max Win** der Runde.

**Falsch.** Die `x`-Werte im Intro-Karussell (`x70`, `x200`, `x285`, `x800`) entsprechen exakt
den **Euro-Preisen** im Kaufmenü bei 1 € Einsatz. Es sind **Preise als Vielfache**.

**Richtig ist der Unterschied trotzdem, nur anders:**

| | Was die Kaufkarte zeigt |
|---|---|
| **Hacksaw** | Preis in Euro + **Volatilität** (`High`, `Very high`) |
| **Nolimit** | Preis in Euro + **Spinzahl** (Bonus) bzw. **Multiplikator-Deckel** (Booster) |

**Hacksaw kommuniziert das Risiko, Nolimit die Menge.** Das bleibt ein echter Unterschied —
aber es ist nicht der Max Win.

### Korrektur 2: Nolimit hat sehr wohl ein Wort im Total-Win-Bild

Mental IIs Gewinnbild zeigte **nur die Zahl**, kein Wort. Ich hatte daraus eine Regel gemacht.

**Punk Rocker 3 schreibt `You won`.** Und die Spinzahl steht mit dabei (`Spins played 9`).

**Mental II war der Sonderfall, nicht die Regel.**

## 5. Total Win

`[GEMESSEN]` **57,35** nach 9 Spins — bei €70 Kauf plus €33 Extraspins ein Verlust.

Aufbau: ein **magenta-oranger Farbklecks** auf der Betonmauer, ein **Punk-Totenkopf mit
Irokese** links, zwei kleine Totenköpfe rechts.

| Zeile | Inhalt | Ausführung |
|---|---|---|
| 1 | `Spins played 9` | **gelbe Handschrift**, klein |
| 2 | `You won` | gelbe Handschrift |
| 3 | `57.35` | **goldene Blockziffern** mit weißer Kontur, groß |
| 4 | `CONTINUE` | weiß |

**Reihenfolge: Spinzahl → Wort → Zahl.** Das ist die Variante von Cursed Crypt, Merlin's
Alchemy und 2 Wild 2 Die — **vierter Beleg** für diese Anordnung, jetzt auch bei Nolimit.

## 6. Übergangsbild — erklärt nichts

`[GEMESSEN]` Ein **Graffiti-Panzer** als Schablone auf der Mauer, `Blitzkrieg` auf einem
**angeschraubten Metallschild**, `SPINS` in weißen Sprühversalien.

**Kein Regeltext, keine Spinzahl** — nur der Name.

**Dritter Beleg** für Nolimits erklärungsfreies Übergangsbild nach Mental II und Tombstone.

Und wieder: **der Textträger ist ein Weltobjekt** (ein Metallschild mit Schrauben), kein
UI-Element.

## 7. Deutsche Rundennamen

`[GEMESSEN]` Die Bonusrunden heißen **`Blitzkrieg Spins`**, **`Die Wende Spins`**,
**`Mauerfall Spins`** — unübersetzt, auch in der englischen Fassung.

**Nolimit nutzt echte deutsche Geschichte als Thema.**

**Für unser Projekt relevant:** ein fremdsprachiger Rundenname wirkt spezifischer als eine
Übersetzung. `Mauerfall Spins` ist markanter als `Wall Fall Spins` — und für ein
deutschsprachiges Publikum unmittelbar verständlich.

## 8. Basisspiel

- **Hintergrund**: Berliner Mauer mit dichtem Graffiti, davor eine Straße mit Verstärkern,
  Sprühdosen, Müllsäcken. `[GEMESSEN]`
- **`PUNK NEVER DIES`** als Graffiti über dem Feld — das Motto steht in der Welt.
- **Kein Rahmen im klassischen Sinn** — die Mauer selbst ist der Grund.
- **Multiplikatoren stehen direkt auf den Symbolen** (`x4`, `x3` auf den Porträts).
- **Kaufknopf**: rotes Blitzsymbol rechts.

### Symbolsatz

| Klasse | Darstellung |
|---|---|
| Niedrig | **Punk-Objekte** — Schuhe, Bierflasche, Schlagring, Kassette, Anarchie-`A` |
| Hoch | **Punk-Porträts im Siebdruckstil** auf farbigen Rechtecken |
| Sonder | **Totenkopf mit Militärmütze** als Wild, trägt Multiplikatoren |

**Alle Symbole sehen aus wie Siebdruck-Schablonen** — dasselbe Verfahren wie die Graffiti
dahinter. Das Material verbindet Symbole und Welt.

## 9. Fünfter Nolimit-Titel, fünfter Stil

| Titel | Machart |
|---|---|
| Mental II | gemalter Realismus, Sepia |
| San Quentin | Comic mit dicken Konturen |
| Fire in the Hole | warmer Bergwerk-Cartoon |
| Tombstone R.I.P. | entsättigter Western |
| **Punk Rocker 3** | **Graffiti-Siebdruck auf Betonmauer** |

**Nolimits Konstante ist die Mechanikstruktur, nicht die Ästhetik.**

## 10. Schriften

| Verwendung | Gattung |
|---|---|
| Logo `Punk Rocker 3` | **Sprühschablonen-Versalien** mit Krone, mehrfarbig |
| Kartenwerte | **keine** — nur Objektsymbole |
| Rundenname | **Metallschild-Gravur** plus Sprühversalien |
| `Spins played` / `You won` | **gelbe Handschrift**, wie Filzstift |
| Gewinnzahl | **goldene Blockziffern** mit weißer Kontur |

Freie Entsprechung: *Rubik Wet Paint*, *Permanent Marker*, *Bangers*; für die Handschrift
*Caveat* oder *Rock Salt*.
Prompt-Wörter: `berlin wall graffiti, spray stencil punk portraits, layered tags, concrete
texture, amplifiers and spray cans, magenta and acid green accents, screen print halftone`

## 11. Übertragbar auf unsere Spiele

1. **Extraspin-Kauf mitten in der Runde** — eigener Umsatzkanal, echte Spielentscheidung
2. **Der Verlängerungspreis skaliert mit dem gesammelten Zustand** — dieselbe Formel wie beim
   Bonuskauf, auf den laufenden Zustand angewandt
3. **Multiplikator-Deckel als Kaufprodukt** — annähernd linear bepreist
4. **Beide Randzonen als Mechanikflächen** — oben Fahrzeug, unten Sammelleiste
5. **Eine bewegte Anzeige** zieht mehr Aufmerksamkeit als ein Schild
6. **Das Feld sprengen** und die Welt dahinter freigeben
7. **Fremdsprachige Rundennamen** wirken spezifischer als Übersetzungen
8. **Symbole im selben Verfahren wie der Hintergrund** — hier alles Siebdruckschablone

## OFFEN

- **Drei von acht Kaufoptionen** nicht gespielt (Die Wende, Mauerfall, Lucky Draw).
- **Kein Booster gekauft** — die vier Booster-Optionen sind ungesehen.
- **Kein Autoplay-Durchgang** über 100 Spins — das Spiel hing einmal und wurde neu geladen.
- **Paytable nicht gelesen** — RTP und Max Win fehlen.
- **Keine benannte Gewinnstufe** gesehen.
- Was die drei Totenkopf-Plaketten im Basisspiel genau zählen, ist ungeklärt.
- **Timing** ungemessen.

### Technischer Hinweis

`[GEMESSEN]` Das Spiel **fror einmal in einem unscharfen Zwischenzustand ein** und reagierte
nicht mehr auf Klicks. Ein Neuladen der Launcher-URL löste es — das Guthaben war zurückgesetzt.
Nolimits Demos sind also nicht sitzungsfest.
