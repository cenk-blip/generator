/* Simulator + calibrator for olympus-clone.
   Usage: node sim.js [baseSpins] [buys] [payScale]
   Reports everything the math playbook's acceptance checklist requires. */
'use strict';
const G = require('./olympus-clone.js');
const C = G.CFG;

function makeRng(seed) {
  let a = seed >>> 0;
  return function () {
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

const EDGES = [0, 1, 5, 20, 50, 100, 500, 1000, Infinity];
const NAMES = ['0 (dead)', '0-1x', '1-5x', '5-20x', '20-50x', '50-100x', '100-500x', '500-1000x', '1000x+'];
function bucketOf(x) {
  if (x === 0) return 0;
  for (let i = 1; i < EDGES.length; i++) if (x <= EDGES[i]) return i;
  return EDGES.length - 1;
}
const f2 = (n) => n.toFixed(2);
const pc = (n) => (n * 100).toFixed(3) + '%';

const N = parseInt(process.argv[2], 10) || 1000000;
const B = parseInt(process.argv[3], 10) || 200000;
if (process.argv[4]) C.PAY_SCALE = parseFloat(process.argv[4]);

console.log(`OLYMPUS-CLONE  6x5 scatter-pays  cap ${C.MAX_WIN_X}x  PAY_SCALE=${C.PAY_SCALE}`);
console.log(`p_orb base=${C.P_ORB} fs=${C.P_ORB_FS}  p_scatter base=${C.P_SCATTER} fs=${C.P_SCATTER_FS}`);
console.log('');

// ---------- BASE ----------
const rng = makeRng(20260808);
const cnt = new Float64Array(EDGES.length), sum = new Float64Array(EDGES.length);
let total = 0, sq = 0, hits = 0, trig = 0, caps = 0, max = 0, gte1000 = 0, tumblesTot = 0;
const t0 = Date.now();
for (let i = 0; i < N; i++) {
  const r = G.playSpin(rng, 'base');
  const x = r.win;
  total += x; sq += x * x;
  if (x > 0) hits++;
  if (x > max) max = x;
  if (x >= 1000) gte1000++;
  if (x >= C.MAX_WIN_X) caps++;
  if (r.triggered) trig++;
  tumblesTot += r.tumbles;
  const b = bucketOf(x); cnt[b]++; sum[b] += x;
}
const secs = ((Date.now() - t0) / 1000).toFixed(1);
const rtp = total / N, sd = Math.sqrt(sq / N - rtp * rtp);

console.log(`=== BASE GAME — ${N.toLocaleString('en-US')} spins (${secs}s) ===`);
console.log(`RTP            : ${pc(rtp)}   (SE +/- ${(sd / Math.sqrt(N) * 100).toFixed(3)}pp)`);
console.log(`Hit rate       : ${pc(hits / N)}`);
console.log(`Avg win / hit  : ${f2(rtp / (hits / N))}x`);
console.log(`SD per spin    : ${f2(sd)}x     CV ${f2(sd / rtp)}`);
console.log(`Avg tumbles    : ${f2(tumblesTot / N)}`);
console.log(`FS trigger     : ${trig ? '1 in ' + (N / trig).toFixed(1) : 'none'}`);
console.log(`Max observed   : ${f2(max)}x   cap hits ${caps}${caps === 0 ? '   <-- CAP NEVER REACHED' : ''}`);
console.log(`P(win>=1000x)  : ${gte1000 ? '1 in ' + (N / gte1000).toFixed(0) : '0 observed'}`);
console.log('');
console.log('BUCKET          |      count |    freq% |  RTP share%');
console.log('----------------+------------+----------+------------');
for (let i = 0; i < EDGES.length; i++) {
  console.log(NAMES[i].padEnd(15) + ' | ' + cnt[i].toLocaleString('en-US').padStart(10) +
    ' | ' + (cnt[i] / N * 100).toFixed(3).padStart(7) + '% | ' + (sum[i] / total * 100).toFixed(3).padStart(10) + '%');
}

// ---------- BUY ----------
console.log('');
const rng2 = makeRng(20260809);
const vals = new Float64Array(B);
let bsum = 0, bmax = 0, bcap = 0, b1000 = 0, retrig = 0, mSum = 0, spinsSum = 0;
const bcnt = new Float64Array(EDGES.length), bsm = new Float64Array(EDGES.length);
for (let i = 0; i < B; i++) {
  const r = G.playBuy(rng2);
  const x = r.win;
  vals[i] = x; bsum += x;
  if (x > bmax) bmax = x;
  if (x >= 1000) b1000++;
  if (x >= C.MAX_WIN_X) bcap++;
  if (r.fs.retriggers > 0) retrig++;
  mSum += r.fs.maxM; spinsSum += r.fs.spins;
  const b = bucketOf(x); bcnt[b]++; bsm[b] += x;
}
const sorted = Array.from(vals).sort((a, b) => a - b);
const q = (p) => sorted[Math.min(B - 1, Math.floor(p * B))];

console.log(`=== BOUGHT FEATURE — ${B.toLocaleString('en-US')} buys @ ${C.BUY.priceX}x ===`);
console.log(`Mean payout    : ${f2(bsum / B)}x     ->  buy RTP ${pc((bsum / B) / C.BUY.priceX)}`);
console.log(`Median         : ${f2(q(0.5))}x`);
console.log(`p90 / p99      : ${f2(q(0.90))}x / ${f2(q(0.99))}x`);
console.log(`p99.9 / p99.99 : ${f2(q(0.999))}x / ${f2(q(0.9999))}x`);
console.log(`Max observed   : ${f2(bmax)}x    cap hits ${bcap}${bcap ? ' (1 in ' + (B / bcap).toFixed(0) + ')' : ''}`);
console.log(`P(bonus>=1000x): ${b1000 ? '1 in ' + (B / b1000).toFixed(0) : '0 observed'}`);
console.log(`Retrigger rate : ${retrig ? '1 in ' + (B / retrig).toFixed(1) + ' buys' : 'none'}   <-- owner observes ~1 in 15`);
console.log(`Avg spins/round: ${f2(spinsSum / B)}   avg peak multiplier ${f2(mSum / B)}x`);
console.log('');
console.log('BONUS BUCKET    |      count |    freq% |  share of value%');
console.log('----------------+------------+----------+-----------------');
for (let i = 0; i < EDGES.length; i++) {
  console.log(NAMES[i].padEnd(15) + ' | ' + bcnt[i].toLocaleString('en-US').padStart(10) +
    ' | ' + (bcnt[i] / B * 100).toFixed(3).padStart(7) + '% | ' + (bsm[i] / bsum * 100).toFixed(3).padStart(15) + '%');
}
console.log('');
console.log(`REACHABILITY: p99.99 ${f2(q(0.9999))}x vs cap ${C.MAX_WIN_X}x -> ratio ${f2(C.MAX_WIN_X / q(0.9999))} ` +
  (C.MAX_WIN_X / q(0.9999) <= 3 ? '(PASS)' : '(FAIL - cap too far out)'));
console.log(`TARGET RTP 96.50%  ->  suggested PAY_SCALE = ${(C.PAY_SCALE * 0.9650 / rtp).toFixed(6)}`);
