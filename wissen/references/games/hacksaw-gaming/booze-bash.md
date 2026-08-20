# Booze Bash — Hacksaw Gaming, 2025-06-12

## Steckbrief

| Feld | Wert | Beleg |
|---|---|---|
| Raster | **6 Walzen in 3 Sektionen, 4 Zeilen** | `[BELEGT]` bigwinboard |
| Auszahlungsmodell | **Match 2 Win** — keine Linien, keine Ways, keine Cluster | `[BELEGT]` bigwinboard |
| RTP | 96,31 % — Betreibervarianten 94,29 / 92,31 / 88,28 | `[BELEGT]` bigwinboard |
| Volatilitaet | hoch, 4/5 | `[BELEGT]` bigwinboard |
| Max Win | 12.500× | `[BELEGT]` bigwinboard |
| Hit Rate | 28 % | `[BELEGT]` bigwinboard |
| Einsatzspanne | 0,10 – 100 | `[BELEGT]` bigwinboard |
| gameid | **1783** | `[BELEGT]` Katalog |

Bonuskauf, `[BELEGT]` bigwinboard:

| Kauf | Preis |
|---|---|
| BonusHunt FeatureSpins | 3× |
| Guilty As Gin | 100× |
| Top-Shelf Trouble | 200× |

*Hell's Happy Hour* ist in den Kaufpreisen **nicht genannt** — vermutlich nicht kaufbar
(Hidden-Epic-Muster). `[UNSICHER]`

**88,28 % als niedrigste RTP-Stufe.** Bei allen anderen Hacksaw-Titeln dieses Dossiersatzes
liegt die unterste Stufe bei 86,x %. Booze Bash liegt zwei Punkte darueber. Kleine Abweichung,
aber sie zeigt, dass die vier Stufen nicht aus einem festen Raster kommen.

## Mechanik

**Der Kniff: das Auszahlungsmodell selbst ist die Neuerung.** Booze Bash hat keine Gewinnlinien,
keine Ways und keine Cluster. Es ist der einzige Titel im gesamten erfassten Hacksaw-Bestand,
bei dem nicht der Feldinhalt neu gedacht wird, sondern die Frage, **was ueberhaupt ein Gewinn
ist**.

Ablauf, `[BELEGT]` bigwinboard:

1. Sechs Walzen, gruppiert in **drei Sektionen**: Walzen 1–2, 3–4, 5–6. Vier Zeilen.
2. **Jedes Symbol landet als linke oder rechte Haelfte.** Ein Symbol ist also nie vollstaendig,
   sondern immer halb.
3. Landen eine passende **linke und rechte Haelfte nebeneinander in derselben Zeile**, bilden sie
   ein **Paar** und zahlen ihren Wert aus.
4. Gewinne entstehen also nur innerhalb einer Sektion — Walze 1 mit 2, Walze 3 mit 4, Walze 5
   mit 6. Sektionsuebergreifend gibt es nichts.
5. **Wilds** ergaenzen eine fehlende Haelfte.
6. **Globale Multiplikatoren ×2 bis ×20** wirken auf das Ergebnis. `[BELEGT]` Katalog.

Damit stehen pro Spin **zwoelf Auswertungsstellen** zur Verfuegung: drei Sektionen mal vier
Zeilen. Jede ist unabhaengig. Die Hit Rate von 28 % beschreibt also die Chance, dass mindestens
eine dieser zwoelf Stellen trifft.

**Warum das eine gute Vorlage ist.** Das Modell ist mechanisch einfacher als Cluster oder Ways —
es braucht keine Nachbarschaftspruefung und keine Wegzaehlung, nur einen paarweisen Vergleich.
Gleichzeitig sieht es auf dem Bildschirm neu aus, weil halbe Symbole ein sofort erkennbares
Bild ergeben. **Niedriger Implementierungsaufwand bei hohem Wiedererkennungswert** — genau das
Verhaeltnis, das der Kunde sucht.

Die Gestaltungsanforderung, die daraus folgt: **jedes Symbol muss an der Bruchkante lesbar
sein.** Eine linke Haelfte muss allein erkennbar bleiben, und die Naht zwischen zwei Haelften
muss sauber schliessen. Das ist eine Zeichenvorgabe, die es bei keinem anderen Modell gibt.

## Bonusrunden

