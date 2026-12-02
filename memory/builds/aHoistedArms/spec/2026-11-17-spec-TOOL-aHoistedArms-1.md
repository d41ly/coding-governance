# TOOL-aHoistedArms-1 — the driver's three derived populations as a static bar leg

**Status:** CLOSED · rev-7 · 2026-11-17 · node a · Tier-2 · base 8eda4a5a0 · streams tooling · order 2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-17-build-TOOL-aHoistedArms-1-1-acceptance-ledger.md](../build/2026-11-17-build-TOOL-aHoistedArms-1-1-acceptance-ledger.md) | journal | — |
| [2026-11-17-build-TOOL-aHoistedArms-1-2-close-observations.md](../build/2026-11-17-build-TOOL-aHoistedArms-1-2-close-observations.md) | journal | TOOL-aHoistedArms-3 |
| [2026-11-17-build-TOOL-aHoistedArms-1-red-fix-1.md](../build/2026-11-17-build-TOOL-aHoistedArms-1-red-fix-1.md) | red-fix | — |
| [2026-11-17-build-TOOL-aHoistedArms-1-red-fix-2.md](../build/2026-11-17-build-TOOL-aHoistedArms-1-red-fix-2.md) | red-fix | — |
| [2026-11-17-build-TOOL-aHoistedArms-1-red-fix-3.md](../build/2026-11-17-build-TOOL-aHoistedArms-1-red-fix-3.md) | red-fix | — |
| [2026-11-17-prompt-TOOL-aHoistedArms-1-1-spec-writer.md](../prompts/2026-11-17-prompt-TOOL-aHoistedArms-1-1-spec-writer.md) | journal | — |
| [2026-11-17-prompt-TOOL-aHoistedArms-1-2-spec-writer.md](../prompts/2026-11-17-prompt-TOOL-aHoistedArms-1-2-spec-writer.md) | journal | — |
| [2026-11-17-prompt-TOOL-aHoistedArms-1-3-spec-writer.md](../prompts/2026-11-17-prompt-TOOL-aHoistedArms-1-3-spec-writer.md) | journal | — |
| [2026-11-17-prompt-TOOL-aHoistedArms-1-4-spec-writer.md](../prompts/2026-11-17-prompt-TOOL-aHoistedArms-1-4-spec-writer.md) | journal | — |
| [2026-11-17-prompt-TOOL-aHoistedArms-1-5-spec-writer.md](../prompts/2026-11-17-prompt-TOOL-aHoistedArms-1-5-spec-writer.md) | journal | — |
| [2026-11-17-prompt-TOOL-aHoistedArms-1-6-spec-writer.md](../prompts/2026-11-17-prompt-TOOL-aHoistedArms-1-6-spec-writer.md) | journal | — |
| [2026-11-17-prompt-TOOL-aHoistedArms-1-brief.md](../prompts/2026-11-17-prompt-TOOL-aHoistedArms-1-brief.md) | research | TOOL-aHoistedArms-2 TOOL-aHoistedArms-3 |
| [2026-11-17-prompt-TOOL-aHoistedArms-1-revision-2.md](../prompts/2026-11-17-prompt-TOOL-aHoistedArms-1-revision-2.md) | research | — |
| [2026-11-17-prompt-TOOL-aHoistedArms-1-revision-3.md](../prompts/2026-11-17-prompt-TOOL-aHoistedArms-1-revision-3.md) | research | — |
| [2026-11-17-prompt-TOOL-aHoistedArms-1-revision-4.md](../prompts/2026-11-17-prompt-TOOL-aHoistedArms-1-revision-4.md) | research | — |
| [2026-11-17-prompt-TOOL-aHoistedArms-1-revision-5.md](../prompts/2026-11-17-prompt-TOOL-aHoistedArms-1-revision-5.md) | research | — |
| [2026-11-17-prompt-TOOL-aHoistedArms-1-revision-6.md](../prompts/2026-11-17-prompt-TOOL-aHoistedArms-1-revision-6.md) | research | — |
| [2026-11-17-prompt-TOOL-aHoistedArms-1-revision.md](../prompts/2026-11-17-prompt-TOOL-aHoistedArms-1-revision.md) | research | — |
| [2026-11-17-review-TOOL-aHoistedArms-1-implementation-diff-round1.md](../reviews/2026-11-17-review-TOOL-aHoistedArms-1-implementation-diff-round1.md) | diff-review | TOOL-aHoistedArms-2 TOOL-aHoistedArms-3 |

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
- **S4** — Each input a population is read from has a liveness refusal. An input read from nothing
  exits 2 and names the population and the file it could not read. §4 "Output" lists the five
  probes. Observed by AC5.
