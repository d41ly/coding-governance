# TOOL-aHoistedArms-1 — the driver's three derived populations as a static bar leg

**Status:** INPROGRESS · rev-3 · 2026-11-17 · node a · Tier-2 · base 8eda4a5a0 · streams tooling · order 2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-17-prompt-TOOL-aHoistedArms-1-1-spec-writer.md](../prompts/2026-11-17-prompt-TOOL-aHoistedArms-1-1-spec-writer.md) | journal | — |
| [2026-11-17-prompt-TOOL-aHoistedArms-1-2-spec-writer.md](../prompts/2026-11-17-prompt-TOOL-aHoistedArms-1-2-spec-writer.md) | journal | — |
| [2026-11-17-prompt-TOOL-aHoistedArms-1-brief.md](../prompts/2026-11-17-prompt-TOOL-aHoistedArms-1-brief.md) | research | TOOL-aHoistedArms-2 TOOL-aHoistedArms-3 |
| [2026-11-17-prompt-TOOL-aHoistedArms-1-revision-2.md](../prompts/2026-11-17-prompt-TOOL-aHoistedArms-1-revision-2.md) | research | — |
| [2026-11-17-prompt-TOOL-aHoistedArms-1-revision.md](../prompts/2026-11-17-prompt-TOOL-aHoistedArms-1-revision.md) | research | — |

<!-- /gen:spec-records -->

## 1. Goal

Three arms of `tools/unattended/unattended.test.sh` compare only text, and they run inside a suite
that takes hours on node `a`. This unit moves them into one static checker,
`tools/unattended/check-driver-populations.sh`, declared as a bar leg. A verb added to the driver
without its parity row, a free-text verb left out of the hostile-value matrix, or a conf key left
undefaulted then reds in seconds. The suite's three copies are deleted, so the checker is their only
reader.

## 2. Scope (IN)

Below, "the checker" is `tools/unattended/check-driver-populations.sh`, "the driver" is
`tools/unattended/unattended.sh`, "the suite" is `tools/unattended/unattended.test.sh` and "the
example" is `tools/unattended/.unattended.conf.example`.

- **S1** — The checker reads the parity population as text. Every verb on the driver's
  `VERBS_SLUG=` and `VERBS_INLINE=` lines must have a row in the suite's `PARITY_ROWS` block, or the
  checker exits 1 naming the verb. Observed by AC1, AC2 and AC6.
- **S2** — The checker reads the matrix population as text. Every verb whose usage line in the driver
  takes a free-text placeholder must be a word of the suite's `_rf_matrix=` line, or the checker
  exits 1 naming the verb. Observed by AC1 and AC3.
- **S3** — The checker reads the init-block population as text. Every key the example declares and
  the driver reads outside a comment must be assigned in the driver's init block, or the checker
  exits 1 naming the key. Observed by AC1 and AC4.
- **S4** — Each population has a liveness refusal. A population read from nothing exits 2 and names
  the population and the file it could not read. Observed by AC5.
- **S5** — Each exit-1 line names the population, the member and the file to edit. Observed by AC2,
  AC3 and AC4.
- **S6** — The checker's header states what it does not check, as §4 lists it. NOT OBSERVED by a
  criterion: it is prose, read in the diff.
- **S7** — The checker is a leg: one row in `tools/gate-legs.json` and the matching `[[gate_leg]]`
  in `tools/unattended/kit.toml`, plus the rows a new leg owes, listed in §4. Observed by AC8.
- **S8** — The suite's three text-comparison arms are deleted: the parity verb loop, the usage-table
  probe with its `--attest` liveness line, and the init-block check with its plausible-count line.
  Every behavioural arm stays: the `PARITY_ROWS` table still executes and the matrix still drives
  each verb in `_rf_matrix`. Observed by AC7.
  **Readers:** by name: `tools/unattended/unattended.test.sh`, the only file that spells the
  deleted arms' variables `_pt_v`, `_rf_usage`, `_rf_u`, `initblock`, `undefaulted` and `checked`
  (each read only inside the lines this item deletes, which §4 cites).
  by value: NO VALUE READERS — the six are locals of the three arm bodies, and no floor or
  count outside them reads their values.
