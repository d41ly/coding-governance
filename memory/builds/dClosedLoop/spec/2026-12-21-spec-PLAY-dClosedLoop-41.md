# PLAY-dClosedLoop-41 — carries.py reads spec revisions only where used, in one batch

**Status:** INPROGRESS · rev-2 · 2026-12-21 · node a · Tier-1 · base 2dd07553 · streams playbook

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-21-prompt-PLAY-dClosedLoop-41-1-prompt-writer.md](../prompts/2026-12-21-prompt-PLAY-dClosedLoop-41-1-prompt-writer.md) | log | — |
| [2026-12-21-prompt-PLAY-dClosedLoop-41-2-spec-writer.md](../prompts/2026-12-21-prompt-PLAY-dClosedLoop-41-2-spec-writer.md) | log | — |
| [2026-12-21-prompt-PLAY-dClosedLoop-41-brief.md](../prompts/2026-12-21-prompt-PLAY-dClosedLoop-41-brief.md) | research | TOOL-dClosedLoop-1 |

<!-- /gen:spec-records -->

## 1. Goal

The carries instrument reads spec revisions only in the modes that use them, and reads them in one
batch where it does. A `--report` then takes seconds and the join minutes instead of about an hour
each, with the same printed bytes, which answers ask TOOL-dGroundRules-112 in
`memory/builds/dGroundRules/BACKLOG.md`.

## 2. Scope (IN)

- **S1** — `--report <slug>` reads no revision: `real_specs` takes a `history` switch, and `main`
  turns it off when `--report` is among the arguments, so every revision list is empty there.
  Observed by AC1, AC2 and AC4.
- **S2** — Where revisions are read, every `<sha>:<path>` read goes through one
  `tree_lib.read_blobs_at` call, each answer with a lone CR folded to LF, and a None answer read
  as the empty text. Observed by AC1, AC2 and AC3.
- **S3** — The per-spec `git log --format=%H -- <path>` keeps its argv, and the logs run in a pool
  bounded by `min(deviation_join.PICKAXE_JOBS_MAX, os.cpu_count() or 1)`. Observed by AC2 and AC3.

## 3. Non-goals (OUT)

- No change to a printed byte, a finding, its order or the report's grammar.
- No change to `tools/memory-tree/`, and no second revision reader.
- No change to what the drop arm reads. `design_lib.read_spec_revisions` is not swapped in, because
  its full-history, no-merges commit set differs from `git log -- <path>`'s on 100 of 2142 chain
  spec paths, with 104 merge commits among them. PINNED: measured by the framing at 2dd07553.
- No change to the packet instrument or the deviations instrument.
- Brief item 4 and the re-pin acceptance bullet are out: the door's carries pin, its reliance
  points and every chain packet's carries pin belong to TOOL-dClosedLoop-1.

### Edges

- **hands-off** `TOOL-dClosedLoop-1` — moves the door's carries pin to this unit's blob and
  re-pins every chain packet, as its spec in this build's folder,
  2026-12-21-spec-TOOL-dClosedLoop-1.md, states.

## 4. Design

### Current code

- `memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-carries.py#real_specs` runs,
  per chain spec, one `git log --format=%H -- <path>` and then one `git show <sha>:<path>` per
  commit, each through `#git`, which is `subprocess.run` with `text=True, encoding="utf-8"`.
- `#main` of that file calls `real_specs(builds)` before every non-fixture mode, `--report`
  included. The `--report` branch keeps only `join`'s carriers and prints `report`.
- `#join` of that file reads a revision list only under `if revs:`, and only to append drop
  findings, which the `--report` branch discards. `#report` reads no revision.
- `tools/chain-packet.py#run_report` already builds `real_specs`'s shape with every revision list
  empty and renders the report in-process from it.
- `tools/memory-tree/tree_lib.py#read_blobs_at` answers `{(rev, path): text or None}` in one
  `git cat-file --batch`. It folds CRLF only, and answers None for a path the rev lacks, a
  non-blob and a non-UTF-8 body.
- `tools/memory-tree/deviation_join.py#PICKAXE_JOBS_MAX` is the kit's one bound on concurrent git
  logs, used as `min(PICKAXE_JOBS_MAX, os.cpu_count() or 1)` by
  `tools/memory-tree/deviation_join.py#read_row_commits`.

### Mechanism

`real_specs(builds, history=True)` first lists each build's sorted `*.md` glob as it does today.
With `history` off it returns each spec as `(path, text, [])`, spawning nothing.

With `history` on it puts `tools/memory-tree` on `sys.path` and imports `PICKAXE_JOBS_MAX` from
`deviation_join` and `read_blobs_at` from `tree_lib`, inside the function. It runs the unchanged
`git("log", "--format=%H", "--", path)` for every spec through a `ThreadPoolExecutor` of
`min(PICKAXE_JOBS_MAX, os.cpu_count() or 1)` workers. `pool.map` keeps the spec order, and each list
keeps `git log`'s commit order, newest first, merge commits included. It then makes one
`read_blobs_at(".", [(sha, path) ...])` call over every pair.