Drei Runden. Die Spinzahlen sind nur fuer die erste belegt.

### Guilty As Gin — 10 Freispiele — Kauf 100×
- **Ausloeser** Scatteranzahl **unbekannt**. `[UNSICHER]`
- **Ablauf** 10 Freispiele. `[BELEGT]` Katalog.
- **Unterschied** Einstiegsstufe.

### Top-Shelf Trouble — Kauf 200×
- **Ausloeser** Scatteranzahl **unbekannt**. `[UNSICHER]`
- **Ablauf** die **Bash Bar deckt zusaetzliche Symbole auf**. `[BELEGT]` Katalog.
  Spinzahl **unbekannt**.
- **Unterschied** mehr Symbole je Spin heisst mehr besetzte Auswertungsstellen — die Runde
  erhoeht die Trefferdichte, nicht den Wert je Treffer.

### Hell's Happy Hour — vermutlich nicht kaufbar
- **Ausloeser** **unbekannt**. `[UNSICHER]`
- **Ablauf** **Bash Bar mit Spezialsymbolen**. `[BELEGT]` Katalog. Spinzahl **unbekannt**.
- **Unterschied** hier kommt Qualitaet statt Menge dazu.

**Die Bash Bar** ist das verbindende Element beider hoeheren Runden — eine Leiste, die Symbole
ins Feld nachliefert. Wo sie sitzt und wie sie aussieht, ist **unbekannt** und gehoert auf die
Live-Liste. Der Name legt eine Theke nahe, also ein Objekt aus der Welt, nicht ein UI-Element.
Das passt zum Hacksaw-Muster aus `hacksaw-live.md` §1: Welt-Assets sind thematisiert.

## Paytable

| Element | Wert | Beleg |
|---|---|---|
| **Vierzehn** verschiedene Paare | 0,5× – 100× | `[BELEGT]` bigwinboard |
| Vier grosse Sonderpreise | 250×, 500×, 1.000×, **12.500× (Max Win)** | `[BELEGT]` |
| Wild-Paar | 1.000× | `[BELEGT]` |
| Globaler Multiplikator | ×2 – ×20 | `[BELEGT]` Katalog |

**Vierzehn Paare** ist ein sehr grosser Symbolsatz — Hacksaw faehrt sonst acht bis zehn. Das
ergibt Sinn, weil ein Paar nur zwei benachbarte Positionen braucht statt drei bis fuenf auf einer
Linie; mit wenigen Symbolen waere die Trefferquote zu hoch.

**Die Wertestruktur ist ungewoehnlich fuer Hacksaw.** Statt einer flachen Symbolstaffel mit
allem Ertrag im Multiplikator (so bei The Count, Hot Ross, Donny and Danny) gibt es hier eine
Staffel von 0,5× bis 100× **plus** vier gesetzte Grosspreise. Das Wild-Paar allein zahlt 1.000×
— das Achtzigfache des hoechsten regulaeren Paares.

Der Max Win von 12.500× steht ausdruecklich **als Preis in der Tabelle**, nicht nur als
theoretische Obergrenze. Das ist derselbe Bau wie bei Le Sortudos Grand Jackpot: die Decke ist
ein **erreichbares Feld**, kein Rechenergebnis. Fuer die Praesentation ist das ein Unterschied —
man kann den Max Win zeigen, bevor er faellt.

Die Zuordnung einzelner Werte zu einzelnen Symbolen ist **unbekannt**.

## Thema und Welt

**Bar, Teufel, Hoelle — als Cartoon.** bigwinboard beschreibt einen Barraum mit einem
**gruenhaeutigen Teufel, der Drinks mixt**, einer **Dreizack-Mistgabel** und einem **umgedrehten
Pentagramm**. `[BELEGT]`

Der Rezensent nennt das Verfahren ausdruecklich eine **„cartoon creep technique"** — die
Hoellenmotive werden bewusst niedlich statt dunkel ausgefuehrt. `[BELEGT]`

Rundennamen: *Guilty As Gin*, *Top-Shelf Trouble*, *Hell's Happy Hour*. Alle drei sind
Wortspiele aus Bar-Vokabular. „Top-Shelf" ist der Barbegriff fuer die teuren Flaschen im oberen
Regal — das ist eine gute Namenslogik fuer eine Bonusleiter, weil sie Rangfolge und Thema in
einem Wort transportiert.