- **S9** — The driver's comments that name the suite as the reader of its init block name the
  checker instead. No code line of the driver moves. Observed by AC9.
- **S10** — A sibling suite, `tools/unattended/check-driver-populations.test.sh`, stages each break
  and each liveness refusal on a copy of the checker and its three inputs. Observed by AC2, AC3,
  AC4, AC5 and AC6, which its arms re-observe.
- **S11** — The checker runs in seconds. Observed by AC10.

## 3. Non-goals (OUT)

- No behavioural arm leaves the suite. The parity rows' execution, the matrix's runs and the
  `_rf_exempt` arms stay where they are.
- The `_rf_exempt` membership loop (`tools/unattended/unattended.test.sh@b17667af:4714`) also
  compares only text, but the brief scopes three arms. It is a follow-up, not this unit.
- No fix to the two red populations. `KEEPALIVE_INTERVAL` is `TOOL-aHoistedArms-2`'s, and the
  matrix cases for `--record-round` and `--wake` are `TOOL-aHoistedArms-3`'s.
- No change to `tools/run-gates/pass_legs.py`, and no hand-typed `pass_leg` field. §8 F1 is the
  fork on pass-leg membership.
- No other suite's arms, and none of TOOL-aTrimmedWait-15, -16 or -17.
- No kit version bump by hand. The lander's mint moves the kit version.
- No `--driver` or `--suite` flag on the checker. It reads the three files beside itself, which is
  also how its suite stages a break.

### Edges

- **consumes-from** `TOOL-aHoistedArms-2` — `KEEPALIVE_INTERVAL=""` in the init block; without it
  AC1 exits 1 naming `KEEPALIVE_INTERVAL`.
- **consumes-from** `TOOL-aHoistedArms-3` — `record-round` and `wake` in `_rf_matrix`; without them
  AC1 exits 1 naming both.
- **hands-off** external — pass-leg membership through a declared admission in the run-gates kit,
  if the owner picks §8 F1 option B; that is a unit this build does not yet hold.

## 4. Design

### What the code does today

Read at `8eda4a5a0`: the driver blob `eb3b617a`, the suite blob `b17667af`, the example blob
`19d83849`.

- **Parity.** The suite iterates `$(verbs_all) --overlaps` and greps each verb against
  `PARITY_ROWS` with `\| *<verb>( |$)` (`tools/unattended/unattended.test.sh@b17667af:2519`).
  `verbs_all` prints `VERBS_SLUG` then `VERBS_INLINE` (`tools/unattended/unattended.sh#verbs_all`),
  and `--overlaps` is already a word of `VERBS_INLINE`
  (`tools/unattended/unattended.sh@eb3b617a:119`), so the extra word adds nothing. The table opens
  on `PARITY_ROWS="` (`tools/unattended/unattended.test.sh@b17667af:2459`) and its last row ends
  in the closing quote.
- **Matrix.** `_rf_matrix` is one line (`tools/unattended/unattended.test.sh@b17667af:4612`). The
  population is a `sed` over the driver's `#   unattended.sh --<verb> ... <text|id|path|p|file|item|n|s>`
  header lines, with `attest` as its liveness member (`tools/unattended/unattended.test.sh@b17667af:4613`).
- **Init block.** An `awk` reads the contiguous assignment lines from the one opening
  `MEMORY_ROOT=memory; ` (`tools/unattended/unattended.test.sh@b17667af:2327`). Keys come from the
  example's `^[A-Z_][A-Z_]*=` lines. A key counts when the driver, with comment bodies stripped,
  holds it after a non-name character. Liveness is at least 8 keys checked
  (`tools/unattended/unattended.test.sh@b17667af:2343`).
- **Measured** with those bodies run as text over `git show <rev>:<path>` of the three files, on
  node `a` on 2026-11-17 (PINNED):

  | rev | parity | matrix | init block |
  |---|---|---|---|
  | `8eda4a5a0`, PINNED | 33 verbs, 41 rows, no miss | 17 free-text verbs, miss `record-round` `wake` | 52 checked, `KEEPALIVE_INTERVAL` |
  | local `main` at `a13fb796f`, PINNED | 34 verbs, 42 rows, no miss | as at base | as at base |
  | `78cc7c112`, PINNED | 33 verbs, 40 rows, miss `--check-specs` | 16, miss `record-round` | 51 checked, none |
  | `92a9228b2`, PINNED | 34 verbs, 42 rows, no miss | as at base | as at base |

  Local `main` carries aTrimmedWait past this build's base, `--check-specs` and its parity row
  included. The populations read the same there, so the landing merge changes no verdict.

