# Stake Engine Web SDK — Front-End Architecture for a Publishable Slot

Source of truth for every `[MEASURED]` value below: `github.com/StakeEngine/web-sdk` @ commit `1843d60cedb94b390e641b563f32ad64353bec5e` (2025-11-28, `main`), read from a local shallow clone, plus the live approval/RGS docs at `stake-engine.com/docs` (read 2026-08-08). `[DERIVED]` = arithmetic I ran on those constants. Sample game used throughout: `apps/ways` (cascading/fall-in board) and `apps/lines` (classic spinning strip), because those two cover both reel engines the SDK ships.

---

## 1. Stack & pinned versions

| Item | Value | Confidence | Src |
|---|---|---|---|
| Renderer | PixiJS 8 (`preference: 'webgpu'`, WebGL fallback) | [MEASURED] | [11] |
| UI framework | Svelte 5 (`5.20.5`), runes (`$state`/`$derived`/`$effect`) | [MEASURED] | [1][33] |
| App shell | SvelteKit `2.17.3`, `adapter-static` | [MEASURED] | [33][29] |
| Bundler | Vite `6.2.0` | [MEASURED] | [33] |
| Monorepo | TurboRepo, pnpm `10.5.0` | [MEASURED] | [1] |
| Node | `22.16.0` (repo README) / `18.18.0` (stale web docs) | [MEASURED] | [1] vs [34] |
| State machine | XState v5 (`setup()` / `fromPromise` / `createActor`) | [MEASURED] | [6][7] |
| Skeletal animation | `@esotericsoftware/spine-pixi-v8` | [MEASURED] | [12] |
| Audio | Howler (single audio sprite + `Howler.ctx`) | [MEASURED] | [13] |
| i18n | Lingui `5.2.0`, 16 languages | [MEASURED] | [33][19] |
| Component workbench | Storybook + `@storybook/addon-svelte-csf 5.0.5` | [MEASURED] | [33] |
| Bridge lib | `pixi-svelte` (in-repo package, also on npm) | [MEASURED] | [1] |

`PIXI.Application.init()` options actually used, verbatim from `InitialiseApplication.svelte` [11] [MEASURED]:

```ts
await context.stateApp.pixiApplication.init({
    autoDensity: true,
    backgroundAlpha: 0,
    hello: true,
    multiView: false,
    antialias: true,
    clearBeforeRender: true,
    preference: 'webgpu',
    powerPreference: 'high-performance',
    resolution: devicePixelRatio.current,
    resizeTo: window,
});
// to prevent that you can't scroll the page with touch on the canvas.
context.stateApp.pixiApplication.renderer.events.autoPreventDefault = false;
context.stateApp.pixiApplication.renderer.canvas.style.touchAction = 'auto';
```
— *StakeEngine/web-sdk, `packages/pixi-svelte/src/lib/components/InitialiseApplication.svelte`* [11]

No fixed ticker FPS is set anywhere; the game runs at Pixi's default `requestAnimationFrame` rate (60 Hz on most panels, 120 Hz on high-refresh) [MEASURED — absence of `ticker.maxFPS` in the whole repo].

---

## 2. Repository layout

| Path | Role | Notable contents |
|---|---|---|
| `apps/lines` | 5×3 payline sample, **spinning** reels | 52 files under `src` |
| `apps/ways` | 5×3 ways sample, **cascading** (fall-in) reels | same shape |
| `apps/cluster` | cluster-pays sample | tumble events |
| `apps/scatter` | scatter-pays sample | — |
| `apps/price` | "price"/collect sample, spinning reels | has `winLevelMap[10]` forced max-win path |
| `apps/number-picker` | non-reel sample (1.4 MB assets vs 54 MB) | proof the book/event model is not slot-specific |
| `packages/pixi-svelte` | declarative Pixi wrappers (`Container`, `Sprite`, `SpineProvider`, `Particles`, `BitmapText`…) 24 components | `createApp`, `assetLoad` |
| `packages/utils-slots` | reel engines: `createReelForSpinning`, `createReelForCascading`, `createEnhanceBoard*` | all spin timing lives here |
| `packages/utils-book` | `createPlayBookUtils` (`playBookEvent`/`playBookEvents`), `recordBookEvent` | |
| `packages/utils-event-emitter` | ~55-line pub/sub, sync + async broadcast | |
| `packages/utils-xstate` | primary actors + 3 intermediate machines + game actor | |
| `packages/utils-layout` | `createLayout` — the entire responsive system, 1 file | |
| `packages/utils-sound` | Howler players: `music` / `loop` / `once` | |
| `packages/state-shared` | 9 global `$state` stores (`stateBet`, `stateUi`, `stateConfig`, `stateUrl`…) | |
| `packages/rgs-requests` + `rgs-fetcher` | 5 RGS calls, OpenAPI-generated `schema.ts` | |
| `packages/components-ui-pixi` | canvas UI: 4 layout variants + 15 buttons | |
| `packages/components-ui-html` | modals/dialogs in DOM | |

Per-app source is small: `apps/ways/src` is **1.7 MB / 68 files**; `apps/ways/static` is **54 MB** [MEASURED]. That ratio is the whole story of this SDK — the code is thin, the assets are the product.

---

## 3. The book / event data model

A **book** is one RGS round. It is pre-computed by the Python math SDK, stored as a line in a `.jsonl.zst` file, and picked by weight from a CSV lookup table [23].

| Field | Type | Meaning | Confidence |
|---|---|---|---|
| `id` | int | simulation number; **this is the replay `event` id** | [MEASURED][23] |
| `payoutMultiplier` | int | ×100 scaled — `1150` = 11.5× | [MEASURED][23] |
| `events` | list<dict> | the ordered animation script | [MEASURED][23] |
| `criteria`, `baseGameWins`, `freeGameWins` | extra | present in sample data, not required | [MEASURED][1] |

Amount scaling — three different multipliers coexist, and mixing them up is the #1 porting bug:

| Layer | Constant | Value | Meaning |
|---|---|---|---|
| RGS wire | `API_AMOUNT_MULTIPLIER` | `1_000_000` | `1000000` = $1.00 (6 dp) |
| Book events | `BOOK_AMOUNT_MULTIPLIER` | `100` | `100` = 1× the bet |
| Fiat floor | `SMALLEST_FIAT_UNIT` | `0.01` | — |

[MEASURED] `packages/constants-shared/bet.ts` [25]. Conversion helper, verbatim [35]:

```ts
export const bookEventAmountToBetAmountMultiplier = (bookEventAmount: number) =>
	bookEventAmount / BOOK_AMOUNT_MULTIPLIER;

export const bookEventAmountToNormalisedAmount = (bookEventAmount: number) => {
	const betAmountMultiplier = bookEventAmountToBetAmountMultiplier(bookEventAmount);
	return stateBet.wageredBetAmount * betAmountMultiplier;
};
```
— *StakeEngine/web-sdk, `packages/utils-shared/amount.ts`*

### 3.1 Real book, verbatim

```ts
{
  id: 1,
  payoutMultiplier: 0.0,
  events: [
    { index: 0, type: 'reveal',
      board: [
        [{ name: 'H1' }, { name: 'H1' }, { name: 'L4' }, { name: 'L4' }, { name: 'L4' }],
        [{ name: 'H1' }, { name: 'H1' }, { name: 'L4' }, { name: 'L4' }, { name: 'H3' }],
        [{ name: 'L2' }, { name: 'L2' }, { name: 'L3' }, { name: 'L3' }, { name: 'H2' }],
        [{ name: 'L3' }, { name: 'H2' }, { name: 'H2' }, { name: 'H5' }, { name: 'H5' }],
        [{ name: 'L3' }, { name: 'H2' }, { name: 'H2' }, { name: 'L2' }, { name: 'L2' }],
      ],
      paddingPositions: [216, 205, 195, 16, 65],
      gameType: 'basegame',
      anticipation: [0, 0, 0, 0, 0] },
    { index: 1, type: 'setTotalWin', amount: 0 },
    { index: 2, type: 'finalWin', amount: 0 },
  ],
  criteria: '0', baseGameWins: 0.0, freeGameWins: 0.0,
}
```
— *StakeEngine/web-sdk, `apps/ways/src/stories/data/base_books.ts`* [MEASURED]

Board arrays are **reel-major with 1 padding row top and bottom**: 5 reels × 5 entries = 3 visible rows (`BOARD_DIMENSIONS = { x: 5, y: INITIAL_BOARD[0].length - 2 }`) [4]. `anticipation` is a per-reel integer array — non-zero means "hold this reel"; the first non-zero index makes every reel from there on `noStop` (unslammable). `paddingPositions` are reel-strip offsets used to fill the blur strip so the fake symbols are strip-consistent.

### 3.2 BookEvent type union (ways), verbatim

```ts
type BookEventReveal = {
	index: number; type: 'reveal';
	board: RawSymbol[][]; paddingPositions: number[];
	anticipation: number[]; gameType: GameType;
};
type BookEventWinInfo = {
	index: number; type: 'winInfo'; totalWin: number;
	wins: { symbol: SymbolName; kind: number; win: number; positions: Position[];
	        meta: { lineIndex: number; multiplier: number; winWithoutMult: number;
	                globalMult: number; lineMultiplier: number } }[];
};
type BookEventSetWin      = { index: number; type: 'setWin';      amount: number; winLevel: number };
type BookEventFreeSpinEnd = { index: number; type: 'freeSpinEnd'; amount: number; winLevel: number };
```
— *StakeEngine/web-sdk, `apps/ways/src/game/typesBookEvent.ts`* [MEASURED]

Note `winLevel` arrives **from the math**, not computed on the client. The client-side threshold helper `createGetWinLevelDataByBookEventAmount` exists in `utils-shared/winLevel.ts` but no shipped sample uses it — every sample reads `winLevelMap[bookEvent.winLevel]` [MEASURED].

---

## 4. The three-layer event pipeline

```
RGS /wallet/play ──► book.state[] ──► playBookEvents()  (sequence(), strictly serial)
                                        └─► playBookEvent(e) ──► bookEventHandlerMap[e.type]
                                                                   └─► eventEmitter.broadcast(…)      (fire & forget)
                                                                   └─► eventEmitter.broadcastAsync(…) (await Promise.all)
                                                                          └─► Svelte components' subscribeOnMount handlers
```

`playBookEvents` verbatim [8]:

```ts
const playBookEvent = async (bookEvent: TBookEvent, bookEventContext: TBookEventContext) => {
	const bookEventHandler = bookEventHandlerMap?.[bookEvent.type];
	if (bookEventHandler) {
		if (debug) console.log(bookEvent);
		await bookEventHandler(bookEvent, bookEventContext);
	} else {
		console.error('Missing bookEventHandler in "bookEventHandlerMap" for: ', bookEvent);
	}
};

const playBookEvents = async (bookEvents, bookEventContext?) => {
	const finalBookEventContext = bookEventContext || {};
	await sequence(bookEvents, async (bookEvent) => {
		await playBookEvent(bookEvent, { ...finalBookEventContext, bookEvents });
	});
};
```
— *StakeEngine/web-sdk, `packages/utils-book/src/createPlayBookUtils.ts`*

The whole event bus is 55 lines [9]:

```ts
const subscriptions = new Set<EmitterEventHandler>();

const subscribeHandlerMap = (emitterEventHandlerMap) =>
	subscribeHandler((emitterEvent) => {
		const h = emitterEventHandlerMap?.[emitterEvent.type];
		if (h) return h(emitterEvent);
	});

const subscribeOnMount = (map) => { onMount(() => subscribeHandlerMap(map)); };

const broadcast = (e) => { subscriptions.forEach((h) => h(e)); };

const broadcastAsync = (e) => {
	const getPromises = () => Array.from(subscriptions).map((h) => h(e));
	return Promise.all(getPromises());
};
```
— *StakeEngine/web-sdk, `packages/utils-event-emitter/src/createEventEmitter.ts`*

Consequences worth internalising:
- **No unsubscribe on destroy.** `subscribeOnMount` returns the deleter from `onMount`, which Svelte calls on destroy — fine — but there is no topic index: every broadcast walks every subscriber. With ~20 components subscribed that is ~20 map lookups per event, negligible [DERIVED].
- **`broadcastAsync` awaits *all* subscribers**, so a single component that never resolves its `oncomplete` deadlocks the round. Every animation component uses the same `waitForResolve((resolve) => (oncomplete = resolve))` idiom to hand its resolver to the Spine `complete` listener.
- **Ordering inside a bookEvent is manual.** `broadcast` = "don't wait", `broadcastAsync` = "wait". That single distinction is the entire choreography language.

