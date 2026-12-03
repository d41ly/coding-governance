# TOOL-aMendedHold-27 — the leak table holds the one spelling only the leak rows' coproc step answers

**Status:** CLOSED · rev-1 · 2026-12-03 · node a · Tier-1 · base 41554698 · streams tooling · order 26

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-03-build-TOOL-aMendedHold-27-widen-3.md](../build/2026-12-03-build-TOOL-aMendedHold-27-widen-3.md) | widen | — |
| [2026-12-02-prompt-TOOL-aMendedHold-1-brief.md](../prompts/2026-12-02-prompt-TOOL-aMendedHold-1-brief.md) | research | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |
| [2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md](../reviews/2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md) | diff-review | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |

<!-- /gen:spec-records -->

## 1. Goal

The leg `scratch-guard self-test` fails one red twin: with the coproc step of the leak rows removed,
every row of its table still answers right. The shared command scanner now steps the bare word
`coproc` first, so the table's two coproc rows no longer reach that step, and the one spelling that
still does is not in the table. The table gains that row, so the twin sees a wrong answer again. The
leg's exit stays 1 on a second cause this unit does not own, which section 3 states.

## 2. Scope (IN)

- **S1** — The `hits` table of the leak-table program in `tools/hooks/scratch-guard.test.sh` gains
  the row `/usr/bin/coproc tail -f x`, wanting `R2`. Observed by AC1.
- **S2** — The verdict count that `check_leak_lines` owes the table's output rises from 149 to 150.
  Observed by AC2.
- **S3** — Nothing else of the suite and nothing of the product moves: no entry of `steps`, no
  other row, and no line of `tools/hooks/leak-rows.js` or `tools/hooks/scratch-guard.js`. Observed
  by AC3.

## 3. Non-goals (OUT)

- **The suite's death on `sgg_rc` is not closed by this unit.** The log of 2026-12-03 ends
  `line 3087: sgg_rc: unbound variable`. The suite runs under `set -u`, and its first call of
  `run_grant_hook` sits inside a command substitution
  (`tools/hooks/scratch-guard.test.sh@ee848fd73689:3086`), so the `sgg_rc` the function sets is
  lost with the subshell and the next line reads a name never set. That is a second cause in the
  suite, apart from the twin. The build's rule is one cause to one unit and no roster row names it.
  Every arm below that line has not run on this tree, so what it reads is unknown.
- No edit to the `steps` entry `the coproc step` or to how a twin is judged. The twin is the grader
  that reads red, and it is right.
- No removal of the leak rows' own coproc step. Section 4 sets down that option and why it lost.
- No speed-up of the leg.

## 4. Design

### The reading, diagnosed

The leak-table program is a here-document of the suite, run by `node` with the hooks directory as
its argument. For each entry of `steps` it writes a copy of `tools/hooks/leak-rows.js` with one
piece of text replaced, and owes that some row of the table then answers wrong
(`tools/hooks/scratch-guard.test.sh@ee848fd73689:2846`). The entry `the coproc step` replaces
`(coproc|setsid)$` by `(coprocX|setsid)$` (`tools/hooks/scratch-guard.test.sh@ee848fd73689:2807`).

The program was extracted and run outside the suite on 2026-12-03. It printed 149 verdict lines and
one `FAIL`, the roster's reading. PINNED, measured on node `a`.

The step it removes is one line of `leak-rows.js#scanSimple`
(`tools/hooks/leak-rows.js@5812d6ddaf75:78`). It matches a command head that is `coproc` or
`setsid`, bare or behind a path, and scans the words after it as a command. `scanSimple` takes its
heads from the scanner with reserved words stepped, and the scanner's list of them holds `coproc`
(`tools/hooks/scratch-guard.js@d553ac728416:2416`). A probe on 2026-12-03 printed the head the
scanner answers for each spelling:

| Command | Head the scanner answers | Row today |
|---|---|---|
| `coproc tail -f /dev/null; echo ok` | `tail`, with `coproc` stepped | `R2` |
| `coproc W { tail -f x; }` | `tail`, with `coproc` and `{` stepped | `R2` |
| `/usr/bin/coproc tail -f x` | `/usr/bin/coproc` | `R2` |
| `setsid tail -f x > o &` | `setsid` | `R2` |

The first two are the table's coproc rows. Their head is already `tail` when the leak rows see it,
so the step never fires for them and its removal changes neither. The third reaches the step and no
row holds it.

`coproc` joined the scanner's list with commit f797dc363, TOOL-dBoundRoles-87, on 2026-11-24. The
leak rows and this twin arrived with commit a553d650b, TOOL-aTetheredBrood-4, on 2026-11-25, on a
line of work that did not hold the first commit. On that line the bare rows reached the step. The
merge of the two left the twin with no row that does.

### Product or suite

The defect is in the suite. The scanner's stepping is a deliberate product change by a landed unit.
The step in `leak-rows.js` still answers a spelling its own pattern admits, a head behind a path,
and the table went stale: it holds no row for the one input the step alone decides. The twin says
exactly that, and it is right to.

### The fix

One row joins `hits`, beside the two coproc rows:

```js
['/usr/bin/coproc tail -f x', 'R2'],
```

The program prints one more `AC1` verdict line for it, so the count `check_leak_lines` owes moves
from 149 to 150 on the one line that names it
(`tools/hooks/scratch-guard.test.sh@ee848fd73689:2923`).

