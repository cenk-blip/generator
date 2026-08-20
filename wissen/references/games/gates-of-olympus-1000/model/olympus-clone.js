/* ============================================================
   OLYMPUS-CLONE â€” math model of the Gates of Olympus 1000 mechanic set,
   re-capped at 10 000x. Pure logic, no rendering. Runs in Node and browser.

   Mechanics taken from the in-game rules screens (see ../CLONE-SPEC.md):
     6x5 scatter-pays, min 8 symbols, unlimited tumble
     multiplier orbs, 16 discrete values
       base game : orb values on screen are SUMMED, the sum MULTIPLIES the sequence win
       free spins: orb values are ADDED to a persistent global multiplier, but only
                   when the spin ends in a win; the global then multiplies the win
     free spins : 4+ scatters -> 15 spins, 3+ scatters during the round -> +5
     ante 1.25x doubles natural trigger chance and disables the buy
     buy 100x guarantees 4 scatters

   DIFFERENCE FROM THE ORIGINAL: max win capped at 10 000x, not 15 000x.

   Randomness: injected rng() -> [0,1). Never Math.random in the outcome path.
   ============================================================ */
'use strict';

const CFG = {
  COLS: 6,
  ROWS: 5,
  CELLS: 30,
  MIN_CLUSTER: 8,
  MAX_WIN_X: 10000,

  // Paytable in x total bet, read off the rules screen and converted at bet $2.00.
  // Bands: [8-9, 10-11, 12-30]
  PAYS: {
    crown:     [10,   25,   50],
    hourglass: [2.5,  10,   25],
    ring:      [2,    5,    15],
    chalice:   [1.5,  2,    12],
    gemRed:    [1,    1.5,  10],
    gemPurple: [0.8,  1.2,  8],
    gemYellow: [0.5,  1,    5],
    gemGreen:  [0.4,  0.9,  4],
    gemBlue:   [0.25, 0.75, 2],
  },

  // Scatter pays by count anywhere on screen
  SCATTER_PAYS: { 4: 3, 5: 5, 6: 100 },

  // --- TUNABLES: these are what calibration solves for ---------------------
  // Flatter than a first guess suggests: with min-cluster 8 out of 30 cells, a
  // steep weight table makes the common gems hit 8+ far too often. Flattening
  // is the primary hit-rate lever for a scatter-pays grid.
  BASE_WEIGHTS: {
    gemBlue: 14, gemGreen: 13, gemYellow: 12, gemPurple: 11, gemRed: 10,
    chalice: 9, ring: 8, hourglass: 7, crown: 6,
  },
  // Separate free-spins reel set ("spezielle Walzen" per the rules screen).
  // Slightly steeper than base: the feature is allowed to hit more often.
  FS_WEIGHTS: {
    gemBlue: 19, gemGreen: 16, gemYellow: 14, gemPurple: 12, gemRed: 10,
    chalice: 9, ring: 8, hourglass: 7, crown: 6,
  },

  // Solved from targets, see ../CALIBRATION.md:
  //   P(>=4 scatters on a board) = 1/220  ->  Poisson lambda ~0.66 over 30 cells
  P_SCATTER: 0.0168,      // per-cell probability of a scatter, base game
  P_SCATTER_ANTE: 0.0336, // ante doubles the natural trigger chance
  //   owner observes retrigger ~1 in 15 buys -> P(>=3 scatters per FS spin) = 0.0046
  //   -> Poisson lambda ~0.33 over 30 cells
  P_SCATTER_FS: 0.0110,

  // Balance solve (see ../CALIBRATION.md Â§2): with trigger 1-in-281 and a 100x buy,
  // the feature must carry 34.3 RTP points and the base 62.2, which requires
  // mean_bonus / base_only = 1.55. The orb density split is the lever that gets there:
  // orbs multiply a single sequence in the base game but ACCUMULATE across the whole
  // free-spins round, so moving orb density from base to feature is strongly non-linear.
  P_ORB: 0.020,           // per-cell probability of a multiplier orb, base game
  P_ORB_FS: 0.140,        // much denser on the free-spins reel set

  ORB_VALUES:  [2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 50, 100, 250, 500, 1000],
  // Shape: heavy on 2-5 (matches both the observed free-spins round and the owner's
  // 7-year recollection), long thin tail. Top values raised slightly versus the first
  // pass so the 10 000x cap stays reachable.
  ORB_WEIGHTS: [3000, 2200, 1500, 1400, 900, 600, 450, 320, 270, 190, 145, 90, 42, 18, 8, 3.4],

  FREESPINS: { trigger: 4, spins: 15, retriggerScatters: 3, retriggerSpins: 5, maxSpins: 400 },
  BUY: { priceX: 100, guaranteedScatters: 4 },
  ANTE: { betMultiplier: 1.25 },

  PAY_SCALE: 0.9046,         // global paytable scale, solved for target RTP
};

// ---------------------------------------------------------------- helpers
function buildCum(weightsObj) {
  const ids = Object.keys(weightsObj);
  const cum = [];
  let t = 0;
  for (const id of ids) { t += weightsObj[id]; cum.push(t); }
  return { ids, cum, total: t };
}
function pickCum(rng, c) {
  const r = rng() * c.total;
  for (let i = 0; i < c.cum.length; i++) if (r < c.cum[i]) return c.ids[i];
  return c.ids[c.ids.length - 1];
}
function buildOrbCum() {
  const cum = []; let t = 0;
  for (const w of CFG.ORB_WEIGHTS) { t += w; cum.push(t); }
  return { cum, total: t };
}
let _baseCum = null, _fsCum = null, _orbCum = null;
function refreshCums() {
  _baseCum = buildCum(CFG.BASE_WEIGHTS);
  _fsCum = buildCum(CFG.FS_WEIGHTS);
  _orbCum = buildOrbCum();
}
refreshCums();

