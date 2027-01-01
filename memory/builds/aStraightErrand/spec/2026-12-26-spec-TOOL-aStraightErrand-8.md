# TOOL-aStraightErrand-8 — a pass file's state belongs to one build and one unit

**Status:** CLOSED · rev-2 · 2026-12-26 · node a · Tier-1 · base 04dc1950 · streams tooling · order 4

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-26-build-TOOL-aStraightErrand-8-1-acceptance-ledger.md](../build/2026-12-26-build-TOOL-aStraightErrand-8-1-acceptance-ledger.md) | log | — |
| [2026-12-26-build-TOOL-aStraightErrand-8-deviation-8.md](../build/2026-12-26-build-TOOL-aStraightErrand-8-deviation-8.md) | deviation | — |
| [2026-12-26-build-TOOL-aStraightErrand-8-deviation-9.md](../build/2026-12-26-build-TOOL-aStraightErrand-8-deviation-9.md) | deviation | — |
| [2027-01-01-build-TOOL-aStraightErrand-1-runlog-6787f76a.md](../build/2027-01-01-build-TOOL-aStraightErrand-1-runlog-6787f76a.md) | log | TOOL-aStraightErrand-1 TOOL-aStraightErrand-2 TOOL-aStraightErrand-3 |
| [2027-01-01-build-TOOL-aStraightErrand-8-red-fix-6.md](../build/2027-01-01-build-TOOL-aStraightErrand-8-red-fix-6.md) | red-fix | — |
| [2027-01-01-build-TOOL-aStraightErrand-8-widen-5.md](../build/2027-01-01-build-TOOL-aStraightErrand-8-widen-5.md) | widen | — |
| [2026-12-26-prompt-TOOL-aStraightErrand-8-1-prompt-writer.md](../prompts/2026-12-26-prompt-TOOL-aStraightErrand-8-1-prompt-writer.md) | log | — |
| [2026-12-26-prompt-TOOL-aStraightErrand-8-2-builder.md](../prompts/2026-12-26-prompt-TOOL-aStraightErrand-8-2-builder.md) | log | — |
| [2026-12-26-review-TOOL-aStraightErrand-1-closing-diff-round2.md](../reviews/2026-12-26-review-TOOL-aStraightErrand-1-closing-diff-round2.md) | diff-review | TOOL-aStraightErrand-1 |

<!-- /gen:spec-records -->

## 1. Goal

`tools/roles/close_pass.py` names its state file after the pass file's path alone. A pass file path used again
hands the next unit the last unit's records, so its close overwrites a committed acceptance ledger and still
answers `committed`. This unit closes item B1 of `2026-12-26-review-TOOL-aStraightErrand-1-closing-diff-round1`.

## 2. Scope (IN)

- **S1** — The state file holds the repository root, the build and the unit. A call whose three differ in any
  one starts from an empty state. Observed by AC1.
- **S2** — The kept ledger path is dropped once HEAD holds it and the pass file has changed, so a fix pass of
  the same unit writes a ledger of its own. Observed by AC2.
- **S3** — A path taken from the state is written or unlinked only where it sits in the call's own
  `<memory root>/builds/<build>/build/` and its name carries `-build-<unit>-`. Observed by AC3.
- **S4** — Arm 31 of `tools/roles/render_agents.py` closes unit 1, then unit 2 through the same pass file path,
  then a fix pass of unit 2. Observed by AC4.
- **S5** — `tools/roles/README.md` and `help/roles.md` say that a pass file path may serve another unit or a
  later pass. Observed by AC5.

## 3. Non-goals (OUT)

- Items M1 to M10, L1, L2 and G1 of `2026-12-26-prompt-TOOL-aStraightErrand-1-fix`. A fix pass of unit 1
  repairs them after this unit, M5's test of a kept commit against HEAD and M4's staged residue included.
- What a faulted run of another unit left in the index. The commit takes the whole index, as before.
- A new flag, a new exit, a change to the role text or to the answer's first line.
- An edit to the CLOSED spec of unit 1. Where its design says that a rerun rewrites the ledger its state file
  names, S2 bounds that to a ledger HEAD does not hold or an unchanged pass file.

### Edges

none

## 4. Design

