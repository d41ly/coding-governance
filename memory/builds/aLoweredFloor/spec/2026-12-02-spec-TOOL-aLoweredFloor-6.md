# TOOL-aLoweredFloor-6 — a bar skips a `scope_of` child while its proven parent executes in the same run

**Status:** CLOSED · rev-2 · 2026-12-04 · node a · Tier-2 · base d6688718 · streams tooling · order 4

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-02-build-TOOL-aLoweredFloor-6-1-acceptance-ledger.md](../build/2026-12-02-build-TOOL-aLoweredFloor-6-1-acceptance-ledger.md) | journal | — |
| [2026-12-02-build-TOOL-aLoweredFloor-6-red-fix-1.md](../build/2026-12-02-build-TOOL-aLoweredFloor-6-red-fix-1.md) | red-fix | — |
| [2026-12-02-build-TOOL-aLoweredFloor-6-red-fix-2.md](../build/2026-12-02-build-TOOL-aLoweredFloor-6-red-fix-2.md) | red-fix | — |
| [2026-12-03-build-TOOL-aLoweredFloor-3-2-measurement.md](../build/2026-12-03-build-TOOL-aLoweredFloor-3-2-measurement.md) | journal | TOOL-aLoweredFloor-3 TOOL-aLoweredFloor-4 TOOL-aLoweredFloor-5 TOOL-aLoweredFloor-7 |
| [2026-12-03-build-TOOL-aLoweredFloor-6-red-fix-5.md](../build/2026-12-03-build-TOOL-aLoweredFloor-6-red-fix-5.md) | red-fix | — |
| [2026-12-02-prompt-TOOL-aLoweredFloor-3-brief.md](../prompts/2026-12-02-prompt-TOOL-aLoweredFloor-3-brief.md) | research | TOOL-aLoweredFloor-3 TOOL-aLoweredFloor-4 TOOL-aLoweredFloor-5 |
| [2026-12-03-prompt-TOOL-aLoweredFloor-6-fix.md](../prompts/2026-12-03-prompt-TOOL-aLoweredFloor-6-fix.md) | research | — |
| [2026-12-04-prompt-TOOL-aLoweredFloor-6-fix-2.md](../prompts/2026-12-04-prompt-TOOL-aLoweredFloor-6-fix-2.md) | research | — |
| [2026-12-04-prompt-TOOL-aLoweredFloor-6-fix-3.md](../prompts/2026-12-04-prompt-TOOL-aLoweredFloor-6-fix-3.md) | research | — |
| [2026-12-03-review-TOOL-aLoweredFloor-3-closing-diff-review-round1.md](../reviews/2026-12-03-review-TOOL-aLoweredFloor-3-closing-diff-review-round1.md) | diff-review | TOOL-aLoweredFloor-3 TOOL-aLoweredFloor-4 TOOL-aLoweredFloor-5 TOOL-aLoweredFloor-7 |

<!-- /gen:spec-records -->

## 1. Goal

Three manifest rows are cheap forms of a larger leg, and a bar runs each beside its parent, so the
same checks run twice. This unit lets the runner skip such a child when its parent executes in the
same run, only for a pair a differential test has proven, and leaves every other pair running.

## 2. Scope (IN)

- **S1** — `tools/run-gates/pass_legs.py` gains `derive_scope_digest` and `read_scope_proofs`: the
  one reading of which `scope_of` rows are proven, from the proof record and the bytes it pins.
  Observed by AC1, AC2 and AC3.
- **S2** — `tools/run-gates/pass_legs.py` gains the verb `--scope-prove <child>`, which runs the
  pair's declared cases in scratch clones, compares the rows, and writes the pair's proof row only
  when every case holds. Observed by AC2 and AC4.
- **S3** — `tools/run-gates/pass_legs.py` gains the verb `--scope-check`, one line per `scope_of`
  row saying proven or unproven and why. Observed by AC1 and AC3.
- **S4** — `tools/run-gates/scope-cases.json` is the authored case list, one entry per child leg,
  and `tools/run-gates/scope-proof.txt` is the record `--scope-prove` writes. Both are gov's own and
  `tools/run-gates/kit.toml` withholds them from the payload. Observed by AC4, AC5 and AC8.
