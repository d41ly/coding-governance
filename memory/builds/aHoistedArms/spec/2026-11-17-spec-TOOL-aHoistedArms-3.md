# TOOL-aHoistedArms-3 — the hostile-value matrix drives `--record-round` and `--wake`

**Status:** CLOSED · rev-1 · 2026-11-17 · node a · Tier-1 · base 8eda4a5a0 · streams tooling · order 1 · closes TOOL-aSmoothedDispatch-10

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-17-build-TOOL-aHoistedArms-1-2-close-observations.md](../build/2026-11-17-build-TOOL-aHoistedArms-1-2-close-observations.md) | journal | TOOL-aHoistedArms-1 |
| [2026-11-17-prompt-TOOL-aHoistedArms-1-brief.md](../prompts/2026-11-17-prompt-TOOL-aHoistedArms-1-brief.md) | research | TOOL-aHoistedArms-1 TOOL-aHoistedArms-2 |
| [2026-11-17-review-TOOL-aHoistedArms-1-implementation-diff-round1.md](../reviews/2026-11-17-review-TOOL-aHoistedArms-1-implementation-diff-round1.md) | diff-review | TOOL-aHoistedArms-1 TOOL-aHoistedArms-2 |

<!-- /gen:spec-records -->

## 1. Goal

The driver's usage table gives `--record-round` and `--wake` a free-text placeholder, and the
hostile-value matrix in `tools/unattended/unattended.test.sh` drives neither, so the matrix's
population arm reds on main. Each gains a `run_hostile_verb` row and a place in `_rf_matrix`, and
is graded on the file it writes, like the matrix's other verbs.

## 2. Scope (IN)

- **S1** — `_rf_matrix` names `record-round` and `wake`, inserted after `record-set` and before
  `rescope`, and stays one `_rf_matrix="..."` line. Observed by AC1.
- **S2** — `run_hostile_verb` gains a `record-round` row,
  `run --record-round tRun --subject "$2" --audited ARCH-tRun-1 --blockers 0 --highs 0`, and a `wake`
  row, `run --wake tRun --keepalive-id "$2"`. Observed by AC2 and AC4.
- **S3** — Inside the matrix loop, `record-round` is graded on the chain record it would write: the
  count of `phase:` lines across `memory/builds/tRun/build/*-chain-rounds.md` is 0 after each form,
  beside the `record-piece|record-set` case. `wake` takes the default arms, since it writes nothing.
  Observed by AC4.
- **S4** — `_rf_exempt` gains a second row,
  `record-round|check 118: the --subject is the round's generation key, held to [A-Za-z0-9-]+ before any byte is written, so no hostile form is a subject`.
  `wake` is not exempt. Observed by AC3 and AC4.
- **S5** — After the exemption arms, one `hit` drives the one-line form through the `record-round`
  row's call on an open run and asserts the refusal names `--subject is outside [A-Za-z0-9-]+`. The
  exemption then rests on the value's own refusal, not on a precondition the call missed. Observed
  by AC4.

## 3. Non-goals (OUT)

- No edit to `tools/unattended/unattended.sh`. Both verbs already behave as the matrix requires.
- No edit to the usage-table probe, `_rf_usage` and its `--attest` liveness line. TOOL-aHoistedArms-1
  moves that comparison into its checker and builds after this unit, reading `_rf_matrix` as text,
  which is why S1 keeps it on one line.
- No row for `--owner-stop`. One row per verb is the matrix's grammar, and `--subject` is the
  verb's first free-text flag.
- No other matrix verb, and no other red the suite prints.
- No kit version bump by hand.

## 4. Design

### What the code does today

Read at `8eda4a5a0`: the suite's blob `b17667af`, the driver's `eb3b617a`.

- `run_hostile_verb` maps each verb to one call carrying the hostile value
  (`tools/unattended/unattended.test.sh@b17667af:4584`). `_rf_matrix` lists 15 verbs on one line
  (`tools/unattended/unattended.test.sh@b17667af:4612`).
