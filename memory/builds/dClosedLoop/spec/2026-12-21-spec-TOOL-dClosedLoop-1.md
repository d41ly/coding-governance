# TOOL-dClosedLoop-1 — the chain-packet door's carries pin moves to the batched carries blob

**Status:** CLOSED · rev-1 · 2026-12-21 · node a · Tier-1 · base 23232c52 · streams tooling · ratified 2026-12-21

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-21-build-TOOL-dClosedLoop-1-deviation-1.md](../build/2026-12-21-build-TOOL-dClosedLoop-1-deviation-1.md) | deviation | — |
| [2026-12-22-build-TOOL-dClosedLoop-1-widen-2.md](../build/2026-12-22-build-TOOL-dClosedLoop-1-widen-2.md) | widen | — |
| [2026-12-21-prompt-PLAY-dClosedLoop-41-brief.md](../prompts/2026-12-21-prompt-PLAY-dClosedLoop-41-brief.md) | research | PLAY-dClosedLoop-41 |
| [2026-12-21-prompt-TOOL-dClosedLoop-1-1-prompt-writer.md](../prompts/2026-12-21-prompt-TOOL-dClosedLoop-1-1-prompt-writer.md) | log | — |
| [2026-12-21-prompt-TOOL-dClosedLoop-1-2-spec-writer.md](../prompts/2026-12-21-prompt-TOOL-dClosedLoop-1-2-spec-writer.md) | log | — |
| [2026-12-21-prompt-TOOL-dClosedLoop-1-3-prompt-writer.md](../prompts/2026-12-21-prompt-TOOL-dClosedLoop-1-3-prompt-writer.md) | log | — |
| [2026-12-21-prompt-TOOL-dClosedLoop-1-4-spec-writer.md](../prompts/2026-12-21-prompt-TOOL-dClosedLoop-1-4-spec-writer.md) | log | — |
| [2026-12-21-prompt-TOOL-dClosedLoop-1-5-prompt-writer.md](../prompts/2026-12-21-prompt-TOOL-dClosedLoop-1-5-prompt-writer.md) | log | — |
| [2026-12-21-prompt-TOOL-dClosedLoop-1-6-builder.md](../prompts/2026-12-21-prompt-TOOL-dClosedLoop-1-6-builder.md) | log | — |

<!-- /gen:spec-records -->

## 1. Goal

The chain-packet door's carries pin takes the blob PLAY-dClosedLoop-41 commits, with its reliance
points read again against those bytes. The owner's console re-pin then moves every chain packet's
carries pin to it, so the door keeps its shortcuts and the packets stay green after the coverage
instrument got fast.

## 2. Scope (IN)

- **S1** — `tools/chain-packet.py#INSTRUMENT_BLOBS` maps `"carries"` to the blob
  `git rev-parse HEAD:memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-carries.py`
  prints once PLAY-dClosedLoop-41 is committed. Observed by AC1.
- **S2** — The comment above that entry states the reliance points as they read in the new bytes,
  the `history` switch of `real_specs` and the `--report` branch turning it off included.
  Observed by AC2.
- **S3** — The module docstring's first "What it does not check" item, which says the
  instrument's child raises on a non-UTF-8 chain spec revision, is rewritten to what holds now.
  Observed by AC3.
- **S4** — The suite's arm CP7 and the header lines that describe it assert what holds after
  PLAY-dClosedLoop-41: a non-UTF-8 revision moves neither render, so `--parity` says identical.
  This item stands on F1's recommendation. Observed by AC7.
- **S5** — After the owner's re-pin, all 22 chain packets pin the new carries blob, and the door
  runs `--check` and `--parity` on its shortcuts. Observed by AC4, AC5 and AC6.

## 3. Non-goals (OUT)

- No change to the carries instrument, the packet instrument, or any other role's blob.
- No agent runs `--repin` or routes around its owner check. The re-pin is the owner's, typed at a
  console, while the chain runs dLinkedLibrary and dTotalRecall are live.
- No change to `tools/chain-packet.py#run_report`: it already builds the no-history shape
  in-process.
