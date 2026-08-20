# slot-forge auf einem weiteren PC einrichten

## 1. Entpacken

Das Zip irgendwohin entpacken, zum Beispiel nach:

```
C:\Users\<DEIN-NAME>\Desktop\SLOT SKILL
```

Der Ort ist frei wählbar — wichtig ist nur, dass der Ordner `SKILL.md` und `references/`
direkt enthält.

## 2. Als Skill registrieren

Claude Code sucht persönliche Skills unter `%USERPROFILE%\.claude\skills\`.
Zwei Wege, beide funktionieren:

**Variante A — Verzeichnis-Junction (empfohlen).**
Der Ordner bleibt auf dem Desktop, Änderungen wirken sofort im Skill, kein Kopierschritt.
In einer Eingabeaufforderung **als Administrator**:

```
mklink /J "%USERPROFILE%\.claude\skills\slot-forge" "C:\Users\<DEIN-NAME>\Desktop\SLOT SKILL"
```

**Variante B — einfach hineinkopieren.**
Den entpackten Ordner nach `%USERPROFILE%\.claude\skills\slot-forge` kopieren. Simpler,
aber Änderungen musst du dann dort machen.

## 3. Prüfen

Claude Code neu starten und `/slot-forge` tippen. Erscheint der Skill in der Liste, passt es.

## 4. Was drin ist

| Ordner | Inhalt |
|---|---|
| `SKILL.md` | der Skill selbst |
| `references/games/` | die Live-Dossiers der analysierten Spiele, inklusive Wanted mit allen Messungen |
| `references/art/`, `feel/`, `math/`, `mechanics/`, `platform/`, `ux/` | die thematischen Wissensteile |
| `references/_BATCH-PROZESS.md` | der Vier-Phasen-Ablauf und alle erarbeiteten Regeln |
| `references/_BATCH-01-BOXING.md` | der laufende Boxing-Batch |
| `references/_UEBERGABE-GENERATOR.md` | der fertige Bauauftrag für HAYMAKER |

## 5. Was NICHT im schlanken Paket ist

- **`references/_boxing/`** — die generierten Bild- und Videoassets (rund 860 MB).
  Die stecken im großen Paket. Für Analyse und Weiterentwicklung brauchst du sie nicht.
- **Der Videokorpus** unter `Desktop\SLOT REF CORPUS\` (~7,7 GB, 23 Aufnahmen echter Spiele).
  Der ist nicht Teil des Skills und muss separat kopiert werden, falls du auf dem anderen
  Rechner daraus messen willst.
- **Die Referenz-Implementierung** unter `Desktop\SLOT 1`.

## 6. Was der Skill auf dem neuen Rechner braucht

- **ffmpeg und ffprobe im PATH** — fast alle Messungen laufen darüber
- **Higgsfield-MCP**, falls du dort auch generieren willst
- Für Live-Analysen an Spielen: den Browser der Claude-Oberfläche, sonst nichts

Hacksaw-Staging-Zugang, der das Tageslimit umgeht — steht auch im Live-Protokoll:

```
https://static-stg.hacksawgaming.com/launcher/static-launcher.html?gameid=<ID>&channel=desktop&language=en&partner=stg&mode=demo&token=<beliebig>
```
