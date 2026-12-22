# TOOL-dWellOiledMachine-83 — the supervisor start claim taken and broken through the tree's guarded mkdir lock, lifted into the kit library

**Status:** CLOSED · rev-5 · 2026-12-13 · node a · Tier-2 · base 0689e7fa · streams tooling · order 30 · advances TOOL-dWellOiledMachine-62

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 |
| [2026-10-27-build-TOOL-dWellOiledMachine-83-deviation-831.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-83-deviation-831.md) | deviation | — |
| [2026-12-06-build-TOOL-dWellOiledMachine-83-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-83-acceptance-ledger.md) | journal | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-83-deviation-1583.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-83-deviation-1583.md) | deviation | — |
| [2026-12-13-prompt-TOOL-dWellOiledMachine-83-1-prompt-writer.md](../prompts/2026-12-13-prompt-TOOL-dWellOiledMachine-83-1-prompt-writer.md) | log | — |
| [2026-12-13-prompt-TOOL-dWellOiledMachine-83-2-spec-writer.md](../prompts/2026-12-13-prompt-TOOL-dWellOiledMachine-83-2-spec-writer.md) | log | — |
| [2026-12-13-prompt-TOOL-dWellOiledMachine-83-handback-brief.md](../prompts/2026-12-13-prompt-TOOL-dWellOiledMachine-83-handback-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dWellOiledMachine-80-spec-audit.md](../reviews/2026-10-27-review-TOOL-dWellOiledMachine-80-spec-audit.md) | spec-audit | TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-90 |
| [2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md) | diff-review | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 TOOL-dWellOiledMachine-975 TOOL-dWellOiledMachine-976 TOOL-dWellOiledMachine-977 TOOL-dWellOiledMachine-978 TOOL-dWellOiledMachine-979 TOOL-dWellOiledMachine-980 TOOL-dWellOiledMachine-981 TOOL-dWellOiledMachine-982 TOOL-dWellOiledMachine-984 TOOL-dWellOiledMachine-990 TOOL-dWellOiledMachine-991 TOOL-dWellOiledMachine-992 TOOL-dWellOiledMachine-993 |

<!-- /gen:spec-records -->

## 1. Goal

Promoted from the spec audit of the round-1 promotions
(`memory/builds/dWellOiledMachine/reviews/2026-10-27-review-TOOL-dWellOiledMachine-63-spec-audit.md`),
finding 30, item H4, at HIGH. TOOL-dWellOiledMachine-78 S4 breaks a stale start claim by renaming it
to `<slug>.starting.stale.<own pid>` and re-checks nothing after the rename. When ticks A and B both
judge one claim stale, B renames, deletes and makes a fresh claim, then A's rename moves B's FRESH
claim, and both ticks hold a claim: the double start the unit exists to prevent. The tree already has
one non-waiting `mkdir` lock that breaks only under a `.break` guard and re-checks staleness under it:
`write_dir_lock` in the `gov_feed_sh` block (`tools/lib/gov-feed.sh#write_dir_lock`), landed by
TOOL-dPlacedRequest-24. This unit lets a caller hand that factory its own stale test, moves the
unattended kit's copy of the block into the kit library the tick sources, takes the start claim
through the factory, and deletes 78 S4's rename break.

## 2. Scope (IN)

- **S1** — The factory takes the caller's stale test. `write_dir_lock` in the `gov_feed_sh` block gains
  an optional fifth argument, the name of the stale test it runs at both of its stale reads: before it
  takes the `<lock>.break` guard and again under it. The argument defaults to `check_dir_lock_stale`,
  so every four-argument call keeps today's rule, and `write_dir_lock_wait` still passes four. The
  function's header comment and the block's directory-lock paragraph each gain one clause saying so.
  The canonical `tools/lib/gov-feed.sh` and every carrier of the block take the same bytes, which
  `tools/lib/resolve-python.test.sh#check_feed_copies` and the parity loop hold identical.
  Observed by AC4.
  **Readers:** by name: `tools/lib/gov-feed.sh` and each carrier in §4 Files touched, which define
  `write_dir_lock`; `tools/unattended/resume-tick.sh`, S3's one five-argument caller. by value: NO VALUE READERS — the default keeps every existing caller's stale reading.
