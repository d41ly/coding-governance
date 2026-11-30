# TOOL-aTetheredBrood-11 — a substitution opened inside a heredoc body stays inside it, and every recursive walk of the leak rows has a cost and depth row

**Status:** CLOSED · rev-1 · 2026-11-26 · node a · Tier-1 · base 3d6c1702 · streams tooling · order 8

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-26-build-TOOL-aTetheredBrood-11-1-acceptance-ledger.md](../build/2026-11-26-build-TOOL-aTetheredBrood-11-1-acceptance-ledger.md) | journal | — |
| [2026-11-26-build-TOOL-aTetheredBrood-11-widen-7.md](../build/2026-11-26-build-TOOL-aTetheredBrood-11-widen-7.md) | widen | — |
| [2026-11-26-prompt-TOOL-aTetheredBrood-11-1-spec-writer.md](../prompts/2026-11-26-prompt-TOOL-aTetheredBrood-11-1-spec-writer.md) | journal | — |
| [2026-11-26-prompt-TOOL-aTetheredBrood-11-2-builder.md](../prompts/2026-11-26-prompt-TOOL-aTetheredBrood-11-2-builder.md) | journal | — |
| [2026-11-26-prompt-TOOL-aTetheredBrood-11-brief.md](../prompts/2026-11-26-prompt-TOOL-aTetheredBrood-11-brief.md) | research | TOOL-aTetheredBrood-12 TOOL-aTetheredBrood-13 |

<!-- /gen:spec-records -->

## 1. Goal

Closes H1 of the closing review's round 2
(`reviews/2026-11-26-review-TOOL-aTetheredBrood-1-closing-diff-round2.md`, ids 3 and 5). A `$(` met
inside an unquoted heredoc body re-enters that body's span and never closes, so ordinary commands
are refused, a long body throws and fails the hook open, and many such heredocs stall a tool call.
After this unit the substitution ends inside its body, and the scratch-guard self-test holds every
recursive walk of `tools/hooks/leak-rows.js` to a cost and depth row.

## 2. Scope (IN)

- **S1** — The nested level `scanQuoted` opens for a `$(` in a heredoc body skips the span it
  opened in and walks no further than that span's end. Observed by AC1, AC2 and AC3.
- **S2** — A backtick pair met in a heredoc body ends at that body's end. Observed by AC3.
- **S3** — `scanExpansions` joins the exports of `leak-rows.js`, so the suite can read a body.
  Observed by AC1.
- **S4** — The leak table gains the body row, four miss rows and three `steps` twins, one per guard
  S1 and S2 add. Observed by AC1, AC2, AC3 and AC7.
- **S5** — The leak table gains eight cost and depth rows, each run in a `node` child under a
  ceiling, and one verdict that the rows name every recursive walk the source holds.
  Observed by AC4, AC5 and AC6.

## 3. Non-goals (OUT)

- Every other finding of round 2. H2 is TOOL-aTetheredBrood-12's, and M1 to M4, L1 and L2 are
  TOOL-aTetheredBrood-13's, including the `lastIndexOf` recovery of a span's opener and the
  arithmetic `<<`.
- Any edit of `tools/hooks/scratch-guard.js`. The spans it hands over are unchanged.
- The cost of deep nesting, which does not grow with a flat count. Nesting thousands deep still
  throws, as the ponytail note on `scanCode` says.
  1000 double-quoted levels take about 2.8 s at unit 10's code and the prototype alike. (PINNED)
- The span lookup's cost per character, which grows with the number of heredocs.
  5000 heredocs in one command take about 3.0 s, and the 30 of AC5 about 5 ms. (PINNED)
- Bounding the single-quote, double-quote and comment arms of `scanCode` by the body's end. A
  nested level's loop stops at its end and returns it, so what an arm walks past the end is never
  part of a body. Only its cost is, once per level.
- A hook timeout in `.claude/settings.json`.

### Edges

- **consumes-from** `TOOL-aTetheredBrood-10` — the `scanExpansions` walk and the leak table's
  generated rows and `steps`, which this unit amends.
- **hands-off** `TOOL-aTetheredBrood-12` — the comment rows and the comment twin land after this
  unit, on the verdict count it leaves.
- **hands-off** `TOOL-aTetheredBrood-13` — the carried opener index, the arithmetic skip and the
  twins for the walk's older guards. The three guards this unit adds carry their own twins.

## 4. Design

### Where the code was read

At `8efcea31`, the run's branch tip, over the blobs the review cites: `leak-rows.js` `6b69a7d2`,
`scratch-guard.test.sh` `d153adda` and `scratch-guard.js` `d6fb43ad`. Every probe below ran on
node a on 2026-11-26 from scratch copies of those two hook files. Each started only its own `node`.