- **S5** — The manifest program inside `tools/run-gates/run-gates.sh` calls `read_scope_proofs` and
  appends a twelfth field to each row. A pass after the two reuse blocks and before dispatch marks a
  proven child `scoped` when the child and its parent would both execute. Observed by AC6 and AC7.
- **S6** — `report_one` prints a `scoped` child as a `GATE skip` line with its own tail and counts
  it in a tally of its own, outside `skips`. The closing line names the count, and every list of
  result words that names `docskip` names `scoped`. Observed by AC6 and AC7.
- **S7** — A row carrying `scope_of` that is not proven prints one stderr line saying why it runs.
  Observed by AC7 and AC9.
- **S8** — `help/pass-legs.md` and `tools/run-gates/README.md` say that a proven child is skipped
  while its parent executes, how a pair is proven, and what makes a proof stale. Observed by AC10.
- **S9** — The main loop proves the three declared pairs at the close and commits the rows the
  verb writes. Observed by AC8 and AC9.

## 3. Non-goals (OUT)

- No skip for a pair with no fresh proof row. Such a child runs exactly as it runs today.
- No skip when the parent is held, guard-skipped, docs-skipped, refused for want of the opt-in,
  run outside the verdict by a selection, or reused from the cache or the ledger. The parent must
  execute in this run.
- No change to what the three child legs or their parents grade, and no edit to
  `tools/gate-legs.json` or `tools/govkit/registry.toml`. No row gains or loses a key.
- No change to the pass-leg runner. It starts the runner over the pass rows alone, the parent is
  not in that list, and the child executes there as it does today.
- No `GATE_` or `GOV_` knob. The proof record is the switch: a pair with no row is off.
- No new verb in the bar's output and no new key in the run record, the verdict record or the
  full-green stamp. The evidence that the mechanism fired is the bar's own `GATE skip` lines and
  its closing line.
- No red for a stale proof. A stale proof costs the saving and prints S7's line. A leg that reds on
  a stale proof row is a follow-up for the build that adds the plan's ratchet, lever 8.
- No fix of an inherited red in any of the six legs.
- No run of the bar, a pass leg or a suite by the pass that builds this unit.

### Edges

none

## 4. Design

### What the code does today

Read at `d6688718`. The runner's blob is `4d214623`, the manifest's `026ffd0e`.

- Three rows carry `scope_of`, and each is also a `pass_leg`. Neither a child nor a parent carries
  a `guard`, so every bar runs all six. Read from `tools/gate-legs.json` by a script over its rows.

  | Child | Parent | Child argv after the parent's |
  |---|---|---|
  | `memory hygiene (the pass checks)` | `memory hygiene` | the same script, plus `--only 9,21,23` |
  | `positional (the citation check alone)` | `tags (the resolver's checks)` | another script, `positional.py check` |
  | `spec tokens (the pass's own spec)` | `spec tokens (a spec's own names resolve)` | the same script, plus `--pass-spec` |

- The only reader of `scope_of` is `tools/run-gates/pass_legs.py#read_scope_reds`, which credits a
  child its parent's reds. The runner does not read the key: its manifest program emits eleven
  fields per row and none is `scope_of` (`tools/run-gates/run-gates.sh@4d214623:3108`).
- The guard pass decides before dispatch and writes a result word into the leg's `.rc` file:
  `ondemand`, `optin`, `docskip` or `skip` (`tools/run-gates/run-gates.sh@4d214623:3626`). A
  selection's `run` row leaves a `.heldrun` marker instead. The two reuse blocks follow and write
  `reuse` (`:4137`, `:4217`). A leg with an `.rc` file is never dispatched.
- `report_one` prints a `skip` and a `docskip` as `GATE skip` with different tails, and adds both to
  `skips` (`tools/run-gates/run-gates.sh@4d214623:4630`). The full-green stamp requires `skips` to
  be 0 (`:6413`). A held leg is counted apart for that reason, which the comment at `:4611` states.
- Three lists of result words name `docskip`: `:5809`, `:6182` and `:6213`.
- `tools/run-gates/profile_bar.py@738be99f:76` pins the verb set and refuses a runner that prints a
  verb outside it. It counts a `skip` line as a leg that did not run.
- The manifest program already imports one sibling module with a fallback
  (`tools/run-gates/run-gates.sh@4d214623:2996`), and computes the row hash as the SHA-1 of the row
  less `DECLARATIVE_LEG_KEYS` (`:3142`).
