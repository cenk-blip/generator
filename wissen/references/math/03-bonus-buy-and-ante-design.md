# Bonus Buy & Ante Bet Design — Pricing, Tiering, Math, UX, Regulatory

Scope: 2021+ online video slots only. Every number carries a confidence tag.
`[MEASURED]` = read off a spec/SDK/official game page/published RTP table · `[OBSERVED]` = from review sites that report tested/quoted in-game figures · `[DERIVED]` = computed here from tagged inputs · `[ESTIMATE]` = informed guess, not fact.

---

## 1. The fair-price identity

### 1.1 Core equation

```
P  =  E_feature / RTP_buy
```

`P` = buy price in x-bet · `E_feature` = expected payout of the purchased feature in x-bet · `RTP_buy` = target RTP of the buy bet mode.

Confirmed as the industry framing: *"To calculate bonus buy cost, divide the average bonus value by target RTP. If the average bonus is 50x wager and target RTP is 90%, then 50/0.90 = 55.55x wager."* [1] `[MEASURED]`

### 1.2 The build form of the identity

Rewrite `E_feature` in terms of things a designer actually chooses. Let

- `N` = spins per natural feature trigger (the "1 in N")
- `F` = the feature's contribution to base-mode RTP, in RTP percentage points
- `f  = F / RTP_base` = the **feature share of RTP**

Then `E_feature = F · N = f · RTP_base · N`, so:

```
P  =  f · RTP_base · N / RTP_buy      ≈   f · N          (when RTP_buy ≈ RTP_base)
```

**`P ≈ f × N`.** `[DERIVED]`

This is the single most useful line in this document. The buy price is not a free parameter — it is forced the moment you pick your trigger rate and your base/feature RTP split.

| Want this buy price | at this trigger rate | ⇒ feature must carry this share of RTP `f` | Source of pairing |
|---|---|---|---|
| 100x | 1 in 200 | 50.0% | `[DERIVED]` |
| 100x | 1 in 300 | 33.3% | `[DERIVED]` |
| 100x | 1 in 400 | 25.0% | `[DERIVED]` |
| 100x | 1 in 450 | 22.2% | `[DERIVED]` |
| 60x | 1 in 231 | 26.0% | `[DERIVED]`, Fire in the Hole 3 |
| 500x | 1 in 200 | 250% → impossible; must be a *super* tier, not the natural feature | `[DERIVED]` |

### 1.3 Back-solving `f` from published numbers

`f = P · RTP_buy / (RTP_base · N)`. All inputs below are `[MEASURED]`/`[OBSERVED]`; `f` and `B` (base-game-only RTP) are `[DERIVED]`.

| Game (provider, yr) | RTP_base | 1 in N | Buy P | RTP_buy | E_feature (x) | F (pp) | **f** | B = base-game-only RTP |
|---|---|---|---|---|---|---|---|---|
| Gates of Olympus 1000 (PP, 2024) | 96.50% | 448 | 100x | 96.49% | 96.49 | 21.54 | **22.3%** | 74.96% |
| Sweet Bonanza 1000 (PP, 2024) | 96.53% | 450 | 100x | 96.52% | 96.52 | 21.45 | **22.2%** | 75.08% |
| Sugar Rush 1000 (PP, 2024) | 96.53% | 323 | 100x | 96.52% | 96.52 | 29.88 | **31.0%** | 66.65% |
| Gates of Olympus Super Scatter (PP, 2025) | 96.50% | 437.6 | 100x | ≈96.5%¹ | 96.50 | 22.05 | **22.8%** | 74.45% |
| Zeus vs Hades — Olympus (PP, 2023) | 96.07% | 409 | 75x | 96.04% | 72.03 | 17.61 | **18.3%** | 78.46% |
| Zeus vs Hades — Hades (PP, 2023) | 96.07% | 203 | 150x | 96.14% | 144.21 | 71.04 | **73.9%** | 25.03% |
| Fire in the Hole 2 (NLC, 2024) | 96.07% | 211 | 70x | ≈96.07%¹ | 67.25 | 31.87 | **33.2%** | 64.20% |
| Fire in the Hole 3 (NLC, 2025) | 96.05% | 231 | 60x | ≈96.05%¹ | 57.63 | 24.95 | **26.0%** | 71.10% |
| Mental 2 (NLC, 2024) | 96.06% | 269 | 100x | 96.19% | 96.19 | 35.76 | **37.2%** | 60.30% |
| Brick Snake 2000 (NLC, 2023) | 96.03% | 200 | 50x | 96.26% | 48.13 | 24.07 | **25.1%** | 71.97% |
| Darkness (Print Studios, 2023) | 96.14% | 300.38 | 100x | 96.79% | 96.79 | 32.22 | **33.5%** | 63.92% |

¹ provider does not publish a per-buy RTP for this title; base RTP substituted, so `f` inherits that assumption. `[ESTIMATE]` on that substitution only.

**Observed range of `f` in modern 96%-RTP slots: 18%–74%, median ≈ 26%.** `[DERIVED]` The Zeus vs Hades "Hades mode" outlier (74%) shows what a mode-switch does: the same game shell with a feature-dominated RTP split and a 2× more frequent, 2× more expensive bonus.

### 1.4 Why real prices deviate from the identity

| Deviation cause | Direction | Typical size | Evidence |
|---|---|---|---|
| Bought feature is *retuned* richer than the natural one (multiplier weight table swapped) | price ↑ vs identity | reference SDK ships bonus-mode freegame multiplier weights `{2:500, 3:100, 4:80, 5:60, 10:5, 20:2, 50:1}` vs base-mode `{2:300, 3:100, 4:30, 5:20, 10:5, 20:5, 50:1}` | `[MEASURED]` [2] |
| Price rounded to a marketing number (100x, 500x, 3,600x, 6,666x) | ±0–8% | Mental 2 God Mode = 6,666x; FitH3 Golden Nugget = 7,000x | `[MEASURED]` [3][4] |
| Buy skips the trigger-screen's own win (see §7.3) | price should ↓ by `s/P` | 1–3 pp of RTP at P=100x | `[DERIVED]` |
| Studio deliberately sets `RTP_buy ≠ RTP_base` to make the buy attractive or to claw margin | ±0.05–0.65 pp | see §2 | `[MEASURED]` |
| Max-win-only tiers priced off a single event, ignoring consolation pays | ±0–10% | Max Win Machine, §3.4 | `[DERIVED]` |
| Volatility target: a cheap tier must not have a near-certain small return, so it is priced above pure EV and padded with variance | price ↑ 5–10% | Hacksaw 3x BonusHunt tiers all tagged "Very High" volatility while the 100x tier is "High" | `[OBSERVED]` [5] |

---

## 2. The buy-RTP convention

Not "always higher". Across titles that publish a per-tier buy RTP, the buy sits **within ±0.65 pp of base, most often within ±0.15 pp**, and it goes both ways.

### 2.1 Measured per-tier buy RTPs

| Game | Base RTP | Tier | Price | Tier RTP | Δ vs base (pp) | Tag |
|---|---|---|---|---|---|---|
| **Drop 'Em** (Hacksaw) | 96.21% | BonusHunt FeatureSpins | 3x | 96.32% | **+0.11** | `[OBSERVED]` [5] |
| | | Big Drop (3 Drops) | 40x | 96.16% | **−0.05** | `[OBSERVED]` [5] |
| | | Drop Spins | 100x | 96.23% | **+0.02** | `[OBSERVED]` [5] |
| | | Mega Drop (5 Drops) | 150x | 96.34% | **+0.13** | `[OBSERVED]` [5] |
| | | High Drop Spins | 200x | 96.29% | **+0.08** | `[OBSERVED]` [5] |
| **Le Bandit** (Hacksaw) | 96.34% | BonusHunt FeatureSpins | 3x | 96.28% | **−0.06** | `[OBSERVED]` [6] |
| | | Rainbow FeatureSpins | 50x | 96.36% | **+0.02** | `[OBSERVED]` [6] |
| | | Luck Of The Bandit | 100x | 96.30% | **−0.04** | `[OBSERVED]` [6] |
| | | All That Glitters Is Gold | 250x | 96.40% | **+0.06** | `[OBSERVED]` [6] |
| **Cursed Crypt** (Hacksaw) | 96.22% | BonusHunt FeatureSpins | 3x | 96.35% | **+0.13** | `[OBSERVED]` [7] |
| | | Curse of Three | 40x | 96.34% | **+0.12** | `[OBSERVED]` [7] |
| | | Wrath of Sobek | 100x | 96.30% | **+0.08** | `[OBSERVED]` [7] |
| | | Curse of Five | 150x | 96.34% | **+0.12** | `[OBSERVED]` [7] |
| | | Tomb of Tutankhamun | 200x | 96.34% | **+0.12** | `[OBSERVED]` [7] |
| **Chaos Crew 2** (Hacksaw) | 96.27% | BonusHunt FeatureSpins | 5x | 96.22% | **−0.05** | `[OBSERVED]` [8] |
| | | Bonus | 100x | 96.34% | **+0.07** | `[OBSERVED]` [8] |
| | | Best of Bonus | 200x | 96.29% | **+0.02** | `[OBSERVED]` [8] |
| | | Epic Drop FeatureSpins | 200x | 96.35% | **+0.08** | `[OBSERVED]` [8] |
| | | Super Bonus | 250x | 96.30% | **+0.03** | `[OBSERVED]` [8] |
| | | Best of Super Bonus | 500x | 96.35% | **+0.08** | `[OBSERVED]` [8] |
| **Brick Snake 2000** (NLC) | 96.03% | 3-scatter Snek Spins | 50x | 96.26% | **+0.23** | `[OBSERVED]` [9] |
| | | Lucky Draw | 96x | 96.23% | **+0.20** | `[OBSERVED]` [9] |
| | | 4-scatter Snek Spins | 100x | 96.28% | **+0.25** | `[OBSERVED]` [9] |
| | | Super Snek Spins | 360x | 96.37% | **+0.34** | `[OBSERVED]` [9] |
| | | God Mode | 1,689x | 96.01% | **−0.02** | `[OBSERVED]` [9] |
| | | God Mode Deluxe | 8,360x | 97.01% | **+0.98** | `[OBSERVED]` [9] |
| **Mental 2** (NLC) | 96.06% | feature buy (aggregate) | 100–1,800x | 96.19% | **+0.13** | `[OBSERVED]` [10] |
| **Wanted Dead or a Wild** (Hacksaw) | 96.38% | all three buys | 80/200/400x | 96.27–96.43% | **−0.11 … +0.05** | `[OBSERVED]` [11] |
| **Hop'N'Pop** (Hacksaw) | 96.20% | all three buys | 100/200/400x | 96.20% | **0.00 (flat)** | `[OBSERVED]` [12] |
| **Pirots 4** (ELK) | 94.00% | all five X-iter tiers | 3–500x | 94.00% | **0.00 (flat)** | `[OBSERVED]` [13] |
| **Zeus vs Hades** (PP) | 96.07% | Olympus buy | 75x | 96.04% | **−0.03** | `[OBSERVED]` [14] |
| | | Hades buy | 150x | 96.14% | **+0.07** | `[OBSERVED]` [14] |
| | | Guaranteed Wild buy | 300x | 96.01 / 96.08% | **−0.06 / +0.01** | `[OBSERVED]` [14] |
| **Sweet Bonanza 1000** (PP) | 96.53% | Buy Free Spins | 100x | 96.52% | **−0.01** | `[OBSERVED]` [15] |
| | | Super Buy | 500x | 96.55% | **+0.02** | `[OBSERVED]` [15] |
| **Sugar Rush 1000** (PP) | 96.53% | Buy Free Spins | 100x | 96.52% | **−0.01** | `[OBSERVED]` [16] |
| | | Super Buy | 500x | 96.55% | **+0.02** | `[OBSERVED]` [16] |
| **Starlight Princess 1000** (PP) | 96.50% | Buy Free Spins | 100x | 96.49% | **−0.01** | `[OBSERVED]` [17] |
| **Gates of Olympus 1000** (PP) | 96.50% | Buy Free Spins | 100x | 96.49% | **−0.01** | `[OBSERVED]` [18] |
| **Money Train 4** (Relax) | 96.10% | both buys | 100/500x | 96.50% | **+0.40** | `[OBSERVED]` [19] |
| **Big Bamboo** (Push) | 96.13% | buy menu | 99–608x | 96.52% | **+0.39** | `[OBSERVED]` [20] |
| **Darkness** (Print Studios) | 96.14% | Feature buy | 100x | 96.79% | **+0.65** | `[OBSERVED]` [21] |
| **Money Jar** (Slotmill) | 96.09% | 2 Jars | 30x | 96.40% | **+0.31** | `[OBSERVED]` [22] |
| | | Bonus game | 100x | 96.90% | **+0.81** | `[OBSERVED]` [22] |