### The checker

One bash script, no function definitions, `set -u`. `HERE` is the checker's own directory, and the
three inputs are `$HERE/unattended.sh`, `$HERE/unattended.test.sh` and
`$HERE/.unattended.conf.example`. A missing input exits 2 naming it.

It carries the three arm bodies above, with three changes:

1. The verbs come from the two assignment lines, read with `sed`, not from sourcing the driver. The
   checker never sources or runs any of the three files.
2. `PARITY_ROWS` is the block from its opening line to the first later line that ends in a `"`
   not preceded by a backslash. A block that reaches the end of the suite without that line exits 2.
3. Membership tests are `case` patterns over strings already read, and the driver's
   comment-stripped text is computed once. No process starts per member. The probe that spawned
   per member took 6.9 s to 15.4 s on node `a` (PINNED, 2026-11-17).

No `while read` loop is fed by a command substitution, and no `$(printf`, `$(basename` or
`$(dirname` is written. The shell-hygiene legs count those shapes.

### Output

A miss is one stdout line and sets `status=1`. The lines read:

```
driver-populations: parity: the verb <verb> has no row in PARITY_ROWS — add one in <suite path>
driver-populations: matrix: the free-text verb --<verb> is not in _rf_matrix — add it, with its run_hostile_verb case, in <suite path>
driver-populations: init block: the conf key <KEY> is read by the driver and not defaulted — add <KEY>="" to the init block in <driver path>
```

A dead probe is one line naming the population and the file, then exit 2:
`driver-populations: REFUSED — <population>: <what read nothing> in <path>`. The three probes are
the parity block or verb lines, the usage probe without `attest`, and fewer than 8 keys checked.

A clean run ends on one line with counts derived at run time:
`driver-populations: parity <n> verb(s) rowed · matrix <n> free-text verb(s) driven · init block <n> key(s) defaulted`.
The exit is `$status`: 0 clean, 1 on any miss. Every miss is printed, not only the first.

`check-arms.py` discovers the checker as a gate by its `status=1` sites, because `ARMS_REFUSALS` is
`graded` (`.memory-tree.conf@fcc90a87:643`). The `fail` helper is not used: its name is an
undeclared verb to the lexicon, and a new definition would move `VERB_OFFENDER_PIN`
(`.lexicon.conf@76b5bec0:364`). Each message opens with a literal of at least 12 characters before
its first expansion, so each site gets its own signature.

### What it does not check

Written into the checker's header:

- Whether a parity row EXERCISES its verb. The match is the verb after a `|` anywhere in the row,
  setup column included. The suite's table run grades the behaviour.
- Whether a matrix verb has a `run_hostile_verb` case. The suite's one-line-form arm reds a verb
  that recorded no exit status.
- A free-text placeholder outside the probe's set, `<unit>` or `<ids>` say. The set is the suite's,
  carried as written.
- A key the driver reads that the example does not declare, and a key matched inside a longer name
  on its right side. The match is the suite's, carried as written.
- A default that sits below a comment line inside the block. The block ends at the first line that
  is not an assignment, and the key then reads undefaulted, which is a red and not a pass.
- A verb the dispatch runs that is on neither verb line. The dispatch reads those two lines
  (`tools/unattended/unattended.sh@eb3b617a:112`), so such a verb does not run.

### The suite edits

- Deleted: the parity verb loop and its comment
  (`tools/unattended/unattended.test.sh@b17667af:2518`); the population comment, `_rf_usage`, its
  liveness line and its loop (`tools/unattended/unattended.test.sh@b17667af:4608`); the
  `THE WHOLE CONTIGUOUS BLOCK` comment through the plausible-count arm
  (`tools/unattended/unattended.test.sh@b17667af:2322`).