- The population arm reads every usage line whose flags take `<text|id|path|p|file|item|n|s>`
  and reds on each verb `_rf_matrix` lacks (`tools/unattended/unattended.test.sh@b17667af:4613`).
  Run as text at `8eda4a5a0` it prints `MATRIX MISS record-round` and `MATRIX MISS wake`. The usage
  lines are `tools/unattended/unattended.sh@eb3b617a:10`, `--wake` by `<id>`, and
  `tools/unattended/unattended.sh@eb3b617a:32`, `--record-round` by `<s>`.
- The loop drives three forms per verb: a line feed, the one-line backslash-n form and a carriage
  return carried in a variable (`tools/unattended/unattended.test.sh@b17667af:4626`). It records the
  one-line form's exit status, and the arm after it reds a non-zero status on a verb `_rf_exempt`
  does not name, and a zero status on one it does (`tools/unattended/unattended.test.sh@b17667af:4700`).
- `write_chain_round` tests the four required flags for presence, then the build folder, then
  `[[ $subj =~ ^[A-Za-z0-9-]+$ ]]`, and refuses through check 118 before writing any byte
  (`tools/unattended/unattended.sh#write_chain_round`). It writes
  `memory/builds/<slug>/build/<date>-build-<id>-chain-rounds.md`, never the run-state file.
- `print_wake` refuses only an empty `--keepalive-id` (`tools/unattended/unattended.sh@eb3b617a:8845`).
  The id is compared with the recorded keepalive (`tools/unattended/unattended.sh@eb3b617a:8855`),
  never written or printed, and the verb returns 0 once the run-state file exists
  (`tools/unattended/unattended.sh#print_wake`).

### Measured

At `78569072`, in this worktree, `--record-round aHoistedArms` with the one-line subject and with
the carriage-return subject each exited 1 printing `UNATTENDED check 118 FAILED — the spec-audit
chain record refuses this: --subject is outside [A-Za-z0-9-]+`, and `git status --porcelain` was
unchanged. That is the exemption's measurement. `--wake`'s acceptance of every form is read from
code, not measured: it needs a run-state file this tree lacks, and AC4's exit-status arm observes it
at the close.

### The change

- S1 and S2 as written. The insertion point keeps both verbs on the run `dispatch` opened, ahead of
  `close` and `abort`, which open a fresh run, and ahead of `hold`, `handoff` and `preflight`, which
  rebuild the tree and reset `_rf_p0`. A `wake` after `handoff` would compare a phase the hand-off
  moved.
- S3 is one case arm in the loop's existing `case "$_rf_v" in record-piece|record-set)` block:
  ```bash
  record-round)
    same "phase lines in the chain record --record-round wrote from a hostile value" \
      "$(cat memory/builds/tRun/build/*-chain-rounds.md 2>/dev/null | grep -c '^phase: ')" 0 ;;
  ```
- S4 appends one line inside the `_rf_exempt` quotes. The reader splits rows on line feeds and the
  verb on `|`.
- S5 runs after the exemption arms, on a fresh `bcopen`, with the same flags as S2's row.

### What the arms do not check

- The S3 count passes when no chain record exists, which is every form today. S5 is the liveness: it
  proves the call reached the subject test, so the zero is a refusal and not a missed call.
- `--wake`'s arms prove it wrote no second `phase:` line and no carriage return into the run-state
  file. They do not prove the file is byte-identical, and they do not read the claim cache, which
  `print_wake` refreshes only under `RUN_CLAIMS=on`.
- No arm drives `--record-round --owner-stop`, `--finding` or `--sibling`.

### Inventory

No file, function or flag is minted. The new row ids are the existing verb names.

### Files touched (estimate)

- `tools/unattended/unattended.test.sh`

### Alternatives rejected

- **`record-round` graded only on the run-state file.** The verb never writes it, so the phase arms
  pass by reading a file it did not touch, the class the matrix's closing review L1 already fixed for
  the record verbs.
