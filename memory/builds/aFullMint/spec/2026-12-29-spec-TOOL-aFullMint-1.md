# TOOL-aFullMint-1 — one `mint` run raises every kit its own writes moved

**Status:** CLOSED · rev-1 · 2026-12-29 · node a · Tier-2 · base b917efc7 · streams tooling · order 1 · closes TOOL-aSmoothedDispatch-23

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-29-build-KICK-aFullMint-2-agent-ledger.md](../build/2026-12-29-build-KICK-aFullMint-2-agent-ledger.md) | log | KICK-aFullMint-2 |
| [2026-12-29-build-KICK-aFullMint-2-reuse-scout.md](../build/2026-12-29-build-KICK-aFullMint-2-reuse-scout.md) | research | KICK-aFullMint-2 |
| [2026-12-29-build-KICK-aFullMint-2-role-metrics.tsv](../build/2026-12-29-build-KICK-aFullMint-2-role-metrics.tsv) | log | KICK-aFullMint-2 |
| [2026-12-29-build-KICK-aFullMint-2-runlog-4e64797f.md](../build/2026-12-29-build-KICK-aFullMint-2-runlog-4e64797f.md) | log | KICK-aFullMint-2 |
| [2026-12-29-build-TOOL-aFullMint-1-1-acceptance-ledger.md](../build/2026-12-29-build-TOOL-aFullMint-1-1-acceptance-ledger.md) | log | — |
| [2026-12-29-build-TOOL-aFullMint-1-flake-1.md](../build/2026-12-29-build-TOOL-aFullMint-1-flake-1.md) | flake | — |
| [2026-12-29-build-TOOL-aFullMint-1-flake-2.md](../build/2026-12-29-build-TOOL-aFullMint-1-flake-2.md) | flake | — |
| [2026-12-29-build-TOOL-aFullMint-1-flake-3.md](../build/2026-12-29-build-TOOL-aFullMint-1-flake-3.md) | flake | — |
| [2026-12-29-build-TOOL-aFullMint-1-leg-tail-1.md](../build/2026-12-29-build-TOOL-aFullMint-1-leg-tail-1.md) | leg-tail | — |
| [2026-12-29-build-TOOL-aFullMint-1-leg-tail-2.md](../build/2026-12-29-build-TOOL-aFullMint-1-leg-tail-2.md) | leg-tail | — |
| [2026-12-29-build-TOOL-aFullMint-1-leg-tail-3.md](../build/2026-12-29-build-TOOL-aFullMint-1-leg-tail-3.md) | leg-tail | — |
| [2026-12-29-build-TOOL-aFullMint-1-red-fix-2.md](../build/2026-12-29-build-TOOL-aFullMint-1-red-fix-2.md) | red-fix | — |
| [2026-12-29-build-TOOL-aFullMint-1-red-fix-3.md](../build/2026-12-29-build-TOOL-aFullMint-1-red-fix-3.md) | red-fix | — |
| [2026-12-29-build-TOOL-aFullMint-1-red-fix-4.md](../build/2026-12-29-build-TOOL-aFullMint-1-red-fix-4.md) | red-fix | — |
| [2026-12-29-prompt-KICK-aFullMint-2-fix-brief.md](../prompts/2026-12-29-prompt-KICK-aFullMint-2-fix-brief.md) | research | KICK-aFullMint-2 |
| [2026-12-29-prompt-KICK-aFullMint-2-scout-question.md](../prompts/2026-12-29-prompt-KICK-aFullMint-2-scout-question.md) | research | KICK-aFullMint-2 |
| [2026-12-29-prompt-TOOL-aFullMint-1-1-prompt-writer.md](../prompts/2026-12-29-prompt-TOOL-aFullMint-1-1-prompt-writer.md) | log | — |
| [2026-12-29-prompt-TOOL-aFullMint-1-2-orienter.md](../prompts/2026-12-29-prompt-TOOL-aFullMint-1-2-orienter.md) | log | — |
| [2026-12-29-prompt-TOOL-aFullMint-1-brief.md](../prompts/2026-12-29-prompt-TOOL-aFullMint-1-brief.md) | research | KICK-aFullMint-2 |
| [2026-12-29-prompt-TOOL-aFullMint-1-unit-brief.md](../prompts/2026-12-29-prompt-TOOL-aFullMint-1-unit-brief.md) | research | — |
| [2026-12-29-review-KICK-aFullMint-2-diff-review-round1.md](../reviews/2026-12-29-review-KICK-aFullMint-2-diff-review-round1.md) | diff-review | KICK-aFullMint-2 |
| [2026-12-29-review-KICK-aFullMint-2-diff-review-round2.md](../reviews/2026-12-29-review-KICK-aFullMint-2-diff-review-round2.md) | diff-review | KICK-aFullMint-2 |