### 4.1 Event-handler registration pattern, verbatim

```ts
export const bookEventHandlerMap: BookEventHandlerMap<BookEvent, BookEventContext> = {
	reveal: async (bookEvent: BookEventOfType<'reveal'>, { bookEvents }: BookEventContext) => {
		const isBonusGame = checkIsMultipleRevealEvents({ bookEvents });
		if (isBonusGame) {
			eventEmitter.broadcast({ type: 'stopButtonEnable' });
			recordBookEvent({ bookEvent });
		}
		stateGame.gameType = bookEvent.gameType;
		await stateGameDerived.enhancedBoard.spin({ revealEvent: bookEvent });
		eventEmitter.broadcast({ type: 'soundScatterCounterClear' });
	},
	winInfo: async (bookEvent: BookEventOfType<'winInfo'>) => {
		eventEmitter.broadcast({ type: 'soundOnce', name: 'sfx_winlevel_small' });
		await sequence(bookEvent.wins, async (win) => {
			await animateSymbols({ positions: win.positions });
		});
	},
	setWin: async (bookEvent: BookEventOfType<'setWin'>) => {
		const winLevelData = winLevelMap[bookEvent.winLevel as WinLevel];
		eventEmitter.broadcast({ type: 'winShow' });
		winLevelSoundsPlay({ winLevelData });
		await eventEmitter.broadcastAsync({ type: 'winUpdate', amount: bookEvent.amount, winLevelData });
		winLevelSoundsStop();
		eventEmitter.broadcast({ type: 'winHide' });
	},
	...
};
```
— *StakeEngine/web-sdk, `apps/ways/src/game/bookEventHandlerMap.ts`* [MEASURED]

### 4.2 Component example, verbatim (the receiving half)

```svelte
<script lang="ts" module>
	import type { RawSymbol, Position } from '../game/types';
	export type EmitterEventBoard =
		| { type: 'boardSettle'; board: RawSymbol[][] }
		| { type: 'boardShow' }
		| { type: 'boardHide' }
		| { type: 'boardWithAnimateSymbols'; symbolPositions: Position[] };
</script>

<script lang="ts">
	const context = getContext();
	let show = $state(true);

	context.eventEmitter.subscribeOnMount({
		stopButtonClick: () => context.stateGameDerived.enhancedBoard.stop(),
		boardSettle: ({ board }) => context.stateGameDerived.enhancedBoard.settle(board),
		boardShow: () => (show = true),
		boardHide: () => (show = false),
		boardWithAnimateSymbols: async ({ symbolPositions }) => {
			const getPromises = () =>
				symbolPositions.map(async (position) => {
					const reelSymbol = context.stateGame.board[position.reel].reelState.symbols[position.row];
					reelSymbol.symbolState = 'win';
					await waitForResolve((resolve) => (reelSymbol.oncomplete = resolve));
					reelSymbol.symbolState = 'postWinStatic';
				});
			await Promise.all(getPromises());
		},
	});
	context.stateGameDerived.enhancedBoard.readyToSpinEffect();
</script>

{#if show}
	<BoardContext animate={false}><BoardContainer><BoardMask /><BoardBase /></BoardContainer></BoardContext>
	<BoardContext animate={true}><BoardContainer><BoardBase /></BoardContainer></BoardContext>
{/if}
```
— *StakeEngine/web-sdk, `apps/ways/src/components/Board.svelte`* [MEASURED]

The double `<BoardBase />` is a **two-pass render split**: static symbols draw inside a mask, animating (Spine) symbols draw in an unmasked pass on top so win animations can overflow the reel frame. `SymbolWrap` culls with `inFrame = y >= 0 && y <= SYMBOL_SIZE * BOARD_DIMENSIONS.y` [MEASURED].

### 4.3 BookEvent → emitterEvent → component map (ways, complete)

| bookEvent | emitterEvents broadcast (in order; **bold** = awaited) | Component(s) | Blocking duration |
|---|---|---|---|
| `reveal` | `stopButtonEnable`(bonus only) → **`enhancedBoard.spin()`** → `soundScatterCounterClear` | Board, Anticipations, Sound | 1077 ms normal / 173 ms turbo [DERIVED §6] |
| `winInfo` | `soundOnce sfx_winlevel_small` → per win: `boardShow` → **`boardWithAnimateSymbols`** | Board, Symbol(Spine) | = Spine clip length × `wins.length` |
| `setTotalWin` | *(none — writes `stateBet.winBookEventAmount`)* | LabelWin (reactive) | 0 ms |
| `setWin` | `winShow` → sfx/bgm → **`winUpdate`** → sfx stop → `winHide` | Win, WinCoins, WinAnimation | `presentDuration` + 300 ms [MEASURED §7] |
| `freeSpinTrigger` | `soundOnce sfx_scatter_win_v2` → **`boardWithAnimateSymbols`** → `soundOnce sfx_superfreespin` → **`uiHide`** → **`transition`** → `freeSpinIntroShow` → `jng_intro_fs` → `bgm_freespin` → **`freeSpinIntroUpdate`** → `freeSpinIntroHide` → `boardFrameGlowShow` → `freeSpinCounterShow`/`Update` → **`uiShow`** → **`drawerButtonShow`** → `drawerFold` | 8 components | sum of 6 awaited stages |
| `updateFreeSpin` | `freeSpinCounterShow`, `freeSpinCounterUpdate` | FreeSpinCounter | 0 ms |
| `freeSpinEnd` | **`uiHide`** → `boardFrameGlowHide` → `freeSpinOutroShow` → `sfx_youwon_panel` → **`freeSpinOutroCountUp`** → `freeSpinOutroHide` → `freeSpinCounterHide` → **`transition`** → **`uiShow`** → **`drawerUnfold`** → `drawerButtonHide` | FreeSpinOutro, UI | `presentDuration` + transition |
| `finalWin` | *(no-op — `// Do nothing`)* | — | 0 ms |
| `createBonusSnapshot` | replays last `freeSpinTrigger`/`updateFreeSpin`/`setTotalWin`/`updateGlobalMult` | all | resume path only |

`winLevelSoundsPlay` has one hard-coded UI rule worth stealing [MEASURED]: `if (winLevelData?.alias === 'max') eventEmitter.broadcastAsync({ type: 'uiHide' });` — the max-win celebration takes over the whole screen.

---

## 5. The state machine

Three tiers. **Primary actors** (`fromPromise`) do the RGS I/O; **intermediate machines** sequence a bet / auto-bet / resume; the **game actor** is the top-level 5-state machine.

Top-level machine, verbatim [36]:

```ts
const gameMachine = setup({
	types: {} as { context: Context },
	actors: {
		bet: intermediateMachines.bet,
		autoBet: intermediateMachines.autoBet,
		resumeBet: intermediateMachines.resumeBet,
	},
}).createMachine({
	context,
	initial: 'rendering',
	states: {
		[STATE_RENDERING]: { on: { RENDERED: { target: 'idle' } } },
		[STATE_IDLE]: { on: { RESUME_BET: { target: 'resumeBet' },
		                      BET:        { target: 'bet' },
		                      AUTO_BET:   { target: 'autoBet' } } },
		[STATE_BET]:        { invoke: { id: 'bet',       src: 'bet',       onDone: 'idle' } },
		[STATE_AUTOBET]:    { invoke: { id: 'autoBet',   src: 'autoBet',   onDone: 'idle' } },
		[STATE_RESUME_BET]: { invoke: { id: 'resumeBet', src: 'resumeBet', onDone: 'idle' } },
	},
});
const gameActor = createActor(gameMachine);
```
— *StakeEngine/web-sdk, `packages/utils-xstate/src/createGameActor.ts`*

The bet machine (one round), verbatim [6]:

```ts
setup({ actors: { newGame, playGame, endGame, checkSpaceHold } }).createMachine({
	context, id: 'bet', initial: 'fetching',
	states: {
		fetching: { invoke: { id: 'newGame', src: 'newGame',
			onDone:  [{ actions: assign(({ context: _, event }) => event.output), target: 'play' }],
			onError: [{ target: 'end' }] } },
		play:     { invoke: { id: 'playGame', src: 'playGame',
			input: ({ context }) => ({ bet: context.bet }),
			onDone: [{ target: 'ending' }] } },
		ending:   { invoke: { id: 'endGame', src: 'endGame',
			input: ({ context }) => ({ bet: context.bet, rawBet: context.rawBet }),
			onDone: [{ target: 'checkSpaceHold' }] } },
		checkSpaceHold: { invoke: { id: 'checkSpaceHold', src: 'checkSpaceHold',
			onDone: 'fetching', onError: 'end' } },
		end: { type: 'final' },
	},
});
```
— *StakeEngine/web-sdk, `packages/utils-xstate/src/createIntermediateMachineBet.ts`*

| Machine | States (in order) | Loop-back |
|---|---|---|
| `gameActor` | rendering → idle ⇄ {bet, autoBet, resumeBet} | via `onDone: 'idle'` |
| `bet` | fetching → play → ending → checkSpaceHold → (fetching \| end) | space-hold re-fires `fetching` |
| `autoBet` | init → checkInsufficientFunds → checkLossLimit → checkIfSingleWinLimit → checkAutoSpinsCounter → playing → updateAutoSpinsCounter → (checkInsufficientFunds \| end) | 7-state guard ring per spin |
| `resumeBet` | resumeGame → play → ending | one-shot |

Auto-bet stop conditions, all `[MEASURED]` [37]:

| Guard | Threshold source | UI options |
|---|---|---|
| spins remaining | `stateBet.autoSpinsCounter` | 10, 25, 50, 75, 100, 250, 500, 1000, ∞ |
| loss limit | `autoSpinsLossLimitAmount`, rounded to 2 dp | 5×, 10×, 25×, 50×, 100×, ∞ |
| single-win limit | `autoSpinsSingleWinLimitAmount` | 5×, 10×, 25×, 50×, 100×, ∞ |
| insufficient funds | `betCost() > 0 && betCost() <= balanceAmount` | — |

### 5.1 `end-round` call timing — the subtle part

`getBetType()` classifies the round, then `BET_TYPE_METHODS_MAP` decides *when* `/wallet/end-round` fires [7] [MEASURED]:

| Bet type | Condition | `end-round` called | Balance credited |
|---|---|---|---|
| `noWin` | `payoutMultiplier === 0`, not bonus | **never** | n/a |
| `singleRoundWin` | `payoutMultiplier > 0`, not bonus | at **newGame** (before animation) | at `endGame`, from cached amount |
| `bonusWin` | `bet.active === true` **or** bonus round | at **endGame** (after animation) | at `endGame` |