- Kept: `example=` and the two `CORE_FLOOR` and `DIRECTIVES_FLOOR` arms that read it, which compare
  values and are not this population. The S6 comment above `example=` is cut to the part those arms
  need.
- Added: one comment line above `PARITY_ROWS="` and one above `_rf_matrix=`, saying the checker
  reads that assignment as text, so its opening spelling is a contract.

### The driver edits

Comments only. The init-block comments at `tools/unattended/unattended.sh@eb3b617a:697`, `:707`,
`:712` and `:717` name "the source-level arm" or "the suite's contiguous read". Each names the
checker instead, and the stale `-A1` sentence at `:697` is cut. The `ls-remote` comment at `:594`
is about another arm and stays.

### The sibling suite

`tools/unattended/check-driver-populations.test.sh`, in the form of
`tools/unattended/check-arms-groups.test.sh`: `set -u`, `HERE`, one `mktemp -d` cleaned by a trap,
`check_has`, `check_lacks` and `check_same` helpers, a `FOREIGN_PREFIX_PROBE` stop after its first
arm, a `FLOOR_ASSERTIONS` floor, the `(<n> assertions executed)` trailer and the `PASS` line.

`seed_kit <dir>` copies the checker and the three tracked inputs into `<dir>`. Each arm seeds a
fresh dir, applies one `sed` edit to one input, runs the checker there and asserts the exit and the
line. The arms are the tracked tree (exit 0 and the summary line), each break of AC2, AC3 and AC4,
each refusal of AC5, and AC6's revision, read with `git show` from the repository the suite sits
in. When that revision is not in the object database, the arm prints `SKIP` and is not counted.

### Inventory

| Minted | Where | Cell |
|---|---|---|
| `tools/unattended/check-driver-populations.sh` | new file | no file cell is declared; named in the `check-<subject>.sh` form of its siblings |
| `tools/unattended/check-driver-populations.test.sh` | new file | as above |
| `seed_kit` | the sibling suite | `sh.function`, OK from `lexicon.py --suggest` |
| `check_has`, `check_lacks`, `check_same` | the sibling suite | `sh.function`, OK, `check` is declared |
| the leg `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` | `tools/gate-legs.json` | no cell grades a leg name |
| the output prefix `driver-populations:` | the checker | no cell grades an output line |

### What the new leg owes

| Owed | File | Form |
|---|---|---|
| the leg row | `tools/gate-legs.json` | after `brief-recorded`; `bash {prefix}/unattended/check-driver-populations.sh`, `chunk` `declarations`, `subject` `repo`, `ceiling` 300, `guard` the checker and its three inputs; no `pass_leg` field |
| the kit row | `tools/unattended/kit.toml` | a `[[gate_leg]]` in the `brief-recorded` row's form, `{kit}/` paths, `red_after_land = true` |
| the subject pin | `tools/govkit/subject-pins.tsv` | regenerated by `govkit.py selfcheck --write` |
| the pending row | `tools/playbook/core-pending.txt` | `leg`, the name, `dWitnessedBar`, which the file's header names as every leg's arming build |
| the dossier claim | `memory/map/features/unattended.md` | the name appended to `gate-legs` |
| the arms floor | `.memory-tree.conf` | the checker's pair in `ARMS_FLOORS`, as `check-arms.py --emit-floors` prints it, with a comment line |
| the budget row | `tools/run-gates/selftest-budgets.txt` | `unattended driver-populations selftest`, its first measured reading x1.5, floored at 60 |
| the kit runner row | `tools/unattended/run-unattended-gates.sh` | one `run_one ... checks` line beside `brief-recorded` |
| the README line | `tools/unattended/README.md` | one line in "Running the kit's own checks" |
| the manifest stamp | `memory/guides/SESSION-KICKOFF.md` | `last-audit` re-stamped, since `tools/gate-legs.json` and `.memory-tree.conf` are watched |

The `run-gates canary` leg's guard already holds `tools/gate-legs.json`, so no guard edit is owed
there; the leg is owed on §7's line. The generated map is the main loop's re-render at the close.
The `subject` is `repo` because a `kit` subject is held off every automatic bar
(`tools/run-gates/README.md@a2116110:86`), which would defeat the goal.

