# TOOL-aLoweredFloor-12 — the runner's new key, scope and path-read logic moves to Python, and the suites fork no process for builtin work

**Status:** CLOSED · rev-1 · 2026-12-03 · node a · Tier-2 · base f2bdee7e · streams tooling · order 9

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-03-build-TOOL-aLoweredFloor-12-1-acceptance-ledger.md](../build/2026-12-03-build-TOOL-aLoweredFloor-12-1-acceptance-ledger.md) | journal | — |
| [2026-12-03-build-TOOL-aLoweredFloor-12-red-fix-6.md](../build/2026-12-03-build-TOOL-aLoweredFloor-12-red-fix-6.md) | red-fix | — |
| [2026-12-03-build-TOOL-aLoweredFloor-12-widen-2.md](../build/2026-12-03-build-TOOL-aLoweredFloor-12-widen-2.md) | widen | — |
| [2026-12-03-build-TOOL-aLoweredFloor-12-widen-3.md](../build/2026-12-03-build-TOOL-aLoweredFloor-12-widen-3.md) | widen | — |
| [2026-12-03-build-TOOL-aLoweredFloor-12-widen-4.md](../build/2026-12-03-build-TOOL-aLoweredFloor-12-widen-4.md) | widen | — |
| [2026-12-03-prompt-TOOL-aLoweredFloor-12-brief.md](../prompts/2026-12-03-prompt-TOOL-aLoweredFloor-12-brief.md) | research | — |

<!-- /gen:spec-records -->

## 1. Goal

Units 3, 6 and 7 grew `tools/run-gates/run-gates.sh` past its `portability (shell lines only shrink)`
row and two suites past their `var-pipe` rows. This unit moves the value-deciding logic those units
added into `tools/run-gates/pass_legs.py`, read inside the manifest program the runner already starts
once per bar, and rewrites the suites' new `var-pipe` sites with builtins. Every key, line, result word
and verdict record stays byte-identical.

## 2. Scope (IN)

- **S1** — `tools/run-gates/pass_legs.py` gains `derive_key_fields`, which returns three fields per
  manifest row: the scope parent, the path set and the key specs. It holds the logic of the manifest
  program's path-proof and scope-proof blocks and of the read loop's key-spec composition. Observed by
  AC1, AC2, AC3 and AC4.
- **S2** — The manifest program inside `tools/run-gates/run-gates.sh` imports and calls
  `derive_key_fields` in place of those two blocks, and appends the key specs as a fourteenth field. No
  process is added. Observed by AC1 and AC5.
- **S3** — The read loop reads the fourteenth field into `keyspecs` and loses its composition loop. It
  keeps the plain-path check of a proven set, the `paths —` lines and every other print. Observed by AC1
  and AC5.
- **S4** — The scope pass loses its chain rule, which `derive_key_fields` now applies, and its dead
  non-numeric arm. Its marker-file test and its `scope —` line stay in shell. Observed by AC1 and AC5.
- **S5** — With `pass_legs.py` absent or raising, the manifest program reads every row with empty key
  specs and no path set, which is the whole-tree key, and every `scope_of` row as `!no proof was read`
  under today's stderr line. Each suite fixture that copies the runner without `pass_legs.py` and
  grades a guarded or path-keyed key copies `pass_legs.py` as well. Observed by AC6.
- **S6** — The reason-literal check that `TOOL-aLoweredFloor-10` adds to `run_selftest` in
  `tools/run-gates/py_reads.py` also reads the source of `derive_key_fields`, so the words that moved
  out of the runner stay checked. Observed by AC7.
- **S7** — The `var-pipe` sites in `tools/run-gates/run-gates.evidence.test.sh` and
  `tools/run-gates/run-gates.test.sh` that this build added, including those of units 8 to 10, are
  rewritten with bash builtins until each suite measures at its registered count. Observed by AC8.
