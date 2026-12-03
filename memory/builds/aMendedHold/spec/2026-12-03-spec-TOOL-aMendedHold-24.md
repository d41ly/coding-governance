# TOOL-aMendedHold-24 — the run-log suite's exit table names the two exits the opt-in cut added below the trap

**Status:** CLOSED · rev-2 · 2026-12-03 · node a · Tier-1 · base 41554698 · streams tooling · order 23 · ratified 2026-12-03

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-03-build-TOOL-aMendedHold-24-widen-5.md](../build/2026-12-03-build-TOOL-aMendedHold-24-widen-5.md) | widen | — |
| [2026-12-02-prompt-TOOL-aMendedHold-1-brief.md](../prompts/2026-12-02-prompt-TOOL-aMendedHold-1-brief.md) | research | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |
| [2026-12-03-prompt-TOOL-aMendedHold-24-1-prompt-writer.md](../prompts/2026-12-03-prompt-TOOL-aMendedHold-24-1-prompt-writer.md) | log | — |
| [2026-12-03-prompt-TOOL-aMendedHold-24-2-spec-writer.md](../prompts/2026-12-03-prompt-TOOL-aMendedHold-24-2-spec-writer.md) | log | — |
| [2026-12-03-prompt-TOOL-aMendedHold-24-revision-1.md](../prompts/2026-12-03-prompt-TOOL-aMendedHold-24-revision-1.md) | research | — |
| [2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md](../reviews/2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md) | diff-review | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |

<!-- /gen:spec-records -->

## 1. Goal

The leg `run-gates run-log line` fails three arms of its exit scan, because the runner gained two
`exit 77` sites below its EXIT trap and the suite's exit table has a row for neither. The table
gains a row for each, and the one that ends the runner gains the arm its row names, so the scan
holds again and the opt-in cut's run-log line is observed for the first time.

## 2. Scope (IN)

- **S1** — The exit table of `tools/run-gates/run-gates.runlog.test.sh` gains one row for the text
  `echo "gates REFUSED — $ran/$ran legs passed$skipnote"; exit 77`, count 1, arm `AC2 optin`.
  Observed by AC1.
- **S2** — The table gains one row for the text `exit 77`, count 1, marked `exempt:` as the six
  subshell rows beside it are, naming `check_suite_grant` and TOOL-aWarnedSuite-2. Observed by AC1.
  This row is the subject of fork F1.
- **S3** — `run-gates.runlog.test.sh#check_ac2_honest` gains the arm `AC2 optin`: one bar over a
  manifest of one leg whose script exits 77, with four checks and an `add_arm_seen` call. Observed
  by AC2 and AC3.
- **S4** — `FLOOR_ASSERTIONS` rises from 230 to 234, with its comment line in the house form.
  Observed by AC4.

## 3. Non-goals (OUT)

- No edit to `tools/run-gates/run-gates.sh`. Both exits are the product working as
  TOOL-aWarnedSuite-2 specified, and section 4 says why.
- No change to `run-gates.runlog.test.sh#scan_exit_sites` or `#check_exit_table`. The scan is the
  grader that reads red, and it is right.
- No row deleted or recounted, and no existing check moved.
- No arm for the `GATE_SELFTESTS` hold pass, which reaches the same exit by a second route. One
  observed route arms the row.
- No speed-up of the leg.

## 4. Design

### The reading, diagnosed

The leg was read alone on 2026-12-03 and ended `FAILED (233 assertions)` with three failing checks,
all of `check_ac8_exits`. Each names the same two texts as exits below the trap with no row.

The scan reads every `exit` in command position below the line `trap cleanup EXIT`
(`tools/run-gates/run-gates.sh@4d21462399e0:2798`) and joins each to the table by its trimmed text
and its site count (`tools/run-gates/run-gates.runlog.test.sh@ff722fbe030e:1103`). A text with no
row is reported as unknown.

A probe ran the suite's own `scan_exit_sites` and `check_exit_table` over the live runner on
2026-12-03, outside the suite. It printed 21 sites and exactly the two unknown texts, with no
miscount and no stale row. PINNED, measured 2026-12-03 on node `a`.