Why: a round that is *not* ended remains resumable from `/wallet/authenticate`. A single-spin win is ended immediately (it can't be meaningfully resumed), a multi-spin bonus is kept open so a disconnect mid-free-spins restores. `requestEndRound` is skipped entirely when `stateUrlDerived.replay()` is true.

Per-event progress is checkpointed only for bonus rounds: `recordBookEvent()` inside the `reveal` handler fires `POST /bet/event { event: String(bookEvent.index) }` — and only when `checkIsMultipleRevealEvents()` is true (i.e. >1 `reveal` in the book) [MEASURED][38].

---

## 6. Reel engines — every timing constant

Both engines share the same public surface (`preSpin`, `prepareToSpin`, `spin`, `stop`, `settle`, `readyToSpinEffect`) and both are driven by `svelte/motion` `Tween`s where **duration is derived from distance ÷ speed**, speed in **px/ms**:

```ts
const slideY = async ({ reelY: targetY, speed, easing = undefined }) => {
	const currentY = reelY.current;
	const distance = Math.abs(targetY - currentY);
	const duration = distance / speed; // (speed unit: pixel / ms)
	await reelY.set(targetY, { duration, easing });
};
```
— *StakeEngine/web-sdk, `packages/utils-slots/src/createReelForSpinning.svelte.ts`* [MEASURED]

Geometry shared by all samples: `SYMBOL_SIZE = 120` px, `REEL_PADDING = 0.53`, board 5×3 visible with 1 padded row top+bottom (reel array length 5) [4][5].

### 6.1 Spinning engine (`apps/lines`, `apps/price`)

| Constant | Normal | Turbo (`fast`) | Unit |
|---|---|---|---|
| `reelPreSpinSpeed` | 2 | 5 | px/ms |
| `reelSpinSpeed` | 3 | 5 | px/ms |
| `reelSpinSpeedBeforeBounce` | 4 | 4 | px/ms |
| `reelBounceBackSpeed` | 0.15 | 0.15 | px/ms |
| `reelBounceSizeMulti` | 0.3 | 0.05 | × symbol height |
| `reelPaddingMultiplierNormal` | 1.2 | 1.2 | × reel length |
| `reelPaddingMultiplierAnticipated` | 10 | 10 | × reel length |
| `reelSpinDelay` | 145 | 145 (skipped in turbo) | ms × reelIndex |

[MEASURED] `apps/lines/src/game/constants.ts` [5]. Easing: `backIn` on the first pre-spin pass, `linear` on loop, `sineOut` on the bounce-back [2].

Derived per-reel timing, 5-reel board, `reelLength = 5`, `defaultY = -120` [DERIVED]:

| Reel | padding units | slide-1 (px @3) | slide-2 (px @4) | bounce (36 px @0.15, sineOut) | reel stops at |
|---|---|---|---|---|---|
| 0 | 6 | 720 → 240 ms | 636 → 159 ms | 240 ms | **639 ms** |
| 1 | 12 | 1440 → 480 ms | 159 ms | 240 ms | **879 ms** |
| 2 | 18 | 2160 → 720 ms | 159 ms | 240 ms | **1119 ms** |
| 3 | 24 | 2880 → 960 ms | 159 ms | 240 ms | **1359 ms** |
| 4 | 30 | 3600 → 1200 ms | 159 ms | 240 ms | **1599 ms** |

→ **reel-stop stagger = 240 ms exactly**, total base spin **1599 ms** [DERIVED].
Turbo: `paddingSize = previous + 0` for every reel → single slide of 606 px @5 = 121 ms + 6 px bounce @0.15 = 40 ms → **161 ms, zero stagger** [DERIVED]. And when the reels were already pre-spinning, the slide is skipped entirely → **~40 ms** to settle.
Anticipated reel (padding +50 units = 6000 px): slide-1 = 2480 ms, total **2879 ms** for reel 2; **4879 ms** for reel 3 if also anticipated [DERIVED].
Pre-spin idle loop: 600 px per cycle → **300 ms first pass (`backIn`), 200 ms per loop (`linear`)** = 25 symbols/s = 3000 px/s [DERIVED].

### 6.2 Cascading engine (`apps/ways`, `apps/cluster`, `apps/scatter`)

| Constant | Normal | Turbo (`fast`) | Unit |
|---|---|---|---|
| `symbolFallOutSpeed` | 3.5 | 7 | px/ms |
| `symbolFallOutInterval` | 20 | 0 | ms × (rows−index) |
| `symbolFallInSpeed` | 3.5 | 7 | px/ms |
| `symbolFallInInterval` | 30 | 0 | ms × (rows−index) |
| `symbolFallInBounceSpeed` | 0.15 | 0.3 | px/ms |
| `symbolFallInBounceSizeMulti` | 0.5 | 0.25 | × symbol height |
| `reelFallInDelay` | 80 | 80 | ms × multiplier |
| `reelFallOutDelay` | 145 | 145 | ms × reelIndex |
| `reelPaddingMultiplierNormal` | 1.25 | 1.25 | × reel length |
| `reelPaddingMultiplierAnticipated` | 18 | 18 | × reel length |

[MEASURED] `apps/ways/src/game/constants.ts` [4]. Easing: `backOut` on the landing bounce [3].

Derived, `reelLength = 5`, `symbolHeight = 120`, fall distance = 4.5 × 120 = **540 px** [DERIVED]:

| Phase | Normal | Turbo |
|---|---|---|
| fall-out distance / duration | 600 px / **171 ms** | 600 px / **86 ms** |
| fall-out per-symbol stagger | 0 / 20 / 40 / 60 / 80 ms | 0 ms |
| fall-out per-reel stagger (`preSpin`) | 0 / 145 / 290 / 435 / 580 ms | skipped |
| fall-in wait, reel 0…4 | **20 / 120 / 220 / 320 / 420 ms** | 0 ms |
| land duration (540 − bounce)/speed | (540−60)/3.5 = **137 ms** | (540−30)/7 = **73 ms** |
| bounce duration (backOut) | 60/0.15 = **400 ms** | 30/0.3 = **100 ms** |
| per-symbol fall-in stagger | 0 / 30 / 60 / 90 / 120 ms | 0 ms |
| **reel 0 fully settled** | 20+137+400 = **557 ms** | **173 ms** |
| **reel 4 fully settled** | 420+137+400 = **1077 ms** | **173 ms** |

→ **reel-stop stagger = 100 ms exactly** in the cascading engine vs 240 ms in the spinning engine [DERIVED]. Turbo compresses a full board reveal from 1077 ms to 173 ms — a **6.2× speed-up** [DERIVED].

Anticipated reels in the cascading engine (padding +90 units each) [DERIVED]:

| Reel | padding units | fall-in wait |
|---|---|---|
| 2 (first anticipated) | 12.5 + 90 = 102.5 | 80 × 19.5 = **1560 ms** |
| 3 | 192.5 | 80 × 37.5 = **3000 ms** |
| 4 | 282.5 | 80 × 55.5 = **4440 ms** |

A 3-scatter tease therefore holds the player for ~4.4 s on the last reel. In turbo the anticipated reels only drop to 1360 / 2800 / 4240 ms because `noStop` forbids skipping — **anticipation is deliberately immune to turbo** [MEASURED, see §6.3].

### 6.3 Skip / turbo / slam-stop, and why it stays correct

The correctness argument is: **the board is pre-known**. `prepareToSpin()` already holds `targetSymbols`; the animation is decoration over a decided outcome, so interrupting it can never change the result — it only shortens the tween.

Three mechanisms:

**(a) `createInterruptible`** — the whole slam-stop primitive, verbatim [39]:

```ts
export const createInterruptible = () => {
	let resolveList: Resolve[] = [];
	const add = (targetToWait: () => Promise<any>) =>
		new Promise<ResolveArgs>(async (resolve) => {
			resolveList.push(resolve);
			await targetToWait();
			resolve({ interrupted: false });
		});
	const clear = () => (resolveList = []);
	const interrupt = () => resolveList.forEach((resolve) => resolve({ interrupted: true }));
	return { add, clear, getLength, interrupt };
};
```
— *StakeEngine/web-sdk, `packages/utils-shared/interruptible.ts`*

The tween itself keeps running; the *await* is released early. The next statement (`removePaddingAndBounceBack` / `placeY`) hard-snaps position, so there is no visual tearing.

**(b) The three-branch skip rule** — identical in both engines [2][3] [MEASURED]:

```ts
// Q: When to skip the slideDown?
// A: When it's preSpinning(isSpinning) and stop button is clicked(isTurbo) and is noStop is false
if (noStop) {
	await slideDown();                     // anticipation: cannot be skipped
} else if (stateBet.isTurbo && isSpinning) {
	// skip                                 // turbo: no wait at all
} else {
	await interruptible.add(slideDown);    // normal: slammable
}
```

| Condition | Behaviour | Player-facing effect |
|---|---|---|
| `noStop === true` (reel ≥ first anticipated index) | full await, no interrupt registered | tease always plays out |
| `isTurbo && already spinning` | zero-wait | instant board |
| otherwise | interruptible await | stop button lands the reels |

**(c) Stop-button gating** [40] — `stopDisabled` latches on `stopButtonClick` and only clears when a handler broadcasts `stopButtonEnable`. Base-game rounds broadcast it at the *end* of `playBet()`; bonus rounds re-enable it at the start of every `reveal`. So one slam per reveal, not a spam surface. And when `stateBet.isTurbo` is on with no auto-bet counter, the button renders as `stop_disabled` — there is nothing left to skip.

**(d) Space-hold** — `WAIT_TO_HOLD_TIMEOUT = 400 ms` [27] [MEASURED]. Holding space >400 ms sets `isSpaceHold = true` **and** forces turbo on persistently; release restores. `checkSpaceHold` in the bet machine loops `ending → fetching` without returning to `idle`, so held-space betting never re-enters the idle UI. Buy-feature modes auto-revert to `BASE` on the second held spin [6].

**(e) Global `timeScale`** — `stateBetDerived.timeScale() = isTurbo ? 2 : 1`, passed to Spine `SpineTrack timeScale` (used by `Anticipation.svelte`) [MEASURED]. Spine clips therefore run at **2× in turbo**; tween-driven motion uses the separate `SPIN_OPTIONS_FAST` table. Two independent speed systems — a real trap when porting.

**(f) Count-up skip** — `WinCountUpProvider` wraps the count-up in the same `interruptible`; `PressToContinue` calls `finishCountUp()` on first press and `oncomplete()` on the second [MEASURED][41].

---

## 7. Win presentation tiers

`winLevelMap` is identical across `lines`, `ways`, `price` [14] [MEASURED]:

| Level | alias | type | text | `presentDuration` | bgm | Spine intro/idle/outro |
|---|---|---|---|---|---|---|
| 1 | zero | small | — | 0 ms | — | — |
| 2 | standard | small | — | **600 ms** | — | — |
| 3 | small | small | — | **1000 ms** | — | — |
| 4 | nice | medium | — | **1500 ms** | — | — |
| 5 | substantial | medium | — | **2000 ms** | — | — |
| 6 | big | big | `BIG WIN` | **6000 ms** | `bgm_winlevel_big` | `big_win_*` |
| 7 | superwin | big | `SUPER WIN` | **18000 ms** | `bgm_winlevel_superwin` | `super_win_*` |
| 8 | mega | big | `MEGA WIN` | **20000 ms** | `bgm_winlevel_mega` | `mega_win_*` |
| 9 | epic | big | `EPIC WIN!` | **26000 ms** | `bgm_winlevel_epic` | `epic_win_*` |
| 10 | max | big | `MAX WIN` | **32000 ms** | `bgm_winlevel_max` | `max_win_*` |

Ratios: 600 → 1000 → 1500 → 2000 (×1.67, ×1.5, ×1.33) then a **3× jump to 6000 ms** at the small/big boundary, then 18000 (×3 again) and +2000/+6000/+6000 [DERIVED]. The 6000 ms gap between "substantial" (2 s) and "big" (6 s) is the single loudest tier signal in the SDK.

Additional presentation constants [MEASURED]:

| Item | Value | Source |
|---|---|---|
| post-count-up hold before resolving | **300 ms** (`waitForTimeout(300)`) | `Win.svelte` [41] |
| big-win dim overlay | `0x000000` @ **alpha 0.5**, full canvas | `Win.svelte` |
| big-win amount font size | `SYMBOL_SIZE * 3.6` = **432 px** @ `maxWidth 2130` | `Win.svelte` |
| small-win amount font size | `SYMBOL_SIZE` = **120 px**, maxWidth = canvasWidth / mainScale | `Win.svelte` |
| coin-burst emitter | active while `!countUpCompleted`, keyed by `levelAlias` | `WinCoins.svelte` |
| `FadeContainer` default fade | Svelte `Tween` default = **400 ms, linear** | [42] [DERIVED] |
| `LayoutPortrait` drawer tween | y 0 → **550 px**, `cubicInOut` | [43] |
| drawer button tween | y 0 → **50 px**, `cubicInOut` | [43] |
| count-up easing | Svelte `Tween` default = **linear** over `presentDuration` | [41] [DERIVED] |

Count-up provider, verbatim [41]:

```ts
const countUpAmount = new Tween(0);
const interruptible = createInterruptible();
const countUp       = () => countUpAmount.set(props.amount, { duration: props.duration });
const resetCountUp  = () => countUpAmount.set(props.amount, { duration: 0 });
const finishCountUp = () => interruptible.interrupt();
const startCountUp  = async () => {
	await interruptible.add(countUp);
	resetCountUp();
	countUpCompleted = true;
	props.oncomplete();
	interruptible.clear();
};
```
— *StakeEngine/web-sdk, `packages/components-pixi/src/components/WinCountUpProvider.svelte`*

---

## 8. Audio

One Howler `Howl` per player role, all three sharing a **single audio sprite**:

| Player | `loop` flag | Volume bus | Re-trigger policy |
|---|---|---|---|
| `music` | true | `volumeMusic()` | pauses all other music, resumes if `paused` |
| `loop` | true | `volumeSoundEffect()` | one instance per name |
| `once` | false | `volumeSoundEffect()` | ignored if already playing **unless `forcePlay: true`** |

[MEASURED] `packages/utils-sound/*` [13].

Volume defaults [44] [MEASURED / DERIVED]:

| Bus | Default | Linear gain | dB |
|---|---|---|---|
| master | 75 / 100 | 0.75 | −2.50 dB |
| music (× master) | 75 | 0.5625 | **−5.00 dB** |
| sfx (× master) | 75 | 0.5625 | **−5.00 dB** |
| per-sound `config.volume` | 1 in all 52 entries | 1.0 | 0 dB |

Audio sprite (`apps/ways/static/assets/audio/sounds.json`) [MEASURED]:

| Metric | Value |
|---|---|
| sprite entries | **52** |
| formats shipped | `.m4a` 4.17 MB, `.mp3` 4.87 MB, `.ogg` 3.73 MB, `.ac3` 4.87 MB — **17 MB total** |
| `bgm_main` | offset 71 000 ms, len **132 452.83 ms**, looping |
| `bgm_freespin` | offset 0, len **69 120 ms**, looping |
| big-win bgm (×5) | **8000 ms** each, looping |
| `sfx_bigwin_coinloop` | **17 125.01 ms**, looping |
| reel-stop sfx ×5 | **239.9 – 246.7 ms** |
| scatter-stop sfx ×5 | **994.9 / 1344.8 / 1060.5 / 996.1 / 997.5 ms** |
| `sfx_anticipation` | **7680.5 ms** looping; faded 0→1 over **1000 ms** on mount |
| `sfx_btn_general` | **58.66 ms** |
| inter-clip gap in sprite | ~1–3 s of silence between entries (decode-safety padding) |

Behavioural rules worth copying [MEASURED]:
- Reel-stop sfx uses `forcePlay: !stateBet.isTurbo` — in turbo the five near-simultaneous stops collapse to one sound instead of a machine-gun burst [45].
- Scatter landings escalate: `SCATTER_LAND_SOUND_MAP[1..5]` clamped by a running `scatterCounter`, reset on every `reveal` [4][45].
- `<Sound />` is deliberately mounted **after** the loading screen is dismissed, with an in-repo comment citing Chrome's autoplay policy: *"The user has interacted with the domain (click, tap, etc.)"* [46].
- Auto-mute on `Howler.ctx.statechange !== 'running'` **or** `document.visibilityState !== 'visible'` — tab-blur silences the game [13].

---

## 9. Asset pipeline

### 9.1 Manifest format

Assets are declared in a single typed object (`apps/<game>/src/game/assets.ts`, 276 lines for `ways`) with five `type`s [MEASURED]:

| `type` | Loader result | Consumed by |
|---|---|---|
| `spine` | `SkeletonData` via `AtlasAttachmentLoader` + `SkeletonJson`/`SkeletonBinary`, `parser.scale = src.scale ?? 1` | `<SpineProvider key=…>` |
| `sprites` | TexturePacker JSON hash → `rawAsset.textures` **spread into the flat key space** | `<Sprite key="frame_bg.png">` |
| `sprite` | single texture keyed by asset name | `<Sprite key="payFrame">` |
| `spriteSheet` | `Object.values(textures)` → ordered frame array | `<SpriteSheet>` / `AnimatedSprite` |
| `audio` | raw Howler config object | `sound.load()` |
| `font` | **not processed** — `if (type === 'font') return;` (BMFont registers itself with Pixi) | `<BitmapText style={{fontFamily:'gold'}}>` |

```ts
H1: {
	type: 'spine',
	src: {
		atlas:    new URL('../../assets/spines/symbols/symbols.atlas', import.meta.url).href,
		skeleton: new URL('../../assets/spines/symbols/h1.json',      import.meta.url).href,
		scale: 2,
	},
},
sound: { type: 'audio', src: new URL('../../assets/audio/sounds.json', import.meta.url).href, preload: true },
```
— *StakeEngine/web-sdk, `apps/ways/src/game/assets.ts`* [MEASURED]

**All 12 Spine assets in `ways` use `scale: 2`** — art is authored at 2× and downscaled, which is how the board stays crisp at `devicePixelRatio` 2–3 [MEASURED].

### 9.2 Atlas strategy

Symbols are packed into **three shared Spine atlases** so a whole symbol set is 1–3 texture binds, not 12:

| Atlas | Page size (px) | PNG | WebP | Contents |
|---|---|---|---|---|
| `symbols.atlas` | 1032 × 1032 | 1 059 912 B | **736 516 B** | H1–H5, L1–L4 |
| `symbols2.atlas` | 1969 × 1222 | — | — | M (multiplier), S (scatter) |
| `symbols3.atlas` | 1606 × 1564 | — | — | W (wild), explosion |
| `mm_bg.atlas` | 2028 × 1439 | 2 387 117 B | **397 202 B** | background animation |
| `mm_bg_feature.atlas` | 2033 × 1561 | 2 000 352 B | **316 110 B** | feature background |
| `loader.atlas` | 1546 × 1540 | 2 228 918 B | **519 116 B** | loading screen |
| `fs_screen.atlas` | 1744 × 1243 | 661 596 B | 201 162 B | FS intro + numbers |
| `anticipation.atlas` | 1140 × 1036 | 792 123 B | 198 286 B | reel tease |
| `big_wins.atlas` | 680 × 1017 | 658 879 B | 254 814 B | big/super/mega/epic/max |
| `transition.atlas` | 1219 × 1042 | — | — | wipe between modes |
| `tumble_win.atlas` | 1984 × 493 | — | — | tumble/multiplier |
| `reelhouse_glow.atlas` | 1913 × 977 | 184 675 B | 58 184 B | frame glow |

[MEASURED] from `apps/ways/static/assets/spines/*`. Atlas headers declare `filter:Linear,Linear` and per-region `scale:0.2` with `bounds`/`offsets` (Spine 4.x atlas format). Pages are **non-power-of-two and non-square** — Pixi 8 handles NPOT fine on WebGL2/WebGPU.

WebP compression ratio across the pairs above: **1.44× to 6.33×**, median ≈ **3.3×** [DERIVED]. Both are shipped; the `.atlas` file names the `.webp`.

Sprite sheets (TexturePacker JSON hash, `meta.scale` set per sheet) [MEASURED]:

| Sheet | Page (px) | `meta.scale` | Frames |
|---|---|---|---|
| `symbolsStatic` | 386 × 1645 | 1 | 17 |
| `reels_frame` | 1791 × 1909 | 1 | 8 |
| `SD2_Coin` | 1889 × 1152 | 2 | 12 |
| `freeSpins` | 932 × 981 | 0.55 | 18 |
| `MM_pressanywhere` | 1748 × 960 | 1 | 16 |
| `MM_Localisation_winsmall` | 512 × 520 | 0.55 | 17 |
| `progressBar` | 1482 × 89 | 0.25 | 3 |

### 9.3 Preload strategy

Two-phase, decided by a single `preload: true` flag per asset [12] [MEASURED]:

```ts
const assetNameList    = keys.filter((k) => Boolean(assets[k].preload) === false);
const preAssetNameList = keys.filter((k) => assets[k].preload === true);
// phase 1: await loadAssets(preAssetNameList) → render children
// phase 2: await loadAssets(assetNameList)    → stateApp.loaded = true
const onProgress = (value) => {
	if (preLoaded && value === 1) { counter++; stateApp.loadingProgress = (counter / assetNameList.length) * 100; }
};
```
— *StakeEngine/web-sdk, `packages/pixi-svelte/src/lib/components/AssetsLoader.svelte`*

| Phase | Assets in `ways` | Purpose |
|---|---|---|
| **preload** (blocks first paint) | `loader` (2.8 MB spine), `pressToContinueText`, `progressBar`, `foregroundAnimation`, `foregroundFeatureAnimation`, `sound` | logo + progress bar + music can start |
| **post-load** (progress bar) | remaining ~28 assets | everything else |

Progress is **per-asset-completed**, not per-byte — `loadingProgress` steps by `100 / assetNameList.length` ≈ **3.6 % per asset** for `ways` [DERIVED]. That means the bar moves in visible jumps and is not proportional to download size; a 2.8 MB asset and a 9 kB asset advance it equally. Worth fixing in a real title.

A hidden third phase: `<PressToContinue />` gates the transition into the game, which is what unlocks Web Audio.

### 9.4 Size budget

| Measured | Value |
|---|---|
| `apps/ways/static` total | **54 MB** [MEASURED] |
| — audio (4 formats) | 17 MB (31 %) |
| — spines | 27 MB (50 %) |
| — sprites | 7.3 MB (14 %) |
| — fonts (BMFont) | 2.0 MB (4 %) |
| `apps/lines`, `apps/cluster`, `apps/scatter` | 54 MB each |
| `apps/price` | 58 MB |
| `apps/number-picker` (non-reel) | **1.4 MB** |
| `stake-engine-loader.gif` shipped in `static/` | 1 297 992 B |

Realistic ship budget after dropping 3 of 4 audio formats (keep `.m4a` + `.ogg`) and the PNG twins of every WebP: **≈ 20–24 MB** [ESTIMATE, from the measured PNG/WebP pairs and audio format sizes].

There is **no published hard byte limit for the front-end bundle**. The only stated rule is qualitative: *"Optimised bundle size — avoid large assets; games that take a long time to load create poor experiences for players"* [18]. Hard limits exist only on the math side: **no single `.jsonl.zst` events file over 4.2 GB, no mode over 10 000 000 events** [15]. Game-tile art has an explicit cap: **background + foreground combined ≤ 3 MB** [21].

### 9.5 Build & publish

```js
// packages/config-vite/index.js
build: { assetsInlineLimit: Infinity, sourcemap: dev }
// packages/config-svelte/index.js
kit: { adapter: adapter(), output: { bundleStrategy: 'inline' } }
```
— *StakeEngine/web-sdk* [29] [MEASURED]

`assetsInlineLimit: Infinity` + `bundleStrategy: 'inline'` means **all JS/CSS is inlined into a single prerendered `index.html`**. The upload payload is:

```
build/
  index.html            ← .svelte-kit/output/prerendered/pages/index.html
  _app/  assets/  favicon.svg  loader.gif  stake-engine-loader.gif
```
[MEASURED][1]. Uploaded via the Stake Engine **Files** page, then **Publish Game → Front End**, then Developer → *Start game session*. Copy the resulting query string back into `pnpm run dev --filter=<game>` to run locally against the real RGS [1].

CSP reality check: *"The game build must consist only of static files and cannot reach external sources. Common issues include downloading fonts from external servers"* and *"All images and fonts must be loaded from the Stake Engine Content Delivery Network (CDN)"* [19][17].

---

## 10. Responsive layout

The whole system is one 130-line file [10]. Two independent classifications:

**Ratio buckets** (`canvasRatio = w / h`):

| Bucket | Condition | → `layoutType` |
|---|---|---|
| `longWidth` | ratio ≥ **1.3** | `desktop` or `landscape` |
| `almostSquare` | 0.8 < ratio < 1.3 | **`tablet`** |
| `longHeight` | ratio ≤ **0.8** | **`portrait`** |

Comment in source: `// GALAXY FOLD EXPAND RATIO IS 1.400390625` [MEASURED].

**Size buckets** (`min(width, height)` in CSS px):

| Bucket | Max | Reference device (in-source comment) |
|---|---|---|
| `smallMobile` | **375** | iPhone SE |
| `mobile` | **480** | iPhone XR |
| `tablet` | **820** | iPad Air |
| `largeTablet` | **1024** | iPad Pro |
| `desktop` | > 1024 | — |

Resolution: `longWidth` + (`mobile` \| `smallMobile`) → **`landscape`**; `longWidth` + bigger → **`desktop`**. So "mobile landscape" is a *size*-driven distinction, not a UA sniff.

**Design canvases** — two parallel coordinate systems [MEASURED][10][47]:

| `layoutType` | game canvas (`mainSizesMap`) | ratio | UI canvas (`STANDARD_MAIN_SIZES_MAP`) | ratio |
|---|---|---|---|---|
| desktop | **1422 × 800** | 1.778 | 1920 × 1080 | 1.778 |
| landscape | **1600 × 900** | 1.778 | 1920 × 1080 | 1.778 |
| tablet | **1000 × 1000** (ways) / 1000×1000 (lines) | 1.000 | 1920 × 1920 | 1.000 |
| portrait | **800 × 1422** | 0.563 | 1080 × 1920 | 0.563 |

```ts
const createMainLayout = (mainSizesMap) => () => {
	const x = canvasSizes().width * 0.5;
	const y = canvasSizes().height * 0.5;
	const mainSizes  = mainSizesMap[layoutType()];
	const widthScale  = canvasSizes().width  / mainSizes.width;
	const heightScale = canvasSizes().height / mainSizes.height;
	const scale = Math.min(widthScale, heightScale);
	return { x, y, scale, width: mainSizes.width, height: mainSizes.height, anchor: 0.5 };
};
```
— *StakeEngine/web-sdk, `packages/utils-layout/src/createLayout.svelte.ts`* [MEASURED]

That is **uniform `contain` fit, centred, `anchor: 0.5`** — letterboxing on both axes, no stretching, no per-axis scale. `mainLayout` scales gameplay; `mainLayoutStandard` scales UI, so UI chrome keeps a constant on-screen size independent of the game canvas choice. `MainContainer` adds `alignVertical="bottom"` / `alignHorizontal` to pin a sub-tree to a screen edge after scaling [48].

**Safe area handling: there is none.** No `env(safe-area-inset-*)`, no `viewport-fit=cover`, no notch logic anywhere in the repo [MEASURED — exhaustive grep]. The letterbox produced by `Math.min(widthScale, heightScale)` is what keeps content off the notch, and UI is inset by hard pixel margins (game name at `x = 20`, logo at `canvasWidth − 20`) [43].

**Background scaling** is separate from the main fit — it *covers* rather than *contains* [10]:

```ts
const createBackgroundLayout = ({ scale, ratio }) => {
	const canvasRatio = getRatio(canvasSizes());
	if (canvasRatio < ratio) return { x: w/2, y: h/2, height: canvasSizes().height * scale };
	return { x: w/2, y: h/2, width: canvasSizes().width * scale };
};
```
Design ratios: normal background **2039 / 1000 = 2.039**, portrait background **1242 / 2208 = 0.5625** [4].

**UI base sizes** [26] [MEASURED]:

| Layout | base size | vs `UI_BASE_SIZE` 150 | background widths |
|---|---|---|---|
| desktop | 135 | ×0.90 | [218.8, 800, 350, 395.6] |
| landscape | 165 | ×1.10 | [267.4, 1000, 530.7] |
| tablet | 180 | ×1.20 | [291.7, 650, 350, 527.6] |
| portrait | 198 | ×1.32 | (drawer layout, no strip) |

Base font size = `UI_BASE_SIZE * 0.3` = **45 px** in the 1920-wide UI canvas [MEASURED].

Portrait uses a **drawer** the other layouts don't: bet controls sit in a container that slides y 0 → **550 px** (`cubicInOut`) when folded during free spins, with a pull tab at y **+50 px**; the win label clamps at `min(drawerY, 350)` so it never leaves the screen [43]. Button anchors, portrait, in the 1080 × 1920 UI canvas: bet at centre, autoSpin at **−180 px**, turbo at **+180 px**, menu at **−440 px**, buyBonus at **+440 px**, all at `height − 400`; bet-amount row at `height − 130` with ± buttons at **±390 px** [MEASURED][43].

`FreeSpinCounter` is rendered **only** on `desktop`/`landscape` — in portrait the counter lives in the UI strip instead [46] [MEASURED].

Stake's own player frames, from the Storybook viewport presets [49] [MEASURED]:

| Preset | Size |
|---|---|
| `stake` (main iframe) | **1200 × 675** (16:9) |
| `stakeMini` (mini-player) | **400 × 225** |
| `stakeMiniExpanded` | **800 × 450** |

Approval requires the board to survive the 400 × 225 mini-player without distortion [17].

---

## 11. Dev tooling, Storybook, and forcing a specific outcome

### 11.1 Storybook taxonomy

| Story path | What it exercises |
|---|---|
| `COMPONENTS/<Game>/component` | full game **including** loading screen |
| `COMPONENTS/<Game>/preSpin` | idle reel spin loop only |
| `COMPONENTS/<Game>/emitterEvent` | a single emitterEvent (e.g. `boardHide`) |
| `COMPONENTS/<Symbol>/component` | one symbol with `state` control |
| `COMPONENTS/<Symbol>/symbols` | all symbols × all states grid |
| `MODE_BASE/book/random` | random book from `base_books.ts` |
| `MODE_BASE/bookEvent/<type>` | one bookEvent from `base_events.ts` |
| `MODE_BONUS/book` \| `bookEvent` | same for bonus |

[MEASURED][1]. Run: `pnpm run storybook --filter=ways` (port 6001, `PUBLIC_CHROMATIC=true`). Windows note from the README: *"Sometimes it takes up to 15 minutes to finish the initial loading"* [1] [MEASURED].

Book story, verbatim [50]:

```svelte
<Story name="random" args={templateArgs({
	skipLoadingScreen: true, data: {},
	action: async () => {
		const index = randomInteger({ min: 0, max: books.length - 1 });
		const data = books[index];
		console.log('Running a book at index', index);
		await playBet({ ...data, state: data.events });
	},
})} {template} />
```
— *StakeEngine/web-sdk, `apps/ways/src/stories/ModeBaseBook.stories.svelte`*

`PUBLIC_CHROMATIC=true` short-circuits `recordBookEvent` to a `console.log` so stories never hit the RGS [38] [MEASURED].

### 11.2 There is no local RGS mock server

Confirmed by exhaustive grep: the repo contains **no MSW, no mock server, no fixture HTTP layer** [MEASURED]. What exists instead:

1. **Storybook books** — `base_books.ts` / `bonus_books.ts` are hand-pasted from math-SDK output; `base_events.ts` holds one instance of each bookEvent type.
2. **`caddyfile`** at repo root — reverse proxy for local HTTPS only.
3. **`/session/start`** on the RGS itself — a "mock-casino endpoint" documented in `schema.ts`, with `balance` (default **100000**) and `setBalance: boolean`, returning a game `url` [31] [MEASURED]. This is the supported way to spin up a play session without a real operator.
4. **Dev mode against staging** — build, publish, start a session on the Developer page, copy the query string (`sessionID`, `rgs_url`, `lang`, `currency`, `device`, `social`, `demo`) into `pnpm run dev --filter=<game>` [1].

### 11.3 Forcing a specific outcome — the real workflow

The mechanism is **Bet Replay**, and it is now **mandatory for approval** [16].

**Step 1 — find the book id.** The math SDK writes `library/forces/force_record_<betmode>.json` per mode plus a summary `force.json`. Entries look like [24]:

```json
{ "search": { "gametype": "basegame", "kind": 5, "symbol": "scatter" },
  "timesTriggered": 22134,
  "bookIds": [7, 12, ...] }
```

Any `gamestate.record({...})` call in the Python model adds a searchable key; the recorded `bookIds` are simulation `id`s — the same `id` that appears in `book.id` [24][23]. Only *accepted* simulations are appended.

**Step 2 — load the front end in replay mode.** Query string [16]:

| Param | Req | Value |
|---|---|---|
| `replay` | ✔ | `true` |
| `game` | ✔ | game UUID |
| `version` | ✔ | math version, e.g. `1` |
| `mode` | ✔ | `BASE` / `BONUS` / `SUPER` |
| `event` | ✔ | **the simulation id from `force.json`** |
| `rgs_url` | ✔ | RGS host |
| `currency`, `amount`, `lang`, `device`, `social` | ✖ | display config |

**Step 3 — the SDK does the rest.** `Authenticate.svelte` branches on `stateUrlDerived.replay()` and calls `requestReplay`, which hits:

```
GET {rgs_url}/bet/replay/{game}/{version}/{mode}/{event}
→ { "payoutMultiplier": 25.0, "costMultiplier": 1.0, "state": { } }
```
It then synthesises `stateBet.betToResume = { ...data, event: '0', active: true, mode }`, flips `stateUi.config.mode = 'replay'` (swapping `UIDefault` → `UIReplay`), and the normal `resumeBet` machine plays the round [28][22] [MEASURED]. `handleRequestEndRound` early-returns in replay so no wallet call fires. **No session or auth is required** — replay URLs are publicly shareable [16].

Reviewers will ask for event IDs covering: normal win, big win, win cap (max win), zero-payout loss, and bonus trigger, **per bet mode** [16].

### 11.4 Reproducing an outcome without any RGS

Paste the book JSON into `src/stories/data/<mode>_books.ts` and hit the Storybook `Action` button. That is the loop the README prescribes for building a new bookEvent [1]:

1. add the event object to `<mode>_events.ts`
2. add a `<Story>` in `Mode<Mode>BookEvent.stories.svelte`
3. type it in `typesBookEvent.ts` and add to the `BookEvent` union
4. add a handler in `bookEventHandlerMap.ts`
5. create the component + its `EmitterEvent…` union in the `<script module>` block
6. add that union to `EmitterEventGame` in `typesEmitterEvent.ts`
7. test at `MODE_*/bookEvent/<type>`, then at `MODE_*/book/random`

---

## 12. Publishing constraints that shape the front end

From the live approval docs [15][16][17][18][19][20][21][30], all `[MEASURED]`:

| Constraint | Value |
|---|---|
| Review panel | **3 independent reviewers**, each 0–3 ★ across design / gameplay / math |
| Approval threshold | mean **≥ 1 ★** → approved; **< 1 ★** → rejected |
| Turnaround | *"as quick as a couple of hours"*; weeks if non-compliant |
| RTP band | **90.0 % – 96.70 %** |
| Cross-mode RTP spread | ≤ **0.5 %** |
| Max payout multiplier | ≤ **500 000×** (hard); 50 000× (2★ soft) / 100 000× (3★ soft) |
| Max cost multiplier | ≤ **2 000×** (hard); 1 000× (2★) / 2 000× (3★) |
| Non-zero hit rate | at least **1 in 50** spins |
| Base mode | must exist at **1.0× cost** and be the cheapest |
| Base volatility | std dev **≥ 0.6**; soft caps 50.0 (2★) / 60.0 (3★) |
| Max-win reachability | *"typically more frequent than 1 in 10 000 000"* |
| Simulation count | **100 000 – 1 000 000** for slot-type games |
| Bet cost cap (RGS) | **$500 000 USD**; over → HTTP 400 `invalid bet amount` |
| Single-bet payout cap (RGS) | **$50 000 000 USD** |
| Bet-level templates | base bet **$1 – $1000 USD** |
| Tail probability P(≥5 000×) | ≤ 0.010 (2★) / 0.050 (3★) |
| Tail probability P(≥10 000×) | ≤ 0.005 (2★) / 0.010 (3★) |
| CVaR per-stake | ≤ **700** (both tiers) |
| CVaR absolute | ≤ 20 000 (2★) / 50 000 (3★) |
| ETL >40× / >10 000× / sum | ≤ 0.8/0.6/1.3 (2★); ≤ 0.9/0.8/1.5 (3★) |
| Events file size | ≤ **4.2 GB** per `.jsonl.zst` |
| Events per mode | ≤ **10 000 000** |
| Game tile art | BG + FG combined ≤ **3 MB** |
| Languages | **16** supported; English mandatory, others must not corrupt |
| Currencies | **48 fiat + 3 social** (XGC, XSC, XEC) |
| Statelessness | *"Each bet must be independent"* — no jackpots, gamble, continuation, cashout |
| Spacebar | must be mapped to the bet button |
| Autoplay | must require explicit confirmation |
| Sample assets | web-SDK sample art **will not be approved** |
| Mini-player | must render at 400 × 225 without distortion |

Failing *non-critical* math tests doesn't block submission — it shrinks your maximum exposure/bet-cost caps down a 6-step penalty ladder ($15M→$100k exposure at 2★, $50M→$500k at 3★), which in turn determines which bet-level template your game gets [15].

Named 1-star failure modes, verbatim: *"Over-reliance on generic AI-generated assets — standard fonts, gradients, emoji icons, and border effects are not sufficient for a quality release"* and *"Shallow gameplay… players typically place only 1–2 bets before losing interest"* [18].

---

## 13. Porting a vanilla-PixiJS 5×5 ways slot (Pixi v7, custom engine)

### 13.1 Verdict

Do **not** port the renderer. Port the **assets and the feel constants**, rewrite the **shell**. The SDK's value is not its Pixi wrappers — it is the RGS wiring, the XState bet lifecycle, the replay mode, and the jurisdiction/currency plumbing, all of which are approval requirements you would otherwise have to reimplement and get reviewed.

The single largest hidden cost is **Pixi v7 → v8**, which is a breaking migration independent of Stake Engine: `Application.init()` is now async, `Graphics` API is rebuilt, filters/`BaseTexture` are reorganised, `Assets` replaces the loader, and `ParticleContainer` semantics changed. Budget that separately from the SDK work.

### 13.2 Keep vs rewrite

| Existing asset | Verdict | Reason | Effort |
|---|---|---|---|
| Symbol art, backgrounds, frame art | **Keep** | Re-pack into shared atlases; Pixi 8 reads TexturePacker JSON hash + Spine 4.x atlas unchanged | 0.5–1 day repack [ESTIMATE] |
| Spine skeletons | **Keep** | `spine-pixi-v8` reads the same `.json`/`.skel` + `.atlas`; only the runtime import changes | 0.5 day [ESTIMATE] |
| Audio files | **Keep, re-sprite** | SDK expects one Howler sprite JSON with `sprite`/`src`/`config`; generate with `audiosprite`/`howler-sprite` | 0.5 day [ESTIMATE] |
| Bitmap fonts (`.fnt`/`.xml` + page) | **Keep** | `type: 'font'` assets bypass processing entirely | 0.25 day |
| Timing/easing constants (your feel) | **Keep — this is the crown jewel** | Map into `SPIN_OPTIONS_*`; see §13.4 for the unit conversion | 1 day |
| Ways-win evaluation code | **Delete** | Wins arrive pre-computed in `winInfo.wins[].positions` | — |
| RNG / reel strips / paytable eval | **Delete** | Lives in the Python math SDK; RTP is verified server-side | — |
| Custom spin state machine | **Delete** | Replaced by `gameActor` + 3 intermediate machines | — |
| Custom tween/ticker layer | **Delete** | Replaced by `svelte/motion` `Tween` + `svelte/easing` | — |
| Custom asset loader / preloader | **Delete** | `AssetsLoader.svelte` two-phase | — |
| Custom resize/scale manager | **Delete** | `createLayout` (§10) | — |
| Custom sound manager | **Delete** | `utils-sound` three-player model | — |
| Custom autoplay/turbo UI | **Rewrite** | Must satisfy approval: confirm-before-autoplay, spacebar→bet, sound toggle | 2–3 days [ESTIMATE] |
| Display-object tree | **Rewrite as Svelte** | `<Container>`/`<Sprite>`/`<SpineProvider>` are declarative components with reactive props; imperative `addChild` trees don't survive | biggest chunk |
| Paytable / rules screens | **Rewrite** | Must be UI-accessible with RTP, max win, all symbol payouts, mode costs [17] | 2–3 days [ESTIMATE] |
| Replay mode | **New build** | Mandatory; SDK gives ~80 % via `Authenticate.svelte` + `UIReplay` | 1–2 days [ESTIMATE] |

### 13.3 5×5 ways: the concrete geometry change

The `ways` sample is **5 reels × 3 visible rows**. For 5×5 you change three declarations and nothing else in the engine:

| Item | Sample (5×3) | Your 5×5 | Note |
|---|---|---|---|
| `INITIAL_BOARD[i].length` | 5 (3 + 2 padding) | **7** (5 + 2 padding) | `BOARD_DIMENSIONS.y = len − 2` |
| `BOARD_DIMENSIONS` | `{x:5, y:3}` | `{x:5, y:5}` | derived |
| `BOARD_SIZES` | 600 × 360 px | **600 × 600 px** | `SYMBOL_SIZE × dims` |
| `reelLength` (engine) | 5 | **7** | changes every derived timing below |
| ways count | 3⁵ = 243 | **5⁵ = 3125** | math side only |
| desktop canvas | 1422 × 800 | likely **1422 × 1000** or shrink `SYMBOL_SIZE` to ~96 | board must fit with UI |

Timing shifts that fall out of `reelLength 5 → 7`, cascading engine [DERIVED]:

| Quantity | 5×3 | 5×5 | Δ |
|---|---|---|---|
| `basePaddingSize` = len × 1.25 | 6.25 | **8.75** | +40 % |
| fall-in wait, reel 0 | 20 ms | 80 × (8.75/7 − 1) = **20 ms** | unchanged |
| fall-in wait, reel 4 | 420 ms | 80 × (43.75/7 − 1) = **420 ms** | unchanged |
| per-reel stagger | 100 ms | **100 ms** | unchanged — the formula is len-invariant |
| fall-out distance = len × 120 | 600 px | **840 px** | +40 % |
| fall-out duration @3.5 | 171 ms | **240 ms** | +40 % |
| fall-in distance = (len−0.5) × 120 | 540 px | **780 px** | +44 % |
| land duration @3.5 (bounce 60) | 137 ms | **206 ms** | +50 % |
| bounce duration @0.15 | 400 ms | **400 ms** | unchanged |
| reel 4 fully settled | 1077 ms | **1146 ms** | +6 % |
| per-symbol fall-in stagger span | 120 ms | 30 × 5 = **150 ms** | +25 % |

So a 5×5 cascading board on stock constants lands in **1146 ms** normal / **≈190 ms** turbo [DERIVED]. If your existing game feels faster than that, cut `reelFallInDelay` from 80 to ~55 ms and `symbolFallInBounceSpeed` from 0.15 to ~0.22 (bounce 400 → 273 ms).

### 13.4 Converting your timings into SDK units

The SDK expresses motion as **px/ms speed**, not duration. Conversion, given your symbol height *h* px and your measured durations [DERIVED]:

| Your value | SDK constant | Formula |
|---|---|---|
| reel-drop duration `D` ms over `n` symbol heights | `symbolFallInSpeed` | `(n·h − bounce) / D` |
| settle/overshoot duration `B` ms with overshoot `o` (fraction of h) | `symbolFallInBounceSpeed` + `…BounceSizeMulti` | `multi = o`; `speed = (o·h) / B` |
| reel-stop stagger `S` ms | `reelFallInDelay` | `S / (basePaddingMultiplier)` — because delay = `reelFallInDelay × (padding/len − 1)` and the per-reel increment of `(padding/len − 1)` is exactly `reelPaddingMultiplierNormal` |
| anticipation hold `A` ms on first teased reel | `reelPaddingMultiplierAnticipated` | `A / (reelFallInDelay) / 1 + …` — solve `A = reelFallInDelay × ((prev + len·mult)/len − 1)` |
| spinning-strip blur speed `v` px/s | `reelSpinSpeed` | `v / 1000` |

Worked example: you want a **125 ms** reel-stop stagger → `reelFallInDelay = 125 / 1.25 = 100` ms [DERIVED]. You want the first anticipated reel to hold **2500 ms** with `reelFallInDelay = 100`, `reelLength = 7`, previous padding 17.5 → solve `2500 = 100 × ((17.5 + 7m)/7 − 1)` → `m = 24.6` → set `reelPaddingMultiplierAnticipated = 24.6` [DERIVED].

### 13.5 Custom spin lifecycle → book/event model

This is the mapping that matters. Left column = a typical custom engine; right = where it goes.

| Your lifecycle stage | SDK destination | Owner |
|---|---|---|
| `onSpinPressed()` | `ButtonBetProvider.onpress()` → `eventEmitter.broadcast({type:'bet'})` → `gameActor.send({type:'BET'})` | UI + `EnableGameActor.svelte` |
| debit balance / call backend | `newGame` actor → `requestBet()` → `POST /wallet/play` | `createPrimaryMachines.ts` |
| start reels spinning immediately (optimistic) | `onNewGameStart` hook → `enhancedBoard.preSpin({})` — fires **before** the network call, skipped when `isTurbo && isAutoBetting` or `isSpaceHold` | `apps/<game>/src/game/actor.ts` |
| receive outcome grid | `data.round.state` = `BookEvent[]`; **`reveal.board` is the grid** | RGS |
| stop reels one by one at outcome | `reveal` handler → `enhancedBoard.spin({revealEvent})` | `bookEventHandlerMap.reveal` |
| decide which reels tease | **not yours any more** — `reveal.anticipation: number[]` comes from the math | math SDK |
| evaluate ways wins | **delete** — `winInfo.wins[]` arrives with `symbol`, `kind`, `win`, `positions[]`, `meta.multiplier` | math SDK |
| animate winning symbols | `winInfo` handler → `sequence(wins, …)` → `boardWithAnimateSymbols` → per-symbol `symbolState = 'win'` → await Spine `complete` → `'postWinStatic'` | `Board.svelte` |
| running total counter | `setTotalWin` → `stateBet.winBookEventAmount = amount` (reactive label) | `state-shared` |
| big-win celebration | `setWin` (carries `winLevel` 1–10) → `winShow`/`winUpdate`/`winHide` | `Win.svelte` |
| enter free spins | `freeSpinTrigger` (carries `totalFs`, `positions`) → 14-step emitterEvent sequence | `bookEventHandlerMap` |
| free-spin counter tick | `updateFreeSpin` `{amount, total}` | `FreeSpinCounter.svelte` |
| free-spin summary | `freeSpinEnd` `{amount, winLevel}` | `FreeSpinOutro.svelte` |
| credit balance / settle | `endGame` actor → `requestEndRound()`, timing per `getBetType()` (§5.1) | `createPrimaryMachines.ts` |
| return to idle | bet machine `end` → `gameActor` `onDone: 'idle'` | XState |
| your "quick spin" flag | `stateBet.isTurbo` + `SPIN_OPTIONS_FAST` + Spine `timeScale()` = 2 | two systems, both must be wired |
| your "stop" button | `stopButtonClick` → `enhancedBoard.stop()` → `interruptible.interrupt()` | `Board.svelte` |
| your disconnect recovery | `resumeBet` machine + `createBonusSnapshot` custom bookEvent | `utils.ts` `convertTorResumableBet` |

Two invariants to internalise:

1. **You no longer own outcome timing, only outcome *presentation*.** The book's event order *is* the storyboard. If you want "wild lands → reel 4 teases → win", the math must emit events in that order; you cannot reorder client-side.
2. **Every custom mechanic becomes a bookEvent + handler + emitterEvent(s) + component.** The README states this as the universal extension recipe [1]. A 5×5 ways game with, say, a walking-wild feature needs `walkingWildMove` in the math, a handler that broadcasts `wildMoveStart`/`wildMoveEnd`, and a component awaiting the Spine completion.

Resume/snapshot is the least obvious piece — verbatim [51]:

```ts
const BOOK_EVENT_TYPES_TO_RESERVE_FOR_SNAPSHOT = [
	'updateGlobalMult', 'freeSpinTrigger', 'updateFreeSpin', 'setTotalWin',
];

export const convertTorResumableBet = (betToResume: Bet) => {
	const resumingIndex = Number(betToResume.event);
	const bookEventsBeforeResume = betToResume.state.filter((_, i) => i < resumingIndex);
	const bookEventsAfterResume  = betToResume.state.filter((_, i) => i >= resumingIndex);
	const bookEventToCreateSnapshot = {
		index: 0, type: 'createBonusSnapshot',
		bookEvents: bookEventsBeforeResume.filter((e) =>
			BOOK_EVENT_TYPES_TO_RESERVE_FOR_SNAPSHOT.includes(e.type)),
	};
	return { ...betToResume, state: [bookEventToCreateSnapshot, ...bookEventsAfterResume] };
};
```
— *StakeEngine/web-sdk, `apps/ways/src/game/utils.ts`*

Any stateful feature you add (global multiplier, sticky wilds, collected symbols) must add its bookEvent type to that whitelist or a mid-bonus reload will lose it.

### 13.6 Effort estimate

All `[ESTIMATE]`, one experienced Pixi dev already fluent in TypeScript, **not** yet fluent in Svelte 5 runes:

| Workstream | Days |
|---|---|
| Learn Svelte 5 runes + `pixi-svelte` idioms (build a symbol + board in Storybook) | 3–5 |
| Scaffold app from `apps/ways`, rip out sample art, wire 5×5 geometry | 2 |
| Asset repack: atlases, sprite sheets, Spine re-export, audio sprite, fonts | 3–4 |
| Port board/symbol/reel-frame component tree | 4–6 |
| Port win presentation (tiers, count-up, coins, big-win Spine) | 3–4 |
| Port free-spins intro/outro/counter/transition | 3–4 |
| Timing tuning against your existing build (side-by-side frame comparison) | 3–5 |
| UI: bet controls, autoplay w/ confirmation, turbo, sound toggle, menu, 4 layouts | 4–6 |
| Paytable + game rules + UI guide screens (approval-mandatory content) | 2–3 |
| Replay mode (`UIReplay`, hide betting, Play/Play-Again) | 1–2 |
| Math SDK: 5×5 ways model, 100k–1M sims, force files, optimisation to RTP band | 8–15 (separate skillset) |
| Publish loop, review fixes, jurisdiction/social language pass | 3–5 |
| **Front-end total** | **28–46 days** |
| **Including math** | **36–61 days** |

The Pixi v7→v8 migration is *implicit* in the port because you rewrite the display tree anyway — that's the one saving grace. Attempting to keep the v7 engine and only bolt on the RGS client (as `Raw-Fun-Gaming/stake-engine-client` does — a Svelte-free TypeScript extraction of the RGS layer) is viable and cuts the front-end estimate to roughly **10–16 days**, but you forfeit `createLayout`, the reel engines, the XState lifecycle, replay scaffolding and the UI packages, and you own compliance for all of them.

---

## BUILD PARAMETERS (machine-readable)

```json
{
  "sdk": {
    "pixiVersion": 8,
    "svelteVersion": 5,
    "viteVersion": "6.2.0",
    "sveltekitVersion": "2.17.3",
    "nodeVersion": "22.16.0",
    "pnpmVersion": "10.5.0",
    "commitRead": "1843d60cedb94b390e641b563f32ad64353bec5e",
    "commitDate": "2025-11-28"
  },
  "pixiApplicationInit": {
    "autoDensity": true,
    "backgroundAlpha": 0,
    "multiView": false,
    "antialias": true,
    "clearBeforeRender": true,
    "preference": "webgpu",
    "powerPreference": "high-performance",
    "resolutionSource": "devicePixelRatio",
    "resizeTo": "window",
    "autoPreventDefault": false,
    "canvasTouchAction": "auto",
    "tickerMaxFps": null
  },
  "amountScaling": {
    "apiAmountMultiplier": 1000000,
    "bookAmountMultiplier": 100,
    "smallestFiatUnit": 0.01,
    "payoutMultiplierScale": 100
  },
  "board": {
    "symbolSizePx": 120,
    "reelPaddingFraction": 0.53,
    "paddedRowsTop": 1,
    "paddedRowsBottom": 1,
    "sampleVisibleRows": 3,
    "sampleReels": 5,
    "target5x5": { "reels": 5, "visibleRows": 5, "reelArrayLength": 7, "boardWidthPx": 600, "boardHeightPx": 600, "ways": 3125 }
  },
  "spinningReel": {
    "normal": {
      "reelPreSpinSpeedPxPerMs": 2,
      "reelSpinSpeedPxPerMs": 3,
      "reelSpinSpeedBeforeBouncePxPerMs": 4,
      "reelBounceBackSpeedPxPerMs": 0.15,
      "reelBounceSizeMulti": 0.3
    },
    "turbo": {
      "reelPreSpinSpeedPxPerMs": 5,
      "reelSpinSpeedPxPerMs": 5,
      "reelSpinSpeedBeforeBouncePxPerMs": 4,
      "reelBounceBackSpeedPxPerMs": 0.15,
      "reelBounceSizeMulti": 0.05
    },
    "reelPaddingMultiplierNormal": 1.2,
    "reelPaddingMultiplierAnticipated": 10,
    "reelSpinDelayMs": 145,
    "easing": { "preSpinFirstPass": "backIn", "preSpinLoop": "linear", "bounceBack": "sineOut" },
    "derived": {
      "reelStopStaggerMs": 240,
      "reelStopTimesMs": [639, 879, 1119, 1359, 1599],
      "turboTotalMs": 161,
      "turboWhileSpinningTotalMs": 40,
      "anticipatedReel2TotalMs": 2879,
      "anticipatedReel3TotalMs": 4879,
      "preSpinLoopPeriodMs": 200,
      "preSpinFirstPassMs": 300,
      "preSpinLoopSpeedPxPerSec": 3000
    }
  },
  "cascadingReel": {
    "normal": {
      "symbolFallOutSpeedPxPerMs": 3.5,
      "symbolFallOutIntervalMs": 20,
      "symbolFallInSpeedPxPerMs": 3.5,
      "symbolFallInIntervalMs": 30,
      "symbolFallInBounceSpeedPxPerMs": 0.15,
      "symbolFallInBounceSizeMulti": 0.5
    },
    "turbo": {
      "symbolFallOutSpeedPxPerMs": 7,
      "symbolFallOutIntervalMs": 0,
      "symbolFallInSpeedPxPerMs": 7,
      "symbolFallInIntervalMs": 0,
      "symbolFallInBounceSpeedPxPerMs": 0.3,
      "symbolFallInBounceSizeMulti": 0.25
    },
    "reelFallInDelayMs": 80,
    "reelFallOutDelayMs": 145,
    "reelPaddingMultiplierNormal": 1.25,
    "reelPaddingMultiplierAnticipated": 18,
    "easing": { "landBounce": "backOut" },
    "derived5x3": {
      "reelStopStaggerMs": 100,
      "fallInWaitPerReelMs": [20, 120, 220, 320, 420],
      "fallOutDurationMs": 171,
      "landDurationMs": 137,
      "bounceDurationMs": 400,
      "reel0SettledMs": 557,
      "reel4SettledMs": 1077,
      "turboSettledMs": 173,
      "turboSpeedupFactor": 6.2,
      "anticipatedHoldMs": [1560, 3000, 4440]
    },
    "derived5x5": {
      "reelStopStaggerMs": 100,
      "fallOutDurationMs": 240,
      "landDurationMs": 206,
      "bounceDurationMs": 400,
      "reel4SettledMs": 1146,
      "turboSettledMs": 190,
      "perSymbolFallInStaggerSpanMs": 150
    }
  },
  "turboAndSkip": {
    "spineTimeScaleTurbo": 2,
    "spineTimeScaleNormal": 1,
    "spaceHoldThresholdMs": 400,
    "spaceHoldForcesTurbo": true,
    "anticipatedReelsUnskippable": true,
    "skipRule": "noStop ? await : (isTurbo && isSpinning) ? skip : interruptibleAwait",
    "stopButtonOneShotPerReveal": true
  },
  "winTiers": {
    "levels": [1,2,3,4,5,6,7,8,9,10],
    "aliases": ["zero","standard","small","nice","substantial","big","superwin","mega","epic","max"],
    "types": ["small","small","small","medium","medium","big","big","big","big","big"],
    "presentDurationMs": [0,600,1000,1500,2000,6000,18000,20000,26000,32000],
    "texts": [null,null,null,null,null,"BIG WIN","SUPER WIN","MEGA WIN","EPIC WIN!","MAX WIN"],
    "winLevelSource": "math-sdk (bookEvent.winLevel)",
    "postCountUpHoldMs": 300,
    "countUpEasing": "linear",
    "bigWinDimColor": "0x000000",
    "bigWinDimAlpha": 0.5,
    "bigWinFontSizePx": 432,
    "smallWinFontSizePx": 120,
    "bigWinMaxWidthPx": 2130,
    "maxWinHidesUi": true
  },
  "ui": {
    "uiBaseSize": 150,
    "uiBaseFontSize": 45,
    "desktopBaseSize": 135,
    "landscapeBaseSize": 165,
    "tabletBaseSize": 180,
    "portraitBaseSize": 198,
    "desktopBackgroundWidths": [218.79, 800, 350, 395.69],
    "landscapeBackgroundWidths": [267.41, 1000, 530.66],
    "tabletBackgroundWidths": [291.72, 650, 350, 527.59],
    "portraitDrawerFoldYPx": 550,
    "portraitDrawerButtonFoldYPx": 50,
    "drawerEasing": "cubicInOut",
    "fadeContainerDefaultMs": 400,
    "autoSpinOptions": [10,25,50,75,100,250,500,1000,"Infinity"],
    "lossLimitMultipliers": [5,10,25,50,100,"Infinity"],
    "singleWinLimitMultipliers": [5,10,25,50,100,"Infinity"],
    "zIndexModal": 50,
    "zIndexDialog": 100,
    "zIndexInfo": 150
  },
  "layout": {
    "ratioBreakpointWideSquare": 1.3,
    "ratioBreakpointNarrowSquare": 0.8,
    "sizeBreakpointSmallMobile": 375,
    "sizeBreakpointMobile": 480,
    "sizeBreakpointTablet": 820,
    "sizeBreakpointLargeTablet": 1024,
    "gameCanvas": {
      "desktop":   { "width": 1422, "height": 800 },
      "landscape": { "width": 1600, "height": 900 },
      "tablet":    { "width": 1000, "height": 1000 },
      "portrait":  { "width": 800,  "height": 1422 }
    },
    "uiCanvasStandard": {
      "desktop":   { "width": 1920, "height": 1080 },
      "landscape": { "width": 1920, "height": 1080 },
      "tablet":    { "width": 1920, "height": 1920 },
      "portrait":  { "width": 1080, "height": 1920 }
    },
    "scaleStrategy": "contain",
    "scaleFormula": "Math.min(canvasW/mainW, canvasH/mainH)",
    "anchor": 0.5,
    "safeAreaInsetsHandled": false,
    "backgroundRatioNormal": 2.039,
    "backgroundRatioPortrait": 0.5625,
    "stakeIframePx": { "width": 1200, "height": 675 },
    "stakeMiniPlayerPx": { "width": 400, "height": 225 },
    "stakeMiniExpandedPx": { "width": 800, "height": 450 }
  },
  "audio": {
    "engine": "howler",
    "players": ["music", "loop", "once"],
    "defaultVolumeMaster": 75,
    "defaultVolumeMusic": 75,
    "defaultVolumeSfx": 75,
    "effectiveMusicGain": 0.5625,
    "effectiveSfxGainDb": -5.0,
    "spriteEntryCount": 52,
    "formatsShipped": ["m4a", "mp3", "ogg", "ac3"],
    "formatSizesBytes": { "m4a": 4169976, "mp3": 4872925, "ogg": 3726515, "ac3": 4872150 },
    "bgmMainLenMs": 132452.83,
    "bgmFreespinLenMs": 69120,
    "bigWinBgmLenMs": 8000,
    "coinLoopLenMs": 17125.01,
    "reelStopSfxLenMs": [243.63, 246.67, 241.00, 241.97, 239.89],
    "scatterStopSfxLenMs": [994.85, 1344.78, 1060.52, 996.15, 997.53],
    "anticipationLoopLenMs": 7680.54,
    "anticipationFadeInMs": 1000,
    "reelStopForcePlayWhenTurbo": false,
    "muteOnTabHidden": true,
    "soundMountedAfterUserGesture": true
  },
  "assets": {
    "spineParserScale": 2,
    "atlasFilter": "Linear,Linear",
    "atlasPageSizes": {
      "symbols": [1032, 1032],
      "symbols2": [1969, 1222],
      "symbols3": [1606, 1564],
      "background": [2028, 1439],
      "backgroundFeature": [2033, 1561],
      "loader": [1546, 1540],
      "fsIntro": [1744, 1243],
      "anticipation": [1140, 1036],
      "bigwin": [680, 1017],
      "transition": [1219, 1042],
      "tumbleWin": [1984, 493],
      "reelhouse": [1913, 977]
    },
    "webpVsPngMedianRatio": 3.3,
    "preloadPhaseAssets": ["loader", "pressToContinueText", "progressBar", "foregroundAnimation", "foregroundFeatureAnimation", "sound"],
    "loadingProgressGranularityPercent": 3.6,
    "sampleStaticTotalMb": 54,
    "sampleAudioMb": 17,
    "sampleSpinesMb": 27,
    "sampleSpritesMb": 7.3,
    "sampleFontsMb": 2.0,
    "realisticShipTargetMb": 22,
    "gameTileArtMaxMb": 3
  },
  "build": {
    "assetsInlineLimit": "Infinity",
    "bundleStrategy": "inline",
    "adapter": "adapter-static",
    "outputEntry": ".svelte-kit/output/prerendered/pages/index.html",
    "outputClientDir": ".svelte-kit/output/client",
    "externalNetworkAllowed": false,
    "storybookPort": 6001,
    "devPort": 3001
  },
  "rgs": {
    "endpoints": {
      "authenticate": "POST /wallet/authenticate",
      "balance": "POST /wallet/balance",
      "play": "POST /wallet/play",
      "endRound": "POST /wallet/end-round",
      "event": "POST /bet/event",
      "action": "POST /bet/action",
      "replay": "GET /bet/replay/{game}/{version}/{mode}/{event}",
      "sessionStart": "POST /session/start",
      "search": "POST /game/search"
    },
    "endRoundTiming": {
      "noWin": "never",
      "singleRoundWin": "at newGame (pre-animation)",
      "bonusWin": "at endGame (post-animation)"
    },
    "eventCheckpointOnlyForMultiReveal": true,
    "queryParamsPlay": ["sessionID", "rgs_url", "lang", "currency", "device", "social", "demo"],
    "queryParamsReplay": ["replay", "game", "version", "mode", "event", "rgs_url", "currency", "amount", "lang", "device", "social"],
    "mockSessionDefaultBalance": 100000,
    "languagesSupported": 16,
    "currenciesFiat": 48,
    "currenciesSocial": 3
  },
  "betModeDefaults": {
    "BASE": { "costMultiplier": 1.0, "type": "default" },
    "ANTE": { "costMultiplier": 1.2, "type": "activate" },
    "SUPERANTE": { "costMultiplier": 5, "type": "activate" },
    "SUPERSPIN": { "costMultiplier": 25, "type": "activate" },
    "BONUS": { "costMultiplier": 100, "type": "buy" },
    "SUPER": { "costMultiplier": 200, "type": "buy" },
    "sampleRtp": 0.97,
    "sampleMaxWinX": 5000
  },
  "approvalLimits": {
    "rtpMinPercent": 90.0,
    "rtpMaxPercent": 96.70,
    "crossModeRtpSpreadPercent": 0.5,
    "maxPayoutMultiplierHard": 500000,
    "maxCostMultiplierHard": 2000,
    "nonZeroHitRateOneInN": 50,
    "baseModeCostMultiplier": 1.0,
    "baseStdDevMin": 0.6,
    "maxWinReachabilityOneInN": 10000000,
    "simulationCountMin": 100000,
    "simulationCountMax": 1000000,
    "rgsMaxBetCostUsd": 500000,
    "rgsMaxSinglePayoutUsd": 50000000,
    "betTemplateBaseBetMinUsd": 1,
    "betTemplateBaseBetMaxUsd": 1000,
    "eventsFileMaxGb": 4.2,
    "eventsPerModeMax": 10000000,
    "twoStar": { "maxExposureUsd": 15000000, "maxBetCostUsd": 100000, "maxPayoutX": 50000, "maxCostX": 1000, "maxBaseStdDev": 50.0, "cvarPerStake": 700, "cvarAbsolute": 20000, "pGte5000x": 0.010, "pGte10000x": 0.005, "etlGt40x": 0.8, "etlGt10000x": 0.6, "etlSum": 1.3 },
    "threeStar": { "maxExposureUsd": 50000000, "maxBetCostUsd": 500000, "maxPayoutX": 100000, "maxCostX": 2000, "maxBaseStdDev": 60.0, "cvarPerStake": 700, "cvarAbsolute": 50000, "pGte5000x": 0.050, "pGte10000x": 0.010, "etlGt40x": 0.9, "etlGt10000x": 0.8, "etlSum": 1.5 },
    "reviewerCount": 3,
    "starScaleMin": 0,
    "starScaleMax": 3,
    "approvalMeanStarThreshold": 1
  },
  "portEstimateDays": {
    "learnSvelteRunes": [3, 5],
    "scaffold": [2, 2],
    "assetRepack": [3, 4],
    "boardComponents": [4, 6],
    "winPresentation": [3, 4],
    "freeSpins": [3, 4],
    "timingTuning": [3, 5],
    "uiAndLayouts": [4, 6],
    "paytableAndRules": [2, 3],
    "replayMode": [1, 2],
    "frontEndTotal": [28, 46],
    "mathSdk": [8, 15],
    "grandTotal": [36, 61],
    "clientOnlyAlternative": [10, 16]
  }
}
```

---

## GAPS

- **No published front-end bundle size limit.** Approval docs only say "optimised bundle size" [18]. The 22 MB ship target in §9.4 is my arithmetic on the sample assets, not a platform rule. *Settled by:* asking Stake Engine support for a byte ceiling, or by measuring a published 3★ title's network waterfall.
- **No `winLevel` threshold table.** Every sample reads `bookEvent.winLevel` straight from the math; the client helper `createGetWinLevelDataByBookEventAmount` is unused and `winLevelToBetAmountMultiplierThresholdMaps` is never populated in the repo. The x-multiplier boundaries for "big"/"mega"/"epic" therefore live in each studio's Python model. *Settled by:* reading a published math config, or `math_docs/source_section/event_info` with the win-level event generator.
- **Svelte `Tween` default duration/easing not stated in the SDK.** I asserted 400 ms / linear from Svelte 5's documented defaults; `FadeContainer` and `WinCountUpProvider` both rely on it implicitly. *Settled by:* reading `svelte/motion` source at the pinned `5.20.5`.
- **No measured frame rate or GPU budget.** No `ticker.maxFPS`, no draw-call target, no texture-memory ceiling anywhere in the repo. Approval says "no laggy" [18] with no number. *Settled by:* profiling a built sample on a mid-range Android at 400×225 and 1200×675.
- **`MOTION_BLUR_VELOCITY = 31` is declared in all six sample apps and referenced by none.** Dead constant — the intended blur filter was removed. Its unit (px/frame? px/ms?) is unrecoverable from the repo.
- **`minimumRoundDuration` in `jurisdiction` is read into `stateConfig` but never enforced** by any SDK code path. Some jurisdictions require a floor (commonly 2500 ms in EU markets) — the SDK leaves that to the studio. *Settled by:* asking which jurisdictions set it non-zero and what value.
- **`/game/search` endpoint is `TBD` in the generated schema** (`bookID`, `kind`, `symbol`, `hasWild`, `wildMult`, `gameType`) and is not called by any SDK code. It looks like the server-side force/search facility that would let a dev request a specific outcome live rather than via replay. *Settled by:* Stake Engine confirming whether it is enabled on dev sessions.
- **Number of Spine draw calls per board.** Ways uses 3 shared symbol atlases; whether Pixi 8 batches across atlas pages during a win animation (when 5–15 symbols animate simultaneously) is unmeasured. *Settled by:* `__PIXI_APP__` devtools capture during a `winInfo` with 10+ positions.
- **`stakeengine.github.io` vs `stake-engine.com/docs` disagree** on Node version (18.18.0 vs 22.16.0) and the GitHub Pages front-end docs are visibly stale relative to `main`. I treated the repo as authoritative throughout; if a reviewer cites the doc site, expect friction.
- **No data on how Stake weights the three reviewer scores in practice**, nor what fraction of submissions land at 1★. The published penalty ladder is precise; the qualitative design bar is not.

---

## Sources

[1] https://github.com/StakeEngine/web-sdk — `README.md` (1107 lines)
[2] https://github.com/StakeEngine/web-sdk/blob/main/packages/utils-slots/src/createReelForSpinning.svelte.ts
[3] https://github.com/StakeEngine/web-sdk/blob/main/packages/utils-slots/src/createReelForCascading.svelte.ts
[4] https://github.com/StakeEngine/web-sdk/blob/main/apps/ways/src/game/constants.ts
[5] https://github.com/StakeEngine/web-sdk/blob/main/apps/lines/src/game/constants.ts
[6] https://github.com/StakeEngine/web-sdk/blob/main/packages/utils-xstate/src/createIntermediateMachineBet.ts
[7] https://github.com/StakeEngine/web-sdk/blob/main/packages/utils-xstate/src/createPrimaryMachines.ts
[8] https://github.com/StakeEngine/web-sdk/blob/main/packages/utils-book/src/createPlayBookUtils.ts
[9] https://github.com/StakeEngine/web-sdk/blob/main/packages/utils-event-emitter/src/createEventEmitter.ts
[10] https://github.com/StakeEngine/web-sdk/blob/main/packages/utils-layout/src/createLayout.svelte.ts
[11] https://github.com/StakeEngine/web-sdk/blob/main/packages/pixi-svelte/src/lib/components/InitialiseApplication.svelte
[12] https://github.com/StakeEngine/web-sdk/blob/main/packages/pixi-svelte/src/lib/components/AssetsLoader.svelte
[13] https://github.com/StakeEngine/web-sdk/tree/main/packages/utils-sound/src
[14] https://github.com/StakeEngine/web-sdk/blob/main/apps/ways/src/game/winLevelMap.ts
[15] https://stake-engine.com/docs/approval-guidelines/math-verification
[16] https://stake-engine.com/docs/approval-guidelines/game-replay-requirements
[17] https://stake-engine.com/docs/approval-guidelines/front-end-communication
[18] https://stake-engine.com/docs/approval-guidelines/game-quality-rankings
[19] https://stake-engine.com/docs/approval-guidelines/rgs-communication
[20] https://stake-engine.com/docs/approval-guidelines/jurisdiction-requirements
[21] https://stake-engine.com/docs/approval-guidelines/game-tile-requirements
[22] https://stake-engine.com/docs/rgs/wallet
[23] https://stakeengine.github.io/math-sdk/rgs_docs/data_format/
[24] https://stakeengine.github.io/math-sdk/math_docs/gamestate_section/force_info/
[25] https://github.com/StakeEngine/web-sdk/blob/main/packages/constants-shared/bet.ts
[26] https://github.com/StakeEngine/web-sdk/blob/main/packages/components-ui-pixi/src/constants.ts
[27] https://github.com/StakeEngine/web-sdk/blob/main/packages/components-shared/src/components/OnHotkey.svelte
[28] https://github.com/StakeEngine/web-sdk/blob/main/packages/components-shared/src/components/Authenticate.svelte
[29] https://github.com/StakeEngine/web-sdk/blob/main/packages/config-vite/index.js and `packages/config-svelte/index.js`
[30] https://stake-engine.com/docs/approval-guidelines
[31] https://github.com/StakeEngine/web-sdk/blob/main/packages/rgs-fetcher/src/schema.ts
[32] `apps/ways/static/assets/**` — file sizes measured on local clone
[33] https://github.com/StakeEngine/web-sdk/blob/main/apps/ways/package.json
[34] https://stake-engine.com/docs/front-end/getting-started
[35] https://github.com/StakeEngine/web-sdk/blob/main/packages/utils-shared/amount.ts
[36] https://github.com/StakeEngine/web-sdk/blob/main/packages/utils-xstate/src/createGameActor.ts
[37] https://github.com/StakeEngine/web-sdk/blob/main/packages/utils-xstate/src/createIntermediateMachineAutoBet.ts
[38] https://github.com/StakeEngine/web-sdk/blob/main/packages/utils-book/src/utils.ts
[39] https://github.com/StakeEngine/web-sdk/blob/main/packages/utils-shared/interruptible.ts
[40] https://github.com/StakeEngine/web-sdk/blob/main/packages/components-ui-pixi/src/components/ButtonBetProvider.svelte
[41] https://github.com/StakeEngine/web-sdk/blob/main/packages/components-pixi/src/components/WinCountUpProvider.svelte and `apps/ways/src/components/Win.svelte`
[42] https://github.com/StakeEngine/web-sdk/blob/main/packages/components-pixi/src/components/FadeContainer.svelte
[43] https://github.com/StakeEngine/web-sdk/blob/main/packages/components-ui-pixi/src/components/LayoutPortrait.svelte
[44] https://github.com/StakeEngine/web-sdk/blob/main/packages/state-shared/src/stateSound.svelte.ts
[45] https://github.com/StakeEngine/web-sdk/blob/main/apps/ways/src/game/stateGame.svelte.ts
[46] https://github.com/StakeEngine/web-sdk/blob/main/apps/ways/src/components/Game.svelte
[47] https://github.com/StakeEngine/web-sdk/blob/main/apps/ways/src/game/stateLayout.ts
[48] https://github.com/StakeEngine/web-sdk/blob/main/packages/components-layout/src/components/MainContainer.svelte
[49] https://github.com/StakeEngine/web-sdk/blob/main/packages/config-storybook/src/preview.ts
[50] https://github.com/StakeEngine/web-sdk/blob/main/apps/ways/src/stories/ModeBaseBook.stories.svelte
[51] https://github.com/StakeEngine/web-sdk/blob/main/apps/ways/src/game/utils.ts
[52] https://github.com/StakeEngine/web-sdk/blob/main/packages/state-shared/src/constants.ts — `DEFAULT_BET_MODE_META`
[53] https://github.com/Raw-Fun-Gaming/stake-engine-client — Svelte-free TypeScript extraction of the RGS client