### Migration

N/A — no data shape moves. The leg is a new manifest row and the suite loses three arms.

### Rollout

No switch. A leg that reds names its own fix. Two of its populations are red at base, so it is
green only once units 2 and 3 have landed, which `order 2` sequences.

### Files touched (estimate)

- `tools/unattended/check-driver-populations.sh`
- `tools/unattended/check-driver-populations.test.sh`
- `tools/unattended/unattended.test.sh`
- `tools/unattended/unattended.sh`
- `tools/unattended/kit.toml`
- `tools/unattended/run-unattended-gates.sh`
- `tools/unattended/README.md`
- `tools/gate-legs.json`
- `tools/govkit/subject-pins.tsv`
- `tools/playbook/core-pending.txt`
- `tools/run-gates/selftest-budgets.txt`
- `memory/map/features/unattended.md`
- `.memory-tree.conf`
- `memory/guides/SESSION-KICKOFF.md`, its `last-audit` re-stamp

### Alternatives rejected

- **Sourcing the driver for `verbs_all`.** Sourcing runs the driver's top level and its conf
  defaults; the two assignment lines are the same fact as text, and the dispatch reads them too.
- **Keeping the suite's copies beside the checker.** Two readers of one population is the drift
  `[one-fact]` forbids; the brief's item 3 deletes them.
- **A Python checker.** The kit is shell-only and copy-installed, so Python would need the inline
  launcher resolver for three `sed` reads. `check-arms.py` also discovers shell gates only, so a
  Python checker would carry no arms requirement.
- **A `fail` helper.** See "Output": it moves the lexicon's verb pin for no gain.

## 5. Production-readiness checklist

- security — N/A: the checker reads three tracked files and writes nothing.
- perf / scale — AC10: no process per member; the leg's guard skips it on a diff that touches none
  of its four files.
- error / empty / loading states — AC5: each empty population is an exit-2 refusal, never a pass.
- observability — the clean line prints each population's count, so a shrunk population is
  visible on a green run.
- risks — the checker reads two assignment spellings in the suite as text. A reformat of either is
  an exit 2 naming it, not a silent pass. Units 2 and 3 must land first, or the leg is red.
- testing — S10's sibling suite, declared in §7; the main loop observes it RED then GREEN at the
  close.
- migration — N/A: no data shape moves.
- user docs — the kit README line, S7. No `help/` page names this kit's legs (`grep` over `help/`
  for `brief-recorded` and `pass-order history` finds none at base).

## 6. Acceptance criteria

The probes run from the worktree root. `$SCRATCH` is the run's scratch directory, spelled absolute.
Each probe that edits an input first seeds a fresh copy of the checker and its three inputs:

```bash
K=$(mktemp -d -p "$SCRATCH"); U=tools/unattended
cp "$U/check-driver-populations.sh" "$U/unattended.sh" "$U/unattended.test.sh" "$U/.unattended.conf.example" "$K"/
C="$K/check-driver-populations.sh"; D="$K/unattended.sh"; T="$K/unattended.test.sh"; E="$K/.unattended.conf.example"
TRACKED_SUITE="$U/unattended.test.sh"
```

"The suite's file name" below is the basename of `$T`, and "the driver's file name" that of `$D`.

- **AC1** — When `bash "$C"` runs over an unedited copy at the unit's commit, after units 2 and 3,
  it exits 0 and its last line opens `driver-populations: parity`.
  Red when: `KEEPALIVE_INTERVAL=""` is missing from the init block, or `_rf_matrix` lacks
  `record-round` or `wake`; it then exits 1 naming each.
  figure: the counts are DERIVED at run time; at base they read 33, 17 and 52.
- **AC2** — When `sed -i '/^beat | /d' "$T"` runs and then `bash "$C"`, the checker exits 1 and
  prints a line holding `parity`, `--beat`, `PARITY_ROWS` and the suite's file name.
  Red when: the parity block is read from the wrong span, or a miss does not set the exit.
