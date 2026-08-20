# Hyper Play — Provider Dossier

**Status: DRAFT IN PROGRESS — research ongoing. Sections marked `[researching]` are incomplete.**

Disambiguation, resolved up front:

| Name collision | What it actually is | Relevant? |
|---|---|---|
| **Hyper Play** (two words) | Slot studio publishing on Stake / Stake Engine. Game slugs carry the `hyper-` studio prefix (e.g. `stake.us/casino/games/hyper-fruit-fall`). | **YES — this is the target** |
| **HyperPlay** (one word, web3) | Web3 game launcher / desktop client (hyperplay.xyz). Nothing to do with slots. | No |
| **HyperPlay** (Pragmatic Play feature) | Turbo/skip-animation spin mode rolled across Pragmatic Play's catalogue from mid-2025. A *feature name*, not a studio. | No |
| **Hyper Strike / Hyper Gold / Hyper Xplorer** | Gameburger Studios (Games Global). Different company. | No |
| **Hyper Gems** | Dream Play. Different company. | No |

---

## 1. Studio profile

| Field | Value | Confidence |
|---|---|---|
| Studio name | Hyper Play | [OFFICIAL] — credited as game provider on Stake game pages |
| Exists as a slot studio | **CONFIRMED** — "Fruit Fall … by Hyper Play" listed on stake.us | [OFFICIAL] |
| Stake game-slug prefix | `hyper-` | [OFFICIAL] |
| Founded | Not published. No corporate site, no press kit, no LinkedIn, no regulator listing found. | [DERIVED] |
| Team size | Not published | — |
| Licensing | Games run under the **Stake Engine RGS** licence umbrella (Curaçao), not under a Hyper Play licence of its own. No B2B supplier licence (MGA/UKGC/Romania/Greece) found in any register. | [DERIVED] |
| Distribution | Stake.com / Stake.us **only**. Not present on any non-Stake operator, and absent from every major slot aggregator database (SlotCatalog, SlotsLaunch, Casino Guru, VegasSlotsOnline, BigWinBoard). | [DERIVED] |
| **Stake Engine relationship** | **PUBLISHES ON STAKE ENGINE — and is Stake-exclusive in practice.** Titles carry the `hyper-` studio slug prefix on Stake and sit in Stake's `only-on-stake` collection. Same pattern as Titan Gaming / Colorful Play / Paperclip Gaming / Valkyrie / Massive Studios — all Stake Engine third-party studios. | [OFFICIAL] slug + collection membership; [DERIVED] exclusivity |
| Release cadence | Unknown — only one title has surfaced publicly, so cadence cannot be measured. | — |
| Catalogue size | **1 title publicly verifiable** (Fruit Fall). Almost certainly a handful more exist behind Stake's provider filter, which is not crawlable. Treat catalogue as **1–6, unknown**. | [DERIVED] |

**Headline finding: this is a micro-studio with essentially no public footprint.** Unlike Titan Gaming (~60 titles, aggregator-indexed) or Paperclip Gaming, Hyper Play has no studio website, no press coverage, no aggregator presence, and exactly one indexable game page. Everything below is what could be extracted from that one page plus Stake's own metadata. This is a *finding*, not a gap in effort.

---

## 2. Catalogue table

Only one title is publicly verifiable. Empty cells are genuinely unknown, not omitted.

| Title | Year | Grid | Pay model | Ways/Lines | Mechanics | RTP | Max win x | Vol | Hit freq | Bonus 1-in-N | Buy price |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **Fruit Fall** (`hyper-fruit-fall`) | 2025–26 [DERIVED, from "New Releases" placement] | | Cascade / tumble [OFFICIAL] | | Cascading reels [OFFICIAL]; farm-fruit theme [OFFICIAL] | **96.70%** [DERIVED from Stake's stated **3.30% house edge** — OFFICIAL] | | | | | |

**Titles that are NOT Hyper Play** — do not add these by mistake, they recur in searches:
Hyper Strike / Hyper Gold / Hyper Xplorer (Gameburger, Games Global) · Hyper Gems (Dream Play) · Hyper Respins (ReelPlay) · Hyper Wins (RTG) · Hypernova Megaways (Reflex/other).

---

## 3. Mechanic vocabulary

[researching]

---

## 4. Math profile

[researching]

**Multiplier model — COMPOUND vs ADDITIVE:** [researching] — this is the single most decision-relevant fact and is not yet verified.

---

## 5. Feel signature

[researching]

---

## 6. RECORDING SHORTLIST

[researching — this is the payload section and will be written last, once the catalogue is established.]

---

## 7. BUILD PARAMETERS

```json
{
  "studio": "Hyper Play",
  "status": "draft",
  "catalogue": [],
  "math_profile": {}
}
```

---

## 8. GAPS

- Entire catalogue beyond `Fruit Fall` unknown.
- Stake blocks automated fetch (HTTP 403) on `stake.com` / `stake.us` — the studio group page must be read in a real browser.