- **S5** — Each exit-1 line names the population, the member and the file to edit. Observed by AC2,
  AC3 and AC4.
- **S6** — The checker's header states what it does not check, as §4 lists it. NOT OBSERVED by a
  criterion: it is prose, read in the diff.
- **S7** — The checker is a leg: one row in `tools/gate-legs.json` and the matching `[[gate_leg]]`
  in `tools/unattended/kit.toml`, plus the rows a new leg owes, listed in §4. Observed by AC8.
- **S8** — The suite's three text-comparison arms are deleted: the parity verb loop, the usage-table
  probe with its `--attest` liveness line, and the init-block check with its plausible-count line.
  Every behavioural arm stays: the `PARITY_ROWS` table still executes and the matrix still drives
  each verb in `_rf_matrix`. The same commit lowers the three executed-count floors and the
  suite's `printf-subst` registry row by what the deletion removes, as §4 "The suite edits" counts
  them. Observed by AC7, AC11 and AC12.
  **Readers:** by name: `tools/unattended/unattended.test.sh`, the only file that spells the
  deleted arms' variables `_pt_v`, `_rf_usage`, `_rf_u`, `initblock`, `undefaulted` and `checked`
  (each read only inside the lines this item deletes, which §4 cites).
  by value: the suite's executed count `n`, which every deleted arm increments, is read by
  `FLOOR_ASSERTIONS`, `FLOOR_SHARD_1` and `FLOOR_SHARD_2` in
  `tools/unattended/unattended.test.sh`, each lowered by §4. The `printf-subst` count of
  `memory/project/spawn-idiom-sites.txt` counts the deleted liveness line's `$(printf`, and its
  row is lowered by §4.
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
- **The executed count.** `same`, `hit` and `miss` each run `n=$((n+1))`
  (`tools/unattended/unattended.test.sh@2e5efad1:278`), and the parity and usage loops run it
  inline. The floor compare is `[ "$n" -ge "$FLOOR" ]`
  (`tools/unattended/unattended.test.sh@2e5efad1:20402`), against `FLOOR_ASSERTIONS=3406`
  unsharded (`:20111`), `FLOOR_SHARD_1=737` (`:20258`) or `FLOOR_SHARD_2=229` (`:20306`). Its last
  raise, 734 -> 737, was counted off the parity loop's lines, so the floor carries no headroom over
  those lines. The init-block arm sits in the region-one block opened at `:992`, the parity loop
  in the region-one block opened at `:2438`, and the usage probe in the region-two block opened at
  `:3666`. No row of `tools/run-gates/selftest-pooled-evidence.txt` names the driver suite, so no
  pooled baseline reads `n`.
- **The spawn-idiom registry.** `memory/project/spawn-idiom-sites.txt` carries
  `tools/unattended/unattended.test.sh printf-subst 23`
  (`memory/project/spawn-idiom-sites.txt@0080c918:298`), and the scanner holds every suite's count
  to its row exactly (`tools/gate-lint/sh_hygiene.py#scan_spawn_tree`).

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