- **S8** — The unit's acceptance ledger records the code-line counts of the runner, both suites and
  `tools/gate-lint/fork-count.sh` before and after, by the shell-role leg's own counter. Observed by AC9.
- **S9** — `KIT_RUN_GATES_VERSION` moves, and `tools/run-gates/README.md` names `derive_key_fields`
  where it says what computes a key or a scope. Observed by AC10.

## 3. Non-goals (OUT)

- No change to which legs reuse, scope or key on paths, to any reason word, to `REUSE_SCHEMA`, or to
  any line the runner prints. The key texts do not change, so the schema does not move.
- No change to the rows of the shell files that grew by merges from main.
- No widen of any ledger row by this unit. The main loop widens the runner's, the suites' and
  `tools/gate-lint/fork-count.sh`'s `shell-role` rows afterwards through `tools/memory-tree/ratchet.py
  widen`, on the owner's approval quoted in the brief. `memory/project/spawn-idiom-sites.txt` is not
  widened.
- No move of a test arm out of shell, and no new suite arm. S6 widens one selftest check.
- No edit to `tools/run-gates/py_reads.py` beyond S6's widening of one check. Its `read_path_proofs`
  is called as today, and `PATHS_REASONS` keeps the words unit 10 gives it.
- No edit under `help/`. No help page says what computes a key or a scope: `help/pass-legs.md` states
  when a scoped leg is skipped, and that behaviour does not move.
- No second Python process. The scope pass's marker-file test stays in shell (§4, Alternatives
  rejected).
- No run of the bar or a suite by the pass that builds this unit, beyond the fixture bars of its own
  probes. Its one leg run is AC8's scanner, run alone as the brief's acceptance names it.

### Edges

- **consumes-from** `TOOL-aLoweredFloor-10` — the closed reason tuples, the `guarded` wording, the
  deletion of the `keypaths` array, and the reason-literal check in `run_selftest` that S6 widens.
  Without it, AC7 has no check to observe and the moved code carries the words of `f2bdee7e`.

## 4. Design

### What the code does today

Read at `f2bdee7e`. The runner's blob is `107fa894`, `pass_legs.py`'s `e524fe40`, `py_reads.py`'s
`4ae8e33b`.

- The manifest program is one `"$PYBIN" -c` process per bar (`tools/run-gates/run-gates.sh@107fa894:2990`).
  It imports `held_halves` from the kit dir with a fallback (`:2996`). Its comment states the house
  rule for a fixture holding the runner alone: "the whole row is hashed: the stricter reading"
  (`:2994`).
- Unit 7's path-proof block (`:3095` to `:3111`) imports `read_path_proofs` from `py_reads` when some
  row declares `reads.paths`. It writes `!guarded`, `!<reason>` or the comma-joined resolved paths per
  declaring row, and `no proof reader` when the import fails.
- Unit 6's scope-proof block (`:3118` to `:3128`) imports `read_scope_proofs` from `pass_legs` when
  some row carries `scope_of`. It writes the parent's manifest index or `!<reason>`. On any exception
  it prints `run-gates: scope — no proof was read (<text>), so every scope_of leg runs` and writes
  `!no proof was read` for every `scope_of` row.
- The rows carry these two values as fields 12 and 13 (`:3194`, `:3198`).
- Unit 3's and unit 7's read loop (`:3243` to `:3269`) checks a proven set's paths with
  `check_plain_guard` and writes `!not plain` on a miss. It prints `run-gates: paths — <leg> is keyed
  on the whole tree: <reason>` for every `!` value. It then composes `keyspecs`: the guard field, or a
  proven set's paths, with each comma turned to US (0x1f), followed by each argv word that is not empty,
  does not open `/`, and passes `[ -f ]`. An unguarded leg with no proven set gets an empty entry, which
  `build_key_text` reads as the whole-tree fingerprint (`:3842`).
- `check_plain_guard` is the dirt rule, stated once in shell for the guard pass, `build_input_keys` and
  the read loop (`:3232`).
- Unit 6's scope pass (`:4393`) skips a row whose field is empty or that has an `.rc` file. It prints
  the `scope —` line for a `!` value. For an index, it skips when the parent's own field is an index
  (the chain rule, `:4399`). Otherwise it writes `scoped` unless one of five marker files exists. Its
  `*[!0-9]*` arm matches nothing the manifest program writes.
- `pass_legs.py` ships to adopters (`tools/run-gates/kit.toml@806250ff:94`), and `py_reads.py` is
  withheld (`:147`). So the new logic, which an adopter's bar runs, lives in `pass_legs.py`.

### `derive_key_fields` (S1)

`derive_key_fields(legs, troot, resolve)` returns `(rows, scope_error)`. `rows` holds one tuple
`(scope, paths, keyspec)` per manifest row, in manifest order and by index, never by name.
`scope_error` is `None` or the text of the exception `read_scope_proofs` raised.

| Field | Value, as today's runner derives it |
|---|---|
| `scope` | `""` for a row with no `scope_of`. Otherwise `!<reason>` for an unproven pair, or the parent's manifest index for a proven one. A proven child whose parent is itself a proven child gets `""`, which is today's chain rule and leaves the scope pass silent on it. When `read_scope_proofs` raises, every `scope_of` row gets `!no proof was read`. |
| `paths` | `""` for a row declaring no `reads.paths`, or whose `reads` the class reader reads as `impure,remote`. Otherwise `!guarded`, `!<reason>` from `read_path_proofs`, `!no proof reader` when `py_reads` does not import or raises, or the comma-joined resolved paths of a proven unguarded set. |
| `keyspec` | The guard field, or else a proven `paths` field, with each comma turned to US. Then each argv word, as the row field spells it after `resolve`, that is not empty, does not open `/`, and is a regular file by `os.path.isfile` from the working directory, each joined by US. Empty when neither source is present. |

The function reads `reads` through the class rule the runner keeps (below), passed in as the
`impure,remote` verdict per row, so the rule stays in one place. `py_reads` is still imported lazily,
only when a row declares `reads.paths`. The reason words are those `TOOL-aLoweredFloor-10` closes.

### The reason-literal check (S6)

Unit 10's check collects every quoted `!` word and every `(False, "<word>")` literal in the runner's
text, and grades a literal on a line naming `scope` against `SCOPE_REASONS` and any other against
`PATHS_REASONS` (`TOOL-aLoweredFloor-10` S5). After this unit the runner keeps two of the four it
counts at `107fa894`: `!no proof was read` in the import fallback and `!not plain` in the read loop.
`!guarded` and `no proof reader` move into `derive_key_fields`. So the check also collects, by the same
two patterns, from the source of `derive_key_fields` alone, read from the `pass_legs` it already
imports. The whole module is not read, since `read_scope_proofs` carries `(False, ...)` literals on
lines that do not name `scope`. Inside `derive_key_fields`, each scope literal sits on a line naming
`scope` so the check's line rule grades it against the right tuple. An empty collection from the
function is a miss, as an empty one from the runner already is.

### The runner (S2 to S5)

- The manifest program keeps its `reads` class reader, since an empty class field would read as pure
  and reusable where the module is absent. It replaces the two blocks with one `try` that imports and
  calls `derive_key_fields`. On any exception the rows fall back as S5 states, and `scope_error` takes
  the exception's text. The `scope — no proof was read` line is then printed once, only when some row
  carries `scope_of`, from one statement in the runner.
- Fields 12 and 13 keep their bytes. Field 14, the key spec, is appended after them, for the reason
  every field since `subject` was appended.
- The read loop reads `ks_` as its fourteenth variable. When the plain-path check fails it sets the
  path value to `!not plain` and empties `ks_`, which is today's outcome. It keeps the `paths —` print,
  and the wording unit 10 gives a `guarded` row, then appends `ks_` to `keyspecs`.
- The scope pass drops the chain-rule line and the `*[!0-9]*` arm. It keeps the rest unchanged.
- `KIT_RUN_GATES_VERSION` moves by the rule the deployer's selfcheck applies to a shipped file.
  `tools/memory-tree/check-memory-hygiene.sh` is not touched. `memory/guides/SESSION-KICKOFF.md`'s
  `last-audit` is re-stamped, since the runner is a watched path.

### The fixtures (S5)

`pass_legs.py` absent is an install state, not a manifest or work-file state, and the shipped kit
always carries it. Some suite fixtures copy the runner alone and grade guarded keys, for example
`ru_repo` (`tools/run-gates/run-gates.evidence.test.sh@8d8354e2:1454`), whose unit 3 and unit 7 arms
read guarded and path keys. Each such fixture adds `pass_legs.py` to its copy. A fixture that carries a
`scope_of` row and asserts `no proof was read` keeps the runner alone. The ledger lists each fixture
changed.

### The suites' `var-pipe` sites (S7)

The suites are graded for the registry classes whatever the leg's pathspec excludes
(`tools/gate-lint/sh_hygiene.py@fadd0860:1045`). At bar `18ba2329-20261203T145601Z-w8` the brief
records 87 sites in the evidence suite against 78 registered and 167 in the canary suite against 165,
PINNED from that bar (`memory/project/spawn-idiom-sites.txt@0d8cb358:182`, `:199`). Units 8 to 10 may
add more. The builder rewrites sites this build added, found by diff against `d6688718`, using the
advice the leg prints for the class. A `grep -q` becomes a `[[ ]]` or `case` match, a `wc -l` or
`grep -c` becomes a count over a `mapfile` array, and a `tr` or `sed s///` becomes a parameter
expansion. A pattern that carries `^` or `$` keeps its per-line meaning: it is matched line by line,
never against the whole string. Each rewritten site asserts what it asserted. The builder stops at the
registered count. A rewrite that lands under it lowers the row to the measured count in the same commit,
since `shrink-only` reds a count that fell (`tools/gate-lint/sh_hygiene.py#check_registry`).