### 2.2 Statistics of that dataset

| Metric | Value | Tag |
|---|---|---|
| n tiers with published RTP | 40 | `[DERIVED]` |
| Mean Δ(buy RTP − base RTP) | **+0.13 pp** | `[DERIVED]` |
| Median Δ | **+0.07 pp** | `[DERIVED]` |
| Fraction with Δ ≤ 0 | **9/40 = 22.5%** | `[DERIVED]` |
| Fraction with \|Δ\| ≤ 0.15 pp | **30/40 = 75%** | `[DERIVED]` |
| Max positive Δ | +0.98 pp (Brick Snake God Mode Deluxe) | `[MEASURED]` |
| Max negative Δ | −0.11 pp (Wanted Dead or a Wild low band) | `[MEASURED]` |
| House style: flat RTP across all tiers | Hacksaw *Hop'N'Pop*, ELK *Pirots 4* | `[OBSERVED]` |
| House style: buy meaningfully above base | Relax (+0.40), Push (+0.39), Print (+0.65), Slotmill (+0.81) | `[OBSERVED]` |
| House style: buy ≈ base to 0.01 pp | Pragmatic Play (all four 2024 "1000" titles) | `[OBSERVED]` |

**Build rule:** target `RTP_buy = RTP_base + 0.00 to +0.15 pp` as the default; only exceed +0.40 pp if the base game is deliberately dry (Relax/Push/Print pattern) and you accept that grinders will bypass the base game entirely. `[ESTIMATE]`

### 2.3 The other RTP axis — do not confuse it

Every one of these titles also ships operator-selectable **RTP bands**, which are a *different* thing from buy RTP. `[MEASURED]`

| Game | Published RTP bands |
|---|---|
| Mental 2 (NLC) | 96.06 / 95.23 / 94.04 / 92.02 / 84.01% [3] |
| Fire in the Hole 3 (NLC) | 96.05 / 95.33 / 94.08 / 92.08 / 84.07% [23] |
| San Quentin 2 (NLC) | 96.13 / 94.03 / 92.11 / 87.13% [24] |
| Wanted Dead or a Wild (Hacksaw) | 96.38 / 94.55 / 92.33 / 88.42% [11] |
| Le Bandit (Hacksaw) | 96.34 / 94.23 / 92.17 / 88.36% [6] |
| Death Becomes You (Hacksaw) | 96.34 / 94.36 / 92.23 / 86.28% [25] |
| Razor Returns (Push) | 96.55 (Push Bet) / 96.16 / 95.40 / 94.49 / 90.55 / 88.83% [26] |
| Gates of Olympus 1000 (PP) | 96.50 / 95.51 / 94.50% [27] |
| Darkness (Print) | 96.14 / 94.14% [21] |

**Every band needs its own certified buy calculation** — the buy price stays constant in x-bet, so a 92% band means the same 100x buy returns 92x instead of 96.5x. [28] `[MEASURED]` Nolimit's 5-band stack × 6 buy tiers = 30 certified buy configurations per title. `[DERIVED]`

---

## 3. Multi-tier buy ladders

### 3.1 What each rung actually changes

| Lever | Concrete example | Price step | Tag |
|---|---|---|---|
| **More scatters at entry** (the dominant lever) | Fire in the Hole 3: 3 / 4 / 5 / 6 scatters = 60x / 200x / 500x / 4,000x | ×3.33, ×2.50, ×8.00 | `[MEASURED]` [23] |
| | Fire in the Hole 2: 3 / 4 / 5 scatters = 70x / 200x / 600x | ×2.86, ×3.00 | `[MEASURED]` [29] |
| | Hop'N'Pop: 3 / 4 / 5 scatters = 100x / 200x / 400x | ×2.00, ×2.00 | `[OBSERVED]` [12] |
| | Razor Returns: 3 / 4 / 5 Torpedo = 106x / 186x / 550x | ×1.75, ×2.96 | `[OBSERVED]` [26] |
| | Brick Snake 2000: 3 / 4 scatter = 50x / 100x | ×2.00 | `[OBSERVED]` [9] |
| **More spins** | Le Bandit: 8 FS (100x) → 12 FS (250x) | ×2.50 for ×1.50 spins | `[OBSERVED]` [6] |
| | Big Bamboo: 7–9 FS (99x) → 8–10 FS + 4 converted symbols (608x) | ×6.14 | `[OBSERVED]` [20] |
| **Entirely different reel set / game mode** | Zeus vs Hades: Olympus buy 75x vs Hades buy 150x — different trigger rate (1 in 409 vs 1 in 203) and different max-win odds (1 in 1.77 M vs 1 in 1.34 M) | ×2.00 | `[OBSERVED]` [14] |
| | Drop 'Em: Drop Spins 100x vs High Drop Spins 200x (high-pay symbols only) | ×2.00 | `[OBSERVED]` [5] |
| | Chaos Crew 2: Bonus 100x vs Best of Bonus 200x ("best of" = pick the better of two runs) | ×2.00 | `[OBSERVED]` [8] |
| **Starting multiplier / persistent symbol** | Money Train 4: 100x plain vs 500x + 1 persistent symbol | ×5.00 | `[OBSERVED]` [19] |
| | Fire in the Hole 3: 4,000x = 6 scatters + guaranteed persistent Dwarf | ×66.7 over base tier | `[MEASURED]` [23] |
| | San Quentin 2: 100x / 500x / 2,500x = Green Mile Spins + 1 / 2 / 3 Jumping Wilds | ×5.00, ×5.00 | `[OBSERVED]` [24] |
| | Death Becomes You: Duel with Death 500x starts the player on x5 | — | `[OBSERVED]` [25] |
| **Randomised tier ("lucky draw")** | Mental 2 Lucky Draw 330x; Brick Snake Lucky Draw 96x (RTP 96.23%); FitH2 Lucky Draw 175x; San Quentin 2 Lucky Draw 580x; Big Bamboo random 300x | sits between tier 2 and tier 3 | `[MEASURED]` [3][9][29][24][20] |
| **Max-win hunt** | Mental 2 God Mode 6,666x; Brick Snake God Mode 1,689x / Deluxe 8,360x; FitH3 Golden Nugget 7,000x; Max Win Machine Super Core 2,100x | 17×–83× the entry tier | `[MEASURED]` |

### 3.2 The "+1 guaranteed scatter" price multiplier

| Step | Observed multipliers | Median | Tag |
|---|---|---|---|
| 3 → 4 scatters | 3.33, 2.86, 2.00, 1.75, 2.00 | **2.86** | `[DERIVED]` |
| 4 → 5 scatters | 2.50, 3.00, 2.00, 2.96 | **2.73** | `[DERIVED]` |
| 5 → 6 scatters | 8.00 (FitH3 500→4,000, but bundles a persistent Dwarf) | — | `[DERIVED]` |

**Build rule: each extra guaranteed scatter multiplies the buy price by 2.0–3.0×, centre 2.75×.** `[DERIVED]` That is consistent with a per-reel scatter probability around 1/2.75 ≈ 0.36 on the marginal reel. `[DERIVED]`

### 3.3 The "super / hyper" buy ratio

| Game | Standard buy | Super buy | Ratio | Tag |
|---|---|---|---|---|
| Sweet Bonanza 1000 | 100x | 500x | **5.00** | `[MEASURED]` [15] |
| Sugar Rush 1000 | 100x | 500x | **5.00** | `[MEASURED]` [16] |
| Gates of Olympus Super Scatter | 100x | 500x | **5.00** | `[OBSERVED]` [30] |
| Money Train 4 | 100x | 500x | **5.00** | `[OBSERVED]` [19] |
| Chaos Crew 2 (Bonus → Best of Super) | 100x | 500x | **5.00** | `[OBSERVED]` [8] |
| Nitropolis 5 / Nitropolis TV / Pirots 4 (ELK) | 100x | 500x | **5.00** | `[OBSERVED]` [13][31] |
| San Quentin 2 | 100x | 500x | **5.00** | `[OBSERVED]` [24] |
| Wanted Dead or a Wild | 80x | 400x | **5.00** | `[OBSERVED]` [11] |
| Hop'N'Pop | 100x | 400x | **4.00** | `[OBSERVED]` [12] |
| Razor Returns | 106x | 550x | **5.19** | `[OBSERVED]` [26] |
| Big Bamboo | 99x | 608x | **6.14** | `[OBSERVED]` [20] |
| Brick Snake 2000 | 50x | 360x | **7.20** | `[OBSERVED]` [9] |
| Le Bandit | 100x | 250x | **2.50** | `[OBSERVED]` [6] |
| Cursed Crypt / Drop 'Em | 100x | 200x | **2.00** | `[OBSERVED]` [5][7] |
| Zeus vs Hades | 75x | 300x | **4.00** | `[OBSERVED]` [14] |
| Fire in the Hole 3 | 60x | 500x | **8.33** | `[MEASURED]` [23] |
| Mental 2 | 100x | 1,800x | **18.0** | `[MEASURED]` [3] |

**Modal super:standard ratio = exactly 5.00× (7 of 17 titles). Secondary cluster at 2.0–2.5× for "one more scatter" supers.** Nolimit City is the outlier house, running 8×–18×. `[DERIVED]`

Sweet Bonanza 1000 is the clean case: standard buy `E = 100 × 0.9652 = 96.52x`, super buy `E = 500 × 0.9655 = 482.75x`, **ratio 5.00×** — the super delivers exactly 5× the EV for exactly 5× the price. `[DERIVED]`

### 3.4 Pricing a max-win-hunt tier (worked example, Max Win Machine, Hacksaw)

Published: game RTP 96.22%, single max win 10,000x, hit frequency 7.5%. [32] `[OBSERVED]`

| Tier | Price | P(max win) | Max-win EV | EV/Price from max win alone | Residual for consolation pays |
|---|---|---|---|---|---|
| Heavy Core | 11x | 1 in 990 | 10.101x | **91.83%** | 4.39 pp |
| Power Core | 105x | 1 in 100 | 100.00x | **95.238%** | 0.98 pp |
| Epic Core | 1,050x | 1 in 10 | 1,000.00x | **95.238%** | 0.98 pp |
| Super Core | 2,100x | 1 in 5 | 2,000.00x | **95.238%** | 0.98 pp |

`[DERIVED]` from `[OBSERVED]` inputs. Three of the four tiers are priced at **exactly `maxWinEV × 1.05`** — a 1/0.95238 grossing-up factor — with the last ~0.98 pp of RTP coming from the 1x / 10x consolation pays. That is a direct, copyable pricing recipe: pick the max-win probability, multiply the resulting EV by 1.05, and let the small pays make up the last point of RTP.

### 3.5 Nested and stacked purchases

Genuinely nested purchase paths that exist in shipped 2021+ titles:

| Pattern | Example | Numbers | Tag |
|---|---|---|---|
| **Per-spin booster stacked on top of a normal spin** (the buy is charged every spin, not once) | Nolimit xBet: FitH2 = +250% of base bet; FitH3 boosters = 2x / 5x / 5x; Mental 2 = 1.4x / 6x; Brick Snake = +5% | 1.05x → 3.5x per spin | `[MEASURED]` [29][23][3][9] |
| | Hacksaw BonusHunt FeatureSpins = 3x bet per spin (5x more likely to trigger); Chaos Crew 2 = 5x | 3x–5x per spin | `[MEASURED]` [5][8] |
| | ELK Bonus Hunt X-iter = 3x bet per spin (4x more likely, Pirots 4; 4x, Nitropolis 5) | 3x per spin | `[MEASURED]` [13][31] |
| **Buy that resolves into a second buy-like decision** | Nolimit "Lucky Draw": one price, engine randomly selects which of the buy tiers you receive. Brick Snake Lucky Draw 96x @ 96.23% sits between the 50x (96.26%) and 100x (96.28%) tiers | 96x vs 50/100x tiers | `[MEASURED]` [9] |
| **Buy + mandatory gamble** | Brick Snake God Mode Deluxe 8,360x forces Double-or-Nothing, doubling max win 8,110x → 16,220x, RTP 97.01% | 4.95× the plain God Mode price | `[MEASURED]` [9] |
| **Buy price re-scaled by an active booster** | Any Nolimit title where xBet is left on: the xBet surcharge applies to the *total* stake, so a 100x buy with a +250% xBet costs 350x | ×3.5 | `[DERIVED]` from [29] |
| **Mutually exclusive by design** | Starlight Princess 1000: bonus buy is available **only when Ante Bet is OFF** | hard lock | `[OBSERVED]` [17] |