- No environment or flag form of `INSTRUMENT_BLOBS`.
- No new suite arm and no floor move: `FLOOR_ASSERTIONS` stays 11.

### Edges

- **consumes-from** `PLAY-dClosedLoop-41` — the committed carries blob this unit pins; without
  that commit there is no blob to read and the constant cannot be set.

## 4. Design

### Current code

- `tools/chain-packet.py#INSTRUMENT_BLOBS` pins `"carries"` to `0b5fab9cc06d`, the blob at
  23232c52. `tools/chain-packet.py#scan_moved` compares each role's `derive_blob` with its constant
  before anything is loaded, and any mismatch prints `chain-packet: shortcuts off` and runs the
  instrument as a child (`tools/chain-packet.py#main`).
- The carries diff in this worktree gives `real_specs(builds, history=True)` and has `#main` of
  `memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-carries.py` call
  `real_specs(builds, history="--report" not in argv)`. `git hash-object` of that file prints
  `b632bcc24bc7`, PINNED at the uncommitted worktree on 2026-12-21. The value set is the
  committed blob, read at build time.
- `design`, `join`, `report`, the sorted `*.md` glob read as UTF-8, and `main`'s `--report`
  branch keep their shape in the new bytes. `join` still reads a revision list only under
  `if revs:`, for findings alone. The new module-scope imports are `concurrent.futures` and `os`;
  `deviation_join` and `tree_lib` are imported inside `real_specs` with `history` on only.
- The packet instrument reaches carries through one child, `carries.py --report <slug>`, in its
  `derive_sources` (`memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py#derive_sources`).
  With PLAY-dClosedLoop-41 that child reads no revision, so it no longer raises on a non-UTF-8 one.
- `tools/chain-packet.test.sh` CP7 commits a non-UTF-8 revision of a kept spec in fixture T and
  asserts `--parity` prints DIFFERENT with "the instrument refused". Derived from the code above,
  that arm reads identical once both changes land, and reds.

### Mechanism

The builder edits `tools/chain-packet.py` in three places.

1. `INSTRUMENT_BLOBS["carries"]` takes the full 40-hex blob of the committed carries file.
2. Its comment keeps today's points and adds two: `real_specs(builds, history)` returns every
   revision list empty with `history` off, and `main`'s `--report` branch passes `history` off,
   prints `report` and returns 0. It adds that loading the module imports the kit only inside
   `real_specs` with `history` on, so the door's load runs no git.
3. The docstring item becomes: a chain spec REVISION in history, which neither the door nor the
   instrument's `carries.py --report` child reads (PLAY-dClosedLoop-41), so one that is not UTF-8
   moves neither render. The parenthesis about `--parity` reporting DIFFERENT goes.

In `tools/chain-packet.test.sh`, CP7 keeps its fixture and asserts exit 0 with stdout opening
`chain-packet: parity $SLUG · identical`. Its comment and the header's CP3-CP9 bullet drop the
"refuses" and "one known difference" wording and say the arm shows a non-UTF-8 revision moves
neither path. The arm then reds if the report child reads history again.

### Rollout

1. PLAY-dClosedLoop-41 commits the carries change.
2. The builder commits this unit, so the door's `--repin` takes its fast path.
3. The owner runs, at a console:
   `python tools/chain-packet.py --repin memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-carries.py`.
4. The main loop commits the 22 re-pinned packets as one records commit, as 96ffdd86fa did for
   the deviations instrument.
5. Both units land in one push through `bash tools/push-main.sh`. Between steps 1 and 4 the suite's
   CP8 and CP11 exit "a role moved", as the precedent TOOL-dTrackedAtlas-18 (01b59ba6b0) saw.

### What it does not check

AC1 compares the constant with the committed blob. Whether the reliance comment is right is seen
only by the suite's CP3 to CP11 and by `--parity`, not by any criterion here.

### Files touched (estimate)

- `tools/chain-packet.py`
- `tools/chain-packet.test.sh`

## 5. Acceptance criteria

`$NEW` is what `git rev-parse HEAD:memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-carries.py`
prints at this unit's commit.