<!-- /gen:spec-records -->

## 1. Goal

`govkit.py mint` grades every kit once and then writes. A marker of one kit can sit in a file another kit ships, so
the writing moves the second kit's bytes and leaves its version unraised. After this unit one run raises that kit
too, each kit once, and ends when no unraised kit moved.

## 2. Scope (IN)

- **S1** — `derive_measured_paths(root, eid, desc)` in `tools/govkit/govkit.py` returns an entry's shipped sources in
  `EPOCH_ROLES`, its declared delegates, and the reason the delegate list did not read. `derive_epoch_state` takes its
  paths from it, and so does S3. Every verdict and line of `epoch` stays as it is. Observed by AC4 and AC5.
- **S2** — `write_next_version(root, desc)` holds the raise that is inline in `cmd_mint` today: the value read from
  the working tree, its last dotted component plus one, the write on the `version_from` line. Observed by AC1.
- **S3** — `cmd_mint` closes over its own writes, as §4 states. Before the first write it reads the measured bytes of
  every entry that declares a version. After each round it raises the entries not yet raised whose bytes differ, and
  it stops at a round that owes none. Observed by AC1, AC2 and AC3.
- **S4** — A raise from the second round on names its cause on its own line. The `clean` lines come last, for the
  entries that were never raised. Observed by AC1 and AC2.
- **S5** — A failed raise, or a regenerate that exits non-zero, ends the run with exit 1 in any round. An entry whose
  grade is `broken` ends it before any write. Observed by AC4.
- **S6** — The docstrings of `cmd_mint` and `cmd_epoch`, and the `mint` passage of `USAGE`, state what now holds.
  Observed by AC6.

## 3. Non-goals (OUT)

- No loop in `tools/push-main.sh`, and no second run of the verb. Under `--prepare` the head it passes never holds the
  raised versions, so a repeat raises the first kits again and does not end.
- No edit of `tools/push-main.sh`. KICK-aFullMint-2 owns the header of that file.
- No change to what `epoch` measures, prints or fails.
- No larger step than the last dotted component, and no version for an entry that declares none.
- No undo of a partial write. The lander discards the tree when the verb exits non-zero, as today.
- No change to `write_version_carriers`, to `derive_marker_basis` or to any descriptor.

### Edges

none

## 4. Design

### Evidence

All figures are PINNED 2026-12-29, read at b917efc7.

- Over a clean checkout of 3d96e5444d, `mint --base f995d2c6ff` raised nine kits, `agent-cap` among them. After a
  commit a second run raised `review-harness` 1.87 to 1.88, and a third raised nothing. The main loop measured this.
- 23 entries declare a version. They measure 535 files (PINNED 2026-12-29), and no file belongs to two of them.
- Three measured files carry another entry's marker. `tools/workflows/spec-audit-optin.js` carries that of
  `agent-cap`. `tools/workflows/drift-audit-code.template.js` and `tools/workflows/drift-audit-state.template.js` carry
  that of `drift-audit`. `review-harness` ships all three.
- One derivation of every entry's measured paths takes 2.6 s.

### The closure

Bytes decide it, not commits. `epoch` reads `--no-merges`, and `--prepare` folds the raised versions into the merge
commit. A kit left unraised there reds nothing, and an adopter then holds two contents under one version.

1. **Grade.** Every entry gets today's `derive_epoch_state` verdict. `skip` and `broken` lines print here. With any
   `broken` entry the run returns 1. The entries graded `moved` are the first round's owed list.
2. **Stop early.** With an empty owed list the `clean` lines print and the run returns 0, with no byte read.
3. **Snapshot.** For each entry graded `clean` or `moved`, `derive_measured_paths` gives its paths and
   `read_measured_bytes(root, paths)` maps each path to its bytes, or to None where no file stands. No write has
   happened yet.
4. **Round.** Call `write_next_version` for each owed entry and print its line. With any failure return 1. Then call
   `write_version_carriers` once, and run the regenerate argvs of the entries raised in this round.
5. **Look again.** The next owed list is every entry of the snapshot not raised so far whose bytes now differ, sorted
   by id. Go to 4 while it is not empty.
6. **End.** Print `mint: <id> · clean` for each entry of the snapshot never raised, and return 0.

Each round raises at least one entry not raised before, and no entry enters the list twice. So the rounds are bounded
by the number of entries that declare a version.

