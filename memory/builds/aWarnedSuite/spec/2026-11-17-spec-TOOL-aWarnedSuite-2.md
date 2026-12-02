# TOOL-aWarnedSuite-2 — every slow suite and runner carries the refusal block, and a gate derives the slow set and reds a carrier that lacks it

**Status:** CLOSED · rev-1 · 2026-11-17 · node a · Tier-2 · base a13fb796 · streams tooling · order 2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-17-build-TOOL-aWarnedSuite-2-1-acceptance-ledger.md](../build/2026-11-17-build-TOOL-aWarnedSuite-2-1-acceptance-ledger.md) | journal | — |
| [2026-11-17-build-TOOL-aWarnedSuite-2-2-acceptance-ledger.md](../build/2026-11-17-build-TOOL-aWarnedSuite-2-2-acceptance-ledger.md) | journal | — |
| [2026-11-17-build-TOOL-aWarnedSuite-2-deviation-21.md](../build/2026-11-17-build-TOOL-aWarnedSuite-2-deviation-21.md) | deviation | — |
| [2026-11-17-build-TOOL-aWarnedSuite-2-red-fix-5.md](../build/2026-11-17-build-TOOL-aWarnedSuite-2-red-fix-5.md) | red-fix | — |
| [2026-11-17-build-TOOL-aWarnedSuite-2-red-fix-6.md](../build/2026-11-17-build-TOOL-aWarnedSuite-2-red-fix-6.md) | red-fix | — |
| [2026-11-17-build-TOOL-aWarnedSuite-2-red-fix-7.md](../build/2026-11-17-build-TOOL-aWarnedSuite-2-red-fix-7.md) | red-fix | — |
| [2026-12-02-build-TOOL-aWarnedSuite-2-override-1.md](../build/2026-12-02-build-TOOL-aWarnedSuite-2-override-1.md) | override | — |
| [2026-11-17-prompt-TOOL-aWarnedSuite-1-brief.md](../prompts/2026-11-17-prompt-TOOL-aWarnedSuite-1-brief.md) | research | TOOL-aWarnedSuite-1 TOOL-aWarnedSuite-3 |
| [2026-11-17-prompt-TOOL-aWarnedSuite-2-fix-brief.md](../prompts/2026-11-17-prompt-TOOL-aWarnedSuite-2-fix-brief.md) | research | — |
| [2026-11-17-review-TOOL-aWarnedSuite-1-3-closing-diff-round1.md](../reviews/2026-11-17-review-TOOL-aWarnedSuite-1-3-closing-diff-round1.md) | diff-review | TOOL-aWarnedSuite-1 TOOL-aWarnedSuite-3 |

<!-- /gen:spec-records -->

## 1. Goal

TOOL-aWarnedSuite-1 builds the owner's grant and one canonical refusal block, `check_suite_grant`, and
puts it in no suite. This unit puts it at every place a slow suite starts: inside each suite of the
derived slow set, and in each runner that launches one, which then reports a refused suite as
skipped, never green and never red. A new bar leg derives the slow set from the manifest and the
declared self-test population and reds a slow suite that does not carry the block. The driver suite
`tools/unattended/unattended.test.sh` is in no manifest, so the derivation reaches it through the
declaration (the build README, "The problem this build exists to solve").

## 2. Scope (IN)

- **S1** — The slow set is derived in one place, the new checker `tools/check-slow-suites.py`, by
  the rule in §4 "The slow set". It is never typed. Observed by AC1.
- **S2** — Each of the 43 shell scripts of the slow set carries the canonical block inline between
  its marker lines, then the call line and `unset CLAUDECODE` before any other work. Observed by
  AC1, AC2 and AC5.
- **S3** — A Python twin of the block, `check_suite_grant` in a new canonical
  `tools/lib/suite_grant.py`, between the marker lines `# >>> suite_grant_py` and
  `# <<< suite_grant_py`. It keeps every rule of TOOL-aWarnedSuite-1's block that a Python process
  can keep (§4 "The Python twin"). Under F1. Observed by AC6 and AC7.
- **S4** — Each of the 13 Python scripts of the slow set carries the twin inline. Eight call it at
  their entry. Five call it inside the branch that runs the suite, so their other modes are
  untouched. Under F1. Observed by AC1, AC2, AC5 and AC13.
- **S5** — An admitted launch clears `CLAUDECODE` for everything it starts, at a suite's call site
  and in a runner after its pre-check. A suite the owner granted therefore runs the suites it nests,
  in a fixture repository too. Observed by AC8.
- **S6** — The self-test runner checks every row whose script carries the block before it runs
  anything, in every executing mode. It prints the block's lines for a refused row, runs no side of
  that row, and exits 77 when a row was refused and none was red. Under `--attribute` its last
  token is `verdict skipped`. Observed by AC9.
- **S7** — The merge-bar runner, under a non-empty `GATE_SELFTESTS`, checks every held leg whose
  script carries the block in its hold pass. A refused leg prints a `GATE skip` line whose tail
  reads `skipped — owner opt-in absent`, and a leg exiting 77 reads the same way. A run with any such
  leg and no red exits 77, so no green record is written for a held tier that did not run. Observed
  by AC10.
- **S8** — The unattended kit's on-demand runner reads exit 77, from its kit gate and from the
  delegated self-test runner, as a `skipped` line and an `unattended gates SKIPPED` verdict with exit
  77. Observed by AC11.
- **S9** — The held-tier WSL runner checks every held leg whose script carries the block before any
  mirror, clone or half. A refused leg refuses the whole run with exit 77. Its `--leg`, `--half` and
  `--setup` modes are untouched. Observed by AC12.
- **S10** — The checker's four arms: forward (a slow script carries its language's block and a call
  outside it), reverse (every carrier is a slow script, a declared runner or a canonical), runners,
  and refusal (an unreadable input exits 2). Observed by AC1, AC2, AC3 and AC4.
- **S11** — The checker is a bar leg in `tools/gate-legs.json` with its own ceiling. Every row
  `tools/run-gates/owed_rows.py` names for a new leg and a new gov-only file is added. Observed by
  AC14.
