# Symbol art direction — why our symbols read as cheap

Diagnosis of the owner's complaint: *"irgendwas optisch an Farbe oder so fehlt — obwohl der Slot da
ist, passt optisch irgendwas nicht."*

**The answer is not colour.** It is outline, grounding and material. Colour and saturation are fine.

Tags: `[MEASURED]` numeric, reproducible · `[OBSERVED]` read off a reference frame, not measured ·
`[RETRACTED]` an earlier claim withdrawn, kept so it is not made again.

---

## 1. The one hard measurement — outline darkness

Method: crop a square region containing one complete symbol, convert to `yuv444p`, run ffmpeg
`signalstats`, read `YMIN`. Limited-range luma, floor 16.

| Source | Symbol | YMIN |
|---|---|---|
| Sugar Rush 1000 (Pragmatic) | green star | **39** |
| Sugar Rush 1000 | red bear | **38** |
| Sugar Rush 1000 | orange heart | **40** |
| Sugar Rush 1000 | pink worm | **42** |
| **Fruit Stacks (ours)** | gold star | **16** |
| **Fruit Stacks** | heart | **16** |
| **Fruit Stacks** | orange | **16** |

`[MEASURED]`

**Pragmatic symbols contain no pixel darker than ~38. Ours bottom out at the absolute floor, every
time.** The crop background cannot explain it: the dark pad used for our crops sits at roughly
Y=36, so the 16 comes from inside the artwork — the contour stroke.

Reproduce:

```bash
ffmpeg -i <symbol>.png -vf "format=yuv444p,signalstats,metadata=print" -f null -
```

### The rule

> **A symbol's darkest pixel must not fall below ~Y=38 (≈15% luma).** Contours are dark *relative*
> to the body, never black. Pure-black strokes are the single loudest "sticker" tell.

---

## 2. What Pragmatic actually does, from the frames `[OBSERVED]`

Read off `sugar-rush-1000_aufnahme_basegame.mov` @ 60 s and
`gates-of-olympus-1000_aufnahme_basegame.mov` @ 95 s.

| | Pragmatic | Ours |
|---|---|---|
| Contour stroke | **none at all** — shape reads from value and hue against the board | thick dark stroke, plus a second inner rim on some symbols |
| Specular | **one large physical highlight per object**, same direction on every symbol | decorative sparkle stars scattered over the surface |
| Grounding | **soft drop shadow, offset down-right**, so the symbol sits on the reel | none — symbols float |
| Material | translucent, light passes through the body, internal gradient | opaque flat fill with cel shading |
| Board value | **light** — blue-to-pink gradient; the symbols are *darker* than the board | dark board assumed |

That last row is worth stopping on. The intuition is "dark board, bright symbols". Sugar Rush does
the opposite: a light pastel board with saturated symbols reading darker than it. Contrast is
carried by hue and saturation, not by value alone.

### The rules

> Symbols separate from the board by **material and value**, not by a drawn line.
> Every symbol gets **one** specular, from **one** light direction, consistent across the whole set.
> Every symbol gets a **soft drop shadow**. Without it nothing sits in the scene.
> The board is allowed to be light. Decide value direction deliberately rather than by default.

---

## 3. Retracted claims

`[RETRACTED]` **"Our symbols are over-saturated."** First pass measured SATAVG 37–48 for ours
against 23–35 for Winna Trillion and concluded we were too hot. Two problems: Winna is a small
studio and the wrong benchmark — the owner said so and he is right — and the crops had different
backgrounds, which contaminates a saturation average. Measured against Sugar Rush, Pragmatic runs
SATAVG 32–55, i.e. *higher* than ours in places. **Saturation is not the problem.**

`[RETRACTED]` **"Ours are cartoon, theirs are 3D-rendered."** Winna Trillion also uses outlined,
stylised symbols and is a shipped commercial game. Outline-versus-3D is not the axis. The axis is
**stroke darkness, grounding and specular discipline**, which are independent of illustration style.

`[RETRACTED]` **The YAVG comparison** (Pragmatic 161–182 vs ours 62–88). The Pragmatic crops include
a light board background; ours sit on a dark pad. That gap is mostly my crop choice, not the art.

Recording these matters: all three were plausible, and two of them were wrong in a way that would
have sent a redesign in the wrong direction.

---

## 4. What to change, in order of effect

1. **Lift the contour.** No pixel below Y≈38. Recolour the stroke to a dark, saturated version of
   the body hue rather than a neutral black — a red cherry gets a deep crimson edge, not a black one.
2. **Add a drop shadow to every symbol.** Soft, offset down-right, consistent across the set.
   Cheapest single change with the largest effect, and it can be done in the renderer without
   touching the art.
3. **Unify the speculars.** One highlight per symbol, one light direction for the whole set.
   Delete the scattered sparkle stars, or move them to a win state where they are an *effect*
   rather than part of the symbol.
4. **Decide the board's value direction deliberately.** Light board with darker symbols, or dark
   board with brighter ones. Either works; drifting between them does not.

Items 1–3 are art edits. Item 2 alone can ship as a renderer change today.

## BUILD PARAMETERS

```json
{
  "symbolArt": {
    "minLumaY": 38,
    "minLumaNote": "limited-range luma floor is 16; no symbol pixel may reach it",
    "contourColour": "dark saturated variant of the body hue, never neutral black",
    "specularsPerSymbol": 1,
    "specularDirection": "single, consistent across the whole symbol set",
    "dropShadow": { "required": true, "direction": "down-right", "softness": "soft" },
    "decorativeSparkles": "not part of the symbol; win-state effect only"
  },
  "measuredReference": {
    "source": "Sugar Rush 1000, Pragmatic Play",
    "yminBySymbol": { "greenStar": 39, "redBear": 38, "orangeHeart": 40, "pinkWorm": 42 },
    "satavgRange": [31.98, 54.94],
    "boardValue": "light — pastel blue-to-pink gradient, symbols darker than board"
  },
  "ours": { "yminBySymbol": { "goldStar": 16, "heart": 16, "orange": 16 } }
}
```

## GAPS

- **No frame of our own rendered Fruit Stacks build exists.** Everything above compares our raw
  symbol PNGs against a composed commercial frame. The composed look also depends on background,
  frame, vignette, lighting and how symbols sit on the board — none of which has been compared.
  A screenshot of the running build would settle whether the symbols are the whole problem or only
  part of it. **This is the single most important missing piece.**
- Drop-shadow parameters are `[OBSERVED]`, not measured. Offset, blur radius and opacity should be
  measured from a Pragmatic frame at known scale.
- Only Sugar Rush was measured for YMIN. Extending to Gates, Sweet Bonanza and Starlight Princess
  would confirm ~38 as a house convention rather than one game's choice.
- The board-value observation rests on two games. Gates uses a dark board, Sugar Rush a light one —
  so it is a per-title choice, and the "light board" claim should not be generalised without more
  samples.
