# TOOL-aTetheredBrood-12 — the comment skip of the leak rows' walk has a row that fails without it, and a twin that removes it

**Status:** CLOSED · rev-2 · 2026-11-26 · node a · Tier-1 · base 3d6c1702 · streams tooling · order 9 · ratified 2026-11-26

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-26-build-TOOL-aTetheredBrood-12-widen-8.md](../build/2026-11-26-build-TOOL-aTetheredBrood-12-widen-8.md) | widen | — |
| [2026-11-26-prompt-TOOL-aTetheredBrood-11-brief.md](../prompts/2026-11-26-prompt-TOOL-aTetheredBrood-11-brief.md) | research | TOOL-aTetheredBrood-11 TOOL-aTetheredBrood-13 |
| [2026-11-26-prompt-TOOL-aTetheredBrood-12-1-spec-writer.md](../prompts/2026-11-26-prompt-TOOL-aTetheredBrood-12-1-spec-writer.md) | journal | — |
| [2026-11-26-prompt-TOOL-aTetheredBrood-12-2-builder.md](../prompts/2026-11-26-prompt-TOOL-aTetheredBrood-12-2-builder.md) | journal | — |

<!-- /gen:spec-records -->

## 1. Goal

Closes H2 of the closing review's round 2
(`reviews/2026-11-26-review-TOOL-aTetheredBrood-1-closing-diff-round2.md`, id 6). The walk in
`leak-rows.js#scanExpansions` skips a comment, and no row of the leak table fails when that skip is
gone, because the generated comment row `ls # $(<idiom>)` holds nothing the walk would report.
After this unit, removing the skip turns the table's driver red on a row the table wants null.

## 2. Scope (IN)

- **S1** — The generated idle context `` (i) => `ls # $(${i})` `` becomes two contexts the walk would
  report without its comment skip: `` (i) => `ls # "$(${i})"` `` and ``(i) => `ls # \`${i}\` ` ``.
  Each is applied to both idioms, so the table gains two miss rows. Observed by AC1.
- **S2** — The `steps` table gains the twin `the comment skip of the walk`, which makes the comment
  branch of `scanCode` never taken. Observed by AC2.
- **S3** — Three miss rows and three twins, one pair per escape skip of the walk, so every skip
  branch of `scanExpansions` has a twin that reds (§7 F1). Observed by AC3.
- **S4** — The `check_leak_lines` want for `table.out` rises by the 9 verdict lines S1 to S3 add,
  from the 75 TOOL-aTetheredBrood-11 leaves to 84. Observed by AC4.

## 3. Non-goals (OUT)

- Any edit of `tools/hooks/leak-rows.js` or `tools/hooks/scratch-guard.js`. The skips are right;
  their checks are missing.
- The comment branch's boundary condition, a `#` read as a comment only after a blank or an
  operator. It is a guard of the walk, and the brief's item 5 gives every disjunct and guard of the
  walk to TOOL-aTetheredBrood-13.
- The hand-written miss row `ls # tail -f x; read < <(tail -f x)` and the twin `the comment cut`.
  They check `buildLeakView`'s comment cut, and that twin reds today.
- The skip branches of the other scanners: `buildCommandView`, `scanSubstitutions` and
  `extractShellBodies`. H2 names the walk alone.
- `help/process-cleanup.md`. It already says text in a comment is not refused, and no behaviour
  moves.
- The twins of the walk's other branches, the single-quote skip and the quoted heredoc skip
  included. TOOL-aTetheredBrood-13 writes them, and its population counts this unit's four.

### Edges

- **consumes-from** `TOOL-aTetheredBrood-11` — the leak table at 75 verdict lines and eleven twins,
  and the walk with its `end` bound. This unit raises that want, and its twins name the walk's text
  as unit 11 leaves it.
- **hands-off** `TOOL-aTetheredBrood-13` — the four skip twins this unit writes, which complete the
  set of the walk's branches unit 13's §4 closes. Every other disjunct and guard of the walk, the
  comment branch's boundary condition included, is unit 13's.

## 4. Design

### Where the code was read

At `8efcea31`, whose `leak-rows.js` blob is `6b69a7d2` and `scratch-guard.test.sh` blob is
`d153adda`, the blobs the review cites. Every probe below ran on node a on 2026-11-26 from a
scratch copy of the driver, over the landed `leak-rows.js` and copies of it. None started a
process.

- The walk's top level is `scanCode`. It skips, in order: a heredoc span whose delimiter is quoted,
  a backslash and the character after it, a single-quoted run, and a comment to the end of its line
  (`tools/hooks/leak-rows.js@6b69a7d2:199`, `tools/hooks/leak-rows.js@6b69a7d2:200`,
  `tools/hooks/leak-rows.js@6b69a7d2:201`, `tools/hooks/leak-rows.js@6b69a7d2:204`).
