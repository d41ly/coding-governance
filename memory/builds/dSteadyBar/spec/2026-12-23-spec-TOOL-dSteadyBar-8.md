# TOOL-dSteadyBar-8 — the resolver suite's six reds: five are mended where the tree broke its rules, one where a runner's short path broke the fixture

**Status:** CLOSED · rev-2 · 2026-12-23 · node d · Tier-2 · base e0f261ed · streams tooling · order 8 · closes TOOL-aLevelledCopy-15

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dSteadyBar-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dSteadyBar-1-agent-ledger.md) | log | TOOL-dSteadyBar-1 TOOL-dSteadyBar-2 TOOL-dSteadyBar-3 TOOL-dSteadyBar-4 TOOL-dSteadyBar-5 TOOL-dSteadyBar-6 TOOL-dSteadyBar-7 TOOL-dSteadyBar-9 TOOL-dSteadyBar-10 TOOL-dSteadyBar-11 TOOL-dSteadyBar-12 |
| [2026-12-23-build-TOOL-dSteadyBar-8-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dSteadyBar-8-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-dSteadyBar-8-deviation-12.md](../build/2026-12-23-build-TOOL-dSteadyBar-8-deviation-12.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyBar-8-deviation-13.md](../build/2026-12-23-build-TOOL-dSteadyBar-8-deviation-13.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyBar-8-deviation-14.md](../build/2026-12-23-build-TOOL-dSteadyBar-8-deviation-14.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyBar-8-deviation-15.md](../build/2026-12-23-build-TOOL-dSteadyBar-8-deviation-15.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyBar-8-red-fix-2.md](../build/2026-12-23-build-TOOL-dSteadyBar-8-red-fix-2.md) | red-fix | — |
| [2026-12-23-build-TOOL-dSteadyBar-8-widen-4.md](../build/2026-12-23-build-TOOL-dSteadyBar-8-widen-4.md) | widen | — |
| [2026-12-24-build-TOOL-dSteadyBar-1-reuse-scout.md](../build/2026-12-24-build-TOOL-dSteadyBar-1-reuse-scout.md) | research | TOOL-dSteadyBar-1 TOOL-dSteadyBar-2 TOOL-dSteadyBar-3 TOOL-dSteadyBar-4 TOOL-dSteadyBar-5 TOOL-dSteadyBar-6 TOOL-dSteadyBar-7 TOOL-dSteadyBar-9 TOOL-dSteadyBar-10 TOOL-dSteadyBar-11 TOOL-dSteadyBar-12 |
| [2026-12-23-prompt-TOOL-dSteadyBar-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dSteadyBar-1-brief.md) | research | TOOL-dSteadyBar-1 TOOL-dSteadyBar-2 TOOL-dSteadyBar-3 TOOL-dSteadyBar-4 TOOL-dSteadyBar-5 TOOL-dSteadyBar-6 TOOL-dSteadyBar-7 TOOL-dSteadyBar-9 TOOL-dSteadyBar-10 TOOL-dSteadyBar-11 |
| [2026-12-23-prompt-TOOL-dSteadyBar-8-2-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dSteadyBar-8-2-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dSteadyBar-8-3-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dSteadyBar-8-3-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dSteadyBar-8-fold.md](../prompts/2026-12-23-prompt-TOOL-dSteadyBar-8-fold.md) | research | — |
| [2026-12-24-review-TOOL-dSteadyBar-1-closing-diff-round1.md](../reviews/2026-12-24-review-TOOL-dSteadyBar-1-closing-diff-round1.md) | diff-review | TOOL-dSteadyBar-1 TOOL-dSteadyBar-2 TOOL-dSteadyBar-3 TOOL-dSteadyBar-4 TOOL-dSteadyBar-5 TOOL-dSteadyBar-6 TOOL-dSteadyBar-7 TOOL-dSteadyBar-9 TOOL-dSteadyBar-10 TOOL-dSteadyBar-11 |