### Figures

- Before, PINNED at `f2bdee7e` by `measure_code_lines`'s rule: the runner holds 3967 code lines against
  its row of 3802, and 3894 at the build's base `d6688718`. The canary suite holds 3367 against 3254,
  the evidence suite 2788 against 2480, and `tools/gate-lint/fork-count.sh` 348 against 344
  (`memory/project/shell-role.txt@eb0ba253:113`, `:114`, `:110`, `:48`).
- After, DERIVED as an estimate from the blocks above: about 28 lines leave the manifest program and
  about 10 return. About 11 leave the read loop and 2 leave the scope pass. The runner lands near 3936,
  plus whatever units 8 to 10 add. The pass measures and records the real figure.
- The runner cannot reach 3802, nor 3894. What this build added and leaves behind is process control or
  the dirt rule: the `reads` admission of `paths`, the plain checks in `build_input_keys`, the scope
  pass's marker test, `report_one`'s `scoped` arm and the result-word lists.
- Processes per bar do not change. The bar now imports `pass_legs.py` on every run, where it imported it
  only for a manifest with a `scope_of` row. That costs one module load inside a process that already
  runs, not a spawn.

### What this does not check

- The equivalence probe covers the states of its table, not every manifest. Its two plants show it can
  see a reason word and a key word move.