- An unquoted `$(` falls to `scanCode`'s last branch and is never reported
  (`tools/hooks/leak-rows.js@6b69a7d2:206`). So `ls # $(<idiom>)` answers null with or without the
  comment skip.
- `scanQuoted` skips a backslash pair inside a double-quoted run or an unquoted heredoc body
  (`tools/hooks/leak-rows.js@6b69a7d2:181`). `scanBacktick` skips one while it looks for the
  closing backtick (`tools/hooks/leak-rows.js@6b69a7d2:174`).
- The driver is the `LEAKJS` heredoc of the self-test. Its generated idle contexts are
  `tools/hooks/scratch-guard.test.sh@d153adda:2036`, its `steps` table starts at
  `tools/hooks/scratch-guard.test.sh@d153adda:2060`, and its want is 58 at
  `tools/hooks/scratch-guard.test.sh@d153adda:2079`.
- A twin whose `from` text stands other than once in `leak-rows.js` prints FAIL naming the count,
  so a drifted twin reds rather than passing
  (`tools/hooks/scratch-guard.test.sh@d153adda:2072`).

### The probe

Each skip branch was made never taken in a copy of `leak-rows.js`, and each copy was asked the
landed table through the driver's own `scanWrong`.

| skip branch | a twin over the base rows | the row that decides it |
|---|---|---|
| quoted heredoc span, `scanCode` | red | already in the table; unit 13 writes its twin |
| single quote, `scanCode` | red | already in the table; unit 13 writes its twin |
| comment, `scanCode` | green | S1's four rows |
| backslash, `scanCode` | green | `echo \"'$(tail -f x)'\"` |
| backslash, `scanQuoted` | green | `echo "\$(tail -f x)"` |
| backslash, `scanBacktick` | green | ``echo "`echo \``" '$(tail -f x)'`` |

The population is six branches, DERIVED by reading the skips of the three functions above. A twin
of four of them stays green over the table as it stands. The comment one is H2. The three escape
skips are H2's class and fall under the review's left-shift gate for H2 (§7 F1).

Against the landed file each row answers null, which is what bash does: none of them runs a `tail`.
Against its branch's copy each answers R1 or R2:

| row | landed | comment skip off |
|---|---|---|
| `ls # "$(read -t 5 < <(tail -f /dev/null))"` | null | R1 |
| ``ls # `read -t 5 < <(tail -f /dev/null)` `` | null | R1 |
| `ls # "$(tail -f x \| grep -m1 y)"` | null | R2 |
| ``ls # `tail -f x \| grep -m1 y` `` | null | R2 |
| `ls # $(tail -f x \| grep -m1 y)`, the base row | null | null |

The base row is dropped, not kept beside the two new ones. Its only twin, `the comment cut`, is
also reddened by the hand-written miss `ls # tail -f x; read < <(tail -f x)`, measured with the
base row absent.

### The edit

All of it is inside the `LEAKJS` heredoc of `tools/hooks/scratch-guard.test.sh`, which is quoted,
so the shell expands none of it. The lines as JavaScript source:

```js
const idles = [(i) => `echo '$(${i})'`, (i) => `cat <<'EOF'\n$(${i})\nEOF`, (i) => `ls # "$(${i})"`, (i) => `ls # \`${i}\``]
misses.push("echo \\\"'$(tail -f x)'\\\"", "echo \"\\$(tail -f x)\"", "echo \"`echo \\``\" '$(tail -f x)'")
  "the comment skip of the walk": ["else if (ch === '#' && ", "else if (false && "],
  "the escape skip of the walk": ["else if (ch === '\\\\') i += 2", "else if (false) i += 2"],
  "the escape skip in double quotes": ["if (text[i] === '\\\\') i += 2", "if (false) i += 2"],
  "the escape skip in backticks": ["text[j] === '\\\\' ? 2 : 1", "false ? 2 : 1"],
```

The `idles` line replaces the one that stands. The `misses.push` line sits after the generated
rows, before `const both`. The four twins sit in `steps` before `the timeout test`, after unit
11's three, so the table holds fifteen twins when this unit lands.

Each `from` text was counted once in the landed `leak-rows.js`. TOOL-aTetheredBrood-11 gives
`scanCode` and `scanBacktick` an `end` bound first; its spec rewrites the loop bounds and the calls,
not these four texts, so they are expected to stand. If one moves, the twin names the same
branch as it then stands, and the count guard says so if it does not. None of the three miss rows
holds a heredoc, so unit 11's bound leaves each walk at `text.length`. That is read from unit 11's
§4, UNVERIFIED against its code, which is not built.

The want rises by 9: two generated rows, three misses and four twins, from unit 11's 75 to 84.
The prototype printed 67 verdict lines, all `ok`, over the landed file and its want of 58; the
same twins over the base rows printed FAIL, every row still answers right, for all four. The driver
took 261 ms against 219 ms at the base, PINNED on node a on 2026-11-26.

### What the arm does not check

- The comment branch's boundary condition, a `#` inside a word. That is TOOL-aTetheredBrood-13's.
- That a twin's row is the only one deciding it. A twin reds when any row moves.
- The skip branches of the scanners outside `scanExpansions`.
- A comment inside a double-quoted run or a heredoc body, where `scanQuoted` has no comment branch,
  correctly.