<!-- /gen:spec-records -->

## 1. Goal

`tools/lib/resolve-python.test.sh` is red on the daily held job in six classes. Four report real breaks of
rules the suite holds over the tree: an entry point with no wrong-shell refusal, a governance push that
skips the change feed, an unresolved python launcher, and a `{prefix}` token resolved by hand. One is the
suite reading a name the compiler makes as a missing import. One is the hosted runner's short temp path.
This unit mends each at its source, so the suite's rules hold again.

## 2. Scope (IN)

- **S1** — The free-name read admits the names the compiler itself makes, derived from a one-line probe module
  at every run. Observed by AC1.
- **S2** — Every entry point the coverage scan names calls `refuse_wrong_shell || exit 2` before it resolves
  python: `.githooks/commit-msg`, `.githooks/prepare-commit-msg`, `.githooks/pre-rebase`,
  `skills/session-kickoff/card-store.fixture.sh`, `tools/runtime/driver.sh` and
  `tools/unattended/resume-tick.sh`. Observed by AC2 and AC3.
- **S3** — `tools/lib/history-store.sh`, a library that is only ever sourced, joins the named exclusions of
  `tools/lib/refuse-wrong-shell.sh` with its reason. Observed by AC2.
- **S4** — The unused `refuse_wrong_shell` block and its call are deleted from `tools/workflows/check-review-join.sh`,
  which has resolved no python since TOOL-dBoundRoles-25. Observed by AC2.
  **Readers:**
  by name: `tools/lib/resolve-python.test.sh` counts the block's carriers, and `tools/lib/refuse-wrong-shell.sh`
  reads the same set under `--coverage`.
  by value: `NO VALUE READERS`, because no program reads that script's wrong-shell exit apart from any other
  exit 2.
- **S5** — The lander's candidate push carries an empty-expected lease and, on success, records the write in the
  change feed. Observed by AC4 and AC5.
- **S6** — The two bare launchers use the python their suite already resolved. The ten launcher strings that
  are data for a checker carry the ban's own marker with a reason. Observed by AC6.
- **S7** — The sixteen hand-written `{prefix}` resolutions in `tools/` go through the marked
  `resolve_prefix_token`, and the ban's population leaves out the memory tree. Observed by AC7 and AC8.
- **S8** — `resolve_prefix` is deleted from `tools/memory-tree/record_kinds.py`; its two callers use
  `coverage_join.resolve_prefix_token`. Observed by AC7.
  **Readers:**
  by name: `tools/memory-tree/record_kinds.py` alone, at its two calls.
  by value: `tools/memory-tree/record_kinds.py` joins the result onto the root, where an empty path and `.` name
  the same directory.
- **S9** — The suite spells its scratch directory in the long form once, where it makes it. Observed by AC9.
- **S10** — The nine shell files that grow keep their `shell-role` rows through one widen record. The two that shrink,
  `tools/workflows/check-review-join.sh` and `.githooks/commit-msg`, have their rows lowered. Observed by AC10.
- **S11** — The suite is green on the daily held job at the default branch's tip, which is the ask's accept
  line. NOT OBSERVED by this unit: the job runs on the default branch after the owner's landing.

## 3. Non-goals (OUT)

- Moving any rule of the suite. The four bans and the parity table grade as before, bar S7's population.
- The record door on the candidate ref. The candidate carries a commit, not a record.
- `legacy_ledger.py seed --home` given an absolute home spelled in the short form. It refuses, names the
  path and writes nothing, which is safe. No caller but this suite's fixture spells one.
- The other lines of `.githooks/pre-push.test.sh` and `tools/unattended/unattended.test.sh`. Each moves by one line.
- A sync tool for inline blocks. The parity table grades them, and three new copies need no tool.
- A kit version bump. Versions are minted at landing.
- Any whole-suite run without the owner's typed opt-in.