- `os.path.isfile` and bash's `[ -f ]` differ on MSYS for a word naming `foo` where only `foo.exe`
  exists: bash answers true and Python false. This repository tracks no `.exe` file, read by
  `git ls-files` at `f2bdee7e`, so no argv word of `tools/gate-legs.json` meets the case. That is a
  reading, not a gate.
- The rewritten suite sites are not executed by the pass. The suites run only on the owner's typed
  opt-in, so a rewrite that changed an assertion's meaning shows there first.
- With `pass_legs.py` absent, a guarded leg is keyed on the whole tree. That is stricter than today and
  never moves a verdict, but it can cost a reuse saving in such an install.

### Inventory

| Minted | Kind | Naming cell |
|---|---|---|
| `derive_key_fields` | function of `pass_legs.py` | `py.function`, answered OK by the lexicon's `--suggest` |
| `ks_` | shell variable of the runner's read loop | none |
| the fourteenth manifest-program field | wire field | none |

### Files touched (estimate)

- `tools/run-gates/run-gates.sh`
- `tools/run-gates/pass_legs.py`
- `tools/run-gates/run-gates.test.sh`
- `tools/run-gates/run-gates.evidence.test.sh`
- `tools/run-gates/README.md`
- `memory/project/spawn-idiom-sites.txt`, only where a rewrite lands under a row
- `tools/run-gates/py_reads.py`, S6's widening of `run_selftest` alone
- `memory/guides/SESSION-KICKOFF.md`, its `last-audit` re-stamp, since the runner is a watched path