- **S2** — The block moved into the kit library. The `gov_feed_sh` block, markers included, leaves
  `tools/unattended/unattended.sh` and enters `tools/unattended/lib-unattended.sh` after the library's
  `health_log_sh` block. The driver sources the library before any of its own code runs, so its calls
  reach the same definitions; its two comments saying the functions are defined in the block "below"
  name the library instead. The suite's four cuts of the block from the driver read the library.
  Observed by AC3.
  **Readers:** by name: `tools/unattended/unattended.sh`, which calls `write_dir_lock_wait`,
  `write_dir_lock`, `remove_dir_lock` and `write_dir_lock_pid`; `tools/unattended/unattended.test.sh`,
  whose four cuts read the block from a file; `tools/lib/resolve-python.test.sh`, whose
  `read_feed_carriers` finds carriers by the block's opening marker. by value: NO VALUE READERS — the
  block moves byte-identical.
- **S3** — The start claim through the factory. In `tools/unattended/resume-tick.sh#run_supervisors`
  the tick clears `CS_AGE`, sets its token to its pid and a UTC stamp, the two values 78 S3 records,
  and takes `<slug>.starting` with
  `write_dir_lock "$claim" "$tok" 0 supervisor-start check_supervisor_claim_stale`.
  A busy return prints `supervisor — <slug> · starting elsewhere` and starts nothing. A take that
  returns 0 prints TOOL-dWellOiledMachine-80's reap line when `CS_AGE` is set, writes the token to
  `tick` as today, runs the live check and the start, and releases with `remove_dir_lock "$claim" "$tok"`,
  so a release never removes a claim a breaker made. The claim's layout is `owner` and `until`, which
  the factory writes, then `tick`, which the tick writes. The seconds argument is 0 because no reader
  of the claim reads `until`. The claim's stale test is kept by passing it: the factory runs
  `check_supervisor_claim_stale` unchanged at both stale reads, and that function reads `tick` and the
  directory's age, never `owner` or `until`. So 78 S4's dead-tick test and 80's incomplete-claim arm
  decide every break, and the factory's own deadline, pid-file and two-minute rule decide none. The
  stale test resets `CS_AGE` on each call, so after a take that broke a claim it holds the verdict of
  the read made under the guard. The file's ONE START PER BUILD comment states the factory and the
  token. Observed by AC1, AC2, AC5.
  **Readers:** by name: `tools/unattended/resume-tick.sh`, the tick that takes the claim. by value: NO VALUE READERS — the claim directory is read only by the ticks that race for it.
- **S4** — The rename break deleted. 78 S4's rename to `<slug>.starting.stale.<own pid>`, its removal
  and its re-`mkdir` leave `tools/unattended/resume-tick.sh#run_supervisors`, and its bare `rm -rf` of
  the claim becomes S3's `remove_dir_lock`: the factory's guarded break is the only path that removes a
  stale claim. Observed by AC2.
  **Readers:** by name: `tools/unattended/resume-tick.sh` (or the runtime kit's copy once
  TOOL-dWellOiledMachine-28 moves it, READER NOT IN TREE), the one tick that spells the stale name. by value: NO VALUE READERS — the stale name was deleted by the tick that made it.

## 3. Non-goals (OUT)

- No change to which claims are stale: 78 S4's test stands, its incomplete-claim arm is
  TOOL-dWellOiledMachine-80's, and both stay in `check_supervisor_claim_stale` as they read today.
- No change to the claim's parent directory or to a non-`EEXIST` failure: TOOL-dWellOiledMachine-89's.
- No change to the directory lock for its existing callers: a four-argument `write_dir_lock` runs
  `check_dir_lock_stale` as before, and `write_dir_lock_wait`, `remove_dir_lock`, the events and the
  guard's one-minute self-heal are unchanged.
