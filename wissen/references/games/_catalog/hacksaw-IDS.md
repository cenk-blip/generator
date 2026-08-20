# Hacksaw — vollständiger Spielkatalog mit Launcher-IDs

Direkt aus der Auslieferungsinfrastruktur gezogen, nicht aus Reviews. **159 Titel**, IDs von
1001 bis 1446, Stand 2026-08-14.

## Wie es ermittelt wurde

Der Launcher lädt pro Spiel `https://static-live.hacksawgaming.com/<gameid>/version.json`.
Antwortet der Pfad mit 200, existiert das Spiel; 403 heißt, es gibt die ID nicht. Der Name
steht im `<title>` von `/<gameid>/<version>/index.html`.

```js
// im Browser auf static-live.hacksawgaming.com ausführen
(async()=>{const res={};const ids=[];for(let i=1000;i<=1450;i++)ids.push(i);
await Promise.all(ids.map(async id=>{try{
  const v=await fetch('/'+id+'/version.json'); if(!v.ok)return;
  const ver=(await v.json()).version;
  const h=await (await fetch('/'+id+'/'+ver+'/index.html')).text();
  const m=h.match(/<title>([^<]*)<\/title>/i);
  (res[m[1].trim()] ||= []).push(id);
}catch(e){}})); return res;})()
```

**Spielen:**
```
https://static-live.hacksawgaming.com/launcher/static-launcher.html?gameid=<ID>&channel=desktop&language=en&partner=bigwinboard&mode=demo&token=<beliebig>
```
`token` frei wählbar; ein neuer Wert gibt eine frische Sitzung mit 5000 Demo-Guthaben.

**IDs kommen in Blöcken von vier bis sechs** mit identischer Versionsnummer. Das sind
RTP-Varianten desselben Titels. Unten steht jeweils die niedrigste ID des Blocks.

---

## A. Moderne Slots — neuester Block (IDs 1280–1446)

Das ist die Prioritätsliste. Absteigend nach ID, also grob neueste zuerst.

| ID | Titel | ID | Titel |
|---|---|---|---|
| 1442 | Dawn of Kings | 1360 | Dragon's Domain |
| 1438 | Klowns | 1356 | Benny The Beer |
| 1434 | Cursed Crypt | 1352 | **Chaos Crew 2** |
| 1430 | Dorks of the Deep | 1348 | Densho |
| 1426 | Beam Boys | 1344 | Eye of the Panda |
| 1422 | Bouncy Bombs | 1340 | Vending Machine |
| 1414 | Merlin's Alchemy | 1309 | **Le Bandit** |
| 1412 | Blademaster | 1305 | Mighty Masks |
| 1408 | Fist Of Destruction | 1301 | Sleepy Grandpa |
| 1404 | Rusty & Curly | 1290 | Commander of Tridents |
| 1400 | 2 Wild 2 Die | 1287 | **RIP City** |
| 1392 | Dark Summoning | 1280 | Beast Below |
| 1378 | **Dork Unit** | | |
| 1376 | Mafia Clash | | |
| 1372 | Feel The Beat | | |
| 1368 | Fireborn | | |
| 1364 | Immortal Desire | | |

**Fett = vom Kunden ausdrücklich genannt.**

## B. Ältere Slots (IDs 1010–1279)