- **A benign subject in the row, so `record-round` is not exempt.** The matrix's property is the
  hostile value reaching the write; a benign value drives nothing.
- **Pinning both verbs in TOOL-aHoistedArms-1's checker.** The owner asked for the matrix repaired
  at the kickoff's READY turn.

## 5. Acceptance criteria

The probes run from the worktree root.

- **AC1** — When the population probe below runs, it prints `done` and no `MATRIX MISS` line.
  ```bash
  m=$(sed -n 's/^_rf_matrix="\(.*\)"$/\1/p' tools/unattended/unattended.test.sh)
  for u in $(sed -n 's/^#   unattended[.]sh --\([a-z-]*\) .*<\(text\|id\|path\|p\|file\|item\|n\|s\)>.*/\1/p' \
      tools/unattended/unattended.sh | sort -u); do
    case " $m " in *" $u "*) ;; *) echo "MATRIX MISS $u";; esac; done; echo done
  ```
  Red when: `record-round` or `wake` is absent from `_rf_matrix`, or the assignment spans two lines
  so the probe reads nothing and names all 17 usage verbs.
- **AC2** — When `sed -n '/^run_hostile_verb()/,/^}/p' tools/unattended/unattended.test.sh` runs,
  it prints one `record-round)` row and one `wake)` row, carrying S2's calls.
  Red when: either row is absent, so the loop drives that verb with no call and records an empty
  status.
- **AC3** — When `bash tools/unattended/unattended.sh --record-round aHoistedArms --subject 'yes\nphase: LANDED' --audited TOOL-aHoistedArms-3 --blockers 0 --highs 0`
  runs, it exits 1 printing `--subject is outside [A-Za-z0-9-]+`, and `git status --porcelain`
  is unchanged.
  Red when: the subject grammar admits the form, so the exemption S4 adds is stale and the verb
  would write a row.
- **AC4** — When the matrix region runs at the close, it prints no FAIL line naming `--record-round`
  or `--wake`, and S5's `hit` passes.
  Red when: a row's call refuses for a reason other than the value, `record-round` leaves
  `_rf_exempt`, or `wake` refuses the one-line form.
  permission: the driver suite runs only from the main loop, on a frozen clone, its matrix region
  alone. No pass runs it.
  cost: minutes for one shard on node `a`, UNVERIFIED.

## 6. Gates

`harness arms (fail branches armed or pinned)` · `shell hygiene (a loop fed by a command substitution)` · `lexicon naming predicates` · `spec tokens (the pass's own spec)`

New arm: tools/unattended/unattended.test.sh · covers AC2 AC4 · the matrix's population, exit-status and exemption arms over the two new verbs, staged RED by taking `wake` out of `_rf_matrix` and by deleting the `record-round` row of `_rf_exempt` · none

The close runs the bar once, after the last unit is terminal. This spec's author ran no gate but
the spec-token checker's `--spec` over this file.

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-11-17 · initial draft from brief `2026-11-17-prompt-TOOL-aHoistedArms-1-brief`,
  item 5, on the owner's "repair the matrix". Grounded at `8eda4a5a0`.

## 9. Reuse audit

The seam is the matrix itself: `run_hostile_verb`, `_rf_matrix` and `_rf_exempt`
(`tools/unattended/unattended.test.sh@b17667af:4584`), with the record verbs' grading case as the
pattern S3 copies. No existing seam fits beyond these. `tools/codebase-map/reuse_lookup.py`
"hostile value matrix drives a verb with a newline" returned only name-stem matches
(`read_policy_value`, `drive`). Recall's first hit was TOOL-aSmoothedDispatch-10, the open ask
this unit closes, and its third TOOL-aSmoothedDispatch-9, the precedent for a measured exemption.

Recall terms used: `python tools/memory-recall/query.py "how is a free-text verb added to the hostile-value matrix and graded" --terms "hostile-value matrix run_hostile_verb exemption one-line form record-round wake refusal usage table"`
