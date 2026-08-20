# Status — 2026-08-08

Handover note. Read this first if you are a fresh session picking this up.

---

## ⛔ CRITICAL — fix before anything else

**`BUY.boost` ships a mode that returns thousands of percent RTP, and it is two taps away.**

Verified by direct simulation against the real `src/math.js`, 20 000 bought features per row:

| | scatter weight | mean bonus | cap hits | mean feature length | hit maxSpins(400) |
|---|---|---|---|---|---|
| Boost **off** | 2 | 100.2× | 0.00% | 15.1 | 0.00% |
| Boost **on** | 6 | **9597.7×** | **95.94%** | **384.4** | **95.94%** |

Buy RTP: **96.37% off → 3076.19% on.** The playbook's independent estimate on the base-game path
is ~101 191%. Both say the same thing.

**Mechanism.** Tripling the scatter weight makes the retrigger process supercritical — each free
spin spawns more than one successor on average, so feature length explodes instead of decaying.
Only `maxSpins: 400` stops it, and that was written as an anti-infinite-loop guard, not an RTP
control.

**Why nobody noticed.** The boost sets the scatter weight inside `src/grid.js:542`
(`setScatterBoost`), not in `src/config.js`. Both `math.js` and `simfast.js` read
`SYMBOLS[].weight` from config, which the boost never touches. **Every measured number in this
repo describes a mode the player can leave with one tap.**

**Reachability.** `ui.js:1297` renders it as the third card in the bonus-buy menu
("BONUS BOOST · 3× scatter chance · Bet ×3 per spin" · ACTIVATE) → `_confirmBoost` →
`main.js:39` → `engine.js:60-65` → `grid.js:542`. Fully wired, no dev flag.

**On-chain exposure.** `onchain.js:47` maps `MODE.BOOST = 1` to a contract slot. If this reaches
BASE, the vault is drained.

**Fix:** remove the boost, or re-tune it so the branching factor `A < 0.80` **and** move it into
`src/math.js` so it is covered by simulation. Then add the criticality gate (playbook R.2 step
1.2) to the build so this class of defect cannot ship again.

Detail: `references/math/00-MATH-PLAYBOOK.md` §R.1 defect 3 and §R.2 phase 1.

---

## Where everything lives

| What | Path | Size |
|---|---|---|
| The skill (this) | `C:\Users\noski\Desktop\SLOT SKILL` | 46 files, ~2.1 MB |
| Live as a personal skill via junction | `C:\Users\noski\.claude\skills\slot-forge` | loads in every chat |
| Reference video corpus | `C:\Users\noski\Desktop\SLOT REF CORPUS` | 30 files, 7.7 GB |
| The game being surpassed | `C:\Users\noski\Desktop\SLOT 1` | Chain Games, 5×5 ways, Pixi v7 |
| Backups (chats + app data) | `C:\Users\noski\Desktop\CLAUDE BACKUP 2026-08-08` | 3.4 GB total |

## Environment problem — RESOLVED 2026-08-08 01:47

Between roughly 23:40 and 01:47 the Claude desktop app was killed every ~13 minutes. It was not
a crash: Windows `AppXSvc` was stuck in a **package repair loop**, repeatedly running a
`Register` (repair) operation on the Claude MSIX package, failing the integrity check
(AppXDeploymentServer errors 8107, 8104, 404, 401, 419) and terminating `claude.exe` in the
process. Visible as `connection ended: failed to read length: EOF` in
`C:\ProgramData\Claude\Logs\cowork-service.log`.

**Fix: installing over the top from claude.ai/download.** The installer ran `Remove` (which
correctly failed on `PreserveApplicationData`, so nothing was lost) then `Add`, which re-laid the
package files cleanly. The repair loop stopped immediately. Verified by a workflow subsequently
running **19.4 minutes uninterrupted** where the loop had previously killed everything at 13.

A reboot alone was not enough — it bought exactly one clean cycle (~16 min) and the loop
returned.

Two false leads, recorded so they are not chased again:
- `SignatureKind: Developer` is **normal** for Claude on Windows (distributed outside the
  Microsoft Store). It is not evidence of corruption.
- The TPM error in the System log around the same time was coincidental, not causal.