### Edges

none

## 4. Design

### What is red, and why

The logged run is 51049694464 at `dcfa9270`. Every class but the last was reproduced on node d on 2026-12-23
by running the suite's own scan outside the suite, over the current tree.

| Class | What the scan prints at the base | Whose |
|---|---|---|
| free names | `__conditional_annotations__`, four hosts | the suite's read |
| wrong-shell coverage | 13 `BREAK` lines over seven files, and one carrier outside the population | the tree |
| change-feed census | the candidate push in `tools/push-main.sh#check_landing_verdict`, repeated in five planted cases | the tree |
| launcher ban | 12 PINNED: two launches and ten strings | the tree |
| `{prefix}` ban | 18 PINNED: sixteen in `tools/`, two in build records | the tree, and the population |
| part 2j, arms 57 AC10 and 62 AC18, and 2o fresh adopt AC1 | the fixture root under two spellings | the runner |

All counts are PINNED, measured on 2026-12-23 at the base.

### S1, the compiler's own names

At the declared floor, a module holding an annotated assignment at its top level refers to
`__conditional_annotations__`, which the compiler makes. It is no builtin and no binding, so the read reports it
for the hosts of `journal_grammar_py` and `redaction_py`. The read learns such names from the running compiler:

```python
_t = symtable.symtable("_x: _y = 0\n", "probe", "exec")
IMPLICIT = derive_free_names(_t, _t) - read_bindings(_t) - {"_y"}
```

`IMPLICIT` joins the starting `have` set. The probe on node d prints nothing for the four hosts with it, and four
lines without it.

### S2 to S4, the wrong-shell refusal

| File | Change |
|---|---|
| `.githooks/commit-msg` | `load_python` calls `refuse_wrong_shell \|\| exit 2`; its return code 2, the `case` arm that read it and the header word for it go |
| `.githooks/prepare-commit-msg` | sources `refuse-wrong-shell.sh` beside the resolver, then calls; its header's "it never refuses" gains the one exception |
| `.githooks/pre-rebase` | sources the same file in the refusal-journal branch, then calls, before the resolver line |
| `skills/session-kickoff/card-store.fixture.sh` | carries the inline block, then calls, before the engine's resolver is read |
| `tools/runtime/driver.sh`, `tools/unattended/resume-tick.sh` | carry the inline block after the `resolve_python` block, then call |
| `tools/lib/refuse-wrong-shell.sh` | a fourth `_rws_excl` row for `${_rws_lib}history-store.sh` |
| `tools/workflows/check-review-join.sh` | the block and its call go |

Two hook arms behave differently in a wrong shell. `commit-msg` calls `load_python` at four sites. Three start a
grading arm, and only one of those read code 2; at the other two a wrong shell looked like a missing launcher and
let the commit through. The fourth is the refusal journal's, in `.githooks/commit-msg`'s `write_refusal_exit`.
`load_python` now exits 2 itself, so all four stop. At the fourth the commit is refused either way, and the refusal
then ends with status 2 instead of the refusing check's own.
`pre-rebase` is already refusing when it reaches the call, so exit 2 refuses as exit 1 does. Both hooks find
`refuse-wrong-shell.sh` in the directory the resolver came from, which ships both files.

### S5, the candidate push

`tools/push-main.sh#check_landing_verdict` pushes the candidate ref with no lease and no feed call, since
TOOL-dWitnessedBar-6. The lander already carries the `gov_feed_sh` block.

```bash
if git push --porcelain "--force-with-lease=refs/gov/candidate/$sha:" "$remote" "$sha:refs/gov/candidate/$sha" >/dev/null 2>&1; then
  write_feed_success "refs/gov/candidate/$sha" "$sha"
```

The lease expects no ref. A second push of the same commit still succeeds, since nothing is to be written:
in a scratch repository both pushes gave exit 0. The comment above the landing arm in the suite says the
lander's candidate push "already prints" a hit. It is rewritten to say the census is clean.