### Alternatives rejected

- **A second Python process after the reuse blocks, holding the whole scope pass.** The marker files it
  reads exist only after both reuse blocks run, so it would be a second process per bar. On node `a` a
  process costs about 251 ms (`tools/run-gates/run-gates.sh@107fa894:4412`), to save about 8 shell
  lines. The brief asks for one process per bar.
- **The home in `py_reads.py`.** It owns the path proofs, but the kit withholds it from adopters, and
  an adopter's runner needs its key specs.
- **A Python copy of `check_plain_guard`.** It would put the dirt rule in a second place, against the
  runner's "THE DIRT RULE, ONCE". The plain check of a proven set stays a shell call that costs 3 lines (DERIVED).
- **Moving the `reads` class reader.** Where the module is absent its fallback would have to be an
  empty field, which the key reads as pure and reusable. The stricter reading is `impure,remote`, and
  that needs the reader in the runner anyway.
- **An inline fallback that rebuilds today's key specs when the module is absent.** That restates the
  rule beside its home. The house rule for a runner without its siblings is the stricter reading
  (`:2994`).

## 5. Production-readiness checklist

- security: N/A — no new write path, input or surface. The function reads the manifest rows the program
  already parsed and stats the argv words the shell already tested.
- perf / scale: no process is added. One module import per bar, inside the manifest program.
- error / empty / loading states: a module that is absent, older or raising falls back to the stricter
  reading of S5. A manifest with no `scope_of` or `reads.paths` row gets empty fields, as today.
- observability: every stderr line is unchanged. The scope fallback line still names the exception.
- risks: a mismatch between the Python and shell rules for a key-spec word would change keys
  silently. AC1 and AC3 are the guard, and the MSYS `.exe` case above is the known gap.
- testing: AC1 to AC6 are fixture probes of the unit's own code, and AC7 is a direct selftest run.
  AC8 runs one leg's scanner alone, and AC9 and AC10 are readings.
- migration: N/A — the wire field is appended, and runner and module ship in one kit version.
- user docs: `tools/run-gates/README.md`, by S9. No help page describes the moved logic.

## 6. Acceptance criteria

The probes run in fixture repositories under the system temp directory, made by `git init`. `$P` is
the unit's parent commit. The equivalence fixture `$E` holds two kits in one committed tree: the
runner kit of `$P` under `a/run-gates/` and the unit's kit under `b/run-gates/`, each beside a copy of
the lib dir the runner sources. It is cloned twice, to `$EA` and `$EB`. Each runner runs in its own
clone with the same command and environment, `GATE_LEGS` naming one manifest file outside both clones,
`GATE_TURNSTILE=0`, `GATE_JOBS=2` and the sample at 0 unless a state draws. A bar's compared output
is: its stdout `GATE ` lines, its stderr `run-gates: paths — ` and `run-gates: scope — ` lines, each
leg's key from the run's ledger row, and its verdict record's keys. The run id, every duration and every
clock reading are masked to fixed tokens.

