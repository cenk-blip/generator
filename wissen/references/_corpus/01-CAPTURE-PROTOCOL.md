# Capture protocol — how to record slots so they can actually be measured

Follow this before the next recording session. The existing corpus is usable but flawed in a way
that cost us real precision, and the flaw is a settings problem, not a skill problem.

---

## 0. The one thing that must change

**The existing 23 recordings are variable frame rate.** Every file reports 60 fps in its
container; the real average rate is between **32.4 and 57.4 fps** and it drifts within a single
file. macOS's built-in screen recorder writes VFR — it drops frames when the machine is busy and
does not tell you.

Consequences we are living with:

- Frame counting is invalid on every existing file. All timing must be derived from presentation
  timestamps, which is slower and coarser.
- `tombstone rip part 2.mov` really runs at 32.4 fps, so **nothing shorter than ~31 ms is
  measurable in it**. Multiplier pops, impact frames and hold beats live in exactly that range.
  That data is simply gone.

Recording constant frame rate fixes this completely and costs nothing but disk.

---

## 1. Recorder settings

Use **OBS Studio**, not the OS screen recorder. OBS writes constant frame rate by default once
FPS is set to a common value.

### Video

| Setting | Value | Why |
|---|---|---|
| Settings → Video → Base (Canvas) Resolution | your native display resolution | no scaling artefacts |
| Settings → Video → Output (Scaled) Resolution | **same as Base** | any downscale destroys fine UI text in paytables |
| Settings → Video → Common FPS Values | **60** | matches how slots render; CFR |
| Downscale Filter | irrelevant if base = output | — |

If your monitor runs at 120 Hz or 144 Hz **and** the game visibly renders at that rate, capture
at that rate instead — finer resolution is strictly better. If unsure, 60 is correct and safe.
Never capture below 60.

### Output

| Setting | Value |
|---|---|
| Output Mode | Advanced |
| Recording → Type | Standard |
| Recording Format | **mkv** while recording, then remux to mp4 in OBS (File → Remux Recordings) |
| Encoder | NVENC H.264 if you have an NVIDIA GPU, otherwise x264 |
| Rate Control | **CQP** (NVENC) or **CRF** (x264) |
| CQP / CRF value | **16–18** |
| Keyframe Interval | 1 second (helps seeking during analysis) |
| Preset | Quality / slow — you are not streaming, spend the CPU |
| Profile | high |

mkv rather than mp4 during capture because a crash mid-recording leaves an mkv playable and an
mp4 corrupt. Remuxing afterwards is lossless and takes seconds.

**Do not use "Lossless" quality.** It produces enormous files for no measurable benefit at CRF 16.

### Audio

| Setting | Value | Why |
|---|---|---|
| Sample Rate | **48 kHz** | matches the existing corpus |
| Channels | **Stereo** | many slots pan reel stops across the stereo field; mono destroys that |
| Desktop Audio | **on** | this is the game |
| Mic / Aux | **off** | a single cough ruins onset detection for that clip |
| Tracks | record Desktop Audio on its own track | isolates game audio cleanly |

Audio is not optional. Half of what makes a slot feel expensive is sound, and a muted clip
cannot answer a single audio question.

### Capture source

Prefer **Window Capture** on the browser window, or **Display Capture** if window capture
misbehaves with the browser's GPU rendering. Verify before starting a long session that the
preview is actually updating at full rate — a frozen or stuttering preview means the capture is
broken and you will not notice until analysis.

---

## 2. Naming and folder structure

**One folder per game.** Not per provider. Games get mixed the moment two of them share a
folder, and a mixed corpus produces a contaminated dossier.

```
RECORDINGS/
  hacksaw/
    le-bandit/
      hacksaw__le-bandit__info-paytable__01.mp4
      hacksaw__le-bandit__info-rules__01.mp4
      hacksaw__le-bandit__buy-menu__01.mp4
      hacksaw__le-bandit__base-spins__01.mp4
      hacksaw__le-bandit__anticipation__01.mp4
      hacksaw__le-bandit__feature__01.mp4
      hacksaw__le-bandit__bigwin__01.mp4
  paperclip/
    motor-ways/
      ...
```

Pattern: `<provider>__<game>__<clip-type>__<NN>.mp4`, all lowercase, hyphens inside names,
double underscore between fields. Clip types: `info-paytable`, `info-rules`, `bet-menu`,
`autoplay`, `buy-menu`, `buy-confirm`, `base-spins`, `turbo`, `anticipation`, `feature`,
`bigwin`, `multiplier`, `intro`.

Numbered suffix so multiple takes of the same type never collide.

---

## 3. Shot list — per game

Ordered. If time runs short, the priority column tells you what to keep.