| ID | Titel | ID | Titel | ID | Titel |
|---|---|---|---|---|---|
| 1275 | Mayan Stackways™ | 1160 | Gladiator Legends | 1068 | Forest Fortune |
| 1271 | Fear The Dark | 1154 | Boxes | 1067 | Wanted Dead or a Wild |
| 1267 | Ronin Stackways™ | 1144 | Double Rainbow | 1066 | Aztec Twist |
| 1263 | Cursed Seas | 1140 | Harvest Wilds | 1065 | Cash Pool |
| 1259 | Keep 'em Cool | 1135 | The Bowery Boys | 1064 | Go Panda |
| 1255 | Lord Venom | 1131 | Warrior Ways | 1063 | Rat Riches |
| 1251 | Bloodthirst | 1127 | King Carrot | 1062 | Crazy Donuts |
| 1247 | Magic Piggy | 1117 | Joker Bombs | 1061 | Balloons |
| 1243 | **Stormforged** | 1102 | Rocket Reels | 1060 | Shave The Sheep |
| 1237 | Temple of Torment | 1099 | Cash Quest | 1059 | **Chaos Crew** |
| 1233 | **RIP City** (Variante) | 1096 | Tasty Treats | 1058 | The Respinners |
| 1229 | Fred's Food Truck | 1093 | Xpander | 1055 | Cash Compass |
| 1225 | Frank's Farm | 1091 | Hop'n'Pop | 1054 | The Bomb |
| 1221 | Gronk's Gems | 1089 | The Big One | 1053 | Koi Cash |
| 1217 | Pug Life | 1087 | **Toshi Video Club** | 1052 | Gold Coins |
| 1213 | Book of Time | 1084 | Stack'em | 1050 | Break The Ice |
| 1209 | Rotten | 1083 | Outlaws Inc. | 1049 | Miami Multiplier |
| 1205 | Break Bones | 1082 | Eggstra Cash | 1043 | Om Nom |
| 1201 | Alpha Eagle | 1081 | Frutz | 1042 | Stick'em |
| 1197 | Fruit Duel | 1075 | Born Wild | 1039 | Haunted Circus |
| 1193 | Undead Fortune | 1072 | Love Is All You Need | 1023 | Lucky Shot |
| 1181 | Time Spinners | 1071 | Mystery Motel | 1022 | Diamond Rush |
| 1176 | Buffalo Stack'n'Sync | 1070 | Let It Snow | 1021 | Ruby Rush |
| 1172 | Dork Unit | 1069 | Cubes 2 | 1020 | Gold Rush |
| 1168 | Itero | | | 1010 | King Treasure |
| 1164 | **Hand of Anubis** | | | | |

## C. Keine Slots — übersprungen

Rubbellose und Instant-Spiele, für unsere Analyse ohne Wert:
SCRATCH! Bronze/Silver/Gold/Platinum · Scratchy / Big / Mini · Happy Scratch · Lucky Scratch ·
Cash Scratch · Frogs Scratch · Football Scratch · Chaos Crew Scratch · Stack'em Scratch ·
Snow Scratcher · Spooky Scary Scratchy · Summer Scratch · Tiger Scratch · The Perfect Scratch ·
Scratch a Million · Scratch'em · Express 100/200 · Lucky Number x8/x12/x16/x20 ·
My Lucky Number · Double Salary 1 Year · Cash Vault I/II · Dream Car Speed/Suv/Urban ·
Prince/Queen/King Treasure · Cut The Grass · Shave The Beard · It's Bananas

Hacksaw-Originals, andere Gattung: Plinko (1294) · Mines (1121) · Hi-Lo (1328) ·
Wheel (1321) · Twenty-One (1416) · Baccarat (1446) · Lines (1334) · Colors (1386) ·
Blocks (1380) · Coins (1148) · Cubes (1048) · Drop'em (1289) · Xmas Drop (1396) ·
Stack'em (1283)

---

## Arbeitsreihenfolge für die Live-Analyse

1. Die vom Kunden genannten: Le Bandit 1309 · RIP City 1287 · Chaos Crew 2 1352 ·
   Dork Unit 1378 · Stormforged 1243 · Hand of Anubis 1164 · Toshi Video Club 1087
2. Danach der neueste Block absteigend ab 1442
3. Danach die älteren Slots, soweit Zeit bleibt

## Weitere nutzbare Pfade

Die Info-Grafiken jedes Spiels liegen offen und verraten den Symbolaufbau, ohne zu spielen:
```
/<id>/<version>/gameinfoassets/low_1.png … low_5.png
/<id>/<version>/gameinfoassets/high_1.png … high_5.png
/<id>/<version>/gameinfoassets/wild.png
/<id>/<version>/gameinfoassets/feature_buy_<name>.png
```
Die Benennung bestätigt die Struktur aus Wanted: **fünf niedrige, fünf hohe Symbole**.
