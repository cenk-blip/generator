# Reference recording corpus — index and measurement method

Real gameplay recordings of commercial modern slots, owned locally. This is the **primary
source** for every `[EXT]` timing value in the Golden Timing Table. Web research gives us
mechanics and math; only these recordings give us *frame-accurate feel*.

**Location:** `C:\Users\noski\Desktop\SLOT REF CORPUS\`
**Origin:** extracted from `Downloads\ways.zip` (5 245 MB) and `Downloads\pay lines.zip` (2 664 MB).
They were never unpacked, which is why earlier filesystem scans never found them.

---

## A. Ways / cluster corpus — `ways.zip`

| File | MB | Studio (per filename) | Notes |
|---|---|---|---|
| `mental no limit.mp4` | 37.9 | Nolimit City | part 1 of 4 |
| `mental no limit part 2.mp4` | 542.4 | Nolimit City | longest Mental segment |
| `mental no limit part 3.mp4` | 49.5 | Nolimit City | |
| `mental no limit part 4.mp4` | 75.1 | Nolimit City | |
| `san quentin part 2.mp4` | 237.5 | Nolimit City | part 1 absent |
| `punk rocker no limit.mp4` | 479.7 | Nolimit City | |
| `blood & shadow 2 no limit.mp4` | 114.2 | Nolimit City | |
| `blood & shadow 2 no limit part 1.mp4` | 492.7 | Nolimit City | |
| `bushido no limit part 1.mov` | 180.9 | Nolimit City | |
| `bushido no limit part 2.mov` | 170.3 | Nolimit City | |
| `tombstone rip part 1.mov` | 73.0 | Nolimit City | |
| `tombstone rip part 2.mov` | 913.0 | Nolimit City | largest single file in corpus |
| `True Grit Redemption 2.mov` | 548.4 | Nolimit City | |
| `Hazakura Ways relax gaming.mp4` | 414.4 | Relax Gaming (labelled) | |
| `motor ways paperclip.mp4` | 212.3 | **Paperclip Gaming** | studio confirmed real by this file |
| `motor ways paperclip part 2.mp4` | 182.9 | Paperclip Gaming | |
| `graffiti ways.mov` | 520.7 | unlabelled | studio to identify |

### Filename convention — the provider is in the name

The owner's filenames follow `<game title> <provider>`, which resolves most attributions:
`mental **no limit**` → Nolimit City · `motor ways **paperclip**` → Paperclip Gaming ·
`Hazakura Ways **relax gaming**` → Relax Gaming · `savage santa **colorful play**` →
**Colorful Play** (a studio, not a play mode — this was initially misread as unlabelled).

That leaves only `graffiti ways.mov` and `wild storm .mov` without a provider in the filename.
Both are likely to come from the studio set the owner is recording next — Pragmatic, Hacksaw,
Valkyrie, Titan Gaming, Push Gaming, Colorful Play, Massive Studios, Paperclip Gaming,
Hyper Play — so check those catalogues first when identifying them from the on-screen UI.

Studio attribution above comes from the **filenames**, not from verification. Game metadata
(RTP, max win, grid, mechanic set, hit frequency) is being filled independently in
`references/mechanics/01-nolimit-city.md` and `04-other-modern-studios...md`; cross-check the
two before trusting either.

## B. Payline corpus — `pay lines.zip`

| File | MB | Studio (per filename) |
|---|---|---|
| `the dog house.mov` | 728.3 | Pragmatic Play |
| `big bass splash.mov` | 603.5 | Pragmatic Play / Reel Kingdom |
| `wild storm/wild storm .mov` | 655.9 | unlabelled |
| `wild storm/Bildschirmaufnahme ...02.23.26.mov` | 216.7 | same session |
| `wild storm/Bildschirmaufnahme ...02.24.40.mov` | 214.4 | same session |
| `savage santa colorful play.mov` | 236.7 | **Colorful Play** |

Plus 7 stills in `pay lines/wild storm/` — useful for paytable/UI layout reading.

## C. Own-production reference (not competitor material)

Kept separate — these are the owner's own generated assets and show what *we* produce, not
what we are targeting. Do not source `[EXT]` values from them.

- `Downloads\landing.zip` — 6 symbol landing animations
- `Downloads\connection.zip` — 5 symbol win/connection animations
- `Downloads\3 scatter intro.zip`, `4 scatter intro.zip` — feature intro sequences
- `Downloads\Download 2026-07-31T...zip` — 9 sushi-theme connection animations
- `Downloads\multi.zip` — 500 multiplier badge PNGs, x2 through x500
- `Downloads\multis x2-x500.zip`, `multis_2x_500x_farbig.zip` — coloured variants
- `Videos\Bildschirmaufzeichnungen\` — 38 recordings of our own builds, 30 fps, mixed
  resolutions, 0.4–650 s

The 500-strong multiplier badge set is worth noting: the art for a proper multiplier value
ladder **already exists**. What is missing is the animation timing to use it — see
`references/feel/06-multiplier-symbol-and-feature-feedback.md`.

---

## Measurement method

`ffmpeg` and `ffprobe` are installed at:
`C:\Users\noski\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-8.1-full_build\bin\`

### Step 0 — THE CORPUS IS VARIABLE FRAME RATE. Never count frames.

Measured across all 23 files `[MEASURED]`:

| Property | Value |
|---|---|
| Resolution | 2114×1178, uniform across every file |
| Video codec | h264 |
| Container frame rate (`r_frame_rate`) | 60/1 on every file |
| **Actual average frame rate** | **32.4 – 57.4 fps, varying per file and within a file** |
| Audio | AAC, 48 000 Hz, 2 ch — present on every file |
| Total runtime | ≈ 41 min across 23 clips (0.2 – 4.5 min each) |

Per-file `avg_frame_rate`: dog house 57.2 · big bass splash 57.4 · savage santa 57.3 ·
wild storm 57.1 · motor ways 57.4 · graffiti ways 57.2 · mental pt1 56.6 · punk rocker 56.1 ·
blood & shadow pt1 56.1 · true grit 56.0 · hazakura 55.6 · bushido pt1 52.7 ·
san quentin pt2 49.4 · mental pt4 44.6 · tombstone pt1 43.7 · mental pt2 42.0 ·
mental pt3 37.9 · **tombstone pt2 32.4**

These are macOS screen captures (`Bildschirmaufnahme … um …`), which write VFR. The container
claims 60 fps and lies.

**Consequence: counting extracted frames and multiplying by 1/60 produces wrong numbers on
every single file, by up to 45%.** Timing must come from presentation timestamps.

Get per-frame timestamps:

```bash
ffprobe -v quiet -select_streams v -show_entries frame=pts_time,pict_type -of csv "<file>"
```

Or extract frames named by their timestamp so the filename *is* the measurement:

```bash
ffmpeg -i "<file>" -vf "select='between(t,START,END)'" -vsync 0 -frame_pts 1 f_%d.png
```

Alternative when a tool genuinely needs constant rate — normalise first, then frames are safe
to count because duplicates fill the gaps:

```bash
ffmpeg -i "<file>" -vsync cfr -r 60 -c:v libx264 -crf 16 "<file>_cfr60.mp4"
```

Normalising costs disk but removes the whole class of error. Prefer it for any file that will
be measured more than once. Note that normalising cannot *create* detail that was never
captured — on `tombstone rip part 2.mov` at 32.4 fps real, the finest resolvable interval is
~31 ms, so sub-30 ms timings from that file are not measurable and must be marked as such.

### Step 1 — locate events with a contact sheet

```bash
ffmpeg -i "<file>" -vf "fps=1/2,scale=320:-1,tile=6x5" -frames:v 1 sheet_%03d.png
```

One frame every 2 s, tiled 6×5 = 60 s of session per sheet. Read the sheets to find spin
starts, anticipation moments, feature triggers and big wins, then note their timestamps.

### Step 2 — measure a located event frame by frame

```bash
ffmpeg -ss <start> -to <end> -i "<file>" -vf "fps=<true_fps>" -start_number 0 frame_%04d.png
```

Then count frames between the state changes and convert: `ms = frames × 1000 / true_fps`.

### What to measure, per event

| Event | Start frame = | End frame = | Yields |
|---|---|---|---|
| Spin latency | button visually depresses | first reel pixel moves | press→motion ms |
| Reel stop stagger | reel *n* settles | reel *n+1* settles | per-reel stagger ms |
| Stop overshoot | symbol passes final position | symbol comes to rest | overshoot amplitude + settle ms |
| Anticipation | anticipated reel begins slowing | that reel settles | slow factor, hold ms |
| Symbol land | symbol contacts final cell | squash/stretch resolves | landing animation ms |
| Win reveal | first winning symbol lights | last one lights | per-connection ms, chain gap |
| Counter roll-up | counter leaves 0 | counter reaches final | duration + curve shape |
| Tier upgrade | banner shows tier *n* | banner shows tier *n+1* | mid-count upgrade timing |
| Multiplier pop | multiplier appears | scale returns to rest | punch factor, punch ms |
| Feature trigger | last scatter settles | transition begins | freeze/silence beat ms |
| Feature intro | intro card enters | intro card exits | hold ms |

Roll-up curve shape: sample the displayed number every 5 frames and fit — do not assume
linear. The acceleration profile is a large part of why a roll-up feels good.

### Step 3 — audio timing

```bash
ffmpeg -i "<file>" -vn -acodec pcm_s16le -ar 48000 audio.wav
ffprobe -f lavfi -i "amovie=audio.wav,astats=metadata=1:reset=1" -show_entries frame_tags=lavfi.astats.Overall.RMS_level -of csv
```

Onset times give the audio/visual sync offset per event, the reel-stop pitch ladder interval,
and the duck depth under wins. Confirm sound-to-visual alignment: a cue that leads the visual
by 2–3 frames reads as tight; one that lags reads as broken.

### Recording every result

Every measurement goes into the relevant `references/feel/*.md` tagged `[EXT]` with the source
file and timestamp, e.g. `[EXT: tombstone rip part 2.mov @ 04:12.3]`. A number without a
traceable source is treated as `[ESTIMATE]` regardless of how confident it looked.

---

## GAPS

- Extraction of the two archives was in progress when this index was written; per-file
  duration, resolution and true frame rate are not yet recorded. Fill the tables above once
  `ffprobe` has run across the corpus.
- `graffiti ways.mov`, `wild storm`, `savage santa` have no studio attribution — identify from
  the in-video UI and paytable.
- `san quentin` part 1 is missing from the archive.
- No corpus coverage yet for: cluster-pays, Megaways, hold-and-win, or tumble/cascade titles
  beyond the Pragmatic payline set. Those mechanic families cannot be frame-measured until
  recordings exist.
- No mobile-portrait recordings — the portrait layout and its timing differences are
  unmeasured.