- **S12** — The parity table of `tools/lib/resolve-python.test.sh` gains the `check_suite_grant` and
  `suite_grant_py` rows, which TOOL-aWarnedSuite-1 handed off, and one part holding the two
  canonicals to one answer. The arms are written and checked with `bash -n`, owed to the owner's
  opted-in run. Observed by AC5 and AC15.
- **S13** — The self-test runner's suite and the merge-bar runner's canary each gain the arm declared
  under §7, written and checked with `bash -n`, owed to the owner's opted-in run. Observed by AC15.
- **S14** — `help/slow-suites.md` gains a section on reading each runner's skipped line, exit 77,
  the pass-down rule and the Python twin. Observed by AC16.
- **S15** — The codebase map's symbols index is regenerated for the new functions. NOT OBSERVED —
  a generated-file refresh that its own leg grades at the close, with nothing for a criterion of
  this unit to add.

## 3. Non-goals (OUT)

- No change to the canonical shell block, the grant file, the phrase or the hook. Those are
  TOOL-aWarnedSuite-1's, and this unit consumes them as that spec's §4 states them.
- No edit to any instruction carrier. The kit READMEs, the kit descriptors and the guides are
  TOOL-aWarnedSuite-3's. This unit edits code, usage text and the help page section in S14.
- No edit to the Definition of Done comments at the head of `tools/run-gates/run-selftests.sh` and
  `tools/unattended/run-unattended-gates.sh`, which tell a person to paste a suite verdict. They are
  instruction text, and TOOL-aWarnedSuite-3 rev-1 does not list them either. This unit leaves them
  as they stand, and the gap goes to the build's cross-read rather than into this unit's mechanism.
- No change to what the plain bar runs. Every pre-check here runs only when `CLAUDECODE` is set, and
  the merge-bar runner's only under a non-empty `GATE_SELFTESTS`. With `CLAUDECODE` unset nothing
  here forks, reads or prints anything new.
- No run of any real slow suite, the merge bar or a self-test suite by this pass. Every behaviour
  probe runs a fixture suite in a fixture repository (§6).
- No faster suite and no change to any budget, ceiling or shard.
- No containment. The block stops forgetting, not evasion (§4 "What escapes it").
- No kit version bump. The build bumps kit versions once, after its last move, as the landing's
  `mint: kit versions` commit did for TOOL-aPiecewiseGrade-6 (`d4888c6a4`).
- No tracked fixture suite. Each probe builds its fixture from the canonical at run time, so the
  checker's reverse arm needs no fixture exemption.

### Edges

- **consumes-from** `TOOL-aWarnedSuite-1` — the canonical `tools/lib/suite-grant.sh` and its function `check_suite_grant <suite name> <what it covers>`, the grant file and its live-line rule, the two refusal lines, exit 77, the `UserPromptSubmit` hook that mints a grant, and `help/slow-suites.md`; without them there is no block to carry, no grant to admit a run, and no page to extend
- **hands-off** `TOOL-aWarnedSuite-3` — the derived slow set and the runners' `skipped` line, which the words "slow suite" in every carrier that unit rewords refer to

## 4. Design

### What the code does today

Read at `652064ca9`, whose tools tree equals base `a13fb796` for every file cited below. The blobs
cited are the same at both.

- The merge-bar runner holds a leg whose `subject` is `kit` or whose `chunk` is `selftests` unless
  `GATE_SELFTESTS` is non-empty (`tools/run-gates/run-gates.sh@55bfad7a:3276` to `:3278`). Its
  report pass prints `GATE held` for it, and `GATE skip` for a guard skip
  (`tools/run-gates/run-gates.sh#report_one`). Any other non-zero exit is `fail`
  (`tools/run-gates/run-gates.sh@55bfad7a:4100`).
- A guard skip counts in `skips`, and the full-green stamp is written only when `skips` is 0
  (`tools/run-gates/run-gates.sh@55bfad7a:5766`). A run that executed nothing over a held-only
  manifest refuses (`tools/run-gates/run-gates.sh@55bfad7a:5539`).
- The push hook and the unattended driver each write `gate-bar-green` only on the bar's exit 0, and
  each records its `selftests` field from the caller's `GATE_SELFTESTS`, not from what ran
  (`.githooks/pre-push@71f1b13c:2431` and `:2443`; `tools/unattended/unattended.sh@1699fab0:11408`
  and `:11425`). A bar that skipped held legs under `GATE_SELFTESTS=1` and exited 0 would therefore
  record a whole held tier.
- The one grammar for a `GATE` line is `VERDICT` in `tools/run-gates/profile_bar.py`
  (`tools/run-gates/profile_bar.py@39b313f7:73`), a closed set holding `skip`. `held_halves.py`
  imports it.
- The self-test runner reads its population from `tools/run-gates/selftest-budgets.txt` and the
  manifest through the inline program `read_population`
  (`tools/run-gates/run-selftests.sh@fa74eed8:662`). Every executing mode reads the rows from one
  file after the liveness refusal (`tools/run-gates/run-selftests.sh@fa74eed8:1166`), and
  `--attribute` joins R's rows to L's by name and runs R's own copy of each L row.
- The declaration is asserted against the held legs in both directions by `--check`, the bar leg
  `every held leg is budgeted, every budget row resolves`. It holds 108 rows: the 80 held legs and 28 <!-- PINNED -->
  rows with their own argv, all under `tools/unattended/`. `--list` prints each row's name, budget
  and resolved argv (`tools/run-gates/run-selftests.sh@fa74eed8:1139`), and the remote CI's
  `held-plan` job parses that output with one row pattern and a count line
  (`.github/workflows/remote-ci.yml@66d4b6a0:217`).
- The unattended kit's runner runs its kit gate through `run_one`, where any non-zero exit is `FAIL`
  (`tools/unattended/run-unattended-gates.sh@7aee59aa:537`). It delegates its self-test half to the
  self-test runner and turns any non-zero exit into `st=1`
  (`tools/unattended/run-unattended-gates.sh@7aee59aa:620` and `:623`).
- The held-tier WSL runner runs its Windows half in a `git clone --local` of the repository and its
  WSL half with `WSLENV` empty (`tools/run-gates/run-held-wsl.sh@75984c42:377` and `:333`). A block
  in the clone finds the clone's git dir and no grant. In WSL it finds no `CLAUDECODE` at all.