- `tools/run-gates/measure_legs.py#derive_leg_argv` builds the argv the runner would run.

### What each pair's code says, read and not run

These are leads for S9. The proving run decides each pair, not this section.

- **Hygiene.** `--only` reaches the checks through `check_selected` alone
  (`tools/memory-tree/check-memory-hygiene.sh@796e017c:414`), and every failing row is printed by
  `fail` as `HYGIENE check <n> FAILED` (`:410`). The header says a scoped run runs every producer.
  The lead is PROVEN.
- **Positional.** `positional.py#run_check` and `gov_tag.py`'s check both call `check_positional`
  with the mode `read_positional_mode` returns, and the parent adds its reds to its own
  (`tools/playbook/gov_tag.py@645ebc3a:373`). The lead is PROVEN. The parent declares no `reads`
  class while the child declares `history`, which is unit 3's question and not this unit's.
- **Spec tokens.** `--pass-spec` hands one spec to the `--spec` path, which takes the named spec
  whatever its status, while the whole run grades live specs only
  (`tools/check-spec-tokens.py@1529bd13:2375`). A pass whose spec is terminal may therefore red in
  the child on a row the parent never prints. The lead is UNPROVEN, and S9's frozen-spec case is
  the test of it.

### The proof (S1 to S4)

A pair is proven when its row in `tools/run-gates/scope-proof.txt` carries the digest
`derive_scope_digest` computes now. The digest is the SHA-1 of a JSON object with sorted keys and
five members.

| Member | Value | What moving it means |
|---|---|---|
| `child` | the child row less `DECLARATIVE_LEG_KEYS` | the child asks another question |
| `parent` | the parent row less the same keys | the parent asks another question |
| `cases` | the child's entry in `tools/run-gates/scope-cases.json` | the proof was of other cases |
| `child_entry` | SHA-1 of the child's entry script, each CRLF folded to LF | the child's code moved |
| `parent_entry` | the same for the parent's entry script | the parent's code moved |

The entry script is the first argv word carrying a `/`, after the prefix token is resolved, which
is the rule `run-gates.sh#derive_leg_script` applies. A row with no such word, or a file that does
not read, has no digest and is unproven.

`read_scope_proofs(legs, troot, resolve, home=HERE)` returns one entry per row carrying `scope_of`:
the parent's name where the pair is proven, else a reason. The reasons are closed: `no parent row`,
`no case entry`, `no proof row`, `proof stale`, `no entry script`. `resolve` is the caller's prefix
resolver, so the function adds no copy of one. It raises nothing on a missing or malformed record:
that reads as `no proof row` for every pair.

`tools/run-gates/scope-cases.json` is one object keyed by child leg name.

```json
{
  "<child leg name>": {
    "rows": "<ERE a failing row of the child matches>",
    "cases": [
      {"name": "<case>", "subject": "<commit subject>",
       "plant": {"<path>": "<whole file text>"}, "append": {"<tracked path>": "<text>"},
       "expect": ["<fixed string a child row must carry>"]}
    ]
  }
}
```

`tools/run-gates/scope-proof.txt` holds `#` header lines naming its columns, then one TAB row per
proven pair, sorted by child: child, parent, digest, cases run, rows compared, node, date.

`--scope-prove <child>` does this, in order.

1. It refuses with exit 2 and writes nothing when the row is absent or carries no `scope_of`, when
   the parent row is absent, when the child has no case entry, when no case carries `expect`, when
   `GOV_NODE` is unset, or when the manifest, the case file or either entry script differs from
   `HEAD`. The digest reads the working tree and the clone reads `HEAD`, so the two must agree.
2. For each case it clones the repository at `HEAD` into a fresh directory under the system temp
   directory, by `tempfile.mkdtemp` with a three-letter prefix. It writes the case's `plant` files,
   appends its `append` text, and commits everything under the case's `subject`.
3. In that clone it runs the parent argv, then the child argv, both from `derive_leg_argv`, each
   bounded by its row's `ceiling`. The environment is the caller's with every `GATE_` variable
   removed, so both read the ranges they read with no base.
4. A case holds when all of these are true. Every string of `expect` occurs in a child line that
   matches `rows`. The child exits non-zero where `expect` is not empty. The parent exits non-zero
   wherever the child does. Every child line matching `rows` is a whole line of the parent's output.