function pickOrbValue(rng) {
  const r = rng() * _orbCum.total;
  for (let i = 0; i < _orbCum.cum.length; i++) if (r < _orbCum.cum[i]) return CFG.ORB_VALUES[i];
  return CFG.ORB_VALUES[CFG.ORB_VALUES.length - 1];
}

// A cell is: a paying symbol id (string) | 'SC' | negative number = orb value
function drawCell(rng, mode) {
  const isFS = mode === 'fs';
  const pOrb = isFS ? CFG.P_ORB_FS : CFG.P_ORB;
  const pSc = mode === 'ante' ? CFG.P_SCATTER_ANTE : isFS ? CFG.P_SCATTER_FS : CFG.P_SCATTER;
  const r = rng();
  if (r < pOrb) return -pickOrbValue(rng);
  if (r < pOrb + pSc) return 'SC';
  return pickCum(rng, isFS ? _fsCum : _baseCum);
}

function fillBoard(rng, mode) {
  const b = new Array(CFG.CELLS);
  for (let i = 0; i < CFG.CELLS; i++) b[i] = drawCell(rng, mode);
  return b;
}

function band(count) { return count >= 12 ? 2 : count >= 10 ? 1 : 0; }

// Returns { win, winners:Set<symbolId> } for paying symbols only
function evaluate(board) {
  const counts = {};
  for (let i = 0; i < board.length; i++) {
    const c = board[i];
    if (typeof c !== 'string' || c === 'SC') continue;
    counts[c] = (counts[c] || 0) + 1;
  }
  let win = 0; const winners = new Set();
  for (const sym in counts) {
    const n = counts[sym];
    if (n < CFG.MIN_CLUSTER) continue;
    const pay = CFG.PAYS[sym][band(n)];
    if (pay > 0) { win += pay * CFG.PAY_SCALE; winners.add(sym); }
  }
  return { win, winners };
}

function countScatters(board) {
  let n = 0;
  for (let i = 0; i < board.length; i++) if (board[i] === 'SC') n++;
  return n;
}
function sumOrbs(board) {
  let s = 0;
  for (let i = 0; i < board.length; i++) if (typeof board[i] === 'number') s += -board[i];
  return s;
}

/* One tumble sequence. Winning symbols are removed and refilled until no win.
   Orbs and scatters are never part of a cluster, so they persist and accumulate.
   Returns { seqWin (pre-multiplier), orbSum, scatters, tumbles } */
function tumbleSequence(rng, mode, board) {
  let seqWin = 0, tumbles = 0;
  for (;;) {
    const ev = evaluate(board);
    if (ev.win <= 0) break;
    seqWin += ev.win;
    tumbles++;
    for (let i = 0; i < board.length; i++) {
      const c = board[i];
      if (typeof c === 'string' && c !== 'SC' && ev.winners.has(c)) board[i] = drawCell(rng, mode);
    }
    if (tumbles > 200) break; // safety, should never trigger
  }
  return { seqWin, orbSum: sumOrbs(board), scatters: countScatters(board), tumbles };
}

/* Free spins round. Global multiplier accumulates on winning spins only. */
function runFreeSpins(rng, award) {
  let left = award, done = 0, total = 0, M = 0, maxM = 0;
  let retriggers = 0;
  while (left > 0 && done < CFG.FREESPINS.maxSpins) {
    left--; done++;
    const board = fillBoard(rng, 'fs');
    const r = tumbleSequence(rng, 'fs', board);
    if (r.seqWin > 0) {
      M += r.orbSum;              // orbs contribute only on a winning spin
      if (M > maxM) maxM = M;
      total += r.seqWin * (M > 0 ? M : 1);
    }
    if (r.scatters >= CFG.FREESPINS.retriggerScatters) {
      left += CFG.FREESPINS.retriggerSpins; retriggers++;
    }
    if (total >= CFG.MAX_WIN_X) return { win: CFG.MAX_WIN_X, spins: done, maxM, retriggers, capped: true };
  }
  return { win: total, spins: done, maxM, retriggers, capped: false };
}

/* One base spin. mode: 'base' | 'ante' */
function playSpin(rng, mode) {
  const board = fillBoard(rng, mode || 'base');
  const r = tumbleSequence(rng, mode || 'base', board);
  let win = r.seqWin;
  if (win > 0 && r.orbSum > 0) win *= r.orbSum;   // base rule: sum of orbs multiplies the sequence
  const sc = Math.min(r.scatters, 6);
  if (CFG.SCATTER_PAYS[sc]) win += CFG.SCATTER_PAYS[sc] * CFG.PAY_SCALE;
  let fs = null;
  if (sc >= CFG.FREESPINS.trigger) {
    fs = runFreeSpins(rng, CFG.FREESPINS.spins);
    win += fs.win;
  }
  return { win: Math.min(win, CFG.MAX_WIN_X), triggered: !!fs, fs, scatters: sc, orbSum: r.orbSum, tumbles: r.tumbles };
}

/* Bought feature: guaranteed 4 scatters, so the round starts in free spins. */
function playBuy(rng) {
  const fs = runFreeSpins(rng, CFG.FREESPINS.spins);
  return { win: Math.min(fs.win, CFG.MAX_WIN_X), fs };
}

module.exports = { CFG, playSpin, playBuy, runFreeSpins, tumbleSequence, fillBoard, evaluate, refreshCums, pickOrbValue };