| Text | Site | What it is |
|---|---|---|
| `exit 77` | `tools/run-gates/run-gates.sh@4d21462399e0:3587` | the last line of the inline `check_suite_grant` block |
| `echo "gates REFUSED — $ran/$ran legs passed$skipnote"; exit 77` | `tools/run-gates/run-gates.sh@4d21462399e0:6664` | the runner's own exit when the opt-in cut a held leg |

Both arrived with commit 6076f42ea, TOOL-aWarnedSuite-2, on 2026-11-17. That commit added the
refusal block to this suite's own head and added no row to its table.

### Product or suite

The defect is in the suite. Its table is the declared inventory of the runner's exits, and it went
stale against a deliberate product change.

The first site is reached only inside a subshell. The block's one call in the runner is `( check_suite_grant … )`
(`tools/run-gates/run-gates.sh@4d21462399e0:3616`), because the block exits to refuse. A subshell
runs no trap of the runner's, which is the class the table's six `exempt:` rows already name.

The second site is a real end of the runner. A leg that exits 77 is counted into `optins`
(`tools/run-gates/run-gates.sh@4d21462399e0:4641`), a green verdict with any such leg becomes
`REFUSED` (`tools/run-gates/run-gates.sh@4d21462399e0:6292`), and the runner exits 77. The EXIT
trap covers it, so it owes a run-log line, and no arm of the suite has ever read that line.

### The fix

Two rows join the table, in its TAB-separated form:

| Text | Count | Third field |
|---|---|---|
| `exit 77` | 1 | `exempt: check_suite_grant's refusal, called only in the hold pass's ( … ) subshell, from TOOL-aWarnedSuite-2, which runs no trap of the runner's` |
| `echo "gates REFUSED — $ran/$ran legs passed$skipnote"; exit 77` | 1 | `AC2 optin` |

The arm join owes every non-exempt row an arm that ran and saw its line, so the second row brings
its arm. In `check_ac2_honest`, beside the other honest-verdict bars and with its fixture script
under the same `$hv` directory outside the scratch clone:

1. Write a script that exits 77, and a manifest `ac2-optin` of one leg running it.
2. Run one bar over it with `run_bar`, with no `GATE_SELFTESTS` and no `CLAUDECODE`.
3. Check four things: the bar exits 77, the journal grew by one line, the line's `verdict` reads
   `REFUSED`, and its `rc` reads 77.
4. Call `add_arm_seen "AC2 optin"` under the same guard form the neighbouring arms use.

The leg-exits-77 route is chosen over the hold pass because it needs no session id, no grant file
and no tracked carrier in the scratch clone. The leg is counted into the bar's leg lines before its
result is read (`tools/run-gates/run-gates.sh@4d21462399e0:4579`), so the bar is not the empty one
that exits 2.

The floor moves with the four checks, 230 to 234, and its comment gains one line naming this unit.

### The exit-table probe

The probe below reads the suite's own table and scan and runs no arm. Saved under the run's scratch
directory as `exits-probe.sh` and run from the repository root, it is the direct check of S1 and S2.

```bash
#!/usr/bin/env bash
WORK=$(cd "$(dirname "$0")" && pwd)
T=tools/run-gates/run-gates.runlog.test.sh
eval "$(sed -n '/^scan_exit_sites() {/,/^check_ac8_exits() {/p' "$T" | sed '$d')"
check_exit_table tools/run-gates/run-gates.sh
echo "sites=$EXIT_SITES unknown=${EXIT_UNKNOWN:-none} miscount=${EXIT_MISCOUNT:-none} stale=${EXIT_STALE:-none}"
```

### Alternatives rejected

- Moving the inline block above the trap line, where the scan does not read. The block would leave
  the scan's sight with no row, which is the grader routed around.
- Editing the block so its last line is not an `exit`. It is a byte-identical copy of
  `tools/lib/suite-grant.sh`, held by the resolver suite's parity table.
- Teaching the scan to drop exits inside a function that is only called in a subshell. The scan
  reads text, not call sites, and a rule that guesses them would hide the next real exit.

### Files touched (estimate)

- `tools/run-gates/run-gates.runlog.test.sh`

## 5. Acceptance criteria