5. With every case held it replaces the pair's row, prints
   `scope-prove: PROVEN <child> under <parent>` with the case and row counts, and exits 0. Otherwise
   it removes the pair's row, prints `scope-prove: UNPROVEN <child>` with the first failing case and
   each missing row, and exits 1. Each case prints one line with both exit statuses and its counts.
   The clones are removed either way.

`--scope-check` prints `scope: <child> · proven under <parent>` or
`scope: <child> · unproven · <reason>` for each row carrying `scope_of`, and exits 0. A manifest
that does not read is the module's existing Refusal, exit 2.

### The cases S9 runs

The case file ships with these entries. Their exact file text is the builder's, bounded by step 4:
a plant that produces no child row fails its own case.

| Child | Case | What is planted | `expect` |
|---|---|---|---|
| `memory hygiene (the pass checks)` | `unbound-record` | a dated build record under this build's folder with no `**Serves:**` line | the hygiene leg's FAILED lines for its checks 21 and 9, as `tools/run-gates/scope-cases.json` spells them |
| `memory hygiene (the pass checks)` | `unevidenced-criterion` | a CLOSED Tier-2 fixture spec whose criterion no ledger line answers | the hygiene leg's FAILED line for its check 23, as `tools/run-gates/scope-cases.json` spells it |
| `positional (the citation check alone)` | `unlisted-citation` | a tracked Markdown file citing a file and line the list does not hold | `tags: positional · unlisted` |
| `spec tokens (the pass's own spec)` | `live-spec` | a live fixture spec carrying a backticked path that resolves to nothing, committed under a subject naming its unit | `spec-tokens: ` |
| `spec tokens (the pass's own spec)` | `frozen-spec` | the same spec with a CLOSED status header | none |

The `frozen-spec` case carries no `expect`, so it asserts nothing about the child being red. It
fails if the child prints a row the parent lacks, which is the lead above.

### The runner (S5 to S7)

- The manifest program imports `read_scope_proofs` from `pass_legs` exactly as it imports
  `held_halves`, and passes its own `resolve_prefix_token`. An `ImportError` or any exception leaves
  every pair unproven and prints one stderr line. The twelfth field is the parent's manifest index
  for a proven pair, `!` followed by the reason for an unproven one, and empty for a row with no
  `scope_of`. It is appended after `heldkeys`, for the reason every field since `subject` was.
- The scope pass sits directly after the lineage block closes and before the calibration section.
  For each leg whose twelfth field is an index, it writes `scoped` into the child's `.rc` file when
  four files are all absent: the child's `.rc` and `.heldrun`, and the parent's `.rc` and
  `.heldrun`. It spawns nothing.
- For each leg whose twelfth field opens with `!`, and which has no `.rc` file, the pass prints
  `run-gates: scope — <child> runs: <reason>` to stderr.
- `report_one` gains a `scoped` arm beside `docskip`. It adds 1 to `scopeds` and to the chunk's
  `c_skip`, never to `skips`, and prints
  `GATE skip  <child>  (scoped: <parent> runs in this bar)`.
- `ran` subtracts `scopeds`. The closing line gains ` (<n> scoped)` after the skipped note when
  `scopeds` is above 0. The three word lists at `:5809`, `:6182` and `:6213` gain `scoped`.
- The kit's version line moves by the rule the deployer's selfcheck applies to a shipped file.

Why `scopeds` stays out of `skips`: the stamp requires `skips` to be 0, so counting a scoped child
there would withhold `gate-full-green` from every full bar and force every later push to a full
bar. The parent's verdict covers the child by the proof, so the green is earned.

### Figures

- Before, PINNED from aDietedBar's leg table, measured 2026-12-02 on node `a`, column `push_s`:
  129.6 s, 50.5 s and 8.0 s for the three children, 188.1 leg-seconds together. All six legs ran,
  and the hygiene and positional children were red beside their red parents.
- After, DERIVED: each proven child's seconds leave the bar. With all three proven that is 188.1
  leg-seconds, 23.5 s of a work-bound wall at width 8. With the leads above it is 180.1 and 22.5.
  The wall does not move while the bar is floor-bound.
- The count of red legs falls by one for each proven child that was red. Its rows stay, under the
  parent's name.