- `DIRECT_CHECK_BOUND = 300` has three copies: `tools/check-spec-tokens.py@7ecdf1aa:696`,
  `tools/unattended/gate-guard.js@b5010178:179`, and the suite `tools/check-spec-tokens.test.sh`.
  `tools/check-spec-tokens.py` already loads a module by path with `importlib`
  (`tools/check-spec-tokens.py@7ecdf1aa:1268`), and is a gov-only file by its registry row in
  `tools/govkit/registry.toml`.
- `tools/lib/resolve-python.test.sh` finds every copy of a row's block with `git grep` over `*.sh`,
  `*.py` and `.githooks/*`, and reds a row with no copy (`tools/lib/resolve-python.test.sh@2f5c19ea:460`).
  A stem matches by prefix, which is why the Python stem below does not begin `check_suite_grant`.
- `CLAUDECODE` has no reader anywhere under `tools/`, `skills/` or `.githooks/` today (`git grep`,
  2026-11-17), so clearing it changes no current behaviour.

### The slow set

A ROW is a line of the self-test runner's `--list` output, the declared population resolved by the
runner itself. A row is SLOW when either holds:

- its name is a manifest leg that the merge-bar runner holds, and that leg's `ceiling` is a number
  above `DIRECT_CHECK_BOUND`;
- its name is no manifest leg, and its budget is above `DIRECT_CHECK_BOUND`. Under F2.

A row's SCRIPT is the first word of its argv that carries a `/`, the rule `derive_flag_suites` uses
(`tools/check-spec-tokens.py#derive_flag_suites`). The slow set is the set of slow rows' scripts.
`DIRECT_CHECK_BOUND` is read from `tools/check-spec-tokens.py` by `importlib`, so no fourth copy
exists. The checker is gov-only, so its import of a gov-only file reaches nothing an adopter lacks.