- `scanQuoted` calls `scanCode(i + 2, null, true)` for a `$(` (`tools/hooks/leak-rows.js@6b69a7d2:184`).
  The nested level's first lookup finds the span it stands in, because its opener is recorded
  (`tools/hooks/leak-rows.js@6b69a7d2:198`). It walks that span again and keeps on to the end of the
  command (`tools/hooks/leak-rows.js@6b69a7d2:212`).
- `scanBacktick` walks to the next backtick anywhere in the text
  (`tools/hooks/leak-rows.js@6b69a7d2:174`).
- Spans never nest. `scratch-guard.js#scanHeredocBodies` resumes its search past each body, so an
  opener inside a body is text.
- The hook calls `checkLeak` on every Bash call and reads a throw as no hit
  (`tools/hooks/scratch-guard.js@d6fb43ad:2392`).
- The leak table is the `LEAKJS` driver (`tools/hooks/scratch-guard.test.sh@d153adda:1994`). Its
  `steps` copy `leak-rows.js` with one text replaced, and each copy must answer the table wrong
  (`tools/hooks/scratch-guard.test.sh@d153adda:2060`). `check_leak_lines` wants 58 verdict lines
  (`tools/hooks/scratch-guard.test.sh@d153adda:2079`).

### S1 and S2, the body bound

`scanCode` gains a fourth parameter, `end`, defaulting to `text.length`. It records the position it
opened at, walks while `i < end`, and returns `end` where it returns `text.length` today. Its span
lookup skips a span that holds the position the level opened at. In `scanQuoted`, the `$(` arm
passes its own `end` to `scanCode`. `scanBacktick` takes an `end` and stops there, and both of its
callers pass theirs.

A nested level opened in a body therefore cannot re-enter that body, cannot reach a later span, and
cannot return a position past the body. A top-level `"$(...)"` keeps `end` at `text.length`, so its
walk is unchanged. The prototype changes eleven lines of the walk, and S3 one export line.

| command | unit 10 | prototype |
|---|---|---|
| `scanExpansions` over `cat <<EOF\n$(date)\nEOF\nls` | body `date)\nEOF\nls` | body `date` |
| `cat > watch.sh <<EOF\nLOG=$(pwd)/app.log\ntail -f "$LOG"\nEOF` | R2 | none |
| `cat <<EOF > r.txt\nBuilt $(date)\nread x < <(sleep 5)\nEOF` | R1 | none |
| `cat <<EOF\nX=$(pwd)\ntail -f x\nEOF` | R2 | none |
| `cat <<EOF\nX=$(pwd)\nread < <(sleep 5)\nEOF` | R1 | none |
| `cat <<EOF\n$(echo it's\nEOF\necho '; tail -f x; '` | R2 | none |
| ``cat <<EOF\n`echo it's\nEOF\necho '; tail -f x; '`` | R2 | none |
| `cat <<EOF\n$(tail -f x \| grep -m1 y)\nEOF` | R2 | R2 |

Bash reads a body to its terminator before it expands it, so a substitution cannot outlast its
body: Git Bash on node a ran the `it's` body as a failed substitution and then the line after
`EOF`. The two `it's` rows are each decided by one half alone. Without the `end` passed to the
nested level, the first answers R2. Without the `end` passed to `scanBacktick`, the second does.
With the span skip removed, the four refusal rows above them answer R2, R1, R2 and R1, as at unit
10's code. The committed table answered 58 of 58 `ok` over the prototype.

### S4, the rows and twins

The four commands of the middle rows of the table above join `misses`. A body verdict asserts that
`real.scanExpansions` over `cat <<EOF\n$(date)\nEOF\nls` answers the texts `['date']`. It prints
FAIL on its own line when the export is absent, so the driver never dies. Three `steps` twins join
the eight:

| twin | the text it takes out |
|---|---|
| `the heredoc-body skip` | the lookup's clause that skips the span holding the level's start |
| `the heredoc-body end` | the `end` the `$(` arm of `scanQuoted` passes to `scanCode` |
| `the backtick end` | the `end` the backtick arm of `scanQuoted` passes to `scanBacktick` |

Each twin's text must stand once in the file, as the driver already requires. The backtick call in
`scanCode` is spelled the same, so the third twin's text carries the `text[i] === '`'` test of
`scanQuoted`'s arm.

### S5, the cost and depth rows

A walk is RECURSIVE when it reaches itself in the call graph of `leak-rows.js`, read from its text
by this predicate:

- A definition is a line opening with `function <name>(` or `const <name> = (...) =>`, after its
  indent.