- No new carrier of the `gov_feed_sh` block, and nothing asked of TOOL-dPlacedRequest-24: that unit
  landed the factory under its names, and this unit extends it by one optional argument.
- No edit to the `gov_ref_sh` block, whose header says every carrier of it carries `gov_feed_sh` beside
  it: the driver reaches the block through the library beside it.

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-78` — the start claim of S3 and the stale test and rename break of S4, which this unit puts behind the guarded lock
- **consumes-from** external — TOOL-dPlacedRequest-24's `write_dir_lock`, `remove_dir_lock` and `check_dir_lock_stale` in the `gov_feed_sh` block, canonical in `tools/lib/gov-feed.sh`, the landed factory S1 extends
- **hands-off** `TOOL-dWellOiledMachine-92` — S1's stale-test argument on the landed factory and §8 F1's re-decision, which claims nothing of TOOL-dPlacedRequest-24's contract (finding 22)
- **hands-off** `TOOL-dWellOiledMachine-94` — S3's claim layout and token, the stale function the factory runs at both of its stale reads, and the reap line printed after the take (findings 4, 19, 29)

## 4. Design

### Evidence

- `tools/lib/gov-feed.sh#write_dir_lock` takes `<dir> <owner> <seconds> <stem>`, breaks a lock only
  under the `<lock>.break` guard, and re-runs `check_dir_lock_stale` under it by name; its header says
  no breaker removes a lock another breaker made. `tools/lib/gov-feed.sh#remove_dir_lock` releases
  only while `owner` reads the caller's token.
- `tools/lib/gov-feed.sh#check_dir_lock_stale` reads a lock stale when its deadline passed, or every
  process its `pid.<role>` files record is gone, or it has no deadline and is older than two minutes.
  `tools/unattended/resume-tick.sh#check_supervisor_claim_stale` reads a claim stale when its `tick`
  pid reads `no` and its stamp is older than two beats, or, its `tick` missing or torn, when the
  directory is older than two beats. The rules differ, so the claim cannot take the default.
- The block is defined in the canonical and six inline carriers (DERIVED:
  `git grep -l '^write_dir_lock()' -- tools skills` prints seven files).
  `tools/lib/resolve-python.test.sh#read_feed_carriers` finds them by the opening marker, and
  `tools/lib/resolve-python.test.sh#check_feed_copies` runs each copy alone beside the `health_log_sh`
  block it reaches: its own, or that of the one sibling it sources by a column-0 `. "$KIT_DIR/<name>"`
  line.
- The tick sources the kit library (`tools/unattended/resume-tick.sh@a4792896:121`) and not the
  driver. The library carries `health_log_sh` and no `gov_feed_sh`, so the factory must reach the
  library for the tick to call it. The driver sources the library
  (`tools/unattended/unattended.sh@9c2c73ac:140`) above its own copy of the block.
- `tools/unattended/resume-tick.sh#run_supervisors` takes the claim with a bare `mkdir`, and on a
  stale read renames it to `<claim>.stale.$$`, deletes it and makes it again, with no guard and no
  re-check; it releases with a bare `rm -rf`.
- No function the block defines is defined in the library or in a script that sources it (DERIVED:
  each `^<name>()` of the block, grepped over `lib-unattended.sh`, `resume-tick.sh`, `unattended.sh`
  less its block, `check-unattended.sh`, `check-brief-recorded.sh` and `check-pass-order.sh`).
- The suite cuts the block from the driver at four sites (DERIVED: `grep -c` of the cut over
  `tools/unattended/unattended.test.sh`): `tools/unattended/unattended.test.sh@94bccdc9:18643`,
  `tools/unattended/unattended.test.sh@94bccdc9:18805`,
  `tools/unattended/unattended.test.sh@94bccdc9:20196` and
  `tools/unattended/unattended.test.sh@94bccdc9:20880`.