- **AC3** — When `sed -i '/^_rf_matrix=/s/ wake / /' "$T"` removes `wake` from the matrix line and
  then `bash "$C"` runs, the checker exits 1 and prints a line holding `matrix`, `--wake`,
  `_rf_matrix` and the suite's file name.
  Red when: the usage probe or the matrix line is read from nothing and the miss goes unseen.
  fixture: unit 3 puts `wake` between `record-round` and `rescope`
  (`2026-11-17-spec-TOOL-aHoistedArms-3`, S1), so a space sits on each side of it.
- **AC4** — When `sed -i 's/KEEPALIVE_INTERVAL=""; //' "$D"` runs and then `bash "$C"`, the checker
  exits 1 and prints a line holding `init block`, `KEEPALIVE_INTERVAL` and the driver's file name.
  Red when: the init block is read past its first non-assignment line, or comments count as reads.
- **AC5** — When each of three edits is applied alone to a fresh copy and `bash "$C"` runs, the
  checker exits 2 with a `driver-populations: REFUSED` line naming the population. The edits are
  `sed -i 's/^PARITY_ROWS="/PARITY_ROWZ="/' "$T"`, `sed -i '/^#   unattended.sh --attest /d' "$D"`
  and `sed -i '21,$d' "$E"`.
  Red when: an empty population passes, which is the vacuous-selector class.
  fixture: the example's first 20 lines hold 1 key the driver reads, under the floor of 8 (PINNED,
  2026-11-17); measured at `8eda4a5a0` with the suite's own loop.
- **AC6** — When the three inputs in the copy are replaced by `git show 78cc7c112:<path>` of each
  and `bash "$C"` runs, the checker exits 1 and its parity line names `--check-specs`.
  Red when: the verb lines are read from the live driver rather than the copy beside the checker.
- **AC7** — When `grep -c` runs over `"$TRACKED_SUITE"` for each of
  `has no row in the parity table`, `_rf_usage=` and
  `every conf key the driver reads is defaulted in its init block`, each count is 0; the same
  `grep -c` for `^PARITY_ROWS="`, `^_rf_matrix=` and `^run_hostile_verb()` each reads 1.
  Red when: a copy survives, or a behavioural arm's anchor went with it.
- **AC8** — When `grep -c 'check-driver-populations.sh'` runs over `tools/gate-legs.json` and
  `tools/unattended/kit.toml`, each reads 1. The same leg name is found by `grep -F` in
  `tools/govkit/subject-pins.tsv`, `tools/playbook/core-pending.txt` and
  `memory/map/features/unattended.md`, and the checker's path in `.memory-tree.conf`'s
  `ARMS_FLOORS`. `python tools/run-gates/pass_legs.py --check` exits 0.
  Red when: a row is missing, or a `pass_leg` field was typed onto the new row.
- **AC9** — When `grep -n "suite's contiguous\|source-level arm greps"` runs over
  `tools/unattended/unattended.sh`, it prints nothing, and
  `grep -c 'check-driver-populations.sh' tools/unattended/unattended.sh` reads at least 1.
  Red when: an init-block comment still names the suite as its reader.
- **AC10** — When `time bash "$C"` runs over an unedited copy on node `a`, real time is under
  10 s (PINNED).
  Red when: a process is started per member, which measured 6.9 s to 15.4 s.
  figure: 10 s is PINNED, set 2026-11-17 against that measurement.

## 7. Gates

`harness arms (fail branches armed or pinned)` · `lexicon naming predicates` · `shell hygiene (a loop fed by a command substitution)` · `codebase-map coverage + freshness` · `govkit selfcheck` · `core meta-check` · `kickoff-manifest ratchet` · `leg ceilings clear their evidenced maximum` · `every held leg is budgeted, every budget row resolves` · `install-prefix (shipped surface)` · `kit epoch (shipped bytes move, the version moves)` · `run-gates canary` · `run-gates gov canary` · `measure-legs selftest` · `policy fixtures` · `scratch-guard self-test` · `tier2-review self-test` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `playbook render selftest` · `recall floor` · `recall floor arms` · `kit/dogfood doc parity` · `transition-audit arms` · `straggler-guard arms` · `memory hygiene (the pass checks)`