- Its body is its own line when that line does not end in `{`. Otherwise it is every line up to the
  first line that is its indent followed by `}`.
- A definition calls another when the other's name, then `(`, stands in its body after its own name,
  with no identifier character before it.

Over the branch tip the predicate names five walks: `scanCode`, `scanQuoted`, `scanLevel`,
`scanSimple` and `checkLone`. Over `0a8c6151`, before `scanExpansions`, it names three. That count
is DERIVED from the predicate. A body cut at the next definition instead named `checkOpener` and
`scanLeakFiles` as well, which is why a body is bounded by its indent.

Each cost row names the walks it drives. One verdict asserts that the union of those names equals
the derived set and is not empty. A walk added or renamed without a row turns it red.

| row | command | walks named |
|---|---|---|
| unquoted | `x=$(date); `, 5000 times | `scanCode` |
| double-quoted | `x="$(date)"; `, 5000 times | `scanQuoted` `scanCode` `scanLevel` |
| backtick | ``x=`date`; ``, 5000 times | `scanLevel` |
| one heredoc | `cat <<EOF\n`, then `echo $(date)\n` 5000 times, then `EOF` | `scanQuoted` `scanCode` |
| thirty heredocs | `cat <<EOF\nline $(date) j\nEOF\n`, 30 times | `scanQuoted` `scanCode` |
| `-c` body | `bash -c 'date'; `, 5000 times | `scanLevel` |
| `setsid` | `setsid date; `, 5000 times | `scanSimple` |
| process substitution | `cat <(bash -c 'date'); `, 5000 times | `checkLone` |

Each row runs in its own child, `spawnSync(process.execPath, ['-e', <child>])`, under a ceiling.
The command goes in on standard input, as JSON beside the hooks folder and the path of the
`leak-rows.js` under test, since the longest row is past the Windows argument limit.
The child requires both files, times one `checkLeak` with `process.hrtime.bigint`, and prints the
milliseconds. A row is `ok` when the child exits 0 and printed less than the bound. Otherwise its
FAIL names the cause: killed at the ceiling, the first line of what it threw, or the time it took.
The child starts nothing, and `spawnSync` ends it at the ceiling before it returns.

| figure | value | why |
|---|---|---|
| the bound, on the child's own timing | 1 s (PINNED) | the review's |
| the ceiling, `spawnSync`'s `timeout` | 10 s (PINNED) | a choice, ten times the bound |
| the flat count | 5000 (PINNED) | unit 10's code threw from 3500 lines and not at 3000 |
| the longest row | 115000 characters (DERIVED) | the process substitution, 23 characters 5000 times |
| the rows at the prototype | 5 ms to 243 ms (PINNED) | the process substitution the slowest |
| a child's start, not timed | about 110 ms (PINNED) | the thirty-heredoc row's wall time less its timing |

The PINNED figures were measured on node a on 2026-11-26. At unit 10's code the one-heredoc row
throws `RangeError` and the thirty-heredoc row is killed at the ceiling. The other six rows answer
`ok` there too.

### What the rows do not check

- That a row reaches the walks it names. The names are a declaration, and the coverage verdict reads
  them as written.
- A recursive call through a callback, a method or a definition form outside the two above, or a
  body formatted off the file's indent. The predicate misses each one.
- Six of the eight cost rows have never been red, because no code re-enters a region there today.
  They are tripwires for the next walk that does, and the two heredoc rows are the arm's seen red.
- Cost on a host slower than node a. The slowest row has about four times its time as headroom
  under the bound, a ratio DERIVED from the table above.

### Inventory

The driver's two new helpers, `scanRecursiveWalks(text)` for the predicate and
`checkCostRow(row)` for one child, live inside the `LEAKJS` heredoc. `leak-rows.js` mints nothing.

### Files touched (estimate)

- `tools/hooks/leak-rows.js`
- `tools/hooks/scratch-guard.test.sh`

### Alternatives rejected

- **Timing the rows in the driver's own process**: unit 10's code does not return from thirty
  heredocs in time to be read, so the row could not be seen red. A child under a ceiling turns a
  hang into a FAIL line. The review measured 39.6 s for twenty heredocs. (PINNED)
- **A sixteen-heredoc row in-process**, red at unit 10's code: the brief names 30, and a later
  regression that hangs would still stall the suite. Sixteen took about 2.7 s there. (PINNED)
- **A twin for the whole fix instead of one per guard**: a single twin cannot show that each guard
  decides a row, which is the class the round's M3 and M4 name.
- **One child for every row**: a hang on one row would cost the verdicts of the rows after it.

## 5. Acceptance criteria