- `skills/session-kickoff/manifest-check.sh` is on the `watch:` line of
  `memory/guides/SESSION-KICKOFF.md`, so editing it moves that manifest's `last-audit` stamp.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `supervisor-start-lock-broken`, `supervisor-start-guard-cleared` | health events | none |
| `stale-claim-race` | `supervise.py --fixture` plant | none |

No function name is minted: S1 adds an argument to `write_dir_lock`.

### Files touched (estimate)

- `tools/lib/gov-feed.sh`: S1, the canonical
- `tools/unattended/lib-unattended.sh`: S1, S2
- `tools/unattended/unattended.sh`: S2
- `tools/unattended/unattended.test.sh`: S2's four cuts
- `tools/memory-tree/gov-claim.sh`: S1
- `tools/push-main.sh`: S1
- `tools/run-gates/post-merge.sh`: S1
- `tools/runtime/bindings.sh`: S1
- `skills/session-kickoff/manifest-check.sh`: S1
- `memory/guides/SESSION-KICKOFF.md`: its `last-audit` re-stamp, for the watched carrier above
- `tools/unattended/resume-tick.sh` (or its tools/runtime/ home once TOOL-dWellOiledMachine-28
  moves it): S3, S4
- `tools/runtime/supervise.py`: the race plant

### Alternatives rejected

- **The factory's default stale rule for the claim, with the tick's pid in a `pid.<role>` file.** It
  breaks a dead tick's claim at once rather than after two beats, and reads the pid through
  `check_proc_gone` rather than the image-checked `check_pid_alive`: a change to which claims are
  stale, which §3 rules out.
- **Shadowing `check_dir_lock_stale` in a subshell around the take.** It leans on a name inside the
  block as a hidden seam, and `CS_AGE` dies with the subshell, so the reap line cannot be printed
  after the take.
- **A second guarded lock typed into the tick.** The directory lock is this kind's factory; a copy is
  the drift the charter's reuse rule exists to stop.
- **A re-check after 78's rename.** A rename that succeeded already moved whatever directory sat at
  the name, so a re-check after it cannot undo a move of a fresh claim.

## 5. Production-readiness checklist

- security — exactly one act session per item, which the claim protects; the release is token-keyed.
- perf / scale — one `mkdir` per start, two more on a break (DERIVED from `write_dir_lock`'s body).
  The library grows by the block's 496 lines (DERIVED: the marker-to-marker cut of
  `tools/lib/gov-feed.sh`, piped to `wc -l`), read by each script that sources it.
- error / empty / loading states — a busy factory prints why nothing started.
- observability — a break appends `supervisor-start-lock-broken` to the health log, and a cleared
  abandoned guard `supervisor-start-guard-cleared`, as the node locks do.
- risks — the factory's stated residual, an abandoned guard removed by two writers while a third
  takes it, applies to the claim unchanged (the block's WHAT THIS DOES NOT CHECK paragraph in
  `tools/lib/gov-feed.sh`). The stale test sets `CS_AGE` as a side effect and runs up to twice; the
  tick reads it only after a take that returned 0.
- testing — AC1 to AC5 and the arm in §7.
- migration — none: the claim keeps its path and its `tick` file, and gains `owner` and `until`. A
  claim an older tick left holds no `owner`, and the guarded break judges it by `tick` and age as
  before.
- user docs — none: no verb, key or message a user types changes.

## 6. Acceptance criteria

- **AC1** — When `python supervise.py --fixture --plant double-tick` starts two ticks together twenty
  times with no claim present, every run ends with exactly one supervisor and one `started` line.
  Red when: both ticks take the claim.
  figure: twenty runs is the plant's `runs` default, PINNED 2026-12-13.