- The proving run costs one parent run and one child run per case: about 446 s, 446 s, 250 s (DERIVED),
  134 s and 134 s, DERIVED from the same column, about 24 minutes in sequence.
- `tools/memory-tree/check-memory-hygiene.sh` took 30 first-parent landings in the 30 days to
  2026-12-02, PINNED from `git log`. Each stales the hygiene proof until S9's verb runs again, so
  the after-figure holds only while the proofs are fresh.

### What this does not check

- The proof is a test over the declared cases, not over every input. A parent that stops before
  the shared checks returns red without the child's rows, and the child is still skipped. The bar's
  verdict is the same, and the rows return when the parent's stop is fixed.
- The digest pins the two entry scripts, not their imports. A helper both legs call cannot change
  the subset relation, since both run it over the same tree. A new import that only one of them
  takes can, and nothing here sees it until the proof is run again.
- A proof made in a clone reads the clone's refs. A check that reads the remote or the mainline
  merge-base may behave there as it does not in a worktree.
- `--scope-check` reads the working tree's bytes, so a dirty entry script reads stale. That is the
  safe direction and it is not a statement about `HEAD`.
- The arm of AC7 uses stub legs. It proves the runner's rule, and S9 proves the real pairs.
- Nothing asserts that a proof is ever refreshed. A pair whose proof stays stale is a mechanism
  that has stopped firing, and S7's line is the only thing that says so.

### Inventory

| Minted | Kind | Naming cell |
|---|---|---|
| `derive_scope_digest`, `read_scope_proofs`, `run_scope_prove`, `check_scope_rows` | functions of `pass_legs.py` | `py.function`, each answered OK by the lexicon's `--suggest` |
| `--scope-prove`, `--scope-check` | verbs of `pass_legs.py` | none |
| `tools/run-gates/scope-cases.json`, `tools/run-gates/scope-proof.txt` | files | none |
| `scoped` | result word of the runner | none |
| `scopeds`, `scopepars` | shell variables of the runner | none |

### Files touched (estimate)

- `tools/run-gates/run-gates.sh`
- `tools/run-gates/pass_legs.py`
- `tools/run-gates/scope-cases.json`
- `tools/run-gates/scope-proof.txt`
- `tools/run-gates/kit.toml`
- `tools/run-gates/run-gates.test.sh`
- `tools/run-gates/run-gates.evidence.test.sh`
- `tools/run-gates/README.md`
- `help/pass-legs.md`
- `memory/guides/SESSION-KICKOFF.md`, its `last-audit` re-stamp, since the runner is a watched path

### Alternatives rejected

- **Skip the child only once its parent is green, and run it after a red parent.** It returns the
  child's rows for every input. It needs a child dispatched after its parent's result, which the
  pool does not do, and on the measured bar both large parents are red, so it would save nothing
  there. The owner's condition is that the parent runs.
- **A manifest key marking a pair proven.** A typed declaration is the thing the plan's
  retrospective found decays. A digest the runner recomputes cannot outlive the bytes it was made
  from.
- **Pinning the proof to a directory of sources.** It stales on every landing in the memory-tree
  kit and pins nothing the two entry scripts do not already route through.
- **A new output verb.** `profile_bar.py` refuses a verb outside its pinned set, and `docskip`
  already shows a second tail on `GATE skip`.
- **Fixture trees smaller than a clone.** Each checker's fixture builder lives inside its own
  suite, so reusing three of them is three refactors. A clone is the input the bar grades.
- **Skipping the child when its parent is reused.** The parent's key would have to cover what the
  child reads, and the positional pair's rows disagree on that today.

## 5. Production-readiness checklist

- security: the proving verb writes only inside clones it made and one tracked record. A case's
  `plant` path is refused when it is absolute or climbs out of the clone.
- perf / scale: the runner gains no spawn. The manifest program hashes at most six small files.
- error / empty / loading states: no record, a malformed record and a missing module each read as
  unproven, and the child runs.
- observability: the `GATE skip` line names the parent, the closing line counts, and S7's line
  names each child that runs and why.
- risks: a proof wider than the truth returns a green the child would have refused. Step 4's
  row comparison and the `expect` liveness are the guard, and the cases are the limit.
- testing: AC1 to AC6 are fixture probes of the unit's own code. AC7 is a suite arm, and AC8 and
  AC9 are the main loop's at the close.
- migration: N/A — no stored shape changes. A runner beside an older `pass_legs.py` reads every
  pair as unproven.