An entry raised in one round can have its bytes moved again by a later one. It owes nothing more: its new version is
not published until the landing's commit, which holds both changes. An entry whose version a branch had already
raised inside the range, and which this mint then moves, is raised again. `epoch` demands that in the attended path,
where the branch's bump precedes the mint commit's move.

The attended lander runs the verb again after a rejected push. Its range then holds the mint commit, where each move
and its bump are one commit, so the grade reads clean and nothing is raised.

### The two helpers

`derive_measured_paths(root, eid, desc) -> tuple[list[str], list[str], str]` returns the shipped paths, the delegates
and the reason. `derive_epoch_state` keeps the order of its verdicts: no shipped path first, then no declared
version, then an unreadable version, then the reason, then the union of both lists. The other readers of
`EPOCH_ROLES` in `govkit.py` and `tools/govkit/step_gate.py` ask about shipped rows alone and stay as they are.

`write_next_version(root, desc) -> tuple[bool, str]` returns whether it wrote and the text to print after
`mint: <id> · `. The text is `<old> -> <new>`, or one of today's two `FAILED` texts unchanged: a version with no
dotted number, and a version line that could not be written.

The regenerate spawn stays inside `cmd_mint`. The table of spawn sites in `govkit.py` and the row of
`tools/govkit/selftest.py` that reads it both name that function.

### What a reader of the output sees

| Round | Line |
|---|---|
| first | `mint: agent-cap · 1.40 -> 1.41` |
| later | `mint: review-harness · 1.87 -> 1.88 · moved by this mint: tools/workflows/spec-audit-optin.js` |
| after the last | `mint: lexicon · clean` |

The values are examples. The cause is the first moved path in sorted order, followed by ` and <n> more` where there
are others. The lander drops lines ending in ` · clean` and lines holding ` · skip · `, so it shows the first two. A
kit never prints both `clean` and a raise, because `clean` prints only when the closure has ended. On exit 1 no `clean` line
prints, since the verdict was not reached.

### What stays unseen

A regenerate output of a kit raised in one round could stamp the version of a kit raised in a later round. No argv does
so today. Outside its entry's marker basis, twelve tracked files carry a marker, and each names the kit that renders
it (PINNED 2026-12-29). The lander's own regeneration runs after the mint. The docstring states this limit.

### Inventory

| Identifier | Kind |
|---|---|
| `derive_measured_paths` | function in `tools/govkit/govkit.py`, graded by the lexicon's `py.function` cell |
| `read_measured_bytes` | function in the same file, same cell |
| `write_next_version` | function in the same file, same cell |

### Files touched (estimate)

- `tools/govkit/govkit.py`
- `tools/govkit/selftest.py`
- `memory/map/generated/symbols.json`, rendered by the codebase map for the new functions, never by hand

### Bug classes

- `two-answers-to-one-question` — the closure and `epoch` must measure one set of paths, so both take it from S1.
- `verdict-printed-before-the-step-that-reverts-it` — a `clean` printed at the grade can be false by the last round.
- `fixture-passes-by-finding-nothing` — a fixture with one hop passes under a single extra pass, so the chain has two.
- `line-claim-matched-over-the-whole-output` — the arms count the lines of one kit, not a substring of the output.

### Alternatives rejected

- Repeat the verb in the lander until it raises nothing — lost to a repeat over one head, which raised three kits three times each · `memory/builds/aFullMint/prompts/2026-12-29-prompt-TOOL-aFullMint-1-unit-brief.md`
- Grade the range again after the writes — lost to the prepared merge, whose head never holds them · `tools/push-main.sh`
- Raise every kit whose file carries another raised kit's marker, from the marker basis alone — lost to the regenerate argvs, whose writes a marker basis does not list · `tools/govkit/govkit.py`

## 5. Production-readiness checklist

- security — no new input and no new spawn. The verb writes the files it writes today, and runs only the regenerate
  argvs of gov's own descriptors.
- perf / scale — a mint that owes nothing reads no file. One that owes something derives the measured paths once more
  and reads their bytes once, then reads the bytes of the unraised entries after each round.
- error / empty / loading states — S5. A measured file that is absent reads as None, so its removal by a regenerate
  counts as a move and never raises an exception.
- observability — each later raise names the file that caused it, and the lander prints that line.
- risks — a marker cycle between two kits ends, because no kit is raised twice. A regenerate argv that is not
  deterministic would raise its kit once per landing.
- testing — the arms in §7. The full suite is slow and runs only on the owner's typed opt-in.
- migration — none. A revert of the commit restores the single pass.
- user docs — N/A — no page under `help/` describes the verb. Its usage text is S6.

## 6. Acceptance criteria