### Files touched (estimate)

- `tools/hooks/scratch-guard.test.sh`

## 5. Acceptance criteria

Each criterion reads the driver's output. The driver is extracted and run alone, with both paths
absolute so that its `require` calls resolve:

```bash
T=$(mktemp -d); mkdir "$T/breaks"
awk '/<<.LEAKJS.$/{f=1;next} /^LEAKJS$/{f=0} f' tools/hooks/scratch-guard.test.sh > "$T/table.js"
node "$T/table.js" "$PWD/tools/hooks" "$T/breaks" > "$T/table.out"
```

- **AC1** — When the extracted driver runs, `grep 'AC2 "ls # ' "$T/table.out"` prints five `ok`
  lines: the hand-written row and S1's four, each `-> null`. No line names `ls # $(`.
  Red when: the generated context is still `ls # $(${i})`, and the grep prints its two base rows.
- **AC2** — When the extracted driver runs, `grep 'comment skip of the walk' "$T/table.out"` prints
  one `ok` line.
  Red when: the generated context is the base form, and the line prints FAIL with
  `every row still answers right`. That is the seen-red, staged by reverting S1's line alone.
- **AC3** — When the extracted driver runs,
  `grep -E 'escape skip|AC2 "echo .*[$][(]tail -f x[)]' "$T/table.out"` prints three miss lines and
  three twin lines, each `ok`.
  Red when: the `misses.push` line is absent, and each of the three twin lines prints FAIL with
  `every row still answers right`.
- **AC4** — When `grep -cE '^(ok   |FAIL )' "$T/table.out"` counts the verdict lines, it equals the
  want of the `check_leak_lines "$sglk/table.out"` line.
  Red when: the want is left where it stood, and `check_leak_lines` prints
  `verdict lines, want`.
  figure: DERIVED, the count of the driver's verdict lines; 84 over unit 11's 75.

## 6. Gates

The suites are the main loop's to run at the close. Only the first reads the edited table; the
others share its guard.

`scratch-guard self-test` · `hook destinations self-test` · `agent-cap self-test` · `verifier fan-out self-test` · `review-join self-test`

New arm: tools/hooks/scratch-guard.test.sh · covers AC1 AC2 AC3 AC4 · the new twins run over the base rows, where each prints FAIL, every row still answers right · the count of verdict lines, 75 to 84

## 7. Open questions

- **F1 — is the population the comment skip alone, or every skip branch of the walk?** Options:
  (a) the comment skip alone, S1 and S2, which is the brief's item 2 as written;
  (b) every skip branch of `scanExpansions`, adding S3's three miss rows and three twins.
  The brief's goal asks for each item's left-shift gate where a row can carry it, and H2's says
  every skip branch of a scanner carries a twin that reds. A row carries it for the three escape
  skips, measured above. With (a), those three stay with no check that fails, which is H2's class
  and can come back as a round-3 finding; the brief's D3 wants no open high. (b) is six verdict
  lines, prototyped green, and changes no code. TOOL-aTetheredBrood-13's §4 counts these four
  twins in its set of the walk's branches. Recommendation (b).
  RESOLVED (agent, 2026-11-26, delegated): (b). The main loop decided it under the run's C9 with
  no owner turn: it is the wider choice and the reversible one, and unit 13 relies on the four
  twins to complete its set.
  options: (b) > (a) · pick: (b) · admitted-by: principle.p18 · widens: none · relaxes: none

## 8. Revision log

- rev-1 · 2026-11-26 · initial draft.
- rev-2 · 2026-11-26 · S3 S4 AC3 AC4 §3 §4 §7 · F1 resolved (b), so S3, AC3 and the count are
  unconditional and the (a) arithmetic is gone; the count starts from unit 11's 75 and ends at 84;
  §3 gains the edges to units 11 and 13.

## 9. Reuse audit

- `python tools/codebase-map/reuse_lookup.py "a removal twin that deletes a scanner's skip branch and asserts the fixture table answers wrong"`
  ranked generic fixture helpers only, none in the hooks kit. No existing seam fits beyond the one
  read above, which this unit extends: the `steps` table and the generated `idles` of the `LEAKJS`
  driver in `tools/hooks/scratch-guard.test.sh`. No new function is minted.
- Recall terms used: `fixture-passes-by-finding-nothing skip branch red twin steps scanExpansions comment leak-rows miss row removal`