- user docs: `help/pass-legs.md`, by S8.

## 6. Acceptance criteria

The fixture probes run in a scratch repository `$F` under the system temp directory, made by
`git init`. It holds a copy of the kit directory at `$F/tools/run-gates/` and a manifest
`$F/tools/gate-legs.json` of two rows, `kid` carrying `scope_of` naming `big`. Its two stub scripts sit under the fixture's `fx` directory. The `big` script prints
one line `ROW <name>` for each file under `bad/` and exits 1 when it printed any. The `kid` script
does the same for `bad/one` alone. The case file's entry for `kid` has `rows` set to `^ROW ` and one
case planting `bad/one` and `bad/two` with `expect` holding `ROW one`. Every command runs from `$F`
with `GOV_NODE` set to `f`.

- **AC1** — When `python tools/run-gates/pass_legs.py --scope-check` runs at the unit's commit in
  the worktree, it prints three lines, one per child of §4's table, each ending
  `unproven · no proof row`, and exits 0.
  Red when: a `scope_of` row prints no line, or a pair reads proven with no row in the record.
- **AC2** — When `python tools/run-gates/pass_legs.py --scope-prove kid` runs in `$F`, it exits 0
  and prints `scope-prove: PROVEN kid under big`, the record gains one row for `kid`, and
  `--scope-check` then prints `scope: kid · proven under big`.
  Red when: the verb writes a row without running both legs, or the check reads another digest
  than the verb wrote.
- **AC3** — When each of these five edits is made alone to the proven `$F` and
  `python tools/run-gates/pass_legs.py --scope-check` runs, it prints
  `scope: kid · unproven · proof stale`: a word added to the argv of `kid`, a word added to the
  argv of `big`, a byte added to the `kid` script, a byte added to the `big` script, and a second case added
  to the case entry. When the `purpose` of `kid` is reworded instead, it still prints proven.
  Red when: one of the five declared inputs moves and the pair stays proven.
- **AC4** — When the `kid` script is changed to print `ROW extra` as well and committed, then
  `python tools/run-gates/pass_legs.py --scope-prove kid` exits 1, prints
  `scope-prove: UNPROVEN kid` naming `ROW extra`, and the record holds no row for `kid`. With
  that script restored and `expect` set to `ROW nine`, it exits 1 naming the case as planting
  nothing the child reports. With the `big` script changed to exit 0, it exits 1 naming the parent green
  under a red child.
  Red when: a child row the parent lacks, a vacuous case, or a green parent still writes a row.
- **AC5** — When `python tools/run-gates/pass_legs.py --scope-prove kid` runs with the `kid`
  script edited and not committed, and again with `GOV_NODE` unset, each exits 2, prints a refusal naming
  the cause, and leaves the proof record byte-identical.
  Red when: a proof is written from a tree the clone did not read.
- **AC6** — When
  `grep -nE 'in .*docskip.*\) continue' tools/run-gates/run-gates.sh | grep -vc scoped` runs, it
  prints 0. When `grep -c 'read_scope_proofs' tools/run-gates/run-gates.sh` runs, it prints at
  least 1. When `grep -c "printf 'scoped' >" tools/run-gates/run-gates.sh` runs, it prints 1, and
  that line sits after the line `unset _lrow _rbase _cls` and before the `runleg()` definition.
  When `grep -c 'skips=\$((skips+1))' tools/run-gates/run-gates.sh` runs, it prints the 3
  it prints at `4d214623`.
  Red when: a word list still treats a `scoped` leg as one that ran, the pass sits before a reuse
  block, or the scoped arm adds to `skips`.
  figure: 3 is PINNED from the runner at blob `4d214623`.
- **AC7** — When the close runs the arm that §7 declares, over the stub manifest of `$F`, it
  observes all of these. With the pair proven and both legs due, the bar prints
  `GATE skip  kid  (scoped: big runs in this bar)`, its closing line carries `(1 scoped)`,
  the `kid` script leaves no marker file, and a clean full bar still writes `gate-full-green`. With
  `bad/one` planted, the bar is RED, `kid` is still skipped, and the output of `big` carries
  `ROW one`. With a byte added to the `kid` script, `kid` executes and stderr carries
  `run-gates: scope — kid runs: proof stale`. With `big` guard-skipped, with `big` held by a
  selection, and with `big` reused, `kid` is never `scoped`.
  Red when: the scope pass's write of the `scoped` word is deleted, so `kid` executes beside `big`.
  permission: the suite runs only from the main loop, on the owner's typed opt-in.