- **AC1** — When a probe loads `tools/chain-packet.py` with `importlib` and prints
  `scan_moved(resolve_instruments())` and `INSTRUMENT_BLOBS["carries"]`, it prints `[]` and `$NEW`.
  Red when: the constant is the old blob, or a blob other than the committed one.
- **AC2** — When `grep -n "history" tools/chain-packet.py` runs, it shows the comment above the
  `"carries"` entry naming the `history` switch of `real_specs` and the `--report` branch passing
  it off.
  Red when: the comment still describes only the pre-batched bytes.
- **AC3** — When `grep -n "child raises" tools/chain-packet.py` runs, it prints nothing, and
  `grep -n "neither the door nor" tools/chain-packet.py` prints the rewritten docstring item.
  Red when: the stale sentence survives.
- **AC4** — After the owner's re-pin, when
  `grep -l "carries.py\` blob \`$NEW\`" memory/builds/*/prompts/2026-10-21-prompt-PLAY-dClosedLoop-1-packet.md | wc -l`
  runs it prints 22, and the same `grep -l 0b5fab9cc06d` count prints 0.
  Red when: a packet keeps the old pin or misses the new one.
  figure: 22 packets, PINNED at 23232c52 by `ls` over that glob, which re-derives it.
- **AC5** — When `python tools/chain-packet.py --check dTrueNorth` runs after the re-pin, it exits
  0 and its stderr holds no `chain-packet: shortcuts off` line.
  Red when: a role still reads moved, or the packet's carries pin is stale.
- **AC6** — When `python tools/chain-packet.py --parity dTrueNorth` runs after the re-pin, it
  prints a line opening `chain-packet: parity dTrueNorth · identical` and exits 0.
  Red when: the door's render and the instrument's differ.
- **AC7** — When `grep -n "CP7" tools/chain-packet.test.sh` runs, the arm's pass label says a
  non-UTF-8 revision makes `--parity` print identical, and no CP7 line asserts DIFFERENT.
  Red when: CP7 still asserts DIFFERENT.

## 6. Gates

`chain-packet self-test`

The suite is slow and runs only on the owner's typed opt-in, so its arms are owed at the joint
landing with PLAY-dClosedLoop-41, where the bar runs once through the lander.

New arm: tools/chain-packet.test.sh CP7 · covers AC7 · the batched carries bytes at HEAD with the old CP7 assertion, which reads identical where it wants DIFFERENT · none
New arm: tools/chain-packet.test.sh CP8 · covers AC1 · the batched carries bytes committed before this unit, so the arm exits "a role moved" · none
New arm: tools/chain-packet.test.sh CP11 · covers AC1 · the batched carries bytes committed before this unit, so the arm exits "a role moved" · none

## 7. Open questions

- **F1 — Which unit fixes CP7, and how?** The framing gave this unit `tools/chain-packet.py`
  alone, but CP7 reds once both units land, so the joint push cannot pass the bar without a fix.
  - (a) This unit rewrites CP7 to assert identical, the floor unchanged. The arm then reds if the
    report child reads history again. Recommended.
  - (b) This unit deletes CP7 and lowers `FLOOR_ASSERTIONS` from 11 to 10, since the one known
    parity difference is gone.
  - (c) A separate unit fixes CP7; this unit drops S4 and AC7, and the joint push waits for it.
  - RESOLVED (owner, 2026-12-21): (a). Asked through AskUserQuestion "How should CP7 be fixed?",
    the owner answered "Rewrite CP7 (Recommended)", so S4 and AC7 stand as written.

## 8. Revision log

- rev-1 · 2026-12-21 · initial draft.

## 9. Reuse audit

The seam is `tools/chain-packet.py#INSTRUMENT_BLOBS` and the door's existing `--repin` fast path;
nothing new is built. The precedent is TOOL-dTrackedAtlas-18, which moved the schedule entry and
the packets together, and 96ffdd86fa, the owner's re-pin of the deviations instrument. Source: the
card's Reuse field; no reuse scout record of dClosedLoop names this unit.

Recall terms used: INSTRUMENT_BLOBS, reliance points, repin, shortcuts off, scan_moved,
derive_blob, chain packet pin, carries blob, CP7 parity DIFFERENT, run_report.