`main` reads the state after the wait on a mark and before `derive_kept_answer`. There it compares the state's
`root`, `build` and `unit` with the call's, and takes `{}` where any differs or is absent. So a state file
written before this unit starts anew, with no upgrade step. Another unit's kept answer is never printed, and
its uncommitted records are left alone.

The state also gains `pass`, the hash of the pass file's bytes, beside those three and outside `answer`. A run
clears `answer` when it starts, so a run that died after its commit leaves no hash there. The four keys are
written with the state's first save of a run, after S2 has compared the old hash.

S2 runs once a new run is certain, before `run_pass` writes anything: where `git cat-file -e HEAD:<ledger>`
succeeds and the kept hash is not this pass file's, `records["ledger"]` becomes `None`. `derive_ledger_path`
then takes the next free number. A faulted run's ledger is not in HEAD, so its corrected rerun still rewrites it.

S3 runs before S2. It is one predicate, `check_state_record`, over each record path the state names: the ledger,
the deviation records and the widen records. It compares the path's parent folder as text and matches the whole
name: a date, `-build-<unit>-`, then only word characters, dots and hyphens, ending `.md`. So a `..` fails, and so
does a backslash, which Windows reads as a separator. A path that fails is dropped from
the state and left untouched on disk, with one `note:` line naming it. A fault would come back on every run,
since the state would keep the path.

Name minted: `check_state_record`, graded by the lexicon cell `py.function`.

### Files touched (estimate)

- `tools/roles/close_pass.py`
- `tools/roles/render_agents.py`
- `tools/roles/README.md`
- `help/roles.md`
- `memory/map/generated/symbols.json`, which the new function and the moved lines change

### Bug classes

- `content-key-omits-a-supplied-input` — the state is keyed by a path, and the build and unit are supplied beside it.
- `record-address-trusted-over-its-file-name` — the ledger path is taken from the state, not from the unit it must name.

## 5. Acceptance criteria

The first three criteria are observed over a scratch git repository holding the roles and memory-tree kits, as arm 31 builds it.

- **AC1** — When `close_pass.py` closes unit 1 and then unit 2 through one pass file path, each with an
  `acceptance` entry, unit 1's ledger is byte-identical at HEAD and unit 2's commit holds a ledger named for unit 2.
  With unit 1's run ended by a fault instead, unit 2's run leaves unit 1's deviation record on disk.
  Red when: the state is read without its build and unit.
- **AC2** — When `close_pass.py` then closes a fix pass of unit 2 through that path, both ledgers of unit 2 stand
  at HEAD and the first is byte-identical. After a fault, a corrected rerun still leaves one ledger for its pass.
  Red when: the kept ledger outlives its commit, or a faulted run's ledger is numbered again.
- **AC3** — When the `.state.json` of unit 2 is edited to name a ledger and a deviation record of unit 1
  that HEAD does not hold, `close_pass.py` leaves both files byte-identical, prints a `note:` naming each, and commits.
  Red when: a path from the state is trusted because it is in the state.
- **AC4** — When `check_close_pass_arm` runs against `close_pass.py` as commit `62acdee9b0` holds it, its new cases fail, and they pass
  against the built one.
  Red when: the arm closes one unit only, and so cannot see the overwrite.
  permission: the `--selftest` flag is refused to a role agent. The main loop observes the arm's own function.
- **AC5** — When `grep -n "pass file"` runs over `help/roles.md` and `tools/roles/README.md`, each says that
  the path may be used again for another unit or a later pass.
  Red when: a page still leaves the reader to choose a new name.

## 6. Gates

`roles render selftest` · `roles catalogue` · `lexicon naming predicates` · `docs` · `policy fixtures` · `recall floor` · `recall floor arms`

New arm: tools/roles/render_agents.py · covers AC1 AC2 AC3 AC4 · arm 31's second unit, fix pass and edited state, seen red against the program before this unit · none

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-26 · initial draft, from item B1 of the closing review's round 1.
- rev-2 · 2026-12-26 · §4 · §6 · fold: §4 states the whole-name match and lists the codebase map, and §6 the two
  legs that path trips, per
  `2026-12-26-build-TOOL-aStraightErrand-8-deviation-8`,
  `2026-12-26-build-TOOL-aStraightErrand-8-deviation-9`.