- **AC2** — When `--plant stale-claim-race` plants one dead tick's stale claim and starts two reaping
  ticks and one fresh claimer together, twenty times, every run ends with exactly one supervisor, and
  `grep -n "starting.stale" tools/unattended/resume-tick.sh` prints nothing.
  Red when: a breaker removes the fresh claim another breaker made and two supervisors start.
  figure: twenty runs, PINNED 2026-12-13.
- **AC3** — When `grep -c '^# >>> gov_feed_sh'` runs over `tools/unattended/unattended.sh` it prints
  0, over `tools/unattended/lib-unattended.sh` it prints 1, and
  `bash -c 'source tools/unattended/lib-unattended.sh && type -t write_dir_lock'` prints `function`.
  Red when: the driver keeps a second copy, or the library carries none and the tick cannot reach the
  factory. At this base it prints 1, 0 and nothing.
- **AC4** — When the probe below runs from the repository root, it prints `no:1`, `yes:0`, `b` and
  `default:0`: a held lock whose deadline is ten minutes off is broken when the passed test reads it
  stale and held when it reads it live, and a four-argument call still breaks a lock whose deadline
  passed. Red when: the fifth argument is ignored, so `yes:1` prints and no owner follows, as at this
  base with the block's cut sourced beside the library.

  ```bash
  bash -c 'set -u; . tools/unattended/lib-unattended.sh; d=$(mktemp -d); git init -q "$d"; ROOT=$d
    st_yes() { return 0; }; st_no() { return 1; }
    mkdir "$d/l"; printf "%s\n" $((EPOCHSECONDS + 600)) > "$d/l/until"
    write_dir_lock "$d/l" a 60 probe st_no; echo "no:$?"
    write_dir_lock "$d/l" b 60 probe st_yes; echo "yes:$?"; cat "$d/l/owner"
    mkdir "$d/m"; printf "%s\n" $((EPOCHSECONDS - 1)) > "$d/m/until"
    write_dir_lock "$d/m" c 60 probe; echo "default:$?"'
  ```

  figure: ten minutes is the probe's own `600`, PINNED 2026-12-13.
- **AC5** — When `python tools/runtime/supervise.py --fixture --plant <case>` runs for each of
  `stale-claim`, `empty-claim`, `torn-claim` and `young-empty-claim`, each prints
  `supervise: PASS — 0 failed`. Red when: the claim's take reads staleness by the factory's default
  rule, so a live tick's claim breaks or an aged empty claim holds.

## 7. Gates

`unattended kit gate` · `routed-commits selftest` · `lexicon naming predicates` · `spec tokens (a spec's own names resolve)` · `memory hygiene` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `scratch-guard self-test` · `tier2-review self-test` · `runtime selftest` · `python resolver (behaviour + inline parity + idiom ban)` · `runtime points registry` · `runtime bindings fixtures` · `runtime workspace fixtures` · `commit-keys selftest` · `manifest-check self-test` · `recall floor` · `recall floor arms`

The unattended kit's self-test suites are waived for this build's landing (the build README's suite
waiver); the suite's four cuts of the block move to the library with it. The parity leg,
`python resolver (behaviour + inline parity + idiom ban)`, reads the library as a carrier by its
marker and runs its copy beside the library's own `health_log_sh`. It does not check the fifth
argument's behaviour, which AC4 observes.

New arm: tools/runtime/supervise.py · covers AC1 AC2 · the race plant staged against 78 S4's rename break with no guard · none

## 8. Open questions