Run over the real tree at `652064ca9` before anything was wired, this rule gives 70 slow rows over
56 scripts: 51 held legs and 19 declared rows, 43 shell scripts and 13 Python ones (PINNED,
2026-11-17; re-derived by AC1's probe). The 19 declared rows are the eight driver shards, the eight
gate-suite shards, and three suites under `tools/unattended/`.

### The carriers

Each carrier holds the canonical block byte for byte between its marker lines, then two lines at top
level, ahead of any fixture, spawn or file write:

```bash
check_suite_grant "${0##*/}" "<what it covers, one clause>"
unset CLAUDECODE
```

The Python form is the twin and its two lines:

```python
check_suite_grant(os.path.basename(sys.argv[0]), "<what it covers, one clause>")
os.environ.pop("CLAUDECODE", None)
```

| Group | Count | Where the call sits |
|---|---|---|
| Shell suites and the kit gate | 43 | top level, after `set` and before the first command that builds or spawns anything |
| Whole-file Python suites | 8 | first statement under `if __name__ == "__main__":` |
| Python modules with a suite flag | 4 | first statement of the branch that dispatches `--selftest` |
| `tools/policy/check_policy.py` | 1 | in `main`'s `--fixture` branch, after `--strict-from` is read, only when no case is named |

The four flag modules are `tools/memory-tree/corpus_ids.py`, `tools/memory-tree/gen_build_index.py`,
`tools/memory-tree/routed_commits.py` and `tools/run-gates/measure_legs.py`. Each has modes besides
its suite, and `gen_build_index.py` and `routed_commits.py` each serve a repo leg in one, so a block
at module level would refuse a bar leg. `check_policy.py --fixture
<case>` stays the scoped direct check that `tools/check-spec-tokens.py#check_bar` admits
(`tools/policy/check_policy.py#main`). The full list is the estimate below, and the checker, not
the list, is what holds it.

### S5 — pass-down

TOOL-aWarnedSuite-1 offers no inheritance channel and leaves pass-down to this unit. A grant names a
file, and the block finds the grant by walking from its own script to a `.git`. A suite that runs
others in a fixture repository, such as `foreign-prefix.gov.test.sh`, which runs every self-test at
three prefixes, would see each inner suite refuse even under the owner's grant for the outer one.

The rule: a launch that the block admitted runs everything it starts as the owner's terminal would,
by clearing `CLAUDECODE`. The owner's word for a suite is the opt-in for what that suite runs. It
writes no grant, so the brief's rule that only the hook writes a grant holds. It is no weaker than
today: `env -u CLAUDECODE` already passes the block, and TOOL-aWarnedSuite-1 lists that escape.

### S6 — the self-test runner

After the liveness refusal and before the `--sweep` block, when `CLAUDECODE` is non-empty:

1. One `git grep -l -E '^# >>> (check_suite_grant|suite_grant_py) '` over the distinct scripts of
   the population names the carriers.
2. For each distinct carrier script, `( check_suite_grant "<file name>" "<its row names>" )` runs in
   a subshell. The subshell is the one way to call a function that exits 77 without exiting the
   runner. The block's two lines print as they stand.
3. A 77 drops every row of that script from the population file before any mode reads it, and adds
   the rows to a skipped count. A 0 keeps them.
4. `unset CLAUDECODE`, so every launch that follows is an admitted one.

The summary line gains `· <k> skipped for want of the owner's opt-in` when `k` is above 0. The exit
is 1 on any red, else 77 when `k` is above 0, else 0. When every row was dropped the run prints why
and exits 77 rather than the empty-filter 2. Under `--attribute` the last token is `verdict skipped`
in that case, so `verdict clean` is never printed over a skipped row. The usage text names the token.

Because R's rows are joined to L's, a row dropped at L never runs at R. That matters: R's copy of a
suite predates its block and would run.

### S7 — the merge-bar runner

In the hold pass, after the existing hold predicate, when `GATE_SELFTESTS` and `CLAUDECODE` are both
non-empty: the same one `git grep` over the held legs' scripts, then one subshell call per distinct
carrier script, its output kept in `$WORK/<i>.optin`. A refused leg gets the rc word `optin`. After
the pass, `unset CLAUDECODE`.

`report_one` prints an `optin` leg, and a leg whose exit is 77, as
`GATE skip  <name>  (skipped — owner opt-in absent: <script>)`, then the kept phrase line indented.
Both count in `skips` and in a new count `optins`. Reusing the `skip` verb keeps `VERDICT` and every
reader of it unchanged, and counting in `skips` withholds the full-green stamp.

With `optins` above 0 and `fails` at 0, the run prints
`run-gates: <k> held leg(s) were skipped for want of the owner's opt-in, so this run is not the held tier GATE_SELFTESTS asked for`,
writes its durable verdict as `REFUSED`, and exits 77. The exit is what keeps the push hook and the
driver from writing a `gate-bar-green` whose `selftests` field reads 1. A run with a red exits 1 as
today.

### S8 — the unattended kit's runner

`run_one` reads exit 77 as `printf 'skipped %-30s %5ss  (owner opt-in absent)\n'` and sets `sk=1`,
not `st=1`. The three delegated calls read the self-test runner's 77 the same way. The pooled call's
status comes from `PIPESTATUS[0]` as today. The final line is `unattended gates RED` on any `st`,
else `unattended gates SKIPPED — <ran> ran on demand, some refused for want of the owner's opt-in`
with exit 77, else the green line. The usage text naming `verdict clean` and `verdict red` gains
`verdict skipped`. This runner carries no block: its kit gate refuses itself, and its suites run
through the self-test runner.

### S9 — the held-tier WSL runner

After `cd "$ROOT"` and before the dirty-tree refusal, in the run and paired modes, when `CLAUDECODE`
is non-empty: the held legs are read from the manifest with the runner's python, the carriers found
by the same `git grep`, and each distinct carrier checked in a subshell. Any refusal prints
`run-held-wsl: <k> held leg(s) lack the owner's opt-in, so neither half runs` and exits 77. With
every carrier admitted it clears `CLAUDECODE`, and the halves run as they do today. The check sits
before the dirty-tree refusal so a probe in a dirty fixture can see it, and so that a broken check
falls to that refusal rather than to a run.

### The checker

`tools/check-slow-suites.py`, gov-only, Python, read-only. It runs the self-test runner's `--list`
under the bash `resolve_bash` picks, loaded from `tools/lib/resolve_bash.py`. The run is the
declared population resolved by its one reader, as the CI's `held-plan` job reads it.

| Function | Does |
|---|---|
| `read_list_rows(text)` | the `--list` rows as `(name, budget, argv)`, and the count line; a row the pattern cannot parse, or a count that differs, refuses |
| `derive_slow_set(legs, rows, bound)` | the slow rows and their scripts, by the rule above |
| `scan_block_carriers(root, stems)` | one `git grep -l` for each stem's opening marker over `*.sh`, `*.py` and `.githooks/*` |
| `check_carriers(slow, carriers, runners, canonicals)` | the findings of the forward, reverse and runner arms |
| `main(argv)` | prints findings and one summary line; exit 0, 1, or 2 on a refusal |

The declared constants are `RUNNERS`, the three runners that carry the block (the merge-bar runner,
the self-test runner and the held-tier WSL runner), and `CANONICALS`, the two canonical files. Each
stem is read from its canonical's first `# >>> ` line, never typed.

- **Forward.** A `.py` slow script carries the `suite_grant_py` block and a line calling
  `check_suite_grant(` outside it. Any other slow script carries the `check_suite_grant` block and a
  line opening `check_suite_grant "${0##*/}" ` at column 0 outside it. A miss prints
  `slow-suites: <script> (<row names>) carries no opt-in block` or `... no call to check_suite_grant`.
- **Reverse.** Every carrier is a slow script, a member of `RUNNERS` or a member of `CANONICALS`.
  Otherwise it prints `slow-suites: <path> carries the opt-in block outside the slow set, so a direct
  check there would be refused`.
- **Runners.** Each member of `RUNNERS` carries the shell block.
- **Refusal.** A missing canonical, an unparsable `--list` row, a count mismatch or an empty slow
  set prints `slow-suites: REFUSING — <why>` and exits 2.

The summary is `slow-suites: <r> slow row(s) over <s> script(s) (<sh> shell, <py> Python), <n>
runner(s), bound <B>s from check-spec-tokens.py — OK` or `— <k> finding(s)`.

### The Python twin

`tools/lib/suite_grant.py` holds `check_suite_grant(name, covers)` between `suite_grant_py` markers,
in the shape `tools/lib/resolve_bash.py` uses for its block. Its imports sit inside the function so
a copy needs nothing from its host module. Its rules:

- `CLAUDECODE` empty or unset returns at the first statement.
- The session id must match TOOL-aWarnedSuite-1's shape, and the walk starts at the directory of
  `sys.argv[0]`, with that spec's linked-worktree rule.
- One `open` of the grant file. A line is live by TOOL-aWarnedSuite-1's rule, with the lifetime
  `43200` as a local.
- A refusal writes the two lines as UTF-8 bytes to `sys.stdout.buffer`, flushes, and calls
  `sys.exit(77)`. The bytes equal the shell block's, em dash and middle dot included.
- No `subprocess`, so it starts no process.

The lifetime and the line bytes are a second spelling of the shell block's. S12's twin part and AC7
hold the two to one answer.

### What escapes it

- Everything TOOL-aWarnedSuite-1 lists, which includes `env -u CLAUDECODE`.
- A launch path that is none of the carriers and none of the runners, such as an import of a suite
  module's function, or a copy of a suite with the block stripped.
- A runner nobody added to `RUNNERS`. The reverse arm reds a carrier nobody declared, but a new
  runner that carries no block is invisible.
- Under pass-down, an admitted suite's children run ungated, which the owner's grant covers by
  design.

### What the design does not check

- Placement. The checker reads that the block and a call are present. It does not read that the call
  comes before the suite's first work, or that a Python call sits in the right branch. AC13 observes
  the branch placement for the shared scripts.
- The `unset CLAUDECODE` line. A carrier without it still refuses correctly; only its nested
  launches refuse too, which is loud.
- The coverage clause. It is prose, and nothing compares it to a row name.
- A suite whose real cost has grown past the bound while its ceiling or budget has not. It is not in
  the slow set.
- Byte identity of the copies. That is the parity table's (S12), not the checker's.
- The CI held job. It runs with `CLAUDECODE` unset, so every suite runs there, by design.

### Inventory

| Identifier | Kind | Naming cell |
|---|---|---|
| `tools/check-slow-suites.py` | file, gov-only | no declared cell |
| `read_list_rows`, `derive_slow_set`, `check_carriers`, `main` | Python functions | `py.function`, lexicon `--suggest` OK |
| `scan_block_carriers` | Python function | `py.function`, the lexicon's suggestion over `find_` |
| `RUNNERS`, `CANONICALS` | Python constants | no declared cell |
| `tools/lib/suite_grant.py` | file, canonical | no declared cell |
| `suite_grant_py` | marker stem | not a code name |
| `check_suite_grant` (Python) | Python function | `py.function`, lexicon `--suggest` OK |
| `slow suites carry the opt-in block` | leg name | not a code name |
| `optin`, `optins` | rc word, shell count | no declared cell |
| `verdict skipped`, `unattended gates SKIPPED` | output tokens | not code names |

### Docs, and what the change owes beyond the code

- `help/slow-suites.md` gains "Reading a runner's skipped line": the `GATE skip` tail and exit 77,
  `verdict skipped`, `unattended gates SKIPPED`, the WSL runner's refusal, the pass-down rule, and
  that a Python suite carries the same block.
- `python tools/run-gates/owed_rows.py --base a13fb796` names every row a new leg owes: the
  `tools/govkit/subject-pins.tsv` row, a registry `[[exempt_leg]]` row, and a codebase-map dossier
  row. Each is added. A registry `[[exempt]]` row covers the new gov-only file, in the shape the
  `tools/check-spec-tokens.py` row takes. The leg's ceiling evidence is the deferred row owed_rows
  prints, written by the close's measured bar.
- The manifest row: argv `python` and the checker, `chunk` `declarations`, `subject` `repo`, no
  guard, `ceiling` 300 until the close measures it.
- `memory/guides/SESSION-KICKOFF.md` watches three paths this unit edits, so its `last-audit` stamp
  moves in the same commit.
- The symbols index is regenerated by `python tools/codebase-map/gen_map.py`.

### Rollout

The carriers land in one commit with the parity rows, so the parity table never sees a row without
copies, nor a copy without a row. With `CLAUDECODE` unset, nothing changes for the owner's terminal
or for the CI. Under an agent, every slow suite refuses from that commit on, until the owner types
the phrase.

### Files touched (estimate)

New: `tools/check-slow-suites.py`, `tools/lib/suite_grant.py`.

Runners: `tools/run-gates/run-gates.sh`, `tools/run-gates/run-selftests.sh`,
`tools/run-gates/run-held-wsl.sh`, `tools/unattended/run-unattended-gates.sh`.

Shell carriers:

- `.githooks/pre-push.runlog.test.sh`
- `.githooks/pre-push.test.sh`
- `skills/session-kickoff/manifest-check.test.sh`
- `tools/chain-packet.test.sh`
- `tools/check-agent-cap-restatement.test.sh`
- `tools/check-dead-paths.test.sh`
- `tools/check-hook-destinations.test.sh`
- `tools/check-install-prefix.test.sh`
- `tools/check-line-length.test.sh`
- `tools/check-microformats.test.sh`
- `tools/check-playbook-parity.test.sh`
- `tools/check-remote-literals.test.sh`
- `tools/check-spec-tokens.test.sh`
- `tools/check-template-size.test.sh`
- `tools/check-testsuite-counts.test.sh`
- `tools/check-wiring.test.sh`
- `tools/codebase-map/adopt-codebase-map.test.sh`
- `tools/hooks/agent-cap.test.sh`
- `tools/hooks/scratch-guard.test.sh`
- `tools/lib/lib-selftest.test.sh`
- `tools/lib/resolve-python.test.sh` (also the parity rows and the twin part)
- `tools/memory-tree/check-memory-hygiene.test.sh`
- `tools/memory-tree/check-method-carriers.test.sh`
- `tools/memory-tree/check-verdict-epoch.test.sh`
- `tools/memory-tree/merge-rows.test.sh`
- `tools/process-monitor/adopt-process-monitor.test.sh`
- `tools/push-main.test.sh`
- `tools/run-gates/adopt-run-gates.test.sh`
- `tools/run-gates/foreign-prefix.gov.test.sh`
- `tools/run-gates/profile_bar.test.sh`
- `tools/run-gates/run-gates.evidence.test.sh`
- `tools/run-gates/run-gates.runlog.test.sh`
- `tools/run-gates/run-gates.test.sh` (also the S13 arm)
- `tools/run-gates/run-gates.turnstile.test.sh`
- `tools/run-gates/run-selftests.test.sh` (also the S13 arm)
- `tools/unattended/check-brief-recorded.test.sh`
- `tools/unattended/check-playbook.test.sh`
- `tools/unattended/check-unattended.sh`
- `tools/unattended/check-unattended.test.sh`
- `tools/unattended/cross-component.test.sh`
- `tools/unattended/unattended.test.sh`
- `tools/workflows/tier2-review.test.sh`
- `tools/workflows/unattended-build.test.sh`

Python carriers:

- `.githooks/pre_push_bar_selftest.py`
- `tools/branch-reconcile/selftest.py`
- `tools/drift-audit/selftest.py`
- `tools/govkit/selftest.py`
- `tools/govkit/upgrade_walk.py`
- `tools/lexicon/selftest.py`
- `tools/memory-recall/selftest.py`
- `tools/memory-tree/corpus_ids.py`
- `tools/memory-tree/gen_build_index.py`
- `tools/memory-tree/routed_commits.py`
- `tools/policy/check_policy.py`
- `tools/run-gates/measure_legs.py`
- `tools/runlog/selftest.py`

Records and docs: `tools/gate-legs.json`, `tools/govkit/registry.toml`,
`tools/govkit/subject-pins.tsv`, `memory/map/features/run-gates.md`,
`memory/map/generated/symbols.json`, `help/slow-suites.md`, `memory/guides/SESSION-KICKOFF.md`
(its `last-audit` re-stamp).

### Alternatives rejected

- **The arm inside `run-selftests.sh --check`.** It is the seam that already joins the declaration to
  the held legs. It ships in the run-gates kit, though, and the bound lives in a gov-only file, so it
  would need a fourth copy of `DIRECT_CHECK_BOUND` or an import an adopter cannot satisfy.
- **Parsing `selftest-budgets.txt` in the checker.** That is a second reader of a format
  `read_population` owns inline in a shipped runner, the copy the charter's `[reuse]` rule refuses.
  Reading `--list` reuses the one reader, as the CI's `held-plan` job does.
- **Runners that launch and read 77 afterwards, with no pre-check.** `--attribute` would then run R's
  copy of a suite, which has no block, and the WSL halves would never see a refusal. A pre-check at
  the population is one seam ahead of every mode.
- **Membership in the runners by the bound.** That needs the bound in three shipped runners. A
  carrier's marker is the membership a runner can read, and the checker's reverse arm keeps the
  marker and the slow set equal.
- **A new `GATE skipped` verb.** `VERDICT` is a closed set read by two kits, and `skip` already means
  neither green nor red.
- **Exit 0 from the merge-bar runner with the full-green stamp withheld.** The push hook and the
  driver write `gate-bar-green` on exit 0 with `selftests` taken from the caller, so a partial held
  tier would be recorded as whole.
- **Writing a grant into a fixture repository for nested suites.** Only the hook writes a grant, and
  clearing `CLAUDECODE` reaches the same end with no write.

## 5. Production-readiness checklist

- security — no write path. The checker and every pre-check read only. A runner clears `CLAUDECODE`
  only for launches the block admitted. The model is TOOL-aWarnedSuite-1's: it stops forgetting, not
  evasion, and §4 lists what passes it.
- perf / scale — with `CLAUDECODE` unset, nothing new runs. Under an agent each runner pays one
  `git grep` and one subshell per distinct carrier script it would launch, at most 56. On this node a
  fork costs 300 to 480 ms (PINNED, the brief's figure, 2026-11-17), so a fully refused run costs up
  to about 27 s against hours of suites (DERIVED from 56 and that figure). The checker pays one
  `--list` run, measured at the close for its ceiling.
- error / empty / loading states — a refused row, leg or run is named with the phrase that admits it.
  An empty slow set, a missing canonical or a `--list` it cannot parse refuses with exit 2. A run
  whose every row was refused exits 77, never 0.
- observability — the block's two lines, each runner's skipped line, the summary counts, and the
  checker's findings.
- risks — a carrier placed after its suite's first work runs that work before refusing; reviewers
  read placement, and the checker does not (§4). A reader of the bar's exit that treats 77 as an
  unknown code reads it as not green, which is the safe side.
- testing — the probes in §6 against fixture repositories, and the arms under §7, written and checked
  with `bash -n`, owed to the owner's opted-in run.
- migration — none. A copy-installed kit receives its carriers with the next kit version.
- user docs — the S14 section of `help/slow-suites.md`.

## 6. Acceptance criteria

`$SCRATCH` is the session scratchpad. Every probe is a script there, run with `bash <probe>`, and
removed after the pass. A probe that needs a fixture repository makes it under `%TEMP%/<short name>`
with `git clone --local` of this worktree, copies the pass's working files over, and removes it at
the end. A fixture suite is built at run time from the canonical, extracted between its markers,
then its call lines, a body that writes a sentinel file and prints `BODY-RAN`. No probe launches a
real slow suite, and the runners run only over fixture populations. Three names stand for files this
unit or TOOL-aWarnedSuite-1 creates: `CHECKER` is `tools/check-slow-suites.py`, `TWIN` is
`tools/lib/suite_grant.py`, and `PAGE` is `help/slow-suites.md`.

- **AC1** — When `python "$CHECKER"` runs over the built tree, it exits 0 and prints
  one summary line ending `— OK`. The row and script counts on it equal those that
  `bash "$SCRATCH/ws2-derive.sh"` prints. That probe derives them with its own reading of
  `tools/gate-legs.json` and `tools/run-gates/selftest-budgets.txt`.
  Red when: the checker reads the manifest half alone and prints 51 rows. <!-- PINNED -->
  figure: DERIVED at observation; 70 rows over 56 scripts, 43 shell and 13 Python, at `652064ca9`.
- **AC2** — When `bash "$SCRATCH/ws2-breaks.sh"` stages three breaks one at a time, the checker
  exits 1 for each, naming the path, and exits 0 after each `git checkout --` restore. The breaks are
  the call line deleted from the driver suite under `tools/unattended/`, the twin deleted from
  the govkit suite, and the block deleted from `tools/run-gates/run-held-wsl.sh`.
  Red when: the forward arm reads only manifest rows, or only shell scripts, or the runner arm is
  absent.
- **AC3** — When the same probe copies the block and its call lines into the format-guard suite
  under `tools/hooks/`, a held leg whose ceiling is 300, the checker exits 1 with a line holding
  `outside the slow set`. A restore returns it to 0.
  Red when: the reverse arm is absent, so a block in a fast suite refuses a direct check unseen.
- **AC4** — When the probe moves `TWIN` aside, the checker exits 2 with a line
  holding `slow-suites: REFUSING`, and a restore returns it to 0.
  Red when: a missing canonical reads as no carriers, and the run reds every Python member or passes.
- **AC5** — When `bash "$SCRATCH/ws2-parity.sh"` extracts every `check_suite_grant` and
  `suite_grant_py` block with the parity table's own `blk` function and compares each to its
  canonical, it prints `sh copies 46 drifted 0` and `py copies 13 drifted 0`.
  Red when: a copy differs by one byte, or a carrier was given a hand-edited block.
  figure: PINNED for F1 and F2 resolved as recommended; 43 suites and 3 runners, 13 Python scripts.
- **AC6** — When `CLAUDECODE=1` and a valid `CLAUDE_CODE_SESSION_ID` are set with no grant, a
  fixture Python suite is launched three ways: by a wrapper script run with `bash`, through
  `bash -c`, and directly with `python`. Each prints `skipped — fxsuite.py · owner opt-in absent`
  first, leaves no sentinel and exits 77. After `node tools/hooks/scratch-guard.js` is fed a
  `UserPromptSubmit` payload whose prompt holds the phrase from the second refusal line, all three
  print `BODY-RAN` and exit 0. The probe is `bash "$SCRATCH/ws2-twin.sh"`.
  Red when: the twin returns on a missing grant file, or writes the line through a text stream that
  fails on the em dash.
- **AC7** — When the same probe writes each grant line itself and runs a shell fixture and a Python
  fixture under each, it prints one line per case with both exits, ending `twin 6 agree 6`. The cases
  are a live line naming another suite, a line under another session id, an epoch
  `$EPOCHSECONDS - 43201`, an epoch `$EPOCHSECONDS - 43199`, a live `all` line, and no file.
  Red when: the twin's lifetime or session compare differs from the shell block's.
- **AC8** — When `bash "$SCRATCH/ws2-nest.sh"` grants an outer fixture suite alone, the outer suite
  runs an inner fixture suite that sits in a second `git init` repository with no grant, and the
  inner suite prints `BODY-RAN`. With `unset CLAUDECODE` deleted from the outer copy, the inner suite
  exits 77.
  Red when: pass-down is missing, so a granted nesting suite refuses its own children.
- **AC9** — When `bash "$SCRATCH/ws2-selftests.sh"` runs the fixture clone's self-test runner with
  `--serial` over a declaration of two rows under `CLAUDECODE=1` with no grant, the output holds
  `skipped — fxslow.sh · owner opt-in absent` and an `ok` line for the plain row. The carrier's
  sentinel is absent, the summary holds `1 skipped`, and the exit is 77. The two rows are a carrier
  and a plain suite. With a grant for `fxslow.sh` both rows run and the exit is 0.
  Red when: the filter sits after the mode split and one mode runs the refused row, or the exit is 0
  over a skipped row.
- **AC10** — When `bash "$SCRATCH/ws2-bar.sh"` runs the fixture clone's merge-bar runner with
  `GATE_LEGS` naming a fixture manifest, it asks for the held tier under `CLAUDECODE=1` with no
  grant. The manifest holds three held legs: a carrier, a plain suite, and a non-carrier that exits
  77. The output then holds a `GATE skip` line with `owner opt-in absent` for the carrier and for the
  77 leg, and a `GATE ok` line for the plain suite. No `gate-full-green` file is in the clone's git
  dir, and the exit is 77. With a grant for the carrier, its line is `GATE ok`.
  Red when: an opt-in skip is counted outside `skips`, or the run exits 0 and a caller would record
  a whole held tier.
- **AC11** — When `bash "$SCRATCH/ws2-unattended.sh"` runs the fixture clone's unattended runner
  with `--checks`, under `CLAUDECODE=1` with no grant, its kit gate is a fixture carrier and its other
  four checks print and exit 0. The output holds a `skipped` line for `kit gate` and the line
  `unattended gates SKIPPED`, and the exit is 77. The same holds with `--selftests --serial` over a
  declaration of one carrier row under the fixture's `tools/unattended/`.
  Red when: `run_one` or a delegated call still turns 77 into `st=1`.
- **AC12** — When `bash "$SCRATCH/ws2-wsl.sh"` runs the fixture clone's held-tier WSL runner with no
  argument, under `CLAUDECODE=1` with no grant and one uncommitted file, the output holds
  `owner opt-in absent` and the exit is 77, with no dirty-tree line before it. With a grant of `all`
  the run reaches the dirty-tree refusal and exits 2. With `--leg` and a trivial command, it exits 0.
  Red when: the check sits after the dirty-tree refusal, or touches the `--leg` shim every pass leg
  runs behind.
- **AC13** — When `CLAUDECODE=1` is set with no grant,
  `python tools/memory-tree/gen_build_index.py --check-format` exits 0, and so does
  `python tools/policy/check_policy.py --fixture fixtures-guard-census`. Neither prints
  `owner opt-in absent`.
  Red when: a flag module's twin call sits at module level and refuses a repo leg's mode, or the
  policy kit's call refuses a named case.
  cost: one policy case, seconds (UNVERIFIED on this node).
- **AC14** — When `python tools/run-gates/owed_rows.py --base a13fb796` runs, it prints no `owed —`
  line naming the new leg or `CHECKER`. `python -c` over `tools/gate-legs.json`
  finds one row named `slow suites carry the opt-in block`, with `chunk` `declarations`, `subject`
  `repo` and a numeric `ceiling`.
  Red when: a pin, exemption or dossier row is missing, and the leg's own siblings would red at the
  close.
- **AC15** — When `bash -n tools/lib/resolve-python.test.sh`,
  `bash -n tools/run-gates/run-selftests.test.sh` and `bash -n tools/run-gates/run-gates.test.sh`
  run, each exits 0. `grep` finds `check_suite_grant|` and `suite_grant_py|` in the first file's
  parity table, and each new arm's label in its file. The canary's `FLOOR_ASSERTIONS` reads above 456.
  Red when: an arm carries a syntax error, or the floor is left where a lost arm passes unseen.
  permission: every one of the three is a slow suite; running it is the owner's opted-in act.
- **AC16** — When `grep` runs over `PAGE`, it finds `GATE skip`, `verdict skipped`,
  `unattended gates SKIPPED`, `unset CLAUDECODE` and the twin's file name.
  Red when: the section is missing and a refused runner's line has no page to read it from.

## 7. Gates

`agent-cap self-test` · `branch-reconcile selftest` · `codebase-map adopter e2e` · `codebase-map gate coverage` · `codebase-map kit selftest` · `drift-audit selftest` · `govkit acceptance matrix` · `govkit refusal join` · `govkit selftest` · `hook destinations self-test` · `lexicon naming predicates` · `lexicon selftest` · `line-length gate selftest` · `manifest-check self-test` · `measure-legs selftest` · `micro-format gate selftest` · `playbook parity selftest` · `playbook render selftest` · `policy fixtures` · `pre-push run-log line` · `process-monitor adopter selftest` · `recall floor` · `recall floor arms` · `remote literals self-test` · `review-join self-test` · `routed-commits selftest` · `run-gates canary` · `run-gates gov canary` · `run-gates run-log line` · `run-selftests self-test` · `runlog selftest` · `scratch-guard self-test` · `selftest harness self-test` · `tier2-review self-test` · `unattended-build self-test` · `verifier fan-out self-test` · `every held leg is budgeted, every budget row resolves` · `govkit selfcheck` · `shell hygiene (a fork spent on builtin work)` · `shell hygiene (a loop fed by a command substitution)` · `spec tokens (a spec's own names resolve)` · `docs` · `help page commands` · `kickoff-manifest ratchet` · `python resolver (behaviour + inline parity + idiom ban)`

The guarded legs above are the ones `python tools/check-spec-tokens.py --legs-for` names for the
estimate's paths, broad guards excluded. The unguarded ones read this change. The held suites in the
line run once, after the build, and only on the owner's typed phrase. The new leg,
`slow suites carry the opt-in block`, is not on the line because the manifest does not hold it yet.

New arm: tools/check-slow-suites.py · covers AC1 AC2 AC3 AC4 · the forward, reverse, runner and refusal arms; staged red by the call line deleted from the driver suite, the twin deleted from the govkit suite, the block deleted from the WSL runner, the block copied into the format-guard suite, and the Python canonical moved aside · none
New arm: tools/lib/resolve-python.test.sh · covers AC5 AC7 · the check_suite_grant and suite_grant_py parity rows and a part holding the two canonicals to one answer over AC7's six cases; staged red by one byte changed in one carrier's copy, and by the twin's lifetime set to 43199 · none
New arm: tools/run-gates/run-selftests.test.sh · covers AC9 · a two-row fixture declaration under CLAUDECODE=1 with no grant, the carrier row skipped and the exit 77; staged red by the filter moved after the sweep block · none
New arm: tools/run-gates/run-gates.test.sh · covers AC10 · a fixture manifest of a held carrier, a plain held leg and a 77 leg under the held tier and CLAUDECODE=1; staged red by optins left out of skips · FLOOR_ASSERTIONS raised by the arm's assertion count

The close runs the bar once, after the last unit is terminal. This spec's author ran no gate except
the spec-format check and the spec-token checker over this file.

## 8. Open questions

- **F1 — How do the 13 Python members of the slow set carry the block?** TOOL-aWarnedSuite-1 ships
  one shell block, and a Python file cannot run it.
  - (a) This unit adds the Python twin `tools/lib/suite_grant.py` as a second canonical, as the
    parity table already holds `health_log_sh` beside `health_log_py`, and every Python member
    carries it. Every member is then refused whatever launches it. Costs S3, S4, AC6, AC7 and the
    twin part of the parity arm.
  - (b) The same twin as its own unit, built after this one. Until it lands, the checker grades shell
    members only and the 13 Python members are refused only through a runner.
  - (c) No twin. The checker prints the Python members as a declared exemption on every run, and a
    direct `python` launch of one stays open, as row D4 of the gate guard leaves it outside an
    unattended run.
  - Recommendation: (a). It is the only option where the brief's "every suite in the slow set carries
    the block" holds at this unit's close, and (b) leaves a window where the gate passes a set it
    does not grade.
  RESOLVED (owner, 2026-11-17): (a) The Python twin now
- **F2 — Which declared rows that are no manifest leg are slow?** The brief's derivation names them,
  and they carry no ceiling.
  - (a) A row is slow when its budget is above `DIRECT_CHECK_BOUND`: 19 rows over 5 scripts at <!-- PINNED -->
    `652064ca9`. The same bound then sorts both halves, and a fast suite in that directory stays a
    suite an agent may run.
  - (b) Every such row is slow: 28 rows over 14 scripts. Nine suites budgeted from 60 s to 300 s <!-- PINNED -->
    gain the block as well.
  - Recommendation: (a). The budget is the one figure such a row declares. (b) would refuse suites
    the manifest half would admit at the same cost, which leaves "slow" meaning two things.
  RESOLVED (owner, 2026-11-17): (a) Budget above DIRECT_CHECK_BOUND

## 9. Revision log

- rev-1 · 2026-11-17 · initial draft, grounded at `652064ca9`, whose tools tree equals base
  `a13fb796` for every cited file, and read against TOOL-aWarnedSuite-1 rev-1.

## 10. Reuse audit

The seams this unit extends, each read in source: the merge-bar runner's hold pass and
`tools/run-gates/run-gates.sh#report_one`, the self-test runner's single population file after its
liveness refusal, `run_one` in the unattended kit's runner, and the mode dispatch of the held-tier
WSL runner. The canonical-and-inline-copy seam is TOOL-aWarnedSuite-1's block with the
`PARITY_ROWS` table of `tools/lib/resolve-python.test.sh`, and `tools/lib/resolve_bash.py` is the
precedent for a Python canonical. The slow-set derivation reuses `DIRECT_CHECK_BOUND` and the script
rule of `tools/check-spec-tokens.py#derive_flag_suites`, and the self-test runner's `--list` as the
CI's `held-plan` job does.

`python tools/codebase-map/reuse_lookup.py` ranked `derive_self_rel` as the SEAM shared by 48
installs, which is the inline-copy pattern this unit follows, and generic `leg` helpers in two
suites, which do not fit. No existing seam fits the checker itself. `run-selftests.sh --check` is the
nearest, and §4 records why it cannot hold the bound. The recall probe returned TOOL-aQuenchedHarness-4, <!-- PINNED -->
which declared the population because a manifest derivation cannot see the driver suite. That is
why the derivation reads the declaration, and TOOL-dDerivedDocket-1 named the self-test runner as
the one on-demand seam. No stale hit disagreed with source.

Probe run: `python tools/codebase-map/reuse_lookup.py "every held self-test leg carries a marker line, a gate reds the leg that lacks it"`.

Recall terms used: `python tools/memory-recall/query.py "how is the declared self-test population checked against the held manifest legs, and which runner reports a suite it did not run" --terms "held self-test population budget declaration run-selftests check both directions ondemand skipped suite opt-in"`.