### S6, the launchers

`.githooks/pre-push.test.sh` and `tools/unattended/unattended.test.sh` each launch `python` once by name. Both set
`_rkd_py` from the resolver earlier, so each launch becomes `"$_rkd_py"`. The ten strings are in
`tools/check-spec-tokens.test.sh` (five), `tools/runtime/gate-guard.test.sh` (four) and
`tools/workflows/unattended-build.test.sh` (one). Each line takes a trailing `# gov:literal-python — <reason>`, the
marker the ban already honours. No such line ends in a continuation, so the comment is legal on each.

### S7 and S8, the prefix token

| File | Sites | Where the marked function comes from |
|---|---|---|
| `tools/loop/stage_coverage.py` | 2 | `coverage_join`, imported in the function, with the root as `parts["prefix"].rstrip("/")` |
| `tools/memory-tree/record_kinds.py` | 1 | `coverage_join`, the sibling module |
| `tools/playbook/core.py` | 6 | `tag_index`, already imported there |
| `tools/playbook/render_playbook.py` | 2 | `tag_index`, imported in the function |
| `tools/run-gates/leg_factory.py` | 2 | `precommit`, imported in the function |
| `tools/run-gates/py_reads.py` | 2 | `measure_legs`, imported in the function, as its `--prove-paths` half does |
| `tools/run-gates/run-held-wsl.sh` | 1 | the marked block, inside its Python heredoc |

The import stays inside the function in `leg_factory.py` because fixtures copy that module with `regen.py` and
without `precommit.py`. For a named tool root the marked function gives the same text as every site but one,
`tools/run-gates/leg_factory.py#check_fixture_population`. That site replaced the token only before a slash, so a
bare token in an argv now reads as the tool root there. Its argv set is only compared with tracked fixture paths,
which a bare tool root never equals, so no verdict moves. At a root install the function drops the token with its
slash, where six sites in `core.py` left a leading `/`.

`pfx_pop` gains `':!memory/'`, as the coverage scan's population has. The two record scripts it held are evidence
of past runs, and a record is not edited to suit a later rule.

### S9, the short path

The hosted runner's `TEMP` is spelled `C:/Users/RUNNER~1/...`. A path from `mktemp -d` keeps that spelling, while
`os.getcwd()` and `git rev-parse --show-toplevel` give the long one. Part 2j then finds no candidate under its
fixture root, and the three ledger arms build a relative path that climbs out of the tree. The suite converts
its scratch directory once, as `tools/memory-recall/recall-opened.test.sh#winp` does:

```bash
derive_long_dir() { # <dir> -> the directory in its long spelling, or as given where cygpath is absent
  if command -v cygpath >/dev/null 2>&1; then cygpath -u "$(cygpath -ml "$1")"; else printf '%s\n' "$1"; fi
}
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT
TMP=$(derive_long_dir "$TMP")
```

The runner's class is UNVERIFIED until the held job runs: node d's scratch volume makes no short names.

### S10, the line ledger

Every shell file here stands at its `shell-role` count with no slack. One
`python tools/memory-tree/ratchet.py widen shell-role` call, with a `--key` for each file that grew, writes the
record and the rows of the nine files that grew. Two rows are lowered to their new counts:
`tools/workflows/check-review-join.sh`, which loses the block, and `.githooks/commit-msg`, which loses the `case` arm
for code 2 and gains no code line.

### Inventory

| Name | Kind | Graded by |
|---|---|---|
| `derive_long_dir` | shell function | `lexicon naming predicates` |
| `IMPLICIT` | Python name inside the suite's `-c` program | no cell grades it |

### Files touched (estimate)