No `while read` loop is fed by a command substitution. Neither the checker nor its sibling suite
writes a site of any class `sh_hygiene.py --spawn-idioms` counts: no `$(printf`, `$(basename`,
`$(dirname`, `$(cat <file>)` or `$(date +FMT)`, and no `printf` or `echo` of one expansion piped
into a one-shot filter. So `HERE` is derived by parameter expansion,
`case $0 in */*) HERE=${0%/*} ;; *) HERE=. ;; esac`, and neither new file owes a registry row.

### Output

A miss is one stdout line and sets `status=1`. The lines read:

```
driver-populations: parity: the verb <verb> has no row in PARITY_ROWS — add one in <suite path>
driver-populations: matrix: the free-text verb --<verb> is not in _rf_matrix — add it, with its run_hostile_verb case, in <suite path>
driver-populations: init block: the conf key <KEY> is read by the driver and not defaulted — add <KEY>="" to the init block in <driver path>
```

A dead probe is one line naming the population and the file, then exit 2:
`driver-populations: REFUSED — <population>: <what read nothing> in <path>`. The five probes, one
per input:

| Population | Input read from nothing | File named |
|---|---|---|
| parity | no `VERBS_SLUG=` or `VERBS_INLINE=` line, or no word on them | the driver |
| parity | no `PARITY_ROWS="` line, or a block with no closing line | the suite |
| matrix | the usage probe without `attest` | the driver |
| matrix | no `_rf_matrix="` line, or no word on it | the suite |
| init block | no line opening `MEMORY_ROOT=memory; `, or fewer than 8 keys checked | the driver, or the example for the key floor |

Each suite assignment and each driver spelling the checker reads is a probe, so a reformat of any
of them is an exit 2 naming it, never a run of exit-1 misses.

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
- Lowered: each floor by the executed assertions the deletion removes from its population, with a
  `LOWERED <old> -> <new> by TOOL-aHoistedArms-1` comment line naming the arms and the count, in the
  form of the `LOWERED 2808 -> 2742` line (`tools/unattended/unattended.test.sh@2e5efad1:20006`).

  | Floor | Deleted arms it pays | Count | Lowered |
  |---|---|---|---|
  | `FLOOR_SHARD_1` | the parity loop, one per verb on the two verb lines plus `--overlaps`: 34 + 1 = 35; the init-block arm's two `same` lines | 37 | 737 -> 700 |
  | `FLOOR_SHARD_2` | the usage probe, one liveness line plus one per usage verb: 1 + 17 | 18 | 229 -> 211 |
  | `FLOOR_ASSERTIONS` | all three | 55 | 3406 -> 3351 |

  The counts are PINNED, measured 2026-11-17 on node `a` over the suite and driver at `d80ddc1d6`
  by reading the two verb lines and the usage probe as the suite does. The parity and usage counts
  move with their populations. Before the commit, the builder re-derives them from the checker's
  own clean line over the tree it deletes from: the parity figure plus 1, and the matrix figure
  plus 1, plus 2. A figure that differs from the table is the one written, with that line as its
  basis.
- Registry: the deleted liveness line's `case " $(printf '%s ' $_rf_usage)"` is the one
  spawn-idiom site the deletion removes, so the suite's row in
  `memory/project/spawn-idiom-sites.txt` moves `printf-subst` 23 -> 22 in the same commit. PINNED,
  measured 2026-11-17 by running `scan_spawn_file` over the suite at `d80ddc1d6` before and after
  the deletion: `printf-subst` 23 -> 22, and every other spawn class, every loop class, every
  location-probe class and every temp-name class unchanged.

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
| the runner label `driver populations` and `BUDGET_driver_populations` | `tools/unattended/run-unattended-gates.sh` | no cell grades a shell variable: `lexicon.py --suggest` declares `sh.function` only; the name is the one `run_one` derives from the label |

### What the new leg owes