| # | Clip | What to do | Length | Priority |
|---|---|---|---|---|
| 1 | `intro` | Load the game from scratch. Capture the loading bar and the splash/intro screen through to the idle base game. Do not click through it. | ~30 s | **P1** |
| 2 | `info-paytable` | Open the paytable. **Hold each page still for 4+ seconds** before advancing. Visit every page. | 30–90 s | **P1** |
| 3 | `info-rules` | Same for every rules/mechanic explanation page, including animated mechanic diagrams — let each animation loop at least twice. | 30–120 s | **P1** |
| 4 | `buy-menu` | Open the bonus buy menu. Hold so every card, price and label is readable. Scroll if there are more cards than fit. | ~20 s | **P1** |
| 5 | `bet-menu` | Open the bet/stake selector. Capture the full ladder, min and max. | ~15 s | P2 |
| 6 | `base-spins` | 15–20 normal spins at a fixed stake, no interruptions. Do not talk over it, do not move the mouse across the reels. | 2–3 min | **P1** |
| 7 | `turbo` | 10 spins with turbo/quick-spin on. Then 3 spins where you press spin a second time mid-spin to trigger the slam stop. | ~1 min | P2 |
| 8 | `anticipation` | Spin until scatters/feature symbols land and the game teases. Capture several. This is often the hardest to get on demand — take whatever occurs during the base-spin block and cut it out later rather than hunting for it. | as it occurs | **P1** |
| 9 | `buy-confirm` | Buy a feature. Capture the confirmation dialog and the transition into the feature. | ~15 s | **P1** |
| 10 | `feature` | The complete feature, uncut: intro card, every spin, the multiplier behaviour, the outro and the payout. **Buy and record this at least 3 times** — a single feature shows you one sample of a random process and tells you nothing about the distribution. | 1–5 min each | **P1** |
| 11 | `multiplier` | If the game has multiplier collect/upgrade, capture it deliberately and hold on the moment. | as it occurs | **P1** |
| 12 | `bigwin` | Any win large enough to trigger a celebration banner. Let it run to completion — do not tap to skip. | as it occurs | P2 |
| 13 | `autoplay` | Open the autoplay config dialog and hold. | ~15 s | P3 |

**The most valuable single change from last time: more feature repetitions per game.** Three
bought features on one game teaches us more than one feature each on three games, because
variance inside the feature is the thing we cannot see from a single sample.

---

## 4. What ruins a recording

Each of these has already cost us data:

- **Variable frame rate.** Fixed by section 1. Nothing else matters if this is wrong.
- **Muted or missing audio.** Half the analysis becomes impossible.
- **Menus flashed open and closed.** If a paytable page is on screen for under 2 seconds we
  cannot read it. Hold for 4.
- **Cursor parked over the reels or the control bar.** Move it to a corner during spins.
- **Downscaled output.** Paytable text becomes unreadable. Base = Output resolution.
- **Cropping off the control bar.** The bet, balance and win displays are needed for reading
  win sizes in x-bet. Capture the whole game area.
- **Skipping the celebration.** Tapping to dismiss a big win destroys the exact thing we are
  trying to measure.
- **Not recording which RTP variant is running.** Many studios ship 3–5 RTP variants and the
  operator picks one. Capture the info screen where RTP is stated — otherwise every math number
  we derive is anchored to an unknown variant.
- **Demo vs real money.** If you record a demo build, note it in the folder. Demo builds
  occasionally run a different configuration.

---

## 5. Per-game checklist

Tick while recording:

- [ ] OBS at 60 fps CFR, base = output resolution, CRF/CQP 16–18
- [ ] Desktop audio on, mic off, 48 kHz stereo
- [ ] Folder created: `<provider>/<game>/`
- [ ] `intro` — loading + splash captured
- [ ] `info-paytable` — every page, 4 s hold each
- [ ] `info-rules` — every page, animations looped twice
- [ ] **RTP value visible somewhere in the info capture**
- [ ] `buy-menu` — all cards and prices readable
- [ ] `base-spins` — 15–20 clean spins
- [ ] `turbo` — including slam stop
- [ ] `buy-confirm` + `feature` × **3 minimum**
- [ ] `multiplier` if the game has one
- [ ] `bigwin` run to completion, not skipped
- [ ] Files named to the pattern before moving on

---

## 6. Priority if time runs out

Recording nine providers × ten titles at full shot list will not fit one day. When it slips,
cut in this order and cut whole clip types, not corners on P1 clips:

1. Drop `autoplay` (P3) — conventions are well documented already.
2. Drop `bet-menu` (P2) — usually inferable.
3. Drop `turbo` (P2) — but keep it for at least two games per provider.
4. Drop `bigwin` (P2) as a dedicated hunt — take whatever the feature captures produce.
5. **Never cut:** `info-paytable`, `info-rules`, `buy-menu`, `base-spins`, `feature` ×3.

And if a whole game has to go: **cut games that duplicate a mechanic already covered.** Ten
variations of one formula teach almost nothing; ten distinct mechanic families give ten reusable
building blocks. The ranked cut list per provider is being produced in
`02-RECORDING-PLAN.md` — read it before starting.

---

## GAPS

- Whether the browser slot renders above 60 fps on this machine is untested. Worth checking once
  with a 120 fps capture on a single game before committing the whole session to 60.
- No mobile-portrait recordings are planned. Portrait layout and its timing differences remain
  entirely unmeasured, and portrait is the majority platform for real players.
- OBS window capture behaviour with GPU-accelerated browser canvas varies by browser and driver.
  Test on one game and verify the preview updates smoothly before recording nine providers.