- `tools/lib/resolve-python.test.sh`
- `tools/lib/refuse-wrong-shell.sh`
- `.githooks/commit-msg`
- `.githooks/prepare-commit-msg`
- `.githooks/pre-rebase`
- `.githooks/pre-push.test.sh`
- `skills/session-kickoff/card-store.fixture.sh`
- `tools/runtime/driver.sh`
- `tools/runtime/gate-guard.test.sh`
- `tools/unattended/resume-tick.sh`
- `tools/unattended/unattended.test.sh`
- `tools/workflows/check-review-join.sh`
- `tools/workflows/unattended-build.test.sh`
- `tools/push-main.sh`
- `tools/check-spec-tokens.test.sh`
- `tools/loop/stage_coverage.py`
- `tools/memory-tree/record_kinds.py`
- `tools/playbook/core.py`
- `tools/playbook/render_playbook.py`
- `tools/run-gates/leg_factory.py`
- `tools/run-gates/py_reads.py`
- `tools/run-gates/run-held-wsl.sh`
- `.lexicon.conf`, whose verb pin counts the three new copies of the inline wrong-shell block
- `memory/project/shell-role.txt`
- `memory/builds/dSteadyBar/build/`, the widen record the ratchet writes

### Alternatives rejected

- Listing `__conditional_annotations__` in the read. The next compiler name reds the suite again.
- Exempting `refs/gov/candidate/` in the census. The lander would keep a push no feed reader can see.
- Marking the two real launches as literals. They do run, and the marker claims they do not.
- One unit per class. Each class is one rule of one suite and the ask closes on the suite, so no part of it
  can be accepted alone.
- Pointing the suite's `TMPDIR` at a long path. The runner's variables are the workflow's, which is outside this
  build.

## 5. Production-readiness checklist

- security — tightened: four `commit-msg` calls and four other entry points now stop in a wrong shell. The
  candidate push gains a lease and never overwrites a ref.
- perf / scale — one `symtable` call and two `cygpath` calls per suite run. The hooks source one small file more.
- error / empty / loading states — a failed candidate push prints its line as before and records no event.
- observability — a published candidate now shows in the change feed.
- risks — a hook run by WSL's bash over a Windows checkout now refuses where it let the commit through. The
  refusal names the shell to use.
- testing — §6, by the suite's scans and by excerpts. The whole suite is owed on the owner's opt-in.
- migration — N/A: no stored shape moves. Adopters receive the new inline blocks as kit bytes.
- user docs — N/A: no page under `help/` states these hooks' shell rule or the candidate ref's feed.

## 6. Acceptance criteria

- **AC1** — When the suite's free-name program runs alone over the hosts of `journal_grammar_py` and `redaction_py`,
  it prints nothing.
  Red when: `IMPLICIT` leaves the starting set; four lines name `__conditional_annotations__`.
  fixture: a Python at the declared floor; an older one makes no such name and cannot go red.
- **AC2** — When `bash tools/lib/refuse-wrong-shell.sh --coverage` runs, it exits 0 with no `BREAK` line and four named
  exclusions, and `scan_rws_coverage`, run alone, prints its `counts` line and nothing else.
  Red when: any one row of the S2 to S4 table is undone; the line names that file.
- **AC3** — When each of the three hooks reaches python in a fixture repository whose copy of
  `refuse-wrong-shell.sh` returns 1, it exits 2. For `commit-msg` this holds at the `load_python` call of
  each of its three grading arms.
  Red when: `load_python` returns 2 instead; the commit-key arm says the launcher is missing and exits 0.
  fixture: the stub stands in for WSL's bash, which node d does not stage.
- **AC4** — When `scan_feed_writers` reads every tracked shell file and hook less the suites, it prints nothing.
  Red when: the lease or the feed call leaves the candidate push; the line `tools/push-main.sh` prints with its number.
- **AC5** — When `check_landing_verdict`, cut from the lander, runs twice over one commit in a scratch repository whose
  stub reader answers `peer-node` and not green, both runs print that `refs/gov/candidate/` was published, the
  remote holds the ref, and the feed holds its event.
  Red when: the feed call is dropped; the ref lands and no event names it.
  fixture: the stub stands in for `verdict_backends.py`, so the arm needs no other unit of this build.