The second blocker that night was a **monthly spend limit**, which surfaced as six agents failing
with "You've hit your monthly spend limit" — unrelated to the app, and not a crash.

### Crash-resilience rules — keep these regardless

They cost nothing and they saved this project. Two rules that demonstrably worked:

1. **Write early, then improve.** Agents that research for 20 minutes and write at the end lose
   everything. Agents told to write a skeleton within 3 minutes and then Edit it section by
   section produced durable output through four kills.
2. **Read your own file first and continue it.** Makes every restart cumulative rather than a
   reset. Provider dossiers grew 1.6 KB → 10.5 KB → 23.9 KB across interrupted runs this way.

Doing work directly (own tool calls, no agents) is the most reliable option — each Write lands
in seconds.

## Done

- `SKILL.md` — golden timing table, volatility recipe, build order, feel checklist, routing
- `references/_audit/` — 5 docs: our code/timings, audio, math, the owner diagnosis, simulator drift
- `references/feel/` — 6 docs: spin timing, anticipation, win presentation, sound, animation tech, multiplier feedback
- `references/mechanics/` — 5 docs: Nolimit, Hacksaw, Pragmatic, other studios, mechanic taxonomy
- `references/math/` — 3 docs: volatility & distribution shaping, benchmark table, bonus buy
- `references/platform/` — 3 docs: Stake Engine math SDK, web SDK, RGS/provably-fair/web3
- `references/ux/` — production pipeline
- `references/_corpus/` — recordings index, capture protocol, 10 frame-measurement docs
- `references/providers/` — 9 provider dossiers, partial but usable

## Measured facts about our game (do not re-derive)

From 50M-spin `simfast.js` runs and a purpose-built histogram against the real `src/math.js`:

| Metric | Value |
|---|---|
| RTP | 95.95% @ 50M spins (converged) |
| Base / feature RTP split | 22.65% / 73.30% |
| Hit rate | **80.03%** |
| Avg win per hit | 1.19× overall, **0.28× base-only** |
| SD per spin | 17.73× (CV 18.6) |
| Feature trigger | 1 in 141 |
| Max observed, 50M spins | **7702×** — the 10 000× cap was hit **0 times** |
| P(win ≥ 1000×) | 1 in 20 080 spins |
| Mean bonus payout | 99.55× · median 47.12× |
| Bonus p99 / p99.9 / p99.99 | 823× / 1971× / 3713× |
| P(bonus ≥ 1000×) | 1 in 157 bonuses |
| Buy RTP @ 104× cost | 95.72% |

Base-game bucket distribution: 19.97% dead, **75.19% of all spins land in 0–1×** carrying only
13.95% of RTP. The 100–500× bucket is 0.17% of spins and 35.97% of RTP.

**That 75% band is the defect.** Three quarters of all spins pay something under the stake.

## Open

- `references/ux/01-screens-ui-conventions-and-compliance.md` — never written
- `references/00-INDEX.md` and `00-GAPS-AND-NEXT-RESEARCH.md` — never written
- 4 frame measurements missing: the Pragmatic titles (dog house, big bass splash, wild storm, savage santa)
- Cross-game timing synthesis — would fill the `[EXT]` column in the golden timing table
- All 14 clone dossiers (`references/games/`) — never started, no cache
- `references/_corpus/02-RECORDING-PLAN.md` — the ranked capture list for the next session
- Provider dossiers are partial; Hyper Play and Push Gaming are thinnest

Workflow scripts to resume are under
`C:\Users\noski\.claude\projects\C--Users-noski-Desktop-SLOT-SKILL\<session>\workflows\scripts\`.
Run IDs: knowledge base `wf_d58e09ea-cc1`, frame analysis `wf_a5aa55ce-6b2`, clone dossiers
`wf_441d1aa0-f38`, providers `wf_e576c5e3-447`.

## Next recording session

The owner records ~10 titles each from: Pragmatic, Hacksaw, Valkyrie, Titan Gaming, Push Gaming,
Colorful Play, Massive Studios, Paperclip Gaming, Hyper Play.

**`references/_corpus/01-CAPTURE-PROTOCOL.md` must be read before recording.** Headline: use OBS
at 60 fps CFR, not the macOS recorder — the existing corpus is variable frame rate (32–57 fps
real against a 60 fps container), which makes frame counting invalid on every file.