New arm: tools/unattended/check-driver-populations.test.sh · covers AC2 AC3 AC4 AC5 AC6 · each break and each refusal staged by one `sed` edit on a seeded copy, AC6 by `git show` of `78cc7c112`; RED by staging a break in the checker, a miss that leaves `status` at 0, so the arm asserting exit 1 fails · `FLOOR_ASSERTIONS`, set by the suite, and the checker's `ARMS_FLOORS` pair

The new leg, `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)`, is
not on the line above because it is not in the manifest until this unit lands it. The close runs it
directly, the matrix region of the driver suite (`--shard 2/8`) once on
a frozen clone, and the bar once, after the last unit is terminal. This spec's author ran no gate
but the spec-token checker's `--spec` over this file.

## 8. Open questions

- **F1 — How does the new leg become a pass leg?** The brief's item 2 asks for `"pass_leg": true`.
  That field is derived and never typed (`tools/run-gates/pass_legs.py#check_pass_eligible`): a leg
  with no recorded red is excluded as `no-red`, and a new leg has none.
  - **A — No field; the rule admits it.** The leg runs on every bar whose diff touches its guard, in
    seconds. It joins the pass legs once a bar's red of it is in the run log and
    `derive-ceilings.py --write` has given it a cost row. Until that first red, a pass does not run
    it. Needs nothing outside this unit.
  - **B — A declared admission in the run-gates kit.** A new unit lets a manifest row declare pass
    membership that `--check`, `--apply` and `--budget` honour, for a leg under the cap. The leg is a
    pass leg from landing. It changes the pass-leg rule and the manifest's contract, so it is its own
    unit and an owner turn (M2, and M3's veto 2).
  - **C — Type the field and feed an `--observed` cost row.** Rejected: the run-gates kit's staged
    `[[regenerate]]` row runs `pass_legs.py --check` at every bar's preflight
    (`tools/run-gates/kit.toml@ebe7850e:165`), which reds on a field the rule does not give
    (`tools/run-gates/pass_legs.py#cmd_check`), and the lander's `--apply` strips it.
  Recommendation: A for this unit. This spec is written to A, and B is compatible with it: B adds a
  unit and leaves this one unchanged. The owner decides whether B joins the build.
  RESOLVED (owner, 2026-11-17): A, the rule admits it; B does not join the build.

## 9. Revision log

- rev-1 · 2026-11-17 · initial draft from brief `2026-11-17-prompt-TOOL-aHoistedArms-1-brief`,
  items 1, 2, 3, 6 and 7. Grounded at `8eda4a5a0`, with local `main` at `a13fb796f` read for the
  populations. F1 raised: the brief's `pass_leg: true` conflicts with the derived field.
- rev-2 · 2026-11-17 · from record `2026-11-17-prompt-TOOL-aHoistedArms-1-1-spec-writer`: S8's
  `**Readers:**` by-name half drops its blob-pinned citations, which hygiene check 25 refused, and
  names the plain suite path; §8 F1 records the owner's answer, A. No design change.
- rev-3 · 2026-11-17 · from record `2026-11-17-prompt-TOOL-aHoistedArms-1-2-spec-writer`: the
  pinned-facts arm's five reds are pinned on their own lines, the parity table's rev cells and the
  AC5 and AC10 figures each carrying PINNED. No figure, criterion or design change.

## 10. Reuse audit

`python tools/codebase-map/reuse_lookup.py "check that every verb the driver dispatches has a row
in a test table, as text"` printed `unscanned layers: none` and ranked name-stem neighbours only:
`rows`, `row`, `read_text`, `check`. None reads a driver population, so no existing seam fits a
checker home. The logic is not rebuilt: the seam extended is the three arm bodies in
`tools/unattended/unattended.test.sh` (`@b17667af:2327`, `:2519`, `:4613`), moved with the three
changes §4 names. The sibling suite takes the form of `tools/unattended/check-arms-groups.test.sh`.
The recall probe's top hits were TOOL-aSmoothedDispatch-10, the `--record-round` matrix miss, and
TOOL-cBriefedPilot-35, closed by TOOL-cSettledDocket-5 as a leg over a derived population; neither
names a reusable checker.

Recall terms used: parity table verb row derived population arm static leg suite cost hostile-value matrix init block default.