Fuer eigene Titel verwertbar: das Paar-Prinzip verlangt Symbole, die sich sinnvoll halbieren
lassen. Flaschen, Glaeser, Shaker, Cocktails — Bar-Objekte sind fast alle **senkrecht
symmetrisch** und deshalb ideal fuer eine Mittelnaht. Die Themenwahl folgt hier der Mechanik,
nicht umgekehrt.

## Visuell — soweit aus Bildern erkennbar

**Quelle: Reviewtext und Screenshots. Nicht aus dem laufenden Spiel.**

- **Medium** Cartoon, ausdruecklich in der niedlich-gruseligen Richtung statt in der dunklen.
  `[BELEGT]`
- **Palette** ein gruenhaeutiger Teufel ist belegt; die uebrige Palette **unbekannt**.
- **Feldaufbau** die Dreiteilung in Sektionen muss sichtbar sein, sonst ist die Mechanik nicht
  lesbar. **Wie** sie sichtbar gemacht wird, ist **unbekannt** — das ist die zentrale offene
  Frage dieses Titels.
- **Linie, Schattierung, Textur, Licht** **unbekannt**.
- **Rahmen** **unbekannt**.
- **Walzenfeld hell oder dunkel** **unbekannt**.
- **Logo-Behandlung** **unbekannt**.

## QUELLEN

- bigwinboard.com/booze-bash-hacksaw-gaming-slot-review/ — Match-2-Win-Erklaerung, Paytable-
  Struktur, Hit Rate, Einsatzspanne, Kaufpreise, Themenbeschreibung
- `references/games/_catalog/hacksaw.md` Anhang A — Katalogeintrag, Bonusrunden, Multiplikator,
  gameid
- Demo: `https://static-live.hacksawgaming.com/launcher/static-launcher.html?gameid=1783&channel=desktop&language=en&partner=bigwinboard&mode=demo&token=123`

## OFFEN — was nur im laufenden Spiel zu klaeren ist

1. **Wie werden die drei Sektionen sichtbar gemacht?** Das ist die Kernfrage. Moeglichkeiten:
   Trennstege im Walzenfeld, Farbwechsel je Sektion, physische Bauteile im Rahmen, oder nur
   Abstand. Die Antwort ist direkt uebertragbar, falls der Kunde das Modell nachbauen will.
2. **Wie sieht ein halbes Symbol aus?** Konkret: laeuft die Bruchkante gerade senkrecht durch die
   Mitte, oder ist sie thematisiert (abgebrochenes Glas, gerissenes Etikett)? Und wie liest sich
   eine einzelne Haelfte, die kein Paar findet — ist sie erkennbar unvollstaendig oder wirkt sie
   wie ein eigenes Symbol?
3. **Was passiert beim Schliessen eines Paars?** Der Moment, in dem zwei Haelften ein Ganzes
   ergeben, ist der Kernmoment des Spiels. Rasten sie ein, gibt es eine Naht-Animation, blitzt
   die Verbindungsstelle?
4. **Die Bash Bar als Objekt.** Sie taucht in zwei Bonusrunden auf und liefert Symbole nach.
   Wo sitzt sie, ist sie eine Theke, ein Regal, eine Leiste?
5. **Die vier Grosspreise 250× / 500× / 1.000× / 12.500×.** Sind das eigene Symbole mit eigener
   Grafik, oder Sonderwerte auf bestehenden Symbolen? Falls eigene: wie sind sie gestaffelt,
   und wird der 12.500×-Preis sichtbar angekuendigt, bevor er faellt?
6. **Vierzehn Symbolpaare gestalten.** Bei 28 Haelften ist die Lesbarkeit an der Bruchkante
   das Hauptproblem. Wie loest Hacksaw das — ueber Farbe, ueber Silhouette, ueber Symbolgroesse?
7. **Der globale Multiplikator ×2–×20.** Wo wird er angezeigt und wie steigt er?
8. **Ausloeser und Spinzahlen der drei Bonusrunden.** Nur Guilty As Gin ist mit 10 Freispielen
   belegt; die anderen beiden fehlen. Zwei sind kaufbar.
9. **Ob Hell's Happy Hour wirklich nicht kaufbar ist.** Steht im Kaufmenue.