| Owed | File | Form |
|---|---|---|
| the leg row | `tools/gate-legs.json` | after `brief-recorded`; `bash {prefix}/unattended/check-driver-populations.sh`, `chunk` `declarations`, `subject` `repo`, `ceiling` 300, `guard` the checker and its three inputs, each as `{prefix}/unattended/<file>`; no `pass_leg` field |
| the kit row | `tools/unattended/kit.toml` | a `[[gate_leg]]` in the `brief-recorded` row's form, the same name, argv and four-entry guard with `{kit}/` paths, `red_after_land = true` |
| the subject pin | `tools/govkit/subject-pins.tsv` | regenerated by `govkit.py selfcheck --write` |
| the pending row | `tools/playbook/core-pending.txt` | `leg`, the name, `dWitnessedBar`, which the file's header names as every leg's arming build |
| the dossier claim | `memory/map/features/unattended.md` | the name appended to `gate-legs` |
| the arms floor | `.memory-tree.conf` | the checker's pair in `ARMS_FLOORS`, as `check-arms.py --emit-floors` prints it, with a comment line |
| the budget row | `tools/run-gates/selftest-budgets.txt` | `unattended driver-populations selftest`, argv `bash {prefix}/unattended/check-driver-populations.test.sh`, on an ESTIMATE basis because the pass that writes the suite may not run it: the suite's checker runs, ten by "The sibling suite"'s arms (the tracked tree, three breaks, five refusals, AC6's revision), times the builder's AC10 reading of one run, x1.5, floored at 60, so any reading of 4 s or under gives 60 (DERIVED: 60 / 1.5 / ten runs). The basis says ESTIMATE, not a reading, and that the main loop's GREEN run of the New arm at the close re-declares the row, in the form of the `unattended gate-guard selftest` row (`tools/run-gates/selftest-budgets.txt@6e443a63:145`). The leg itself owes no row: the file's population is self-test suites, and the `declarations` leg `brief-recorded` has none |
| the kit runner row | `tools/unattended/run-unattended-gates.sh` | one `run_one "driver populations" checks bash "$HERE/check-driver-populations.sh"` line after the `brief-recorded` row, and `BUDGET_driver_populations=60` after `BUDGET_brief_recorded`, its basis on the line: AC10's PINNED 10 s bound x1.5 is 15, floored at 60, the floor `tools/run-gates/selftest-budgets.txt` applies and the figure `BUDGET_skill_wiring` declares. `run_one` reads `BUDGET_<label>` with spaces and dashes folded to `_` and fails a label with none (`tools/unattended/run-unattended-gates.sh@7aee59aa:546`, `:555`) |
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
- `memory/project/spawn-idiom-sites.txt`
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
- risks — the checker reads two assignment spellings in the suite and three spellings in the
  driver as text. A reformat of any of them is an exit 2 naming it, by §4 "Output"'s five probes,
  not a silent pass. Units 2 and 3 must land first, or the leg is red. The floors are lowered by a
  count pinned at `d80ddc1d6`; a verb landing before this unit moves it, which the builder's
  re-derivation in §4 "The suite edits" catches.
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

The manifest probe, run as `python - <<'EOF'` from the worktree root:

```python
import json, tomllib
N = "driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)"
F = ["check-driver-populations.sh", "unattended.sh", "unattended.test.sh", ".unattended.conf.example"]
j = [r for r in json.load(open("tools/gate-legs.json")) if r["name"] == N]
k = [r for r in tomllib.load(open("tools/unattended/kit.toml", "rb"))["gate_leg"] if r["name"] == N]
assert len(j) == 1 and len(k) == 1, "rows"
assert j[0]["argv"] == ["bash", "{prefix}/unattended/" + F[0]] and k[0]["argv"] == ["bash", "{kit}/" + F[0]], "argv"
assert sorted(j[0]["guard"]) == sorted("{prefix}/unattended/" + f for f in F), "json guard"
assert sorted(k[0]["guard"]) == sorted("{kit}/" + f for f in F), "kit guard"
assert "pass_leg" not in j[0], "pass_leg"
print("ok")
```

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
- **AC5** — When each of five edits is applied alone to a fresh copy and `bash "$C"` runs, the
  checker exits 2 with a `driver-populations: REFUSED` line naming the population. The edits are
  `sed -i 's/^PARITY_ROWS="/PARITY_ROWZ="/' "$T"`, `sed -i '/^#   unattended.sh --attest /d' "$D"`,
  `sed -i '21,$d' "$E"`, `sed -i 's/^_rf_matrix=/_rf_matriz=/' "$T"` and
  `sed -i 's/^MEMORY_ROOT=memory; /MEMORY_ROOT=memoryx; /' "$D"`.
  Red when: an empty population passes, which is the vacuous-selector class, or a renamed
  `_rf_matrix=` or init-block opening prints exit-1 misses instead of the refusal.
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
- **AC8** — When the manifest probe above runs, it prints `ok` and exits 0: each manifest holds
  one row of the leg's name, its argv runs the checker, its guard is the checker and its three
  inputs, and the JSON row has no `pass_leg` field. A `grep -c` of the checker's file name is not
  the observation: §4 puts it on the argv line and on a guard line in each manifest, so it reads 2
  in each. The same leg name is found by `grep -F` in
  `tools/govkit/subject-pins.tsv`, `tools/playbook/core-pending.txt` and
  `memory/map/features/unattended.md`, and the checker's path in `.memory-tree.conf`'s
  `ARMS_FLOORS`. Over the unattended kit's runner,
  `grep -c '^run_one "driver populations" .*check-driver-populations.sh' "$U/run-unattended-gates.sh"`
  and `grep -cE '^BUDGET_driver_populations=60( |$)' "$U/run-unattended-gates.sh"` each read 1. `python tools/run-gates/pass_legs.py --check` exits 0.
  Red when: a row is missing, a guard drops one of the four files, so the leg is skipped on a diff
  that touches it, the runner row lands without its budget, which `run_one` fails as
  `declares no ceiling`, or a `pass_leg` field was typed onto the new row.
  fixture: observed 2026-11-17 on node `a`: the probe exits 1 on `rows` over the tree at
  `24bb54d7f`, prints `ok` over a scratch copy of both manifests with §4's two rows added, and exits
  1 on `kit guard` once one guard entry is cut from that copy.
- **AC9** — When `grep -n "suite's contiguous\|source-level arm greps"` runs over
  `tools/unattended/unattended.sh`, it prints nothing, and
  `grep -c 'check-driver-populations.sh' tools/unattended/unattended.sh` reads at least 1.
  Red when: an init-block comment still names the suite as its reader.
- **AC10** — When `time bash "$C"` runs over an unedited copy on node `a`, real time is under
  10 s (PINNED).
  Red when: a process is started per member, which measured 6.9 s to 15.4 s.
  figure: 10 s is PINNED, set 2026-11-17 against that measurement.
- **AC11** — When `grep -E '^FLOOR_(ASSERTIONS|SHARD_1|SHARD_2)='` runs over `"$TRACKED_SUITE"`,
  it prints four lines. The first is the shadowed `FLOOR_ASSERTIONS=675  # SHADOWED ...` line,
  unchanged, because a later assignment overrides it and nothing reads its figure
  (`tools/unattended/unattended.test.sh@2e5efad1:19741`). The next three are the effective pins,
  each lowered by its §4 count, 3351, 700 and 211 at `d80ddc1d6`, and each new figure has a
  `LOWERED` comment line naming TOOL-aHoistedArms-1 above it.
  Red when: a floor keeps its old figure, so the suite's executed count falls below
  `FLOOR_SHARD_1`'s counted pin and reds at the close.
  figure: PINNED at `d80ddc1d6`, 2026-11-17; the builder's re-derivation in §4 "The suite edits"
  replaces it when a population has moved.
- **AC12** — When `grep -P '^tools/unattended/unattended\.test\.sh\tprintf-subst\t'` runs over
  `memory/project/spawn-idiom-sites.txt`, the row's count reads 22, and
  `grep -cE '\$\((printf|basename|dirname|cat|date) '` over each of the two new files reads 0.
  Red when: the row still reads 23 after its site is deleted, or a new file carries a spawn site
  with no row, either of which the `shell hygiene (a fork spent on builtin work)` leg reds.
  figure: 22 is PINNED, measured 2026-11-17 with `scan_spawn_file` over the suite at `d80ddc1d6`
  with the deletion applied.

## 7. Gates

`harness arms (fail branches armed or pinned)` · `lexicon naming predicates` · `shell hygiene (a loop fed by a command substitution)` · `shell hygiene (a fork spent on builtin work)` · `codebase-map coverage + freshness` · `govkit selfcheck` · `core meta-check` · `kickoff-manifest ratchet` · `leg ceilings clear their evidenced maximum` · `every held leg is budgeted, every budget row resolves` · `install-prefix (shipped surface)` · `kit epoch (shipped bytes move, the version moves)` · `run-gates canary` · `run-gates gov canary` · `measure-legs selftest` · `policy fixtures` · `scratch-guard self-test` · `tier2-review self-test` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `playbook render selftest` · `recall floor` · `recall floor arms` · `kit/dogfood doc parity` · `transition-audit arms` · `straggler-guard arms` · `memory hygiene (the pass checks)` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)`

New arm: tools/unattended/check-driver-populations.test.sh · covers AC2 AC3 AC4 AC5 AC6 · each break and each refusal staged by one `sed` edit on a seeded copy, AC6 by `git show` of `78cc7c112`; RED by staging a break in the checker, a miss that leaves `status` at 0, so the arm asserting exit 1 fails · `FLOOR_ASSERTIONS`, set by the suite, and the checker's `ARMS_FLOORS` pair

The new leg, `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)`, is
on the line above since this unit landed it in the manifest at `c230dde7f`. The close runs it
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
- rev-4 · 2026-11-17 · S4 · S8 · §4 · §5 · §7 · AC5 · AC8 · AC11 · AC12 · repair unit
  TOOL-aHoistedArms-1, from its builder's divergence at `d80ddc1d6`, recorded as
  `2026-11-17-prompt-TOOL-aHoistedArms-1-3-spec-writer`: S8's by-value half names the three floors
  that read `n` and the spawn-idiom row, and §4 lowers each by a PINNED count (37, 18 and 55; 23 ->
  22) with the builder's re-derivation; the kit runner row adds `BUDGET_driver_populations=60`
  with its basis; §4 "Output" lists five probes, the `_rf_matrix=` line and the init-block opening
  added, so §5's exit-2 claim holds and AC5 carries five edits; §7 adds the spawn-idiom leg.
- rev-5 · 2026-11-17 · §4 · AC8 · AC11 · repair unit TOOL-aHoistedArms-1, from its builder's
  divergence at `24bb54d7f`, recorded as `2026-11-17-prompt-TOOL-aHoistedArms-1-4-spec-writer`:
  AC8's `grep -c` of 1 contradicted §4's guard, which puts the checker on a second line in each
  manifest. §4 now spells both guards out, and AC8 reads both rows with a parsing probe, observed
  red, green and red on a guard cut. §4's budget row takes an ESTIMATE basis (ten checker runs x
  AC10's reading x1.5, floored at 60, re-declared from the close's reading), because a pass may not
  run the suite. AC11 expects the shadowed `FLOOR_ASSERTIONS=675` line as its first, unchanged.
- rev-6 · 2026-11-17 · §4 · from record `2026-11-17-prompt-TOOL-aHoistedArms-1-5-spec-writer`: the
  budget row's `4 s` carries DERIVED on its line, the pinned-facts arm's one red. No figure,
  criterion or design change.
- rev-7 · 2026-11-17 · §7 · from record `2026-11-17-prompt-TOOL-aHoistedArms-1-6-spec-writer`: the
  leg line names `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)`,
  the leg whose guard §4's Files touched trips, and the note under it says so. The name was added,
  not restored: rev-1 (`854a330b5`) also left it off the line. No design change.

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