Each probe calls the kit's own functions from a scratch script over a copy of the hook files, and
starts no process but its own `node` and the children AC4 to AC6 name.

- **AC1** — When a scratch script calls `scanExpansions` over `cat <<EOF\n$(date)\nEOF\nls`, it
  answers one body, `date`, at offset 12.
  Red when: the nested level re-enters the span it opened in and walks past its end, and the body
  is `date)\nEOF\nls`, as at unit 10's code.
- **AC2** — When `checkLeak` reads `cat <<EOF\nX=$(pwd)\ntail -f x\nEOF`, its R1 twin
  `cat <<EOF\nX=$(pwd)\nread < <(sleep 5)\nEOF`, and the review's two commands, it answers null
  for each. It still answers R2 for `cat <<EOF\n$(tail -f x | grep -m1 y)\nEOF`.
  Red when: the span skip is taken out, and the four answer R2, R1, R2 and R1.
- **AC3** — When `checkLeak` reads `cat <<EOF\n$(echo it's\nEOF\necho '; tail -f x; '` and its
  backtick twin, it answers null for both.
  Red when: the nested level is not passed the body's end and the first answers R2, or
  `scanBacktick` is not and the second does.
- **AC4** — When a child times `checkLeak` over one heredoc holding `echo $(date)` 5000 times, it
  exits 0 under the bound of §4.
  Red when: the nested level re-enters its span, and the child throws `RangeError`, as at unit 10's
  code.
  figure: 5000 is PINNED, the throw measured from 3500 lines on node a on 2026-11-26.
- **AC5** — When a child times `checkLeak` over `cat <<EOF\nline $(date) j\nEOF\n` 30 times, it
  exits 0 under the bound of §4.
  Red when: each heredoc's `$(` re-walks the ones after it, and the child is killed at the ceiling,
  as at unit 10's code.
  figure: 30 and the bound are the review's, PINNED.
  cost: the ceiling of §4, at the red observation.
- **AC6** — When `scanRecursiveWalks` reads `tools/hooks/leak-rows.js`, it answers the five walks,
  and the cost rows name exactly that set. Each of the eight rows exits 0 under the bound in its
  child.
  Red when: it reads the `leak-rows.js` of `0a8c6151`, and the set is three walks the rows do not
  equal.
  figure: five is DERIVED by the predicate.
- **AC7** — When a scratch script makes a copy of `leak-rows.js` per twin of §4 and calls
  `checkLeak` over that twin's row, the skip copy answers R2 for `cat <<EOF\nX=$(pwd)\ntail -f x\nEOF`,
  the end copy R2 for the `$(echo it's` row, and the backtick copy R2 for its twin.
  Red when: a twin's text matches nothing in the file, so its copy keeps the guard and its row
  answers null.

## 6. Gates

The kit's suites are the main loop's to run at the close.

`scratch-guard self-test` · `hook destinations self-test` · `agent-cap self-test` · `verifier fan-out self-test` · `review-join self-test`

New arm: tools/hooks/scratch-guard.test.sh · covers AC1 AC2 AC3 AC4 AC5 AC6 AC7 · the new rows, twins and cost rows run over unit 10's `leak-rows.js`, blob `6b69a7d2`, where AC1 to AC3 answer wrong, the one-heredoc row throws and the thirty-heredoc row is killed at its ceiling · the count of verdict lines, 58 to 75, DERIVED from the 17 lines this unit adds

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-11-26 · initial draft.

## 9. Reuse audit

- `python tools/codebase-map/reuse_lookup.py "bound a nested scan to the region it opened in, and time a walk over many flat repeats under a ceiling in a child process"`
  ranked generic names. The seam extended is the one §4 reads: `leak-rows.js#scanExpansions` with
  its inner `scanCode`, `scanQuoted` and `scanBacktick`, and the `LEAKJS` driver's `steps` and
  `check_leak_lines` in the scratch-guard self-test.
- Two candidates were read and do not fit. `tools/lib/needs_graph.py#scan_cycles` finds cycles, but
  it is Python under the gov-internal `tools/lib/`, and the driver is `node`, where the reach test is
  two lines. `tools/codebase-map/map_lib.py#scan_js_definitions` names JS definitions but neither
  their body extents nor their calls, which are the predicate's whole work.
- The recall probe also ranked `TOOL-dRankedPlan-75`, a substitution span in a heredoc body. It is a
  DEFERRED spec over `tools/loop/ratify.py`, a Python scanner of another kit, so no seam fits there.
- Recall terms used: `scanExpansions scanCode scanQuoted heredoc span re-enter recursion RangeError fail-open stall cost-row leak-rows nested-walk`