- **F1 — How does the tick reach the tree's one guarded lock?** Rev-4 asked where a lifted lock would
  live and under which names, and resolved (a), the library under TOOL-dPlacedRequest-24's names, on
  that unit being DEFERRED. It has since landed the factory as `write_dir_lock` and its siblings in the
  `gov_feed_sh` block, so the names are settled and the question is the route: the tick sources
  `tools/unattended/lib-unattended.sh`, which carries no copy. (a) Move the block from the driver into
  the library: the kit keeps one carrier, the driver reaches it through the library it already
  sources, every script that sources the library reaches the factory, and the suite's four cuts read
  the library. (b) Copy the block into the library beside the driver's copy: an eighth carrier, and
  the driver defines each function twice, its own copy shadowing the library's. (c) The tick carries
  the block inline: an eighth carrier, reachable from the tick alone. (a) reaches the most callers with
  the fewest copies and leaves no copy for a later unit to fold.
  RESOLVED (agent, 2026-12-13, delegated): (a). By the build method's fork rule
  (`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`) and the brief
  2026-12-13-prompt-TOOL-dWellOiledMachine-83-handback-brief. widens: none · relaxes: none
  options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of the round-1 promotions, finding
  30 (H4).
- rev-2 · 2026-10-27 · §3 · Edges: the reciprocal of each edge the spec audit of the round-2
  promotions' promoted units declare on this unit, mirrored from TOOL-dWellOiledMachine-92, TOOL-dWellOiledMachine-94.
- rev-3 · 2026-12-03 · §7 Gates · the legs
  `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)`,
  `scratch-guard self-test` and `tier2-review self-test` join the leg line, tripped by
  `tools/unattended/unattended.sh`, which §4 Files touched names, by the brief
  2026-12-03-prompt-TOOL-dWellOiledMachine-45-reground-brief and the record
  2026-12-03-build-TOOL-dWellOiledMachine-1-asbuilt-crosscheck, rows none.
- rev-4 · 2026-12-05 · §7 · names the runtime selftest leg its files touched trip, by the brief 2026-12-05-prompt-TOOL-dWellOiledMachine-16-runtime-leg-brief.
- rev-5 · 2026-12-13 · §1 · §2 S1 to S4 · §3 Non-goals and Edges · §4 Evidence, Inventory, Files
  touched, Alternatives rejected · §5 · §6 AC1 to AC5 · §7 · §8 F1 · §10 · rebuilt at HEAD on
  TOOL-dPlacedRequest-24's landed `write_dir_lock`: S1 a stale-test argument on the factory in every
  carrier, S2 the block moved from the driver into the kit library by F1's re-decision, S3 the claim
  taken in the factory's real signature with 78 S4's and 80's test passed in, AC3 and AC4 over names
  that exist, AC5 the four stale-claim plants, and the parity leg joining §7. Two edges' payloads
  changed: the 92 hand-off now carries S1's argument and F1's re-decision in place of a lifted factory,
  and the 94 hand-off drops the lifted lock's criterion, its call-site count and its symbol render
  (findings 21, 30, 44), which name functions no longer in the tree. By the brief
  2026-12-13-prompt-TOOL-dWellOiledMachine-83-handback-brief.

## 10. Reuse audit

The seam extended is the directory lock in the `gov_feed_sh` block
(`tools/lib/gov-feed.sh#write_dir_lock`), TOOL-aGraftedHelix-37's lock made a factory by
TOOL-aPiecewiseGrade-6 and moved into the block by TOOL-dPlacedRequest-24. It takes one optional
argument rather than a copy, as the charter's reuse rule asks at a kind's second instance, and the
build method's reuse probes (`doc.build-method#m5-recall-and-reuse`) were run at this revision. The
probe `python tools/codebase-map/reuse_lookup.py "break a stale mkdir lock under a guard and re-check"`
ranked `check`, `checks` and `check_line` by name stem, none a lock, and
`python tools/codebase-map/reuse_lookup.py "write a directory lock with an owner token and a stale test"`
ranked `write`, `write_text` and `set_writable`, none a lock. The definition grep in §4 Evidence found
the factory in seven files. The recall query below raised an `AttributeError` in
`tools/playbook/tag_index.py#derive_context` at this base, so recall rests on the hand-back brief and
the block's own header.

Recall terms used: `python tools/memory-recall/query.py "how does a caller pass its own stale test to
the directory lock" --terms "write_dir_lock check_dir_lock_stale gov_feed_sh carrier stale function
supervisor start claim"`