- **AC1** — When `bash exits-probe.sh` of section 4 runs from the repository root, it prints
  `sites=21 unknown=none miscount=none stale=none`.
  Red when: either row is absent or miscounted, where the base prints both texts under `unknown`.
  - `figure:` PINNED. 21 was measured on 2026-12-03 and moves only if the runner is edited, which
    this unit does not do.
- **AC2** — When `grep -c 'add_arm_seen "AC2 optin"' tools/run-gates/run-gates.runlog.test.sh`
  runs, it prints `1`.
  Red when: the row names an arm that nothing registers, where the arm join reports `[AC2 optin]`.
- **AC3** — When the leg runs alone at the fix commit, its log holds no `FAIL AC2` line for the
  `ac2-optin` bar: the bar exits 77 and writes one line whose `verdict` is `REFUSED` and whose `rc`
  is 77.
  Red when: the fixture leg exits 0, where the bar exits 0 and the first of the four checks fails.
  - `permission:` the main loop runs the leg; a role agent runs no suite.
- **AC4** — When `grep -c '^FLOOR_ASSERTIONS=234$' tools/run-gates/run-gates.runlog.test.sh` runs,
  it prints `1`, and the leg alone at the fix commit ends `PASS (237 assertions)` with exit 0.
  Red when: an arm stops asserting, where the count falls under the floor.
  - `permission:` the main loop reads the leg's last line.
  - `figure:` DERIVED. 237 is the base run's 233 plus the four checks of S3, and both last lines
    are read from the two runs' own logs.

## 6. Gates

The main loop observes the first leg below alone at the close, by its argv in
`tools/gate-legs.json` with `{prefix}` as `tools`. It owes exit 1 at the base and exit 0 at the fix
commit, with 237 assertions against 233. Both readings land under `build/`.

`run-gates run-log line` · `profile-bar selftest` · `measure-legs selftest` · `run-gates turnstile` · `run-gates adopter e2e` · `pre-push run-log line` · `policy fixtures`

New arm: tools/run-gates/run-gates.runlog.test.sh · covers AC3 · the fixture leg's script changed to exit 0, where the bar exits 0 and the arm's first check fails, or the row of S1 removed, where the scan names its text unknown · the floor 230 to 234

## 7. Open questions

- **F1 — May the table gain an `exempt:` row for the block's `exit 77`?**
  The build's rule allows no new exemption without the owner's explicit approval, and the suite's
  own word for a row that names no arm is `exempt:`. The row of S2 is such a row. Its ground is the
  one the six rows beside it state: the exit is reached only inside a subshell, which runs no trap
  of the runner's, so no run-log line exists for an arm to read.
  - (a) Add the row of S2 and the armed row of S1 with its arm. The leg goes green and checks four
    things more than at the base.
  - (b) Add neither row and list the leg in the owner-decision record with section 4 as its
    evidence.
  - (c) Add the armed row and its arm alone. The leg stays red on the one text `exit 77`, and that
    text goes to the owner-decision record.

  Recommendation: (a). The row classifies an exit that can write no line; it excuses no check the
  leg makes today, and the scan still reports any second site of the same text as a miscount. This
  run holds no mandate, so the pick is the owner's.

  RESOLVED (owner, 2026-12-03): (a)

## 8. Revision log

- rev-1 · 2026-12-03 · initial draft.
- rev-2 · 2026-12-03 · §7 · F1 resolved by the owner, who typed "Approve rows", option (a); the mark
  stands in F1's own span and the header carries `ratified 2026-12-03`. No scope item, criterion,
  gate or design choice moves.

## 9. Reuse audit

The seam is the suite's own exit table and its arm registry, `ARMS_SEEN` with `add_arm_seen`, in
`tools/run-gates/run-gates.runlog.test.sh`; the unit adds two rows and one arm in the forms already
there and builds no mechanism. `tools/codebase-map/reuse_lookup.py "the runner's exits below the trap
joined to a table of rows by text and count"` ranked only generic row helpers of other suites, so
no shared seam exists outside this file. Recall returned the build's own roster row and the
TOOL-aWarnedSuite-2 records for the opt-in cut.

Recall terms used: exit-scan trap exits.tsv opt-in refused inline parity resolve_python
guarded_write junction symlink skeleton coproc reserved leak-rows red twin