- **AC8** — When the main loop runs `python tools/run-gates/pass_legs.py --scope-prove <child>` for
  each child of §4's table, each run ends in a `scope-prove: PROVEN` or `scope-prove: UNPROVEN`
  line, the whole output of each is kept in the unit's acceptance record, and
  the proof record holds a row for exactly the children that printed PROVEN.
  Red when: a run ends in a refusal, or a row is committed for a child whose run did not print
  PROVEN.
  cost: about 24 minutes in sequence on node `a`, DERIVED in §4.
  permission: the runs start gate checkers in clones, so they are the main loop's, with no other
  bar on the node.
- **AC9** — When the close's push-shaped bar runs under `python tools/run-gates/profile_bar.py`,
  each child AC8 proved prints its `GATE skip` line with the `scoped:` tail and the closing line
  counts them, each child AC8 left unproven prints its ordinary verdict line and S7's stderr line,
  and no parent's verdict differs from the same bar's reading of it without this unit.
  Red when: a proven child executes, or an unproven child is skipped.
  figure: the count is DERIVED from AC8's rows at the close.
  permission: the bar is the main loop's, once, at the close.
- **AC10** — When `grep -c 'scope-prove' help/pass-legs.md tools/run-gates/README.md` runs, each
  file prints at least 1, and `grep -c 'The full leg still runs at the bar' help/pass-legs.md`
  prints 0.
  Red when: the help page still says a child always runs beside its parent.

## 7. Gates

`recall floor` · `recall floor arms` · `lexicon naming predicates` · `spec tokens (the pass's own spec)` · `spec tokens (a spec's own names resolve)` · `memory hygiene (the pass checks)` · `docs`

New arm: tools/run-gates/run-gates.test.sh · covers AC7 · the stub pair of §6 run through the runner in six states, staged RED by deleting the scope pass's write of the `scoped` word, so `kid` executes beside `big` · the suite's assertion floor rises by the arm's count
New arm: tools/run-gates/run-gates.evidence.test.sh · covers AC2 AC3 AC4 AC5 · the proving verb and the check over the same stub pair, staged RED by making `derive_scope_digest` leave out the child's entry script, so the edited `kid` script still reads proven · the suite's assertion floor rises by the arm's count

The pass verifies with AC1 to AC6. The close observes both arms RED then GREEN, runs AC8 with no
other bar on the node, then runs the bar once. Both suites are slow and run only on the owner's
typed opt-in.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-02 · initial draft from brief `2026-12-02-prompt-TOOL-aLoweredFloor-3-brief`,
  item 6. Grounded at `d6688718`.
- rev-2 · 2026-12-04 · §4 the case table's `expect` cells for the hygiene child name the FAILED lines
  `tools/run-gates/scope-cases.json` spells, in place of quoting them, since the tags check reads a
  quoted hygiene check number as an unlisted positional citation. No case, scope or criterion moved.

## 10. Reuse audit

The seam is `tools/run-gates/pass_legs.py#read_scope_reds`, the one reader of `scope_of`, in the
module that already owns the pass-leg evidence record and its `--write` and `--check` verbs. The
runner side extends the guard pass's result words and `report_one`'s `docskip` arm, the manifest
program's sibling import of `held_halves`, and `measure_legs.py#derive_leg_argv` for the argv.
`tools/codebase-map/reuse_lookup.py` "skip a leg whose parent leg runs in the same bar because it
grades a subset" returned name-stem matches only, none a skip rule. For the proving of a pair no
existing seam fits: no module runs two legs over one planted tree and compares their rows, and
recall's nearest records are TOOL-aNimbleMend-4, which added the three rows, and
TOOL-dThriftyLanding-1, the `docskip` precedent. Where they disagree with source: the plan calls
the hygiene pair verified, and that was a reading of its argv, not a test.

Recall terms used: `python tools/memory-recall/query.py "skip a scope_of child leg on a full bar when its parent leg runs, proven a strict subset" --terms "scope_of pass_leg cheap form parent leg read_scope_reds guard skip full-green stamp skips held ondemand gate-legs"`