The first, second and fourth criteria read the fixture registry that `check_mint_verb` builds, extended as §7 says. The
function is called alone by `python -c`, with `tools/govkit` first on `sys.path`, so no suite runs.

- **AC1** — When `mint --base <base>` runs once over the fixture, where only `vk` moved, `vk`, `hk` and `ik` each go from
  1.0 to 1.1, and stdout holds exactly one line with ` -> ` for each. The lines of `hk` and `ik` each name the file
  that moved. After a commit `epoch` with `GATE_PUSH_BASE` set exits 0.
  Red when: the base engine runs, which leaves `hk` at 1.0, or one extra pass is hard-coded, which leaves `ik` there.
- **AC2** — When `mint --base <base> --head <tip>` runs in a merge of the tip made with `--no-ff --no-commit`, the three
  kits rise by one step from their value, each has one ` -> ` line, and none has a `mint: <id> · clean` line.
  Red when: the closure grades the range again, which raises `vk` a second time, or `clean` prints at the grade.
- **AC3** — When `mint --base f995d2c6ff` runs once in a scratch clone at 3d96e5444d, stdout holds one ` -> ` line for
  `review-harness` naming `tools/workflows/spec-audit-optin.js`. After a commit of the minted files a second run
  prints no ` -> ` line. A fresh clone minted with `--head 3d96e5444d` raises the same kits.
  Red when: the base engine runs, whose first run prints no line for `review-harness`.
  cost: two clones and three mints. Nothing is pushed.
  fixture: this unit's `govkit.py` is copied over the clone's own and left out of the commit. No entry measures it.
- **AC4** — When a kit raised in the second round declares a regenerate argv that exits 3, `mint` exits 1 and prints
  `FAILED · regenerate exited 3`. When `gate.sh` of `dk` does not read and `vk` moved in the range,
  `mint` exits 1, prints `mint: dk · FAILED · delegates:` and leaves `vk.sh` at its old value.
  Red when: the later round ignores the exit code, or the raises are written before the grade is complete.
- **AC5** — When `python tools/govkit/govkit.py epoch --base <base>` runs with the base engine and with this unit's over one
  commit, the two outputs are byte-equal.
  Red when: `derive_epoch_state` lost a path or changed the order of its verdicts.
  fixture: a scratch clone whose `tools/govkit/govkit.py` is swapped between the two runs, since the engine reads the
  checkout it lies in.
- **AC6** — When `git grep -n "moved by this mint" -- tools/govkit/govkit.py` runs, it prints the line that builds the cause
  and one in the docstring of `cmd_mint`. The `mint` passage that `govkit.py --help` or a usage refusal prints says a
  kit moved by the mint's own writes is raised too.
  Red when: the texts still say that `mint` raises only what `epoch` would fail over the range.

## 7. Gates

`govkit selfcheck` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `lexicon naming predicates` · `recall floor` · `recall floor arms` · `policy fixtures`

`govkit selftest`, `recall floor arms` and `policy fixtures` are self-tests. They run only on the owner's typed opt-in, and
one that did not run is named as owed at the wrap-up.

The arms are run alone by one `python -c` that imports `selftest` and calls `check_mint_verb` with an empty short
directory under `%TEMP%`. The function took 38 s that way before this unit (PINNED 2026-12-29). For the RED half,
`selftest.GOVKIT` is set to a `govkit.py` of b917efc7 whose directory also holds `adopters.toml` and `upgrade_steps.py`.

New arm: `tools/govkit/selftest.py` · covers AC1 AC2 AC4 · `check_mint_verb` gains two kits, `hk` whose shipped `note.sh` carries the marker of `vk`, and `ik` whose shipped `note.sh` carries that of `hk`, each through `marker_carriers`; the base engine leaves both unraised in the default-head case and in the `--head` case over an uncommitted merge, and a regenerate argv that fails on `hk` is reached only in the second round · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-29 · initial draft.

## 10. Reuse audit

- The seam is `cmd_mint` in `tools/govkit/govkit.py`, with `derive_epoch_state`, `write_version_carriers` and
  `derive_regenerate_argvs` beside it. For the closure itself no existing seam fits: nothing in the engine compares
  measured bytes before and after a write, and `step_gate.py` compares two commits. The house index gave no answer
  within its bound, so no scout record exists, and the claim rests on a search of `tools/` for the readers of `EPOCH_ROLES`.
  The records behind the verb are TOOL-aMendedFleet-65, TOOL-aMendedFleet-64 and TOOL-aDatedDelegate-1.
- Recall terms used: `mint epoch marker_carriers write_version_carriers last-audit re-stamp watch C5 manifest-check
  push-main run_minter fixpoint`