**Build rule:** decide up front whether your booster is *additive to the buy* (Nolimit) or *mutually exclusive with it* (Pragmatic). Additive means every (booster × tier) combination is a separate certified RTP; Nolimit's Mental 2 has 4 xBet levels × 4 buy tiers × 5 RTP bands = up to 80 certified combinations. `[DERIVED]`

---

## 4. Ante bet

### 4.1 The real numbers

| Game / mechanic | Provider | Stake uplift `c` | Advertised effect | Measured trigger change | RTP without | RTP with | Tag |
|---|---|---|---|---|---|---|---|
| Ante Bet | Pragmatic Play (Gates of Olympus 1000) | **+25%** (c=1.25) | "more scatters" | not published | 96.50% | 96.50% | `[OBSERVED]` [18] |
| Ante Bet | Pragmatic Play (Sweet Bonanza 1000) | **+25%** | "doubles chance" | not published | 96.53% | **96.50%** (−0.03) | `[OBSERVED]` [15] |
| Ante Bet | Pragmatic Play (Starlight Princess 1000) | **+25%** | more scatters | not published | 96.50% | 96.50% | `[OBSERVED]` [17] |
| Ante Bet | Pragmatic Play (Starlight Princess Super Scatter) | **+25%** | "doubles" | **1 in 200 → 1 in 130** = ×1.538 | 96.50% | **96.55%** (+0.05) | `[OBSERVED]` [33] |
| Ante Bet | Pragmatic Play (Gates of Olympus Super Scatter) | **+50%** (c=1.50) | doubles FS trigger | 1 in 437.62 base | 96.50% | 95.50%¹ | `[OBSERVED]` [30] |
| **Scatter Boost** | Print Studios (Darkness) | **+50%** | more scatters | **1 in 300.38 → 1 in 122.19** = ×2.458 | 96.14% | **96.40%** (+0.26) | `[OBSERVED]` [21] |
| **Push Bet** | Push Gaming (Razor Returns) | **+10%** (c=1.10) | — | not published | 96.16% | **96.55%** (+0.39) | `[OBSERVED]` [26] |
| **xBet** | Nolimit City (Brick Snake 2000) | **+5%** (c=1.05) | guaranteed scatter reel 2, bottom row off | not published | 96.03% | **96.03%** (0.00) | `[OBSERVED]` [9] |
| **xBet** | Nolimit City (Mental 2, level 1) | **1.4x** (c=1.40) | guaranteed Cognitive scatter reel 1 | not published | 96.06% | not published | `[MEASURED]` [3] |
| **xBet** | Nolimit City (FitH2) | **2.5x** (c=2.50) | ≥1 bonus symbol on last inactive row; removes dirt | not published | 96.07% | not published | `[MEASURED]` [29] |
| **BonusHunt FeatureSpins** | Hacksaw (Le Bandit, Drop 'Em, Cursed Crypt) | **3x** (c=3.00) | "5× more likely to trigger" | ×5 (advertised) | 96.34 / 96.21 / 96.22% | 96.28 / 96.32 / 96.35% | `[OBSERVED]` [5][6][7] |
| **BonusHunt FeatureSpins** | Hacksaw (Chaos Crew 2) | **5x** (c=5.00) | more likely to trigger | — | 96.27% | 96.22% | `[OBSERVED]` [8] |
| **Bonus Hunt X-iter** | ELK (Pirots 4) | **3x** (c=3.00) | "quadruple the chance" | ×4 | 94.00% | 94.00% | `[OBSERVED]` [13] |
| **Bonus Hunt X-iter** | ELK (Nitropolis 5) | **3x** | "4× more likely" | ×4 | 94.00% | — | `[OBSERVED]` [31] |
| **Bonus Reels™** | Relax Gaming (5 titles, 13 Oct 2025) | **10x** (c=10.0) | 1-in-10 chance to enter the bonus; reels filled only with bonus symbols or blanks | — | — | *"keeping RTP … the same"* | `[MEASURED]` [34] |
| **Chance x2** | BGaming (Bonanza Billion) | "slightly increases the bet" | more chances at 4+ scatters | — | 95.97% | not published | `[MEASURED]` [35] |
| **Golden Bet** | (multiple) | **+50%** | sticky wilds + increased FS chance | — | — | — | `[OBSERVED]` [36] |

¹ bigwinboard lists 96.50 / 95.50 / 94.50 for this title labelled base / ante / buy; those three values are also exactly the standard Pragmatic RTP band ladder, so the labelling is ambiguous. Flagged in GAPS.

**The "standard +25% for double scatters" is real as a marketing pairing, but the measured multiplier on the one title where both endpoints are published is ×1.538, not ×2.0.** `[OBSERVED]` [33]

### 4.2 The ante neutrality identity

Treat the ante surcharge as an added charge and the win table as indexed to the pre-ante base bet. Let `c` = total stake multiplier, `k` = trigger-rate multiplier, `B` = base-game-only RTP, `F` = feature RTP contribution, `f = F/(B+F)`.

```
RTP_ante = (B + k·F) / c
```

Setting `RTP_ante = RTP_base = B + F` and solving:

```
k_neutral  =  c  +  (c − 1) · B / F        =        c  +  (c − 1) · (1 − f) / f
```

`[DERIVED]`

**Corollary — the reason the industry settled on "+25% for 2× scatters":**

> `k = 2` is exactly RTP-neutral at `c = 1.25` **if and only if `f = 25.0%`** — i.e. the feature carries exactly a quarter of total RTP. `[DERIVED]`

That is precisely the band Pragmatic's flagship titles sit in (§1.3: Gates 1000 f = 22.3%, Sweet Bonanza 1000 f = 22.2%, Gates Super Scatter f = 22.8%). The pairing is not arbitrary — it is fitted to their house RTP split.

### 4.3 Neutral trigger multiplier lookup table

`k_neutral = c + (c−1)(1−f)/f`. All `[DERIVED]`.

| `f` (feature share of RTP) | c = 1.05 | c = 1.10 | c = 1.25 | c = 1.50 | c = 2.00 | c = 3.00 | c = 5.00 | c = 10.0 |
|---|---|---|---|---|---|---|---|---|
| 15% | 1.333 | 1.667 | 2.667 | 4.333 | 7.667 | 14.33 | 27.67 | 61.00 |
| 20% | 1.250 | 1.500 | 2.250 | 3.500 | 6.000 | 11.00 | 21.00 | 46.00 |
| **25%** | 1.200 | 1.400 | **2.000** | 3.000 | 5.000 | 9.000 | 17.00 | 37.00 |
| 30% | 1.167 | 1.333 | 1.833 | 2.667 | 4.333 | 7.667 | 14.33 | 31.00 |
| 35% | 1.143 | 1.286 | 1.714 | 2.429 | 3.857 | 6.714 | 12.43 | 26.71 |
| 40% | 1.125 | 1.250 | 1.625 | 2.250 | 3.500 | 6.000 | 11.00 | 23.50 |
| **50%** | 1.100 | 1.200 | 1.500 | **2.000** | 3.000 | **5.000** | 9.000 | 19.00 |
| 60% | 1.083 | 1.167 | 1.417 | 1.833 | 2.667 | 4.333 | 7.667 | 16.00 |
| 70% | 1.071 | 1.143 | 1.357 | 1.714 | 2.429 | 3.857 | 6.714 | 13.86 |

Cross-checks against shipped games:

| Game | c | advertised/measured k | implied `f` | independent `f` from §1.3 | verdict |
|---|---|---|---|---|---|
| Hacksaw BonusHunt (Le Bandit, Drop 'Em, Cursed Crypt) | 3.00 | 5.0 | **50.0%** | n/a | consistent with Hacksaw's feature-heavy split and with buy RTPs landing within 0.13 pp of base `[DERIVED]` |
| ELK Bonus Hunt (Pirots 4) | 3.00 | 4.0 | **66.7%** | n/a | consistent with a 94% RTP game whose base game is famously dry `[DERIVED]` |
| Starlight Princess Super Scatter | 1.25 | 1.538 | **46.5%** | n/a | consistent with the +0.05 pp RTP bump `[DERIVED]` |
| Print Studios Darkness Scatter Boost | 1.50 | 2.458 | **50.3%** required | 33.5% measured | **mismatch — see §4.4** |
| Relax Bonus Reels™ | 10.0 | N/10 where N = natural spins/trigger | at f = 50% ⇒ N = 190; f = 40% ⇒ N = 235; f = 60% ⇒ N = 160 | — | 10x-for-1-in-10 is RTP-neutral only on games triggering roughly 1 in 160–235 `[DERIVED]` |

### 4.4 Where the published numbers do not close — Darkness worked example

Published `[OBSERVED]` [21]: RTP 96.14% base / 96.40% with Scatter Boost / 96.79% on the 100x buy; FS 1 in 300.38 base, 1 in 122.19 boosted; boost cost `c = 1.50`.

Solve the two-mode system assuming a single feature value `V`:

```
(1)  B + V/300.38 = 0.9614
(2)  (B + V/122.19) / 1.50 = 0.9640   →   B + V/122.19 = 1.4460
(2)−(1):  V · (1/122.19 − 1/300.38) = 0.4846
          V · 0.004855 = 0.4846   →   V = 99.81x
          B = 0.9614 − 99.81/300.38 = 0.6291  (62.91%)
```

`[DERIVED]`. But the published buy RTP says the *purchased* feature is worth `100 × 0.9679 = 96.79x`, not 99.81x — a **3.0% shortfall**. The three published RTPs are mutually inconsistent with a single feature distribution.

**Conclusion: Print Studios retunes the feature per mode.** The boosted-mode feature is ~3% richer than the bought one. This is normal and it is the answer to "should the buy match the natural distribution?" — see §7.2. `[DERIVED]`

### 4.5 How the scatter weight is actually changed

| Method | Where used | Mechanics | Tag |
|---|---|---|---|
| **Swap to an alternate reel-strip set with more scatter stops** | Pragmatic Ante Bet; the standard PAR-sheet method — "to increase the probability of a scatter symbol appearing from a reel strip, more numbers can be assigned to the stop associated with that symbol"; weights specified per 1,000 virtual stops, outer reels typically 5–8 scatter positions vs 2–3 on central reels | scatters displace paying symbols, so base-game RTP `B` falls; this is what absorbs part of the extra trigger value | `[MEASURED]` [37] |
| **Per-mode `reel_weights` dict in the bet-mode config** | Stake Engine `Distribution.conditions.reel_weights` — a mandatory field on every distribution, keyed by game type (`BR0` base reels, `FR0` free reels) | the buy/ante mode simply names different reel sets; no code path change | `[MEASURED]` [2][38] |
| **Guarantee, not reweight** | Nolimit xBet ("guarantees at least 1 bonus symbol on the final inactive row", "guaranteed Cognitive scatter on reel 1", "scatter guaranteed on reel 2"); Hacksaw Curse of Three/Five ("guarantees ≥3 / ≥5 Curse symbols"); Relax Bonus Reels ("reels populated solely with bonus-triggering symbols or blanks") | one reel's strip is replaced by a forced-symbol strip; cheaper to certify, deterministic to test | `[MEASURED]` [29][3][9][7][34] |
| **Force flag in simulation** | `force_freegame: bool` (default `False`) and `force_wincap: bool` (default `False`) on each `Distribution` | the buy mode's only distribution is `freegame` with `force_freegame=True`, `quota=1.0` | `[MEASURED]` [2][38] |

**Do not implement an ante by rejection-sampling spins until a scatter appears** — that changes the joint distribution of every other symbol on the trigger screen and silently moves base-game RTP. Use a second certified reel set. `[ESTIMATE]`

---

## 5. Feature spins, bonus-lite purchases and "double chance" toggles

The taxonomy, by price band, all `[MEASURED]`/`[OBSERVED]` from the tables above:

| Band | Cost per spin | Names in market | What it buys | Typical RTP delta |
|---|---|---|---|---|
| **A — micro-ante** | 1.05x–1.10x (i.e. +5% to +10%) | Nolimit xBet (Brick Snake +5%), Push Bet (+10%) | one guaranteed scatter position, or a structural tweak (bottom row off) | 0.00 to +0.39 pp |
| **B — classic ante** | 1.25x–1.50x (+25% / +50%) | Pragmatic Ante Bet, Print Scatter Boost, Golden Bet, BGaming Chance x2 | ~1.5×–2.5× trigger rate via a scatter-rich reel set | −0.03 to +0.26 pp |
| **C — heavy booster** | 1.4x–5x | Nolimit xBet L2–L4, Hacksaw BonusHunt (3x/5x), ELK Bonus Hunt (3x) | 4×–5× trigger rate, or a hard guarantee | −0.06 to +0.13 pp |
| **D — bonus-lite purchase** | 8x–60x | Slotmill Money Jar "2 Jars" 30x; FitH3 boosters 2x/5x; Hacksaw "Rainbow FeatureSpins" 50x, "Feline Frenzy" 50x, "Heroic" 50x, "Big Drop" 40x, "Curse of Three" 40x, "Death Row" 60x; San Quentin 2 Booster 2 45x; Money Jar 2 from 8x | a partial guarantee, not the bonus itself: N guaranteed special symbols on ONE spin | −0.05 to +0.31 pp |
| **E — the bonus** | 50x–200x | ~everything | the actual feature at its natural or near-natural value | −0.11 to +0.81 pp |
| **F — super** | 200x–700x | Super Bonus / Super Free Spins / Best of Super | 5× the EV for 5× the price (modal) | −0.06 to +0.34 pp |
| **G — max-win hunt** | 1,050x–8,360x | God Mode, God Mode Deluxe, Golden Nugget, Super Core, Guaranteed Persistent Dwarf | a single shot at the win cap at 1-in-5 to 1-in-990 | −0.02 to +0.98 pp |

Relax's **Bonus Reels™** (13 Oct 2025) is the newest structural variant: a *toggle*, not a menu — `10x` stake for a `1-in-10` bonus entry, pre-certified network-wide, marketed explicitly as *"Unlike a traditional feature buy … while keeping RTP and return efficiency the same."* Launch titles: Bill & Coin 2 Mummy Mischief, Jumbo Juicy, Conquer Babylon, Aura God, Ancient Tumble. `[MEASURED]` [34]

---

## 6. Reference implementation: Stake Engine math SDK (open source)

The only fully public, inspectable production-grade buy implementation. All values below `[MEASURED]` from the repo/docs. [2][38][39][40]

### 6.1 `BetMode` fields

| Field | Type | Meaning |
|---|---|---|
| `name` | str | mode id (`"base"`, `"bonus"`, `"superspin"`) |
| `cost` | float | stake multiplier of the mode — **this is the buy price in x-bet** |
| `rtp` | float | target RTP *of that mode*, expressed against `cost` |
| `max_win` | float | win cap in x-bet |
| `auto_close_disabled` | bool | if `False` (default) RGS `/endround` fires automatically; bonus modes set `True` so the player can resume |
| `is_feature` | bool | preserves mode selection across rounds |
| `is_buybonus` | bool | marks the mode as a direct purchase |
| `distributions` | list[Distribution] | see below |

`Distribution`: `criteria` (str), `quota` (0–1, normalised across distributions, min 1 sim each), `win_criteria` (float, usually `0.0` or `self.wincap`), `conditions{ reel_weights, force_wincap=False, force_freegame=False, mult_values, scatter_triggers }`.

### 6.2 Shipped sample configs

| Sample game | Mode | `cost` | `rtp` | `max_win` | `is_feature` | `is_buybonus` | Distribution quotas |
|---|---|---|---|---|---|---|---|
| `0_0_ways` | base | 1.0 | 0.967 | 5000 | True | False | wincap 0.001 / freegame 0.1 / zero 0.4 / basegame 0.5 |
| `0_0_ways` | bonus | **100.0** | 0.967 | 5000 | False | **True** | freegame 1.0 |
| `0_0_expwilds` | base | 1.0 | 0.967 | 5000 | True | False | wincap 0.001 / freegame 0.1 / zero 0.4 / basegame 0.5 |
| `0_0_expwilds` | bonus | **200.0** | 0.967 | 5000 | False | **True** | wincap 0.001 / freegame 0.1 |
| `0_0_expwilds` | superspin | **50.0** | 0.967 | 2000 | True | False | wincap 0.001 / zero 0.1 / basegame 0.9 |

Note `superspin` is `is_buybonus=False, is_feature=True` — a **band-D bonus-lite purchase**, modelled as an alternate bet mode, not as a buy. `[MEASURED]`

### 6.3 RTP allocation across criteria (the optimiser targets)

| Sample game | Mode | `wincap` | `freegame` | `basegame` | `0` | Σ |
|---|---|---|---|---|---|---|
| `0_0_ways` | base | rtp 0.001 | rtp **0.376**, hr **200** | rtp **0.590**, hr 3.5 | rtp 0, av_win 0 | **0.967** |
| `0_0_ways` | bonus | rtp 0.001 | rtp **0.966**, hr free | — | — | **0.967** |
| `0_0_lines` | base | rtp 0.001 | rtp **0.367**, hr **200** | rtp **0.599**, hr 3.5 | rtp 0 | **0.967** |
| `0_0_lines` | bonus | rtp 0.001 | rtp **0.966**, hr free | — | — | **0.967** |
| `0_0_expwilds` | base | rtp 0.001 | rtp **0.376**, hr **200** | rtp **0.590**, hr 3.5 | — | **0.967** |
| `0_0_expwilds` | bonus | rtp 0.001 | rtp **0.966** | — | — | **0.967** |
| `0_0_expwilds` | superspin | rtp 0.001 | — | rtp **0.966**, hr 1.9 | — | **0.967** |

`[MEASURED]` [39][40]. Constraint stated in the docs: *"all hit-rates of all win-types must sum to be exactly 1"*; you specify two of {rtp, av_win, hit_rate} and the optimiser solves the third; one criterion may leave hr undefined (`hr="x"`) as the free variable. `[MEASURED]` [41]

### 6.4 What those numbers prove about buy pricing

`0_0_ways`, base mode: feature share `f = 0.376/0.967 = 38.9%`, `N = 200`.

```
E_natural_feature = 0.376 × 200            = 75.2x   (+ 0.001 × 200 = 0.2x from wincap)  = 75.4x
Matched fair price  = 75.4 / 0.967          = 78.0x
Shipped buy price                            = 100.0x
Over-price vs matched                        = +28.3%
E_bought_feature    = 100 × 0.966 + 0.1     = 96.7x
Bought / natural feature EV ratio            = 96.7 / 75.4 = 1.283
```

`[DERIVED]` — and `0_0_expwilds` at `cost = 200` gives `193.4x / 75.4x = 2.565×`.

**The reference implementation deliberately does NOT match the natural feature distribution.** It is visible in the config: the same `freegame` criterion carries different multiplier weight tables per mode. `[MEASURED]` [2]

| Multiplier | base-mode weight | bonus-mode weight | ratio |
|---|---|---|---|
| x2 | 300 | 500 | 1.67 |
| x3 | 100 | 100 | 1.00 |
| x4 | 30 | 80 | 2.67 |
| x5 | 20 | 60 | 3.00 |
| x10 | 5 | 5 | 1.00 |
| x20 | 5 | 2 | 0.40 |
| x50 | 1 | 1 | 1.00 |
| Σ weights | 461 | 748 | — |
| E[mult] | **3.213** | **3.283** | **1.022** |

`[DERIVED]` from `[MEASURED]` weights. The mean multiplier moves only +2.2%; the shape moves a lot more (x4/x5 mass up 2.7–3.0×, x20 mass down 60%). The bought feature is *tighter and fatter in the middle* — deliberately less variance-dominated than the natural one, because a player who has just paid 100x expects a visible return, not a 90%-zero distribution.

---

## 7. Math implementation

### 7.1 Making a buy match the naturally-triggered distribution (when you want that)

Correct construction, in order:

1. Simulate base mode. Tag every round whose criterion is `freegame` (or `wincap`-via-freegame).
2. Record, per triggered round, the **whole round payout from the trigger spin onward** — including the trigger screen's own scatter pay and any concurrent line/cluster win, plus every retrigger.
3. The buy mode's lookup table is that conditional set, resampled with its own weights. Do **not** re-simulate a fresh feature from scratch with different reel weights unless you intend a different product.
4. Price `P = mean(that set) / RTP_buy`.
5. Verify: `RTP_buy_measured = mean(buy payouts)/P` must land within your certification tolerance (typically ±0.05 pp on a 1e8 sim, see §7.4).

In Stake Engine terms this is: buy mode = single `Distribution(criteria="freegame", quota=1.0, conditions={reel_weights: <SAME dicts as base mode>, force_freegame: True})`, and `BetMode(cost=P, rtp=<same as base>)`. `[MEASURED]` field names [2][38]; `[ESTIMATE]` on the "same reel_weights" prescription being what every studio does.

### 7.2 Where studios deliberately do not match — and the evidence

| Game | Evidence of a mismatch | Size |
|---|---|---|
| Stake Engine `0_0_expwilds` / `0_0_ways` | different `mult_values` weight tables per mode; bought EV / natural EV = 1.28–2.57 | `[MEASURED]` |
| Print Studios *Darkness* | 3-equation system on published RTPs closes only if the boosted-mode feature is 3.0% richer than the bought one (§4.4) | `[DERIVED]` |
| Relax *Money Train 4* | buy RTP 96.50% vs base 96.10% → the bought Money Cart cannot be the natural one at a matched price | +0.40 pp `[OBSERVED]` |
| Slotmill *Money Jar* | 30x tier at 96.40% and 100x tier at 96.90% against 96.09% base — two different products at two prices | +0.31 / +0.81 pp `[OBSERVED]` |
| Hacksaw *Drop 'Em* | five tiers spanning 96.16%–96.34% on a 96.21% base; the 40x tier is *worse* than base, the 150x tier is *better* | 0.18 pp spread `[OBSERVED]` |
| Hacksaw *Hop'N'Pop*, ELK *Pirots 4* | flat RTP across every tier — the matched case | 0.00 pp `[OBSERVED]` |

Legitimate reasons to mismatch, in order of how often they justify it:
1. **Variance shaping** — a purchased feature that returns zero must be rare enough that the player buys again. Reference SDK shifts multiplier mass from the tail to x4/x5 for exactly this. `[MEASURED]`
2. **Price rounding** — you want a 100x button, not a 78x button.
3. **Tier separation** — a super buy at 5× the price must feel like a different feature, not five draws from the same urn.
4. **Regulatory RTP band** — the 92% band cannot carry the same feature as the 96% band at the same price.

### 7.3 The base-game contribution pitfall

**The failure mode:** implement the buy as "set gamestate = FREE_SPINS; run feature; pay out". The player pays `P` and never sees the trigger screen. Everything the trigger screen was worth is silently deleted from the buy's RTP.

What the trigger screen is worth, on real titles:

| Game | Trigger-screen pay on the buy path | As pp of RTP at P = 100x |
|---|---|---|
| Sweet Bonanza 1000 | scatter pays 0.25x–10x for 8–9 symbols, 2x–50x for 12+ | 0.25–50 pp | `[OBSERVED]` [15] |
| Starlight Princess 1000 | same band: 0.25–10x / 2–50x | 0.25–50 pp | `[OBSERVED]` [17] |
| Hop'N'Pop | 3/4/5 scatters also grant 1× x2 / 2× x2 / 4× x4 multipliers into the feature | non-trivial | `[OBSERVED]` [12] |

**Rule:** `RTP_buy_shortfall = s / P` where `s` is the mean on-screen win of the trigger round. At `s = 3x` and `P = 100x` that is **3.00 pp** — twenty times larger than the entire ±0.15 pp spread that the whole industry operates inside. `[DERIVED]`

Symmetric pitfall in the other direction: awarding a *full extra base spin* plus the feature over-pays by `B` (typically 60–79 pp of a 96.5% RTP, see §1.3) divided by `P` → at `B = 0.75` and `P = 100x`, **+0.75 pp**. `[DERIVED]`

Detection test: after a buy simulation, assert
```
mean(buy_payout) / P  −  RTP_buy_target   <   0.0005      (0.05 pp)
```
and separately assert that the count of trigger-screen pay events in the buy set equals the count in the conditional base set. `[ESTIMATE]` on the tolerance figure; it matches the granularity at which studios publish (2 d.p. of a percent).

### 7.4 Pricing a buy from a simulation — sample-size arithmetic

Standard error of a simulated RTP is `SE = σ / √n` where `σ` is the per-round payout standard deviation in x-bet.

| Game class | Win cap | P(cap) | σ from the cap alone | σ total (est.) | n for SE = 0.10 pp | n for SE = 0.02 pp |
|---|---|---|---|---|---|---|
| Low-vol cluster, 5,000x | 5,000x | 1 in 200,000 | 11.2 | ~15 | **2.3 × 10⁸** | 5.6 × 10⁹ |
| Hacksaw-class, 10,000x | 10,000x | 1 in 14,000,000 | 2.7 | ~8 | **6.4 × 10⁷** | 1.6 × 10⁹ |
| Nolimit-class, 70,000x | 70,000x | 1 in 14,300,000 | 18.5 | ~25 | **6.3 × 10⁸** | 1.6 × 10¹⁰ |
| Relax MT4-class, 150,000x | 150,000x | ~1 in 5 × 10⁷ | 21.2 | ~28 | **7.8 × 10⁸** | 2.0 × 10¹⁰ |

`[DERIVED]`, using `[MEASURED]` cap probabilities: Le Bandit 1 in 14,000,000 [6]; FitH3 1 in 14.3 M [23]; FitH2 1 in 17 M [42]; Sweet Bonanza 1000 1 in 71,428,571 [15]; Sugar Rush 1000 1 in 12,800,000 [16]; Big Bamboo 1 in 21,000,000 [20]; Razor Returns 1 in 397,360,429 [26]; Chaos Crew 2 1 in 1,700,000 [8].

This is why the Stake Engine architecture exists: it does **not** brute-force. It simulates *per criterion* with `force_freegame` / `force_wincap` flags, assigns each criterion a `quota` of the simulation budget, then reweights to hit the declared per-criterion `rtp`. A wincap criterion with `rtp = 0.001` gets `quota = 0.001` of the sims but is forced to hit, so its EV is estimated from ~10³–10⁵ *actual* cap events instead of from 10⁹ spins that produce ~20. `[MEASURED]` structure [39][41]; `[DERIVED]` on the efficiency argument.

Practical recipe:

```
1. Fix N (spins per trigger) and f (feature share of RTP) from the product brief.
2. P_target  =  f · N                                        (§1.2)
3. Round P_target to a marketing number: {50,60,75,80,90,99,100,106,125,150,200}
4. Re-solve f = P_rounded / N  and push the delta into the base/feature RTP split.
5. Build the buy mode: cost = P_rounded, rtp = RTP_base + Δ (Δ ∈ [0, +0.0015]).
6. Simulate the buy mode conditionally (force_freegame=True, quota=1.0).
7. Shape: move multiplier weight from the far tail into the x4–x5 band until
   P(buy returns 0) ≤ target.  Reference SDK moves x4 weight 30→80, x5 20→60,
   x20 5→2 to do exactly this.                                (§6.4)
8. Verify RTP and max-win probability at n ≥ 10^8 per §7.4.
9. Repeat for every certified RTP band.
```
`[DERIVED]` / `[MEASURED]` step 7.

---

## 8. UX

### 8.1 Buy menu card counts, by house

| House | Cards in the buy menu | Evidence |
|---|---|---|
| Pragmatic Play | **1–2** (Buy Free Spins, Super Buy) | Sweet Bonanza 1000, Sugar Rush 1000, Gates Super Scatter `[OBSERVED]` |
| Hacksaw Gaming | **4–5** (always: 1 BonusHunt at 3–5x, 1–2 guarantee tiers, 1–2 bonus tiers) | Le Bandit 4, Cursed Crypt 5, Drop 'Em 5, Chaos Crew 2 6, Death Becomes You 5 `[OBSERVED]` |
| ELK Studios (X-iter) | **5**, fixed | Nitropolis 5, Nitropolis TV, Pirots 4 `[OBSERVED]` |
| Push Gaming | **5** | Razor Returns (106/186/550/200/500) `[OBSERVED]` |
| Relax Gaming | **2** | Money Train 4 `[OBSERVED]` |
| Nolimit City | **4–9** (buys + boosters + Lucky Draw + God Mode, often on separate panes) | Mental 2 9, FitH3 9, Brick Snake 6, San Quentin 2 6 `[OBSERVED]` |
| Slotmill | **2–5** | Money Jar 2 spans 8x–500x `[OBSERVED]` |

**Build rule: 4–5 cards is the modern default. Below 3 you have no ladder; above 6 the menu needs a second pane or a scroll and the price anchoring breaks.** `[ESTIMATE]`

### 8.2 What each card shows

| Element | Convention | Evidence |
|---|---|---|
| Tier name | flavour name, not "Buy 1 / Buy 2" — *Wrath of Sobek*, *All That Glitters Is Gold*, *Dead Man's Hand*, *God Mode Deluxe* | `[OBSERVED]` throughout |
| Price | currency amount as the primary readout, `x bet` as secondary | `[ESTIMATE]` |
| **Per-card RTP** | shipped by Hacksaw, Push, Nolimit, Slotmill — *"RTP values … are displayed at the bonus buy menu"* | `[MEASURED]` [26], reproduced per-card in [5][6][7][8][9][22] |
| **Per-card volatility** | Hacksaw prints a volatility class per tier: Drop 'Em Mega Drop = High, all other tiers = Very High; Cursed Crypt = High/Very High per card; Wanted Dead or a Wild = Medium / Very High / Very High | `[OBSERVED]` [5][7][11] |
| What it grants | one line, ≤ 8 words, naming the guarantee ("5 Drop symbols guaranteed", "at least 2 Summoning symbols") | `[OBSERVED]` [5][43] |
| Not-purchasable tiers | the top tier is often shown but locked — Drop 'Em: *"It is not possible to buy into Wild Drop Spins"*; Rad Maxx: "To The Maxx doesn't feature in the buy menu" | `[OBSERVED]` [5][44] |

Showing per-card RTP is the strongest UX signal in the whole pattern: it turns "is this a rip-off" into a two-decimal comparison, and it is the reason the ±0.15 pp convention is enforced — a tier printed at 95.8% next to a 96.3% base would not sell.

### 8.3 Interaction flow

| Step | Convention | Tag |
|---|---|---|
| Entry | dedicated BUY button beside SPIN; disabled while a round is in flight, in autoplay, or in free spins | `[ESTIMATE]` |
| Menu open | modal over a dimmed reel area; 180–260 ms fade + scale-in | `[ESTIMATE]` |
| Card select | card lifts / border highlight; price re-renders in the footer | `[ESTIMATE]` |
| **Confirmation** | second, explicit step showing the currency amount and a Yes/No or Confirm/Cancel pair — the standard two-button confirmation dialog pattern applied to an irreversible debit | `[OBSERVED]` [45] |
| Debit | RGS `/wallet/play` with `{amount, sessionID, mode}`; `mode` selects the bet mode (e.g. `"BASE"`, or the buy mode name from `BetMode.name`); amount is an integer with six decimal places (`"1000000"` = $1) | `[MEASURED]` [46] |
| **Insufficient balance** | RGS returns **`ERR_IPB` — "Insufficient Player Balance"** (siblings: `ERR_VAL` invalid request, `ERR_IS` invalid session, `ERR_ATE` auth failure) | `[MEASURED]` [46] |
| Insufficient-balance UI | surface the shortfall and a deposit CTA; never auto-reduce the stake to make the buy affordable | `[ESTIMATE]` |
| Bet validation | `minBet ≤ amount ≤ maxBet`, `amount % stepBet == 0`, all three returned by `/wallet/authenticate` — note the *buy* amount must satisfy these, which is why buy prices in x-bet interact with the operator's bet ladder | `[MEASURED]` [46] |
| Round close | buy modes set `auto_close_disabled = True` so `/endround` is **not** fired automatically and the player can resume an interrupted purchased feature | `[MEASURED]` [2] |
| Mutual exclusion | ante and buy locked against each other (Starlight Princess 1000) *or* stacked multiplicatively (Nolimit) — pick one and enforce it in the UI, not just the math | `[OBSERVED]` [17] |

### 8.4 Communicating expected value honestly

Real titles do not print EV. They print RTP per card, which is the same information given the price:
`E_feature = P × RTP_card`. `[DERIVED]`

| Card | Price | RTP shown | ⇒ EV the player is buying |
|---|---|---|---|
| Drop 'Em — Bonus Hunt | 3x | 96.32% | 2.89x |
| Drop 'Em — Drop Spins | 100x | 96.23% | 96.23x |
| Drop 'Em — High Drop Spins | 200x | 96.29% | 192.58x |
| Brick Snake — God Mode Deluxe | 8,360x | 97.01% | 8,109.9x |

`[DERIVED]`. Note the last row: `8,360 × 0.9701 = 8,109.9x`, and the game's non-gamble max win is **8,110x**. The most expensive purchase in the game is priced so that its EV equals its win cap to four significant figures — i.e. it is a near-pure one-shot at the cap. `[DERIVED]` from `[OBSERVED]` [9]. That is a real, reproducible design pattern for a top-tier card.

---

## 9. Regulatory

### 9.1 Market status

| Market | Bonus buy | Ante bet | Legal mechanism | Confidence |
|---|---|---|---|---|
| **Great Britain** | **Not shipped** | permitted in practice | **No named RTS clause bans it.** The 2021 RTS (14B–14F, 8C) covers reverse withdrawals, autoplay, 2.5 s minimum spin, turbo/slam-stop, and celebrating returns ≤ stake — feature buy is **absent** from the RTS text and from the Jan-2025 remote game design changes. The removal came from Commission notifications to aggregators/suppliers, backed by LCCP social-responsibility duties around chasing losses and stake escalation. | `[MEASURED]` on RTS text [47][48]; `[OBSERVED]` on the notification route [49] |
| **Netherlands** | **Banned** | permitted | KSA classifies bonus buy as a form of **automatic play** (player buys multiple rounds in one action), which the Dutch remote-gambling rules prohibit | `[OBSERVED]` [50] |
| **Germany** | **Structurally impossible** | structurally impossible | **§ 22a GlüStV 2021**: *"Der Einsatz darf einen Euro je Spiel nicht übersteigen"* (max €1 stake per game), *"Ein Spiel muss durchschnittlich mindestens fünf Sekunden dauern"* (min 5 s), plus an explicit autoplay ban (a new game may only start on a fresh player declaration after the previous game ends). A 100x buy is a single game costing >€1 → prohibited. An ante at +25% on a €1 max stake → €1.25 → prohibited. | `[MEASURED]` [51] |
| **Sweden** | permitted (as of the sources found) | permitted | Play'n GO survey: 55% of Swedish slot players and 69% of the general public support a ban; 61% of players think Sweden should follow NL/UK | `[OBSERVED]` [50] |
| **Malta (MGA)** | permitted | permitted | allowed under MGA licensing | `[OBSERVED]` [52] |
| **Canada / Ontario, New Zealand, India** | permitted | permitted | — | `[OBSERVED]` [52][53] |
| Belgium, Italy, Denmark, Australia | **not determined** | — | see GAPS | — |

### 9.2 Ship-both operator config

What must be switchable per operator/jurisdiction, derived from the above:

| Config key | Values | Consequence if wrong |
|---|---|---|
| `buyEnabled` | bool | buy button and menu hidden entirely; the buy `BetMode`s must also be rejected server-side, not just hidden in the client |
| `anteEnabled` | bool | ante toggle hidden |
| `featureSpinsEnabled` | bool | band-C/D purchases are *also* buys under the NL "automatic play" reading — treat separately from `buyEnabled` |
| `rtpBand` | e.g. 96.05 / 95.33 / 94.08 / 92.08 / 84.07 | each band × each buy tier is a separately certified calculation |
| `maxStakePerGame` | e.g. 1.00 EUR (DE) | must be enforced against the *buy* amount, not the base bet |
| `minRoundDurationMs` | 2500 (GB slots) / 5000 (GB non-slot casino, DE) | a purchased feature is one round; the timer applies to entering it |
| `autoplayEnabled` | false in GB (RTS 8C), false in DE (§22a) | |
| `turboEnabled` | false in GB (RTS 14E) | a buy that skips to the result is *not* covered by 14E, but a "skip the free spins animation" button is |
| `celebrateBelowStake` | false in GB (RTS 14F) | **a 100x buy returning 40x is a loss** — do not run the big-win celebration on it. This is the single most commonly broken rule on buy features: the win-tier threshold for a buy round must be measured against the buy price, not against the base bet |

That last row is a real engineering consequence: **win-tier thresholds inside a purchased feature must be normalised by `cost`, not by `bet`.** A 250x win on a 100x buy is a 2.5× return; a 250x win on a 1x spin is a 250× return. Same payout, opposite celebration. `[DERIVED]` from RTS 14F [47].

Practically: build the buy as a bet mode with its own `cost`, and have the presentation layer divide all payouts by `cost` before choosing a win tier. The Stake Engine `BetMode.cost` field is exactly the hook for this. `[MEASURED]` [2]

---

## 10. Master title table (2021+ releases)

Prices in x total bet. `RTP_buy` blank = provider does not publish per-tier RTP. Release years marked `~` are not individually source-verified.

| # | Game | Provider | Yr | Tier name | Price (x bet) | What it grants | RTP_buy | Base RTP |
|---|---|---|---|---|---|---|---|---|
| 1 | Sweet Bonanza 1000 | Pragmatic | 2024 | Buy Free Spins | 100 | 10 FS | 96.52% | 96.53% |
| | | | | Super Free Spins | 500 | enhanced FS | 96.55% | |
| 2 | Sugar Rush 1000 | Pragmatic | 2024 | Buy Free Spins | 100 | FS | 96.52% | 96.53% |
| | | | | Super Free Spins | 500 | enhanced FS | 96.55% | |
| 3 | Gates of Olympus 1000 | Pragmatic | 2024 | Buy Free Spins | 100 | 15 FS | 96.49% | 96.50% |
| 4 | Starlight Princess 1000 | Pragmatic | 2024 | Buy Free Spins | 100 | 15 FS (ante must be OFF) | 96.49% | 96.50% |
| 5 | Gates of Olympus Super Scatter | Pragmatic | ~2025 | Free Spins | 100 | FS | — | 96.50% |
| | | | | Super Free Spins | 500 | super FS | — | |
| 6 | Zeus vs Hades: Gods of War | Pragmatic | ~2023 | Olympus Free Spins | 75 | 10 FS, Olympus mode | 96.04% | 96.07% |
| | | | | Hades Free Spins | 150 | 10 FS, Hades mode | 96.14% | |
| | | | | Guaranteed Expanding Wild | 300 | FS + 1 guaranteed wild spin 1 | 96.01 / 96.08% | |
| 7 | Fruit Party 2 | Pragmatic | ~2021 | Buy Free Spins | 100 | FS | — | 96.53% |
| 8 | Big Bass Splash | Pragmatic | ~2022 | Buy Free Spins | 100 | FS | — | 96.71% |
| 9 | Fire in the Hole 2 | Nolimit City | 2024 | 3-Scatter Lucky Wagon | 70 | 3 scatters | — | 96.07% |
| | | | | Lucky Draw | 175 | random tier | — | |
| | | | | 4-Scatter Lucky Wagon | 200 | 4 scatters | — | |
| | | | | 5-Scatter Lucky Wagon | 600 | 5 scatters | — | |
| | | | | Guaranteed Persistent Dwarf | 3,600 | persistent Dwarf | — | |
| 10 | Fire in the Hole 3 | Nolimit City | ~2025 | Booster 1 / 2 / 3 | 2 / 5 / 5 | scatter reel 2 / 3 scatters in ice / all 6 rows | — | 96.05% |
| | | | | 3 / 4 / 5 Scatters | 60 / 200 / 500 | Lucky Wagon Spins | — | |
| | | | | Evil Dwarf Forever | 700 | Evil Dwarf every spin | — | |
| | | | | Guaranteed Dwarf | 4,000 | 6 scatters + persistent Dwarf | — | |
| | | | | Golden Nugget | 7,000 | max symbol in ice block | — | |
| 11 | Mental 2 | Nolimit City | 2024 | xBet L1 / L2 | 1.4 / 6 | Cognitive scatter reel 1 / Fire Frames all positions | — | 96.06% |
| | | | | xHole | 99 | xHole activation | — | |
| | | | | Bloodletting Spins | 100 | 8–14 FS | 96.19%¹ | |
| | | | | Surgery Spins | 250 | 9–17 FS | 96.19%¹ | |
| | | | | Lucky Draw | 330 | random tier | — | |
| | | | | Experimental Spins | 1,800 | 10–20 FS | 96.19%¹ | |
| | | | | xMental | 3,200 | xMental activation | — | |
| | | | | God Mode | 6,666 | xGOD on every reel, 99,999x hunt | — | |
| 12 | San Quentin 2: Death Row | Nolimit City | ~2024 | Booster 1 / 2 | 2 / 45 | 1 scatter / 2 scatters | — | 96.13% |
| | | | | Green Mile + 1 Jumping Wild | 100 | 8 FS + 1 wild | — | |
| | | | | Green Mile + 2 Jumping Wilds | 500 | 8 FS + 2 wilds | — | |
| | | | | Lucky Draw | 580 | random tier | — | |
| | | | | Green Mile + 3 Jumping Wilds | 2,500 | 8 FS + 3 wilds | — | |
| 13 | Brick Snake 2000 | Nolimit City | ~2023 | xBet | +5% | scatter reel 2, bottom row off | 96.03% | 96.03% |
| | | | | 3-Scatter Snek Spins | 50 | 3 scatters | 96.26% | |
| | | | | Lucky Draw | 96 | random tier | 96.23% | |
| | | | | 4-Scatter Snek Spins | 100 | 4 scatters | 96.28% | |
| | | | | Super Snek Spins | 360 | super FS | 96.37% | |
| | | | | God Mode | 1,689 | max-win hunt | 96.01% | |
| | | | | God Mode Deluxe | 8,360 | forced Double-or-Nothing, 16,220x cap | 97.01% | |
| 14 | San Quentin xWays | Nolimit City | 2021 | three tiers | 100 / 400 / 2,000 | escalating FS entries | — | 96.03% |
| 15 | Punk Rocker | Nolimit City | ~2021 | two tiers | 80 / 243 | FS entries | — | 96.11–96.64% |
| 16 | The Rave | Nolimit City | ~2022 | two tiers | 68 / 522 | FS entries | — | 94.29–96.09% |
| 17 | Wanted Dead or a Wild | Hacksaw | 2021 | The Great Train Robbery | 80 | 10 FS + sticky wilds | 96.27–96.43% | 96.38% |
| | | | | Duel at Dawn | 200 | 10 FS, more VS symbols | 96.27–96.43% | |
| | | | | Dead Man's Hand | 400 | wild/mult collect + 3 Showdown spins | 96.27–96.43% | |
| 18 | Le Bandit | Hacksaw | 2023 | BonusHunt FeatureSpins | 3/spin | 5× trigger chance | 96.28% | 96.34% |
| | | | | Rainbow FeatureSpins | 50 | guaranteed Rainbow each spin | 96.36% | |
| | | | | Luck Of The Bandit | 100 | 8 FS | 96.30% | |
| | | | | All That Glitters Is Gold | 250 | 12 FS | 96.40% | |
| 19 | Cursed Crypt | Hacksaw | 2024 | BonusHunt FeatureSpins | 3/spin | 5× trigger chance | 96.35% | 96.22% |
| | | | | Curse of Three | 40 | ≥3 Curse symbols | 96.34% | |
| | | | | Wrath of Sobek | 100 | direct bonus | 96.30% | |
| | | | | Curse of Five | 150 | ≥5 Curse symbols | 96.34% | |
| | | | | Tomb of Tutankhamun | 200 | direct bonus | 96.34% | |
| 20 | Chaos Crew 2 | Hacksaw | 2023 | BonusHunt FeatureSpins | 5/spin | more trigger chance | 96.22% | 96.27% |
| | | | | Bonus | 100 | bonus | 96.34% | |
| | | | | Best of Bonus | 200 | best-of bonus | 96.29% | |
| | | | | Epic Drop FeatureSpins | 200 | epic drop guarantee | 96.35% | |
| | | | | Super Bonus | 250 | super bonus | 96.30% | |
| | | | | Best of Super Bonus | 500 | best-of super bonus | 96.35% | |
| 21 | Drop 'Em | Hacksaw | ~2024 | Bonus Hunt FeatureSpins | 3/spin | 5× trigger chance | 96.32% | 96.21% |
| | | | | Big Drop FeatureSpins | 40 | 3 Drop symbols | 96.16% | |
| | | | | Drop Spins | 100 | 10 FS | 96.23% | |
| | | | | Mega Drop FeatureSpins | 150 | 5 Drop symbols | 96.34% | |
| | | | | High Drop Spins | 200 | 10 FS, high-pays only | 96.29% | |
| 22 | Rad Maxx | Hacksaw | ~2023 | BonusHunt FeatureSpins | 3/spin | 5× trigger chance | — | 96.32% |
| | | | | Feline Frenzy FeatureSpins | 50 | ≥1 Wild Plus + 3 Crazy Cats | — | |
| | | | | Mad Maxx | 100 | Mad Maxx bonus | — | |
| | | | | Maxximice | 200 | Maxximice bonus | — | |
| 23 | Hop'N'Pop | Hacksaw | ~2022 | 3 / 4 / 5 Scatters | 100 / 200 / 400 | 10 FS + 1×x2 / 2×x2 / 4×x4 mults | 96.20% (flat) | 96.20% |
| 24 | Death Becomes You | Hacksaw | ~2024 | BonusHunt FeatureSpins | 3/spin | trigger boost | — | 96.34% |
| | | | | Death Row FeatureSpins | 60 | guarantee tier | — | |
| | | | | Meet Your Maker | 100 | bonus | — | |
| | | | | Drop Dead | 250 | bonus | — | |
| | | | | Duel with Death | 500 | duel, player starts at x5 | — | |
| 25 | Max Win Machine | Hacksaw | ~2025 | Heavy Core | 11 | 1 in 990 at 10,000x | — | 96.22% |
| | | | | Power Core | 105 | 1 in 100 at 10,000x | — | |
| | | | | Epic Core | 1,050 | 1 in 10 at 10,000x | — | |
| | | | | Super Core | 2,100 | 1 in 5 at 10,000x | — | |
| 26 | Dark Spiral | Hacksaw | ~2025 | Summon the FeatureSpins | 100 | ≥2 Summoning symbols | — | — |
| 27 | Spinman | Hacksaw | ~2024 | Heroic FeatureSpins | 50 | ≥2 Spinman symbols | — | 96.23% |
| 28 | Hand of Anubis | Hacksaw | ~2022 | two tiers | 129 / 200 | FS entries | — | 96.24% |
| 29 | RIP City | Hacksaw | ~2022 | BonusHunt / bonus | 3 / 200 | trigger boost / bonus | — | 96.22% |
| 30 | Money Train 4 | Relax | ~2023 | Bonus | 100 | Money Cart round | 96.50% | 96.10% |
| | | | | Premium Bonus | 500 | Money Cart + 1 persistent symbol | 96.50% | |
| 31 | Top Dawg$ | Relax | ~2022 | Bonus | 90 | bonus | — | 96.10% |
| 32 | Book of Power | Relax | ~2023 | two tiers | 100 / 200 | FS entries | — | 96.11% |
| 33 | Bonus Reels™ titles (Bill & Coin 2, Jumbo Juicy, Conquer Babylon, Aura God, Ancient Tumble) | Relax | 2025 | Bonus Reels toggle | 10/spin | 1-in-10 bonus entry; reels = bonus symbols or blanks | "same RTP" | — |
| 34 | Razor Returns | Push | ~2023 | Push Bet | +10%/spin | RTP → 96.55% | 96.55% | 96.16% |
| | | | | 3 Torpedo Free Spins | 106 | 3 torpedoes | — | |
| | | | | 4 Torpedo Free Spins | 186 | 4 torpedoes | — | |
| | | | | Random Free Spins | 200 | random tier | — | |
| | | | | Razor Reveal | 500 | reveal feature | — | |
| | | | | 5 Torpedo Free Spins | 550 | 5 torpedoes | — | |
| 35 | Big Bamboo | Push | ~2022 | Bonus | 99 | 7–9 FS | 96.52% | 96.13% |
| | | | | Bonus + 2 converted | 179 | 7–9 FS + 2 converted symbols | 96.52% | |
| | | | | Random | 300 | random allocation | 96.52% | |
| | | | | Bonus + 4 converted | 608 | 8–10 FS + 4 converted symbols | 96.52% | |
| 36 | Darkness | Print Studios | 2023 | Scatter Boost | +50%/spin | FS 1 in 300.38 → 1 in 122.19 | 96.40% | 96.14% |
| | | | | Feature Buy | 100 | 10/12/14 FS | 96.79% | |
| 37 | Nitropolis 5 | ELK | ~2024 | Bonus Hunt | 3/spin | 4× trigger chance | — | 94.00% |
| | | | | Gang Warfare | 10 | Nitro Booster full of features | — | |
| | | | | NPD 4EVA | 25 | NPD Holding Cell feature | — | |
| | | | | Bonus | 100 | bonus | — | |
| | | | | Super Bonus | 500 | super bonus | — | |
| 38 | Nitropolis TV | ELK | 2025 | X-iter ×5 | 3 → 500 | up to both-ways + Nitro Reel of wilds every FS | — | 94.00% |
| 39 | Pirots 4 | ELK | ~2024 | Bonus Hunt | 3/spin | 4× trigger chance | 94.00% | 94.00% |
| | | | | Alien Invasion | 25 | feature | 94.00% | |
| | | | | Lost in Space | 50 | feature | 94.00% | |
| | | | | Free Spins | 100 | 5 FS | 94.00% | |
| | | | | Super Free Spins | 500 | FS on 8×8 grid | 94.00% | |
| 40 | Nitropolis 4 | ELK | ~2022 | X-iter ×5 | 2 → 500 | escalating | — | 94.00% |
| 41 | Buffalo Toro | ELK | ~2023 | X-iter | 10 → 500 | escalating | — | 94.00% |
| 42 | Cygnus 2 | ELK | ~2021 | X-iter | 2 → 500 | escalating | — | 95.00% |
| 43 | Money Jar | Slotmill | ~2022 | 2 Jars | 30 | 2 guaranteed jars | 96.40% | 96.09% |
| | | | | Bonus game | 100 | bonus | 96.90% | |
| 44 | Money Jar 2 | Slotmill | ~2023 | ladder | 8 → 500 | escalating | 95.80% base | 95.80% |
| 45 | Bonanza Billion | BGaming | ~2021 | Chance x2 | small % uplift | more 4+ scatter chances | — | 95.97% |
| | | | | Buy Bonus | price on button | FS | — | |
| 46 | Starburst XXXtreme | NetEnt | 2021 | Feature buy | 60 | feature | — | 95.29% |

Distinct titles: **46**. Distinct priced tiers: **~110**.

---

## BUILD PARAMETERS (machine-readable)

```json
{
  "_schema": "slot.bonusBuyAndAnte.v1",
  "_scope": "2021+ online video slots; all values x total bet unless suffixed",

  "fairPrice": {
    "identityFormula": "buyPriceXBet = expectedFeaturePayoutXBet / targetBuyRtp",
    "buildFormula": "buyPriceXBet ≈ featureShareOfRtp * spinsPerNaturalTrigger",
    "featureShareOfRtpObservedMin": 0.183,
    "featureShareOfRtpObservedMax": 0.739,
    "featureShareOfRtpObservedMedian": 0.260,
    "baseGameOnlyRtpObservedMin": 0.2503,
    "baseGameOnlyRtpObservedMax": 0.7846,
    "marketingRoundingTargetsXBet": [50, 60, 66, 70, 75, 80, 90, 96, 99, 100, 105, 106, 129, 150, 175, 179, 186, 200, 250, 300, 360, 400, 500, 550, 580, 600, 608, 700, 1050, 1689, 1800, 2100, 2500, 3200, 3600, 4000, 6666, 7000, 8360],
    "maxWinTierGrossUpFactor": 1.05,
    "maxWinTierGrossUpNote": "price = maxWinXBet * pHit * 1.05; residual ~0.98pp of RTP from consolation pays"
  },

  "buyRtpConvention": {
    "defaultDeltaFromBaseRtpPp": 0.10,
    "recommendedDeltaRangePp": [0.00, 0.15],
    "observedMeanDeltaPp": 0.13,
    "observedMedianDeltaPp": 0.07,
    "observedMinDeltaPp": -0.11,
    "observedMaxDeltaPp": 0.98,
    "fractionOfTiersWithinPointOneFivePp": 0.75,
    "fractionOfTiersAtOrBelowBase": 0.225,
    "houseStyleFlatRtpAcrossTiers": ["hacksaw_hopnpop", "elk_pirots4"],
    "houseStyleDryBasePlusRichBuy": {"relax": 0.40, "push": 0.39, "print": 0.65, "slotmill": 0.81},
    "houseStyleMatchedToBase": {"pragmatic": -0.01}
  },

  "tierLadder": {
    "cardCountDefault": 5,
    "cardCountRange": [4, 6],
    "cardCountByHouse": {"pragmatic": [1,2], "hacksaw": [4,6], "elk": 5, "push": 5, "relax": 2, "nolimit": [4,9], "slotmill": [2,5]},
    "extraGuaranteedScatterPriceMultiplierMedian": 2.75,
    "extraGuaranteedScatterPriceMultiplierRange": [1.75, 3.33],
    "superToStandardPriceRatioModal": 5.00,
    "superToStandardPriceRatioSecondaryCluster": [2.00, 2.50],
    "superToStandardPriceRatioObservedRange": [2.00, 18.00],
    "superToStandardEvRatioVerified": 5.00,
    "randomTierPricePositionRule": "price between tier2 and tier3; RTP between tier2 and tier3",
    "topTierOftenNotPurchasable": true
  },

  "anteBet": {
    "neutralityFormula": "kNeutral = c + (c - 1) * (1 - f) / f",
    "kNeutralAlt": "kNeutral = c + (c - 1) * baseGameOnlyRtp / featureRtpContribution",
    "cornerstone": "k = 2.0 is exactly RTP-neutral at c = 1.25 iff f = 0.25",
    "stakeMultiplierOptions": {
      "microAnte": [1.05, 1.10],
      "classicAnte": [1.25, 1.50],
      "heavyBooster": [1.40, 2.00, 2.50, 3.00, 5.00],
      "bonusReelsToggle": 10.00
    },
    "defaultStakeMultiplier": 1.25,
    "defaultAdvertisedTriggerMultiplier": 2.0,
    "measuredTriggerMultiplierStarlightPrincessSuperScatter": 1.538,
    "measuredTriggerMultiplierDarknessScatterBoost": 2.458,
    "measuredTriggerBeforeAfterDarkness": [300.38, 122.19],
    "measuredTriggerBeforeAfterStarlightPrincessSS": [200, 130],
    "rtpDeltaFromAntePp": {"min": -0.03, "max": 0.39, "typical": 0.00},
    "hacksawBonusHuntCostXBetPerSpin": 3,
    "hacksawBonusHuntTriggerMultiplier": 5,
    "hacksawBonusHuntImpliedFeatureShare": 0.50,
    "elkBonusHuntCostXBetPerSpin": 3,
    "elkBonusHuntTriggerMultiplier": 4,
    "elkBonusHuntImpliedFeatureShare": 0.667,
    "relaxBonusReelsCostXBet": 10,
    "relaxBonusReelsEntryProbability": 0.10,
    "relaxBonusReelsNeutralNaturalTriggerRange": [160, 235],
    "implementationMethod": "swap to a second certified reel-strip set with more scatter stops; never rejection-sample",
    "scatterStopsPerThousandVirtualStopsOuterReels": [5, 8],
    "scatterStopsPerThousandVirtualStopsCentralReels": [2, 3],
    "mutualExclusionWithBuy": true
  },

  "kNeutralLookup_c125": {"f015": 2.667, "f020": 2.250, "f025": 2.000, "f030": 1.833, "f035": 1.714, "f040": 1.625, "f050": 1.500, "f060": 1.417, "f070": 1.357},
  "kNeutralLookup_c150": {"f015": 4.333, "f020": 3.500, "f025": 3.000, "f030": 2.667, "f035": 2.429, "f040": 2.250, "f050": 2.000, "f060": 1.833, "f070": 1.714},
  "kNeutralLookup_c300": {"f015": 14.33, "f020": 11.00, "f025": 9.000, "f030": 7.667, "f035": 6.714, "f040": 6.000, "f050": 5.000, "f060": 4.333, "f070": 3.857},

  "betModeSchema": {
    "engine": "StakeEngine math-sdk",
    "fields": ["name", "cost", "rtp", "max_win", "auto_close_disabled", "is_feature", "is_buybonus", "distributions"],
    "distributionFields": ["criteria", "quota", "win_criteria", "conditions"],
    "conditionFields": ["reel_weights", "force_wincap", "force_freegame", "mult_values", "scatter_triggers"],
    "forceWincapDefault": false,
    "forceFreegameDefault": false,
    "autoCloseDisabledForBuyModes": true,
    "referenceBaseMode": {"cost": 1.0, "rtp": 0.967, "max_win": 5000, "is_feature": true, "is_buybonus": false,
      "quotas": {"wincap": 0.001, "freegame": 0.1, "zero": 0.4, "basegame": 0.5}},
    "referenceBuyMode_ways": {"cost": 100.0, "rtp": 0.967, "max_win": 5000, "is_feature": false, "is_buybonus": true, "quotas": {"freegame": 1.0}},
    "referenceBuyMode_expwilds": {"cost": 200.0, "rtp": 0.967, "max_win": 5000, "is_feature": false, "is_buybonus": true, "quotas": {"wincap": 0.001, "freegame": 0.1}},
    "referenceSuperSpinMode": {"cost": 50.0, "rtp": 0.967, "max_win": 2000, "is_feature": true, "is_buybonus": false, "quotas": {"wincap": 0.001, "zero": 0.1, "basegame": 0.9}}
  },

  "rtpAllocationTargets": {
    "base_wincapRtp": 0.001,
    "base_freegameRtp": 0.376,
    "base_freegameHitRateOneIn": 200,
    "base_basegameRtp": 0.590,
    "base_basegameHitRateOneIn": 3.5,
    "buy_wincapRtp": 0.001,
    "buy_freegameRtp": 0.966,
    "superspin_basegameRtp": 0.966,
    "superspin_basegameHitRateOneIn": 1.9,
    "sumConstraint": "all criteria hit-rates must sum to exactly 1; specify 2 of {rtp, av_win, hit_rate}"
  },

  "multiplierWeightShaping": {
    "baseModeFreegameWeights": {"2": 300, "3": 100, "4": 30, "5": 20, "10": 5, "20": 5, "50": 1},
    "buyModeFreegameWeights":  {"2": 500, "3": 100, "4": 80, "5": 60, "10": 5, "20": 2, "50": 1},
    "baseModeExpectedMultiplier": 3.213,
    "buyModeExpectedMultiplier": 3.283,
    "expectedMultiplierRatio": 1.022,
    "shapingRule": "move tail mass (x20) into the x4-x5 band for buy modes so a paid feature rarely returns near-zero"
  },

  "simulationBudget": {
    "seFormula": "SE_rtp = sigma / sqrt(n)",
    "sigmaEstimate_cap5000x": 15,
    "sigmaEstimate_cap10000x": 8,
    "sigmaEstimate_cap70000x": 25,
    "sigmaEstimate_cap150000x": 28,
    "nForSe010pp_cap5000x": 230000000,
    "nForSe010pp_cap10000x": 64000000,
    "nForSe010pp_cap70000x": 630000000,
    "nForSe010pp_cap150000x": 780000000,
    "verifyToleranceRtp": 0.0005,
    "strategy": "simulate per criterion with force_freegame/force_wincap and reweight by declared per-criterion rtp; do not brute-force"
  },

  "pitfalls": {
    "skipTriggerScreenShortfallFormula": "shortfallPp = 100 * meanTriggerScreenWinXBet / buyPriceXBet",
    "skipTriggerScreenShortfallAt3xOn100x": 3.00,
    "extraBaseSpinOverpayFormula": "overpayPp = 100 * baseGameOnlyRtp / buyPriceXBet",
    "extraBaseSpinOverpayAt075On100x": 0.75,
    "assertion": "abs(mean(buyPayout)/buyPrice - targetBuyRtp) < 0.0005"
  },

  "rgsIntegration": {
    "playEndpoint": "/wallet/play",
    "playParams": ["amount", "sessionID", "mode"],
    "amountEncoding": "integer with six implied decimals; 1000000 == 1.00",
    "betValidation": "minBet <= amount <= maxBet and amount % stepBet == 0 (all from /wallet/authenticate)",
    "errorInsufficientBalance": "ERR_IPB",
    "errorInvalidRequest": "ERR_VAL",
    "errorInvalidSession": "ERR_IS",
    "errorAuthFailure": "ERR_ATE",
    "endroundAutoFire": "suppressed when auto_close_disabled = true"
  },

  "buyMenuUx": {
    "cardShowsPricePrimary": "currency",
    "cardShowsPriceSecondary": "xBet",
    "cardShowsRtp": true,
    "cardShowsVolatilityClass": true,
    "cardShowsGrantLineMaxWords": 8,
    "confirmationStepRequired": true,
    "confirmationButtons": ["Confirm", "Cancel"],
    "menuOpenFadeMs": 220,
    "menuOpenFadeMsRange": [180, 260],
    "menuOpenEasing": "cubic-bezier(0.16, 1, 0.3, 1)",
    "cardSelectHighlightMs": 120,
    "insufficientBalanceShowsShortfall": true,
    "insufficientBalanceAutoReduceStake": false,
    "buyDisabledDuringAutoplay": true,
    "buyDisabledDuringFreeSpins": true,
    "_uxTimingConfidence": "ESTIMATE - no primary source read for these values"
  },

  "winTierNormalisation": {
    "rule": "divide all payouts by BetMode.cost before selecting a win tier",
    "reason": "UKGC RTS 14F forbids celebrating a return <= total stake gambled; a 250x win on a 100x buy is a 2.5x return"
  },

  "operatorConfig": {
    "buyEnabled": true,
    "anteEnabled": true,
    "featureSpinsEnabled": true,
    "rtpBands_nolimitStyle": [96.05, 95.33, 94.08, 92.08, 84.07],
    "rtpBands_hacksawStyle": [96.38, 94.55, 92.33, 88.42],
    "rtpBands_pragmaticStyle": [96.50, 95.51, 94.50],
    "rtpBands_pushStyle": [96.55, 96.16, 95.40, 94.49, 90.55, 88.83],
    "certifiedCombinationsFormula": "rtpBands * buyTiers * boosterLevels",
    "maxStakePerGameEUR_DE": 1.00,
    "minRoundDurationMs_GB_slots": 2500,
    "minRoundDurationMs_GB_otherCasino": 5000,
    "minRoundDurationMs_DE": 5000,
    "autoplayEnabled_GB": false,
    "autoplayEnabled_DE": false,
    "turboEnabled_GB": false,
    "celebrateBelowStake_GB": false,
    "serverSideRejectBuyModeWhenDisabled": true
  },

  "marketStatus": {
    "buyBanned": ["GB", "NL", "DE"],
    "buyBannedMechanism": {"GB": "supplier/aggregator notifications + LCCP social responsibility; no named RTS clause", "NL": "KSA classifies buy as automatic play", "DE": "GlueStV 2021 s22a EUR1 max stake per game makes it impossible"},
    "buyPermitted": ["MT", "CA", "ON", "NZ", "IN", "SE"],
    "buyStatusUndetermined": ["BE", "IT", "DK", "AU"],
    "germanRules": {"maxStakePerGameEUR": 1.00, "minGameDurationSeconds": 5, "autoplayBanned": true, "currencyEuroCentOnly": true},
    "ukgcRts": {"14B": "no cancel-withdrawal", "14C": "no simultaneous slots", "14D": "min 2.5s per game cycle", "14E": "no player-led speed-up (turbo/quickspin/slamstop)", "14F": "no celebration of return <= total stake", "14G": "min 5s for non-slot casino, from 17 Jan 2025", "8C": "no autoplay"}
  }
}
```

---

## GAPS

- **No primary provider math report was obtainable.** Every per-tier buy RTP above comes from review sites reproducing the in-game buy menu, not from a certified PAR sheet. Settled by: a GLI/BMM certification report or a provider's operator-facing game spec sheet for any one of the Hacksaw/Nolimit titles.
- **Pragmatic Play does not publish the ante-bet trigger multiplier.** "Doubles your chance" is marketing copy; the only measured before/after pair found (Starlight Princess Super Scatter, 1 in 200 → 1 in 130 = ×1.538) contradicts it. Settled by: a game info screen or math report stating the FS probability with ante ON.
- **Gates of Olympus Super Scatter RTP labelling is ambiguous.** The values 96.50 / 95.50 / 94.50 reported as base / ante / buy are also exactly Pragmatic's standard three-band RTP ladder. Cannot tell which reading is correct. Settled by: the in-game paytable text.
- **Darkness's three published RTPs are mutually inconsistent** with a single feature distribution (§4.4, 3.0% gap). Cannot tell whether the boost mode, the buy mode, or the natural mode is the retuned one. Settled by: per-mode feature EV figures from Print Studios.
- **Whether payouts under an active ante are indexed to the base bet or to the ante-inclusive total bet** was not confirmed from any primary source. The §4.2 identity assumes base-bet indexing; the neutral-`k` numbers change materially under the other convention. Settled by: a game rules screen showing a win amount at a known ante-on stake.
- **No source read for buy-menu animation timings, easing curves, or confirmation-dialog copy.** All §8.3 millisecond figures are `[ESTIMATE]`. Settled by: frame-stepped capture of a Hacksaw or Nolimit buy menu at a known fps.
- **Nested-buy pricing when a booster stacks on a buy** (e.g. xBet at +250% while purchasing a 100x bonus) was inferred, not read. Whether the surcharge applies to the buy price or only to the base stake is unconfirmed. Settled by: an in-game price readout with xBet toggled.
- **Bonus buy legal status in Belgium, Italy, Denmark and Australia** was not established from any regulator source. Settled by: the relevant national technical standards documents.
- **The exact Dutch statutory article** the KSA relies on was not found; only the "automatic play" reasoning was reported second-hand. Settled by: the Besluit kansspelen op afstand text or a KSA guidance note.
- **UK: no evidence found of an explicit feature-buy prohibition in any published UKGC instrument.** The RTS (Feb 2021, updated Jul 2023) and the Jan-2025 remote game design changes do not mention it. The ban appears to operate through supplier notifications plus LCCP social-responsibility duties. Settled by: an LCCP provision or Commission guidance note naming feature buys.
- **Release years marked `~` in §10** were not individually verified. Verified directly: Wanted Dead or a Wild 29 Sep 2021, Chaos Crew 2 28 Sep 2023, Le Bandit 24 Aug 2023, Cursed Crypt 6 Jun 2024, Relax Bonus Reels 13 Oct 2025.
- **σ values in §7.4 are `[ESTIMATE]`.** Only the cap probabilities are measured; total per-round payout variance was not published for any title.
- **Stake Engine `run.py` default simulation counts** were not read; the §7.4 budget table is derived from the SE formula, not from SDK defaults.

---

## Sources

[1] https://legacy-pac.org/slot-machine-bonus-buy-cost-analysis-unveiling-the-true-value-behind-instant-feature-access/
[2] https://raw.githubusercontent.com/StakeEngine/math-sdk/main/games/0_0_expwilds/game_config.py
[3] https://www.bigwinboard.com/mental-2-nolimit-city-slot-review/
[4] https://nolimitcity.com/games/fire-in-the-hole-3
[5] https://hideousslots.com/slot-review/drop-em/
[6] https://www.bigwinboard.com/le-bandit-hacksaw-gaming-slot-review/
[7] https://www.bigwinboard.com/cursed-crypt-hacksaw-gaming-slot-review/
[8] https://www.bigwinboard.com/chaos-crew-2-hacksaw-gaming-slot-review/
[9] https://www.bigwinboard.com/brick-snake-2000-nolimit-city-slot-review/
[10] https://hideousslots.com/slot-review/mental-2/
[11] https://www.bigwinboard.com/wanted-dead-or-a-wild-hacksaw-gaming-slot-review/
[12] https://www.bigwinboard.com/hop-n-pop-hacksaw-gaming-slot-review/
[13] https://www.bigwinboard.com/pirots-4-elk-studios-slot-review/
[14] https://www.bigwinboard.com/zeus-vs-hades-gods-of-war-pragmatic-play-slot-review/
[15] https://www.bigwinboard.com/sweet-bonanza-1000-pragmatic-play-slot-review/
[16] https://www.bigwinboard.com/sugar-rush-1000-pragmatic-play-slot-review/
[17] https://www.bigwinboard.com/starlight-princess-1000-pragmatic-play-slot-review/
[18] https://www.bigwinboard.com/gates-of-olympus-1000-pragmatic-play-slot-review/
[19] https://www.bigwinboard.com/money-train-4-relax-gaming-slot-review/
[20] https://www.bigwinboard.com/big-bamboo-push-gaming-slot-review/
[21] https://www.bigwinboard.com/darkness-print-studios-slot-review/
[22] https://www.bigwinboard.com/money-jar-slotmill-slot-review/
[23] https://fruityslots.com/slots/reviews/fire-in-the-hole-3-slot/
[24] https://www.bigwinboard.com/san-quentin-2-death-row-nolimit-city-slot-review/
[25] https://www.bigwinboard.com/death-becomes-you-hacksaw-gaming-slot-review/
[26] https://www.bigwinboard.com/razor-returns-push-gaming-slot-review/
[27] https://slotcatalog.com/en/slots/Gates-of-Olympus-1000
[28] https://igaming.whimsygames.co/blog/slot-math-design-rtp-volatility-bonus-buy-and-megaways-mechanics-explained/
[29] https://nolimitcity.com/games/fire-in-the-hole-2
[30] https://www.bigwinboard.com/gates-of-olympus-super-scatter-pragmatic-play-slot-review/
[31] https://fruityslots.com/slots/reviews/nitropolis-5/
[32] https://www.bigwinboard.com/max-win-machine-hacksaw-gaming-slot-review/
[33] https://starlight-princess-super-scat.readme.io/reference/starlight-princess-super-scatter-rtp-volatility
[34] https://www.relax-gaming.com/news/2025/10/relax-gaming-takes-slot-appeal-to-the-next-level-with-the-launch-of-bonus-reelstm
[35] https://bgaming.com/games/bonanza-billion
[36] https://www.olbg.com/slots/articles/thunderkick-slots
[37] https://slotgamedesign.com/2019/01/19/slot-math-tutorial-creating-par-sheets/
[38] https://stakeengine.github.io/math-sdk/math_docs/gamestate_section/configuration_section/betmode_overview/
[39] https://raw.githubusercontent.com/StakeEngine/math-sdk/main/games/0_0_ways/game_optimization.py
[40] https://raw.githubusercontent.com/StakeEngine/math-sdk/main/games/0_0_lines/game_optimization.py
[41] https://stakeengine.github.io/math-sdk/math_docs/optimization_section/optimization_algorithm/
[42] https://www.bigwinboard.com/fire-in-the-hole-2-nolimit-city-slot-review/
[43] https://www.bigwinboard.com/dark-spiral-hacksaw-gaming-slot-review/
[44] https://hideousslots.com/slot-review/rad-maxx/
[45] https://en.wikipedia.org/wiki/Confirmation_dialog
[46] https://stakeengine.github.io/math-sdk/rgs_docs/RGS/
[47] https://www.gamblingcommission.gov.uk/consultation-response/online-games-design-and-reverse-withdrawals/ogdrw-annex-1-summary-of-changes-to-rts
[48] https://www.wiggin.co.uk/insight/remote-game-design-changes-taking-effect-17-january-2025/
[49] https://www.bigwinboard.com/ukgc-set-to-ban-the-bonus-buy-feature/
[50] https://intikkertje.nl/bonus-buy-verboden-in-nederland/
[51] https://www.gesetze-bayern.de/Content/Document/StVGlueStV2021-22a
[52] https://www.casinowizard.com/bonus-buy-slots/
[53] https://www.bigwinboard.com/bonus-buy-slots/
[54] https://raw.githubusercontent.com/StakeEngine/math-sdk/main/games/0_0_ways/game_config.py
[55] https://stakeengine.github.io/math-sdk/math_docs/gamestate_section/configuration_section/betmode_dist/
[56] https://github.com/StakeEngine/web-sdk