The manifest holds these rows:

| Row | Declares | Exercises |
|---|---|---|
| `ga` | guard `ga/`, argv `bash fx/a.sh fx/absent.txt /abs/word` | a file word outside the guard, an absent word, an absolute word |
| `gx` | guard `gb/`, argv `bash fx/x#y.sh`, a tracked file | a non-plain file word, the dash key |
| `u` | argv `bash fx/u.sh`, no guard | the whole-tree key |
| `pp` | argv `python fx/pp.py`, `reads.paths` `["gp/"]` | a proven set, then each reason word |
| `pg` | guard `gc/`, `reads.paths` `["gp/"]` | `guarded` and its wording |
| `big`, `kid` | `kid` `scope_of` `big` | a proven pair |
| `kid2` | `scope_of` `kid` | the chain rule |
| `orph` | `scope_of` `nobody` | `no parent row` |

The states run in order on both clones: a cold bar; `GATE_REUSE=1` after a commit outside every guard;
`GATE_REUSE=1` after a commit to `fx/a.sh`; `GATE_REUSE=1` drawing `kid` by the sample; the path
record emptied; `fx/pp.py` edited; and `py_reads.py` removed from both kits. Unit 10's state for
`not plain` is added as that unit's arm builds it. `pp` and `kid` are proven by the kit's own
`--prove-paths` and `--scope-prove` verbs, and both kits carry byte-identical records.

- **AC1** — When the equivalence probe, whose script text the acceptance ledger keeps, runs over every
  state of the table, it prints one `same` line per state and `equivalence: 0 differing states`.
  Red when: a key, a `GATE` line, a reason line or a verdict key differs between the two kits in some
  state.
  cost: about 16 fixture bars of a few seconds each, DERIVED from 8 states on 2 kits.
- **AC2** — When `derive_key_fields` in the clone `$EB`'s kit is changed to spell `no proof reader` as
  `no proof readr`, and the probe runs again, it names the `py_reads.py`-removed state as differing, on
  the `paths — pp` line.
  Red when: the probe stays at 0 differing states, so it cannot see a reason word move.
- **AC3** — When `derive_key_fields` in `$EB`'s kit is changed to leave out the argv file words, and the
  probe runs again, it names the cold state as differing on the key of `ga`, and the state that commits
  to the script of `ga` on its `GATE reuse` line.
  Red when: the probe stays at 0 differing states, so it cannot see a key word move.
- **AC4** — When `derive_key_fields` is called from `$E` over its manifest with the resolver the runner
  inlines, it returns the guard and the script of `ga`, joined by US, as the key spec of `ga`, with no
  absent or absolute word. It returns an empty key spec for `u`, `""` as the scope of `kid2`, and
  `!no parent row` as the scope of `orph`.
  Red when: the absent or absolute word enters the key spec, or the chain child carries an index.
- **AC5** — When `grep -cE 'from (py_reads|pass_legs) import read_(path|scope)_proofs' tools/run-gates/run-gates.sh`
  runs, it prints 0. When `grep -c '_ks_w' tools/run-gates/run-gates.sh` runs, it prints 0. When
  `grep -c 'derive_key_fields' tools/run-gates/run-gates.sh` runs, it prints at least 1. When
  `grep -c '"\$PYBIN"' tools/run-gates/run-gates.sh` runs, it prints the count the runner at `$P`
  prints.
  Red when: the moved logic still sits in the runner, or the runner starts another Python.
  figure: the `$PYBIN` count is DERIVED from the runner at `$P`.
- **AC6** — When a fixture bar runs with `pass_legs.py` removed from `$EB`'s kit, it exits with the
  verdict the full kit's bar returns. It prints `run-gates: scope — no proof was read` once, `kid` and
  `kid2` execute, and `ga` is not reused after a commit outside `ga/`.
  Red when: a missing module reads as an empty scope field or as a guard-only key.