The fix was probed on 2026-12-03 over a scratch copy of the extracted program with that one row
added and no edit to the tree. It printed 150 verdict lines and no `FAIL`, among them `ok` for the
new row and `ok` for `red twin: with the coproc step removed a table answers wrong`. PINNED,
measured on node `a`.

The leg checks more than it did: one more row, and a twin that passes on a real wrong answer. With
the step removed the new row answers `null`, which a second probe read from a copy of
`leak-rows.js` without it.

### The leak-table probe

Run from the repository root with the run's scratch directory as `$S`, this runs the suite's
embedded program alone. It reads the tree, writes its copies under `$S/breaks`, and runs no other
arm.

```bash
mkdir -p "$S/breaks"
sed -n "/<<'LEAKJS'\$/,/^LEAKJS\$/p" tools/hooks/scratch-guard.test.sh | sed '1d;$d' > "$S/leak-table.js"
node "$S/leak-table.js" "$PWD/tools/hooks" "$S/breaks" > "$S/table.out" 2>&1
grep -c '^ok  \|^FAIL' "$S/table.out"; grep -c '^FAIL' "$S/table.out"; grep 'coproc' "$S/table.out"
```

### Alternatives rejected

- Deleting the coproc half of the step from `leak-rows.js`, re-pointing the twin at the scanner's
  reserved word, and adding a twin for `setsid`. Probed on 2026-12-03: with the half deleted every
  row still answers right, a `setsid` twin sees one wrong row, and a scanner copy without the word
  sees two. It lost because it edits the twin that reads red, and because it moves a product answer:
  `/usr/bin/coproc tail -f x` reads `R2` today and `null` with the half deleted. The step doing work
  the scanner also does is left for the owner as an observation, not as work of this build.
- Replacing both words in the twin's mutation, so the `setsid` row answers wrong. The coproc step
  would stay unobserved under a twin that names it.
- Removing the entry from `steps`. That is a deleted assertion.

### Files touched (estimate)

- `tools/hooks/scratch-guard.test.sh`

## 5. Acceptance criteria

- **AC1** — When the leak-table probe of section 4 runs, `table.out` holds the lines `ok
  TOOL-aTetheredBrood-4 AC1 /usr/bin/coproc tail -f x -> R2` and `ok   TOOL-aTetheredBrood-4 AC1-AC3
  red twin: with the coproc step removed a table answers wrong`, and its two counts print `150` and
  `0`.
  Red when: the row is absent, where the base prints `149` and `1` and the twin's line begins
  `FAIL`.
  - `figure:` PINNED. 149 was measured on 2026-12-03, and 150 is that count plus the one row.
- **AC2** — When `grep -c 'check_leak_lines "$sglk/table.out" 150 ' tools/hooks/scratch-guard.test.sh`
  runs, it prints `1`.
  Red when: the owed count stays 149, where the suite reports 150 verdict lines against 149 wanted.
- **AC3** — When `git diff --numstat 41554698f -- tools/hooks/` runs, it prints one line: `2`, `1`
  and the suite's path.
  Red when: the diff touches `leak-rows.js`, `scratch-guard.js`, or a third line of the suite.
  - `figure:` PINNED. One row added and one count line changed, read 2026-12-03.
- **AC4** — When the leg runs alone at the fix commit, its log holds the twin's line beginning `ok`
  where the base log's begins `FAIL`, and holds no other line beginning `FAIL` above the `sgg_rc`
  line.
  Red when: the twin's line begins `FAIL`.
  - `permission:` the main loop runs the leg; a role agent runs no suite.
  - `fixture:` the leg's exit stays 1 while the suite dies on `sgg_rc`, so this criterion reads the
    log's lines and not the exit. The suite prints no count before it dies, so the `ok` lines of the
    two logs are counted instead: 945 at the base, and 947 owed, one for the row and one for the
    twin.
  - `figure:` DERIVED. Both counts are `grep -c '^ok'` over the two runs' own logs.

## 6. Gates

The main loop observes the first leg below alone at the close, by its argv in
`tools/gate-legs.json` with `{prefix}` as `tools`. It owes the twin's line `ok` at the fix commit
against `FAIL` at the base. Its exit is 1 at both, on the second cause section 3 states, which goes
to the build's record as a cause with no unit. Both readings land under `build/`.

`scratch-guard self-test` · `hook destinations self-test` · `verifier fan-out self-test` · `review-join self-test`

New arm: tools/hooks/scratch-guard.test.sh · covers AC1 · the new row's wanted answer changed to `R1`, where its `AC1` line reads `FAIL`, or the row removed, where the coproc twin reads `FAIL` as at the base · the table's verdict count 149 to 150

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-03 · initial draft.

## 9. Reuse audit

The seam is the leak-table program's own `hits` table and its `steps` twins in
`tools/hooks/scratch-guard.test.sh`; the unit adds one row in the table's form and builds nothing.
`tools/codebase-map/reuse_lookup.py "a shell reserved word stepped before a command head in the leak
rows"` ranked row helpers of other suites and nothing of the hooks kit, so the table is the only
place a leak row is declared. Recall returned the TOOL-dBoundRoles-87 spec and acceptance ledger for
the scanner's reserved words, and TOOL-aTetheredBrood-12, an earlier unit that closed a twin the
same way: a row that fails without the step.

Recall terms used: exit-scan trap exits.tsv opt-in refused inline parity resolve_python
guarded_write junction symlink skeleton coproc reserved leak-rows red twin