Each revision is the answer with `"\r"` replaced by `"\n"`. That fold makes the text equal what
`text=True` printed, because `read_blobs_at` has already folded CRLF and universal newlines also
fold a lone CR. A None answer reads as `""`, the empty stdout `git show` gave for a spec deleted at
that commit.

`main` calls `real_specs(builds, history="--report" not in argv)`. The `--fixture` route calls no
`real_specs` and is unchanged.

The door's reliance points in `tools/chain-packet.py#INSTRUMENT_BLOBS` all keep their shape:
`design`, `join`, `report`, the sorted `*.md` glob read as UTF-8, and `main`'s `--report` branch.
The door loads carries as a module and calls `design`, `join` and `report` only, so it imports
nothing new.

### What it does not check

- A revision that is not UTF-8 raised from `git show` before; `read_blobs_at` answers None for it,
  so the join now reads it as empty text, which can hide a drop that only that revision shows. The
  before join run at the base completing is the witness that no chain spec revision there is
  non-UTF-8. The `--report` route already reads no history, as the door's does.
- No revision in today's tree is known to hold a lone CR, or to be a deletion. AC3 therefore
  cannot red on a missing fold or a missing None read; only the source shows them.
- `read_blobs_at` runs git under `tree_lib`'s environment, with the leak variables stripped, while
  `#git` used the ambient one.

### Landing

Changing this file moves its blob off the door's `INSTRUMENT_BLOBS["carries"]`. CP8 and CP11 in
`tools/chain-packet.test.sh@407847f1e4080905fb3ed7aa6d2c0e1f21419304:494` then exit with "a role
moved", so this unit does not land alone. It lands in one push with TOOL-dClosedLoop-1, whose re-pin
restores them.

### Files touched (estimate)

- `memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-carries.py`

## 5. Acceptance criteria

The before outputs are captured at 2dd07553 from a detached tree in the session scratchpad by
`C:/Temp/claude/s/686809423314/scratchpad/runner.py`. That runner runs a script as `__main__` and
writes its exit, wall time and subprocess spawn count to a stats file.

- **AC1** — When `cmp` runs on each before and after stdout pair, for `--report dTrueNorth`,
  `--report dLinkedLibrary`, `--report dWitnessedBar`, `--build dTrueNorth` and `--fixture`, all
  run at one commit, each `cmp` exits 0 and each pair's exit code is equal.
  Red when: an after run prints a different byte, a different finding order or a different exit.
  cost: the before `--build dTrueNorth` run takes about an hour, PINNED from the brief.
  fixture: the before stdout files under the scratchpad's `out/` folder; the scratchpad can be
  cleared, and then the before runs are taken again at 2dd07553.
- **AC2** — When `runner.py` runs the five after commands, extended to tally spawns by git
  subcommand, each `--report` spawns no `git log`, `git show` or `git cat-file`. The
  `--build dTrueNorth` run spawns no `git show`, one `git cat-file --batch`, and as many `git log`
  as its before run. Each run's wall time and spawn count, before and after, is recorded.
  Red when: `--report` still reads history, or the join still spawns one `git show` per revision.
  figure: every count is DERIVED by the runner at observation time.
- **AC3** — When a probe loads the before and after `carries.py` as two modules and compares
  `real_specs({"dTrueNorth": {}})` from each, the two results are equal, every revision list
  included in order.
  Red when: a revision list changes order or content, a None answer reaches the list, or a CR fold
  differs.
  fixture: dTrueNorth holds 30 specs, PINNED at 2dd07553; no lone CR or deletion revision is known
  among them.
- **AC4** — When a probe runs the before and after `--report dTrueNorth` and prints the sorted
  `sys.modules` keys at exit, the two sets are equal, and `deviation_join` is absent from both.
  Red when: the kit imports move to module scope, so the report route imports what it never uses.

## 6. Gates

`chain-packet self-test` · `policy fixtures` · `recall floor` · `recall floor arms`

All four are owed by the touched path's guard and run at the joint landing with TOOL-dClosedLoop-1,
where the bar runs once through the lander. This unit adds no suite arm.

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-21 · initial draft.
- rev-2 · 2026-12-21 · §3 Edges · the hands-off line names TOOL-dClosedLoop-1 by its spec, now
  drafted.

## 9. Reuse audit

The seam is `tools/memory-tree/tree_lib.py#read_blobs_at`, the kit's one `<rev>:<path>` reader,
for every revision read. The bound is `tools/memory-tree/deviation_join.py#PICKAXE_JOBS_MAX`, read
from its owner and not copied. The `--report` shape follows `tools/chain-packet.py#run_report`.
The precedent is TOOL-dTrackedAtlas-18. Source: the card's Reuse field; no reuse scout record of
dClosedLoop names this unit.

Recall terms used: read_blobs_at, cat-file batch, PICKAXE_JOBS_MAX, read_row_commits,
read_spec_revisions, run_report, real_specs, git show revision.