- **AC7** — When `python tools/run-gates/py_reads.py --selftest` runs in the worktree, it exits 0. When
  it runs in a scratch copy of the kit whose `derive_key_fields` carries the reason `no proof readr`,
  it exits 1 naming `no proof readr`.
  Red when: the check reads only the runner, so a word that moved to `pass_legs.py` drifts unseen.
- **AC8** — When
  `python tools/gate-lint/sh_hygiene.py --spawn-idioms memory/project/spawn-idiom-sites.txt . ":!*.test.sh" ":!memory/"`
  runs at the unit's commit, no output line names the evidence suite or the canary suite beside
  `var-pipe` as a drift or an undeclared site. `git diff $P -- memory/project/spawn-idiom-sites.txt`
  shows no count raised.
  Red when: either suite measures above its row, or the registry was widened.
- **AC9** — When the acceptance ledger is read, it carries the
  `python tools/gate-lint/sh_hygiene.py --shell-role --measure . <paths>` output at `$P` and at the
  unit's commit, for the runner, both suites and the fork counter, each against its row.
  Red when: a count is missing or is not the counter's own output.
  figure: every count is DERIVED by the counter at observation time.
- **AC10** — When `git diff $P -- tools/run-gates/run-gates.sh | grep -c '^+KIT_RUN_GATES_VERSION='`
  runs, it prints 1. When `grep -c 'derive_key_fields' tools/run-gates/README.md` runs, it prints at
  least 1.
  Red when: the version or the README stays as it was.

## 7. Gates

`run-gates evidence` · `run-gates canary` · `run-gates gov canary` · `portability (shell lines only shrink)` · `shell hygiene (a fork spent on builtin work)` · `recall floor` · `recall floor arms` · `lexicon naming predicates` · `spec tokens (the pass's own spec)` · `memory hygiene (the pass checks)`

New arm: tools/run-gates/py_reads.py · covers AC7 · run_selftest's reason-literal check, widened to the source of derive_key_fields, staged RED by planting the reason no proof readr there · none

The pass verifies with AC1 to AC10 and runs no bar beyond the fixture bars of its own probes. The
`portability (shell lines only shrink)` leg stays red on the runner, the suites and
`tools/gate-lint/fork-count.sh` until the main loop widens their rows on the owner's approval. The
slow suites are left owed by the owner, and they are the first run of the rewritten sites and of the
fixtures that now copy `pass_legs.py`. The widened selftest check is fast and is observed RED by its
direct `--selftest` run at the close.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-03 · initial draft from brief `2026-12-03-prompt-TOOL-aLoweredFloor-12-brief`.
  Grounded at `f2bdee7e`.

## 10. Reuse audit

The seam is `tools/run-gates/pass_legs.py#read_scope_proofs`, in the module the kit ships and the
manifest program already imports with a fallback. `derive_key_fields` sits beside it and calls it and
`tools/run-gates/py_reads.py#read_path_proofs` as the runner calls them today. The runner keeps its one
manifest-program process (`tools/run-gates/run-gates.sh@107fa894:2990`). `tools/codebase-map/reuse_lookup.py`
"compute each leg's key paths and scope parent in python once per bar for the runner" returned
name-stem matches only, such as `key`, `legs`, `derive_key` and `parse_key`, none a key-spec or
scope-field reader. Where recall and source disagree: the brief names "the lineage key" among the
growth, and unit 3's lineage change was a deletion of the manifest term (`:4347`), so there is no
lineage logic to move. Recall's nearest record, `TOOL-aHonedLegs-10`, says `ratchet.py widen` once
wrote a `shell-role` value below the leg's measure. The main loop's widen after this unit should be
read against S8's ledger counts for that reason.

Recall terms used: `python tools/memory-recall/query.py "move shell runner logic into a python module so the shell file's code lines shrink" --terms "shell-role shrink-only code lines runner manifest program pass_legs py_reads keyspecs widen ratchet var-pipe"`