- **AC6** — When `bare_scan` reads every tracked shell file but the resolver suite, it prints nothing.
  Red when: one marker or one resolved launch is undone; the scan prints that line.
- **AC7** — When `scan_prefix_token` reads the new population, it prints nothing, and
  `grep -rn 'def resolve_prefix(' tools` prints nothing.
  Red when: one site keeps its own replacement; the scan prints that line.
- **AC8** — When `python tools/playbook/render_playbook.py --reference --check`, `python tools/run-gates/leg_factory.py --conform`
  and `python tools/loop/stage_coverage.py` run at the base and at the tip, each prints the same lines and exit.
  Red when: a converted site resolves its path another way; the outputs differ.
- **AC9** — When `derive_long_dir` is given `C:/PROGRA~1`, it prints `/c/Program Files`, and given a long path it prints that
  path unchanged.
  Red when: it echoes its argument, as the suite's `TMP` does at the base.
  fixture: a volume with short names on, which node d's C: is.
- **AC10** — When `python tools/gate-lint/sh_hygiene.py --shell-role memory/project/shell-role.txt . ':!memory/'` runs, it names
  no file of this unit.
  Red when: a file grows or shrinks and its row does not follow; the line names both counts.

## 7. Gates

`python resolver (behaviour + inline parity + idiom ban)` · `lexicon naming predicates` · `portability (shell lines only shrink)` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `govkit selftest` · `govkit acceptance matrix` · `straggler-guard arms` · `policy fixtures` · `record door fixtures` · `review-join self-test` · `spawn-guard self-test` · `tier2-review self-test` · `unattended-build self-test` · `verifier fan-out self-test` · `recall floor` · `recall floor arms` · `memory hygiene`

No arm is added or moved: each class above is an arm of the suite that is red at the base. The suite is slow
and held, so its run at the close is owed and starts only on the owner's typed opt-in.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft.
- rev-2 · 2026-12-23 · §2 S10 · §4 · §5 · §6 AC3 · §7 · under the fold record
  `2026-12-23-prompt-TOOL-dSteadyBar-8-fold`, folds
  `2026-12-23-build-TOOL-dSteadyBar-8-deviation-12` (editorial): `commit-msg` calls `load_python` at four sites, the
  refusal journal's among them, and §5 and AC3 follow the count;
  `2026-12-23-build-TOOL-dSteadyBar-8-deviation-13` (editorial): two `shell-role` rows are lowered, not one;
  `2026-12-23-build-TOOL-dSteadyBar-8-deviation-14` (editorial): the marked prefix function also resolves a bare token
  in `check_fixture_population`; and `2026-12-23-build-TOOL-dSteadyBar-8-deviation-15` (additive): Files touched gains
  `.lexicon.conf`, and §7 the two legs that path trips. The line citation of `tools/push-main.sh` in §4 becomes a
  symbol citation. No criterion's label, number or observation moves.

## 10. Reuse audit

Each change extends a seam that exists, bar one: for the long-path conversion no existing seam fits, since
`winp` in the memory-recall suite is a precedent inside one suite and no shared copy. `house_index.py` lists `resolve_prefix_token` as an inline block with 33 install
sites, PINNED on 2026-12-23, and S7 routes the hand-written sites to it. The wrong-shell block, its named
exclusions, `write_feed_success`, the `gov:literal-python` marker and the `shell-role` widen door are used as they
stand. TOOL-aMendedHold-25 closed the drifted blocks of this suite and listed
four of these classes as undiagnosed. The build has no scout record to cite.

Recall terms used: refuse_wrong_shell coverage population exit table bypass run log fixture parent probe
resolve_kit_dir held suite 8.3 short name change feed census literal-python prefix token
